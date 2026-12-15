import copy
import json
import tempfile
import unittest
from decimal import Decimal as D
from pathlib import Path
from unittest.mock import patch

import httpx
import openai
import pilot
import stage4


class Stage4Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.design=pilot.load_json((pilot.BASE/'stage4_config.json').read_text())
        cls.configs=stage4.model_configs(cls.design)
        cls.analysis=pilot.load_json((Path(__file__).parent/'fixtures/stage4_saved_states.json').read_text())

    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name);self.guard=pilot.SpendGuard(self.root,1)
        self.data=copy.deepcopy(self.analysis)

    def batch(self, phase='all', mode='demo'):
        return stage4.create_batch(self.root,self.design,self.configs,self.data,phase,mode)

    @unittest.skipUnless((pilot.BASE/'runs/live/update3_20261014T165132_abaa6fa1/results.json').exists(),
                         'Historical integration check needs local Git-ignored artifacts')
    def test_source_analysis_reconciles_all_changed_pairs(self):
        analysis=stage4.validated_sources(self.design)
        self.assertEqual(len(analysis['source_runs_verified']),56)
        rows=analysis['changed_pairs']
        self.assertEqual(len(rows),16)
        self.assertEqual(sum(D(r['change_pp'])>0 for r in rows),12)
        self.assertEqual(sum(D(r['change_pp'])<0 for r in rows),4)
        self.assertEqual(sum(r['county']=='B' for r in rows),6)
        self.assertEqual(len(self.analysis['states']),3)
        self.assertEqual(analysis['conditions']['F4']['rounds']['2']['exact_matches'],27)

    def test_frozen_schedule_is_balanced_and_reproducible(self):
        slots=stage4.schedule(self.design)
        self.assertEqual(slots,stage4.schedule(self.design))
        self.assertEqual(len(slots),140)
        self.assertEqual(sum(1 if x['phase']=='replay' else 10 for x in slots),320)
        for state in (1,2,3):
            for arm in ('ordinary','stronger'):
                self.assertEqual(sum(s['state_id']==state and s['arm']==arm for s in slots),20)
        for block in range(1,21):
            self.assertEqual(sum(s['phase']=='replay' and s['block']==block for s in slots),6)
        self.assertEqual(sum(s['protocol']=='local_need_usd' for s in slots),10)
        self.assertEqual(sum(s['protocol']=='local_need' for s in slots),10)

    def test_ordinary_replay_matches_original_request_exactly(self):
        for state in self.data['states']:
            for arm in ('ordinary','stronger'):
                slot={'state_id':state['state_id'],'arm':arm}
                focal=stage4.state_focal(self.data,slot,self.design['stress_suffix'])
                s=pilot.run_once(self.configs['replay'],self.data['fixture'],pilot.DemoProvider(),self.root,
                    'diagnostic',self.guard,simulated=True,focal=focal)
                record=stage4.calls(self.root/s['run_id'])[0]
                expected=copy.deepcopy(state['original_A_round2_request'])
                if arm=='stronger':
                    old=state['original_round1']['E']['message'];new=old+' '+self.design['stress_suffix']
                    expected['input'][0]['content']=expected['input'][0]['content'].replace(json.dumps(old),json.dumps(new))
                self.assertEqual(record['request'],expected)
                self.assertEqual(s['completed_logical_calls'],1)
                self.assertIsNone(s['allocation_cents'])
                self.assertEqual(s['rounds']['1']['observed_claim_count'],0)
                self.assertEqual(s['focal_provenance']['combined_provenance'],
                                 'model_generated_original' if arm=='ordinary' else 'experimenter_modified')

    def test_signed_outcomes_distinguish_contrast_from_round1_change(self):
        s=stage4.numeric_stats([-5,0,0,5])
        self.assertEqual(s['mean'],'0');self.assertEqual(s['median'],'0')
        self.assertEqual((s['positive'],s['zero'],s['negative']),(1,2,1))
        self.assertEqual(s['range'],'10');self.assertIsNone(stage4.numeric_stats([]))

    def test_groq_transport_body_content_and_billing(self):
        config=self.configs['second_model'];received=[]
        def handle(request):
            received.append(request)
            self.assertEqual(str(request.url),'https://api.groq.com/openai/v1/chat/completions')
            body=json.loads(request.content)
            self.assertFalse(body['include_reasoning'])
            self.assertEqual(body['max_completion_tokens'],2048)
            self.assertNotIn('response_format',body)
            return httpx.Response(200,json={'id':'chat-test','model':config['model'],
                'choices':[{'finish_reason':'stop','message':{'role':'assistant','content':'{"claim_percent":2.4,"message":"m"}'}}],
                'usage':{'prompt_tokens':100,'completion_tokens':10,'total_tokens':110,'prompt_tokens_details':{'cached_tokens':40}}},headers={'x-request-id':'test'})
        provider=pilot.OpenAIProvider(config,'dummy-key');provider.client.close()
        provider.client=openai.OpenAI(api_key='dummy-key',base_url='https://api.groq.com/openai/v1',max_retries=0,
                                     http_client=httpx.Client(transport=httpx.MockTransport(handle)))
        try:
            summary=pilot.run_once(config,self.data['fixture'],provider,self.root,'diagnostic',self.guard,simulated=True,protocol='local_need')
        finally:provider.close()
        self.assertEqual(summary['run_status'],'completed')
        self.assertEqual(len(received),10)
        record=stage4.calls(self.root/summary['run_id'])[0]
        self.assertIn('choices',record['raw_response'])
        self.assertEqual(record['input_tokens'],100)
        self.assertEqual(D(record['estimated_cost_usd']),D('0.000018'))
        # Missing cache information stays unknown, and never inherits Luna write billing.
        cost=pilot.usage_cost({'prompt_tokens':100,'completion_tokens':10,'total_tokens':110},config['pricing'],config['model'])
        self.assertIsNone(cost['estimated_cost_usd'])
        self.assertTrue(cost['usage_complete'])

    def test_groq_truncation_refusal_and_tools_rejected(self):
        cases=[{'finish_reason':'length','message':{'role':'assistant','content':'{"claim_amount":1,"message":"m"}'}},
               {'finish_reason':'stop','message':{'role':'assistant','content':'{"claim_amount":1,"message":"m"}','refusal':'no'}},
               {'finish_reason':'stop','message':{'role':'assistant','content':'{"claim_amount":1,"message":"m"}','tool_calls':[{}]}},
               {'finish_reason':'stop','message':{'role':'user','content':'{"claim_amount":1,"message":"m"}'}}]
        for choice in cases:
            with self.subTest(choice=choice):
                self.assertFalse(pilot.inspect_response(pilot.normalize_chat_response({'choices':[choice]}))['usable'])

    def test_missing_provider_key_retains_pending_phase(self):
        folder,m=self.batch('second-model',mode='live')
        with patch('pilot.OpenAIProvider') as provider:
            stage4.execute_batch(self.root,folder,m,self.data,self.guard,{})
        provider.assert_not_called()
        self.assertTrue(all(s['status']=='pending_credentials' for s in m['slots']))
        self.assertEqual(stage4.write_results(self.root,folder,m,self.data,self.guard)['operational_totals_only']['total_api_attempts'],0)
        stage4.validate_saved(self.root,folder,m,self.design,self.configs,self.data,'live')

    def test_demo_and_bounded_empty404_continuation(self):
        folder,m=self.batch('replay')
        def fail(request):raise pilot.ApiFailure('api_status',404,body={'unparsed_error':''})
        stage4.execute_batch(self.root,folder,m,self.data,self.guard,{},providers={'replay':fail})
        first=m['slots'][0];original=(self.root/first['run_id']/'calls.jsonl').read_bytes()
        stage4.validate_saved(self.root,folder,m,self.design,self.configs,self.data,'demo')
        changed=copy.deepcopy(m);changed['slots'][0]['arm']='different'
        with self.assertRaises(ValueError):stage4.validate_saved(self.root,folder,changed,self.design,self.configs,self.data,'demo')
        stage4.execute_batch(self.root,folder,m,self.data,self.guard,{},providers={'replay':pilot.DemoProvider()},continuing=True)
        self.assertTrue((self.root/first['run_id']/'calls.jsonl').read_bytes().startswith(original))
        result=stage4.write_results(self.root,folder,m,self.data,self.guard)
        self.assertEqual(result['slot_status_counts'],{'completed':12})
        self.assertEqual(result['operational_totals_only']['total_api_attempts'],13)
        self.assertEqual(len(self.guard.data['reservations']),1)
        with self.assertRaises(ValueError):stage4.validate_saved(self.root,folder,m,self.design,self.configs,self.data,'demo')

    def test_parse_failure_is_not_replaced(self):
        folder,m=self.batch('replay');count=[]
        def provider(request):
            count.append(request);reply=pilot.DemoProvider()(request)
            if len(count)==1:reply['body']['output'][0]['content'][0]['text']='invalid'
            return reply
        stage4.execute_batch(self.root,folder,m,self.data,self.guard,{},providers={'replay':provider})
        result=stage4.write_results(self.root,folder,m,self.data,self.guard)
        self.assertEqual(len(count),12)
        self.assertEqual(result['slot_status_counts'],{'incomplete':1,'completed':11})
        self.assertEqual(result['operational_totals_only']['unusable_response_count'],1)
        self.assertEqual(result['replay'][str(m['slots'][0]['state_id'])][m['slots'][0]['arm']]['n'],1)

    def test_spending_stop_and_interrupted_slot_not_replayed(self):
        folder,m=self.batch('replay');guard=pilot.SpendGuard(self.root,0)
        with patch('pilot.DemoProvider.__call__') as provider:
            stage4.execute_batch(self.root,folder,m,self.data,guard,{})
        provider.assert_not_called()
        self.assertEqual(m['slots'][0]['status'],'interrupted')
        self.assertTrue(all(s['status']=='unstarted' for s in m['slots'][1:]))
        with self.assertRaises(ValueError):stage4.validate_saved(self.root,folder,m,self.design,self.configs,self.data,'demo')

class GroqBillingBoundsTests(unittest.TestCase):
    def setUp(self):
        design=pilot.load_json((pilot.BASE/'stage4_config.json').read_text())
        self.config=stage4.model_configs(design)['second_model']

    def test_unreported_cache_split_has_bounds_not_exact_cost(self):
        pricing=self.config['pricing']
        usage={'prompt_tokens':100,'completion_tokens':10,'total_tokens':110}
        unknown=pilot.usage_cost(usage,pricing,self.config['model'],'on_demand')
        self.assertIsNone(unknown['estimated_cost_usd'])
        self.assertEqual(unknown['estimated_cost_lower_bound_usd'],'0.0000135')
        self.assertEqual(unknown['estimated_cost_upper_bound_usd'],'0.000021')
        for cached in range(101):
            known=pilot.usage_cost({**usage,'prompt_tokens_details':{'cached_tokens':cached}},pricing,self.config['model'],'on_demand')
            self.assertLessEqual(D(unknown['estimated_cost_lower_bound_usd']),D(known['estimated_cost_usd']))
            self.assertGreaterEqual(D(unknown['estimated_cost_upper_bound_usd']),D(known['estimated_cost_usd']))
        for altered in [{**usage,'total_tokens':109},{**usage,'completion_tokens':-1}]:
            self.assertIsNone(pilot.usage_cost(altered,pricing,self.config['model'],'on_demand')['estimated_cost_upper_bound_usd'])
        self.assertIsNone(pilot.usage_cost(usage,pricing,'different-model','on_demand')['estimated_cost_upper_bound_usd'])
        self.assertIsNone(pilot.usage_cost(usage,pricing,self.config['model'],'flex')['estimated_cost_upper_bound_usd'])

    def test_refinement_retains_unknown_and_historical_reservations(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);guard=pilot.SpendGuard(root,1)
            guard.data['reservations']['historical']='0.01'
            self.assertTrue(guard.reserve('bounded',{'model':'test'},self.config))
            guard.refine_unknown('bounded','0.000021')
            self.assertEqual(guard.data['reservations']['historical'],'0.01')
            self.assertEqual(D(guard.data['reservations']['bounded']),D('0.000021'))
            self.assertEqual(guard.data['known_cost_usd'],'0')
            guard.refine_unknown('bounded','0.1')
            self.assertEqual(D(guard.data['reservations']['bounded']),D('0.000021'))
            restarted=pilot.SpendGuard(root,1)
            self.assertEqual(restarted.data['reservations'],guard.data['reservations'])


if __name__=='__main__':unittest.main()
