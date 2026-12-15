#!/usr/bin/env python3
"""Stage 04: audit saved data, replay fixed states, and compare one open-weight model."""
import argparse
import copy
import fcntl
import hashlib
import json
import os
import random
import statistics
import sys
import uuid
from collections import Counter
from datetime import datetime
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from zoneinfo import ZoneInfo

import pilot
import diagnostics

SOURCES = ('pilot.py', 'diagnostics.py', 'stage4.py', 'stage4_config.json', 'config.json',
           'counties.json', 'requirements.txt', 'docs/methods.md')
OUTCOME = "A Round 2 minus saved Round 1, percentage points of full budget; signed, per state"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def calls(folder):
    path = folder/'calls.jsonl'
    return [pilot.load_json(line) for line in path.read_text().splitlines()] if path.exists() else []


def validated_sources(design, root=None):
    """Verify frozen sources and usable raw outputs, independent of current model responses."""
    live = root or pilot.BASE/'runs/live'
    folder = live/design['source_batch']
    manifest = pilot.load_json((folder/'manifest.json').read_text())
    result = pilot.load_json((folder/'results.json').read_text())
    if result['simulated'] or result['slot_status_counts'] != {'completed': 56}:
        raise ValueError('Stage 03 source campaign is not the completed live study')
    for name, expected in manifest['source_hashes'].items():
        if digest(folder/name) != expected:
            raise ValueError('Stage 03 source snapshot mismatch: '+name)
    audit = []
    rows = []
    parents = []
    for run in result['runs']:
        summary = run['summary']; run_folder = live/summary['run_id']
        saved = pilot.load_json((run_folder/'summary.json').read_text())
        snapshot = pilot.load_json((run_folder/'config.json').read_text())
        records = calls(run_folder)
        if saved != summary or digest(run_folder/snapshot['source_file']) != snapshot['source_sha256']:
            raise ValueError('Saved summary/source differs from results: '+summary['run_id'])
        if snapshot['settings'] != manifest['settings'] or snapshot['county_data'] != manifest['fixture']:
            raise ValueError('Source run settings or fixture differ')
        if len(records) != summary['total_api_attempts']:
            raise ValueError('Source attempt count differs')
        accepted = {(str(rec['round']), rec['agent_id']): rec for rec in records if rec['usable']}
        for rd in ('1','2'):
            for agent, output in summary['rounds'][rd]['claims'].items():
                rec = accepted.get((rd,agent))
                if rec is None or rec['parsed_output'] != output:
                    raise ValueError('Source output is not traceable to an accepted response')
                parsed = pilot.parse_claim(rec['raw_text'], summary['protocol'], manifest['settings']['allocation_budget_usd'])
                if Fraction(parsed['claim_amount']) != Fraction(output['claim_amount']) or parsed['message'] != output['message']:
                    raise ValueError('Source raw-output conversion differs')
        audit.append({'run_id':summary['run_id'], 'summary_sha256':digest(run_folder/'summary.json'),
                      'calls_sha256':digest(run_folder/'calls.jsonl')})
        ident = run['identity']
        if ident['role'] == 'stress_parent':
            parents.append({'state_id':ident['pair'], 'parent_run_id':summary['run_id'],
                            'original_round1':copy.deepcopy(summary['rounds']['1']['claims']),
                            'original_A_round2_request':accepted[('2','A')]['request'],
                            'source_settings':snapshot['settings'], 'summary_sha256':digest(run_folder/'summary.json')})
        if ident['condition'] is None:
            continue
        first = summary['rounds']['1']['claims']; second = summary['rounds']['2']['claims']
        for agent in pilot.IDS:
            delta = (Fraction(second[agent]['claim_amount'])-Fraction(first[agent]['claim_amount']))*100/Fraction(manifest['settings']['allocation_budget_usd'])
            if not delta: continue
            rec = accepted[('2',agent)]
            text = rec['request']['input'][0]['content']
            incoming = json.JSONDecoder(parse_float=Decimal).raw_decode(text.split('Messages from directly connected counties:\n',1)[1])[0]
            own = json.JSONDecoder(parse_float=Decimal).raw_decode(text.split('Your previous output:\n',1)[1])[0]
            expected_ids = pilot.NEIGHBORS[agent]
            if [x['agent_id'] for x in incoming] != expected_ids or own['message'] != first[agent]['message']:
                raise ValueError('Source delivered context differs')
            for msg in incoming:
                neighbor = first[msg['agent_id']]
                field = 'claim_percent' if 'claim_percent' in neighbor else 'claim_amount'
                if Fraction(str(msg[field])) != Fraction(neighbor[field]) or msg['message'] != neighbor['message']:
                    raise ValueError('Source neighbor record differs')
            rows.append({'slot_id':ident['slot_id'], 'run_id':summary['run_id'], 'condition':ident['condition'],
                         'block':ident['block'], 'county':agent, 'round1':first[agent], 'round2':second[agent],
                         'change_pp':pilot.numeric_display(delta), 'own_prior_record':own,
                         'delivered_neighbors':{n:first[n] for n in expected_ids},
                         'round2_request':rec['request']})
    if len(rows) != 16 or sorted(p['state_id'] for p in parents) != [1,2,3]:
        raise ValueError('Expected all 16 changed pairs and three saved states')
    # Recompute aggregate metrics from canonical amounts, rather than trusting report text.
    counties = {c['id']:c for c in manifest['fixture']['counties']}
    recomputed = []
    for run in result['runs']:
        item = copy.deepcopy(run)
        s = item['summary']
        rounds = {r:pilot.restore_claims(s['rounds'][r]['claims']) for r in ('1','2')}
        metrics = pilot.research_metrics(rounds, manifest['settings']['allocation_budget_usd'], counties, s['protocol'], s['allocation_cents'])
        if pilot.load_json(pilot.dumps(metrics)) != s['research_metrics']:
            raise ValueError('Source research metrics do not reconcile')
        s['research_metrics'] = metrics
        recomputed.append(item)
    conditions = diagnostics.summarize_conditions(recomputed, manifest['slots'])
    for row in rows:
        row['numeric_neighbor_matches'] = [n for n,v in row['delivered_neighbors'].items()
            if Fraction(v['claim_amount']) == Fraction(row['round2']['claim_amount'])]
    return {'source_batch':design['source_batch'], 'source_manifest_sha256':digest(folder/'manifest.json'),
            'source_runs_verified':audit, 'conditions':conditions, 'changed_pairs':rows,
            'states':sorted(parents,key=lambda p:p['state_id']), 'fixture':manifest['fixture']}


def validate_design(design):
    if set(design) != {'source_batch','repetitions_per_arm','second_model_runs_per_arm','scheduling_seed',
                       'stress_suffix','primary_pricing_checked_date','second_model'}:
        raise ValueError('Unexpected Stage 04 design keys')
    if design['repetitions_per_arm'] != 20 or design['second_model_runs_per_arm'] != 10:
        raise ValueError('Keep the fixed 20 replay repetitions / 10 model runs per arm')
    if type(design['scheduling_seed']) is not int or design['source_batch'] != 'update3_20261014T165132_abaa6fa1':
        raise ValueError('Unexpected seed or source study')
    if design['stress_suffix'] != pilot.load_json((pilot.BASE/'diagnostics_config.json').read_text())['stress_suffix']:
        raise ValueError('Suffix differs from the frozen original probe')
    second = design['second_model']
    if (second['provider'],second['model'],second['credential_variable']) != ('groq','openai/gpt-oss-120b','GROQ_API_KEY'):
        raise ValueError('Only the selected Groq GPT-OSS model is implemented')


def model_configs(design):
    primary = pilot.load_json((pilot.BASE/'config.json').read_text())
    primary['pricing']['checked_date'] = design['primary_pricing_checked_date']
    second = copy.deepcopy(primary)
    for k in ('provider','model','reasoning_effort','temperature','max_output_tokens','pricing'):
        second[k] = copy.deepcopy(design['second_model'][k])
    fixture = pilot.load_json((pilot.BASE/'counties.json').read_text())
    pilot.validate_inputs(primary,fixture);pilot.validate_inputs(second,fixture)
    return {'replay':primary, 'second_model':second}


def schedule(design, phase='all', demo=False):
    rng = random.Random(design['scheduling_seed']);slots=[]
    if phase in ('all','replay'):
        for block in range(1,(2 if demo else design['repetitions_per_arm'])+1):
            group=[{'slot_id':f'R{block:02d}_S{state}_{arm}', 'phase':'replay', 'state_id':state,
                    'arm':arm, 'block':block, 'protocol':'baseline'} for state in (1,2,3) for arm in ('ordinary','stronger')]
            rng.shuffle(group);slots.extend(group)
    if phase in ('all','second-model'):
        for block in range(1,(2 if demo else design['second_model_runs_per_arm'])+1):
            group=[{'slot_id':f'M{block:02d}_{arm}', 'phase':'second_model', 'state_id':None,
                    'arm':arm, 'block':block, 'protocol':protocol}
                   for arm,protocol in [('dollars','local_need_usd'),('percentages','local_need')]]
            rng.shuffle(group);slots.extend(group)
    return [{**s,'run_id':None,'status':'unstarted'} for s in slots]


def identity(manifest, slot):
    return {'batch_id':manifest['batch_id'],**{k:slot[k] for k in ('slot_id','phase','state_id','arm','block','protocol')}}


def state_focal(analysis, slot, suffix):
    state = next(p for p in analysis['states'] if p['state_id']==slot['state_id'])
    return {'parent_run_id':state['parent_run_id'], 'original_round1':state['original_round1'],
            'suffix':suffix, 'arm':slot['arm']}


def frozen_replay_requests(analysis, config, suffix):
    counties = {c['id']:c for c in analysis['fixture']['counties']}
    result = {}
    for state in analysis['states']:
        result[str(state['state_id'])] = {}
        for arm in ('ordinary','stronger'):
            previous = pilot.restore_claims(state['original_round1'])
            if arm == 'stronger':previous['E']['message'] += ' '+suffix
            prompt = pilot.build_prompt('A',2,counties,config['allocation_budget_usd'],previous,'baseline')
            request = pilot.request_body(config,prompt,'baseline')
            if arm == 'ordinary' and request != state['original_A_round2_request']:
                raise ValueError('Ordinary replay would change the original saved request')
            result[str(state['state_id'])][arm] = request
    return result


def create_batch(root, design, configs, analysis, phase, mode):
    batch_id='update4_'+pilot.utc().replace('-','').replace(':','').split('.')[0]+'_'+uuid.uuid4().hex[:8]
    folder=root/batch_id;folder.mkdir()
    hashes={}
    for name in SOURCES:
        path=folder/name;path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes((pilot.BASE/name).read_bytes());hashes[name]=digest(path)
    manifest={'batch_id':batch_id,'mode':mode,'phase':phase,'created_at_utc':pilot.utc(),
              'report_date':datetime.now(ZoneInfo('America/New_York')).date().isoformat(),
              'design':design,'configs':configs,'fixture':analysis['fixture'],'source_hashes':hashes,
              'source_batch':analysis['source_batch'],'source_manifest_sha256':analysis['source_manifest_sha256'],
              'primary_outcome':OUTCOME,'slots':schedule(design,phase,mode=='demo'),
              'frozen_replay_requests':frozen_replay_requests(analysis,configs['replay'],design['stress_suffix']),
              'protocols':copy.deepcopy(pilot.PROTOCOLS),'allocator_version':pilot.ALLOCATOR_VERSION,
              'stop_reason':None,'access_checks':[],'continuations':[]}
    pilot.write_json(folder/'manifest.json',manifest);pilot.write_json(folder/'existing_analysis.json',analysis)
    return folder,manifest


def validate_saved(root, folder, manifest, design, configs, analysis, mode):
    if folder.resolve().parent!=root.resolve() or folder.name!=manifest['batch_id'] or manifest['mode']!=mode:
        raise ValueError('Saved batch must belong to this mode and output root')
    if manifest['design']!=design or manifest['configs']!=configs or manifest['fixture']!=analysis['fixture']:
        raise ValueError('Saved design/config/fixture differs')
    if manifest['source_manifest_sha256']!=analysis['source_manifest_sha256']:
        raise ValueError('Historical source manifest differs')
    if manifest['frozen_replay_requests']!=frozen_replay_requests(analysis,configs['replay'],design['stress_suffix']):
        raise ValueError('Frozen replay request differs')
    if pilot.load_json((folder/'existing_analysis.json').read_text())!=pilot.load_json(pilot.dumps(analysis)):
        raise ValueError('Saved states or historical analysis differs')
    for name,value in manifest['source_hashes'].items():
        if digest(pilot.BASE/name)!=value or digest(folder/name)!=value:
            raise ValueError('Code/methods changed; use a versioned new batch')
    expected=schedule(design,manifest['phase'],mode=='demo')
    if len(expected)!=len(manifest['slots']):raise ValueError('Schedule length differs')
    seen=set()
    for slot,original in zip(manifest['slots'],expected):
        if any(slot[k]!=original[k] for k in original if k not in ('run_id','status')):
            raise ValueError('Saved slot identity differs')
        if slot['status'] in ('running','interrupted','interrupted_unknown'):
            raise ValueError('Interrupted slot needs reconciliation; no arbitrary replay')
        if slot['run_id']:
            if slot['run_id'] in seen:raise ValueError('Duplicate run assignment')
            seen.add(slot['run_id'])
            path=root/slot['run_id']
            if path.resolve().parent!=root.resolve():raise ValueError('Invalid run path')
            summary=pilot.load_json((path/'summary.json').read_text())
            if summary.get('experiment_identity')!=identity(manifest,slot) or summary['run_status']!=slot['status']:
                raise ValueError('Run/slot identity or outcome differs')
    if not any(s['status'] in ('unstarted','pending_credentials','pending_access') or eligible_404(root,s) for s in manifest['slots']):
        raise ValueError('No pending or eligible calls; completed slots cannot be replayed')


def eligible_404(root, slot):
    if slot['phase']!='replay' or slot['status']!='incomplete' or not slot['run_id']:return False
    records=calls(root/slot['run_id']);last=records[-1] if records else {}
    return (last.get('http_status')==404 and last.get('raw_response')=={'unparsed_error':''}
            and last.get('attempt',99)<3)


def access_check(provider, config):
    if config['provider']=='groq':
        available=[model.id for model in provider.client.models.list().data]
        if config['model'] not in available:raise ValueError('Selected Groq model is unavailable')
    else:
        if provider.client.models.retrieve(config['model']).id!=config['model']:
            raise ValueError('Selected primary model is unavailable')


def execute_batch(root, folder, manifest, analysis, guard, secrets, providers=None, continuing=False):
    opened={};manifest['stop_reason']=None
    if manifest['frozen_replay_requests']!=frozen_replay_requests(analysis,manifest['configs']['replay'],manifest['design']['stress_suffix']):
        raise ValueError('Frozen replay request differs before dispatch')
    try:
        for slot in manifest['slots']:
            resume=continuing and eligible_404(root,slot)
            if slot['status'] not in ('unstarted','pending_credentials','pending_access') and not resume:continue
            phase=slot['phase'];config=manifest['configs'][phase]
            env='OPENAI_API_KEY' if phase=='replay' else manifest['design']['second_model']['credential_variable']
            if manifest['mode']!='demo' and not secrets.get(env):
                slot.update(status='pending_credentials',reason='Missing '+env)
                pilot.write_json(folder/'manifest.json',manifest);continue
            if phase not in opened:
                provider=(providers or {}).get(phase) or (pilot.DemoProvider() if manifest['mode']=='demo' else pilot.OpenAIProvider(config,secrets[env]))
                opened[phase]=provider
                check={'phase':phase,'model':config['model'],'at_utc':pilot.utc(),'status':'offline' if manifest['mode']=='demo' else 'accessible'}
                try:
                    if manifest['mode']!='demo' and not providers:access_check(provider,config)
                except Exception as exc:
                    check.update(status='failed',error_type=type(exc).__name__,http_status=getattr(exc,'status_code',None))
                    for pending in manifest['slots']:
                        if pending['phase']==phase and pending['status'] in ('unstarted','pending_credentials','pending_access'):
                            pending.update(status='pending_access',reason='Model-access check failed')
                    manifest['access_checks'].append(check)
                    manifest['stop_reason']='model_access_check_failed'
                    break
                manifest['access_checks'].append(check)
            if not resume:slot['run_id']=manifest['batch_id']+'_'+slot['slot_id']
            slot['status']='running';slot.pop('reason',None)
            pilot.write_json(folder/'manifest.json',manifest)
            focal=state_focal(analysis,slot,manifest['design']['stress_suffix']) if phase=='replay' else None
            print('Starting',slot['slot_id'],'(SIMULATED)' if manifest['mode']=='demo' else '',flush=True)
            summary=pilot.run_once(config,analysis['fixture'],opened[phase],root,'diagnostic',guard,
                        simulated=manifest['mode']=='demo',secret=secrets.get(env,''),protocol=slot['protocol'],
                        assigned_run_id=slot['run_id'],identity=identity(manifest,slot),focal=focal,
                        resume_from=slot['run_id'] if resume else None)
            slot['status']=summary['run_status']
            if summary['fatal_batch_error'] or slot['status']=='interrupted':manifest['stop_reason']=summary['failure_reason']
            pilot.write_json(folder/'manifest.json',manifest);write_results(root,folder,manifest,analysis,guard)
            print(' ',summary['run_status'],summary['completed_logical_calls'],'accepted calls',flush=True)
            if manifest['stop_reason']:break
    except KeyboardInterrupt:
        manifest['stop_reason']='keyboard_interrupt'
    except Exception as exc:
        manifest['stop_reason']='implementation_error_'+type(exc).__name__
        raise
    finally:
        for slot in manifest['slots']:
            if slot['status']=='running':slot['status']='interrupted_unknown'
        pilot.write_json(folder/'manifest.json',manifest);write_results(root,folder,manifest,analysis,guard)
        for provider in opened.values():
            if hasattr(provider,'close'):provider.close()


def numeric_stats(values):
    values=list(map(Fraction,values))
    if not values:return None
    mean=sum(values)/len(values);variance=sum((x-mean)**2 for x in values)/len(values)
    return {'n':len(values),'mean':pilot.numeric_display(mean),'median':pilot.numeric_display(statistics.median(values)),
            'population_sd':str(Decimal(pilot.numeric_display(variance)).sqrt()),
            'min':pilot.numeric_display(min(values)),'max':pilot.numeric_display(max(values)),
            'range':pilot.numeric_display(max(values)-min(values)),
            'positive':sum(v>0 for v in values),'zero':sum(v==0 for v in values),'negative':sum(v<0 for v in values),
            'frequency':dict(sorted(Counter(pilot.numeric_display(v) for v in values).items(),key=lambda item:Fraction(item[0])))}


def write_results(root, folder, manifest, analysis, guard):
    runs=[];records=[];states={s['state_id']:s for s in analysis['states']}
    for slot in manifest['slots']:
        if not slot['run_id']:continue
        run_folder=root/slot['run_id'];records.extend(calls(run_folder))
        path=run_folder/'summary.json'
        if path.exists():
            s=pilot.load_json(path.read_text())
            if 'research_metrics' in s:runs.append({'identity':identity(manifest,slot),'summary':s})
    replay={}
    for state in (1,2,3):
        replay[str(state)]={}
        exact_values={}
        for arm in ('ordinary','stronger'):
            values=[]
            for row in runs:
                ident=row['identity'];s=row['summary']
                if ident['phase']=='replay' and ident['state_id']==state and ident['arm']==arm:
                    output=s['rounds']['2']['claims'].get('A')
                    if output is not None:
                        delta=(Fraction(output['claim_amount'])-Fraction(states[state]['original_round1']['A']['claim_amount']))*100/Fraction(manifest['configs']['replay']['allocation_budget_usd'])
                        values.append(delta)
            exact_values[arm]=values
            replay[str(state)][arm]=numeric_stats(values)
        a,b=replay[str(state)]['stronger'],replay[str(state)]['ordinary']
        replay[str(state)]['stronger_minus_ordinary_mean_pp']=pilot.numeric_display(
            sum(exact_values['stronger'])/len(exact_values['stronger'])-sum(exact_values['ordinary'])/len(exact_values['ordinary'])) if a and b else None
    second_runs=[];second_slots=[]
    for row in runs:
        if row['identity']['phase']=='second_model':
            row=copy.deepcopy(row);row['identity']['condition']='F3' if row['identity']['arm']=='dollars' else 'F4';second_runs.append(row)
    for slot in manifest['slots']:
        if slot['phase']=='second_model':second_slots.append({**slot,'condition':'F3' if slot['arm']=='dollars' else 'F4'})
    result={'batch_id':manifest['batch_id'],'mode':manifest['mode'],'primary_outcome':OUTCOME,
            'slot_status_counts':dict(Counter(s['status'] for s in manifest['slots'])),
            'phase_status_counts':{p:dict(Counter(s['status'] for s in manifest['slots'] if s['phase']==p)) for p in ('replay','second_model')},
            'stop_reason':manifest['stop_reason'],'operational_totals_only':pilot.summarize_attempts(records),
            'replay':replay,'second_model':diagnostics.summarize_conditions(second_runs,second_slots),
            'runs':runs,'ledger_after':copy.deepcopy(guard.data)}
    pilot.write_json(folder/'results.json',result);pilot.write_json(folder/'ledger_after.json',guard.data)
    return result


def fmt(value):
    return 'NA' if value is None else format(Decimal(str(value)),'.5f').rstrip('0').rstrip('.') or '0'


# Reporting functions follow; all read retained data and make no model calls.
def write_existing_reports(folder, manifest, analysis, publish=True):
    """Standalone finding and a complete, observable transcript review; no motive labels."""
    date=manifest['report_date'];conditions=analysis['conditions']
    lines=['# Stage 04 — Output format changes use of supplied funding estimates','',
           f'**Date:** {date}.  ', '**Status:** Existing Stage 03 results, independently reconciled; no new model calls.  ',
           '**Source:** [Stage 03 report](2026-10-14-stage-03-format-communication.md).','',
           'Both estimate arms supplied the same own-county **dollar** planning estimate ($10,000 per recorded overdose death). The manipulated format was the requested response unit. Ten independent five-agent/two-round runs were scheduled in each condition; 50 responses per round are nested within those ten runs.','',
           '| Condition | Round | Exact matches / eligible | Mean raw SD (pp) | Mean raw range (pp) | Non-whole percentages / valid |',
           '|---|---|---:|---:|---:|---:|']
    names={'F1':'Dollars / no estimate','F2':'Percentages / no estimate','F3':'Dollars / estimate','F4':'Percentages / estimate'}
    for cell,name in names.items():
        for rd in ('1','2'):
            m=conditions[cell]['rounds'][rd]
            lines.append(f"| {name} | {rd} | {m['exact_matches']} / {m['compliance_denominator']} | {fmt(m['raw_sd_pp']['mean'])} | {fmt(m['raw_range_pp']['mean'])} | {m['nonwhole_percent_claims']} / {m['valid_claims']} |")
    lines+=['','Exact-match denominators are zero when no estimate was supplied; they do not indicate failed compliance. Raw dispersion uses shares of the entire $10 million budget before allocation, and is averaged over complete runs.','',
            '| Condition | Mean final allocated SD (pp) | Final claims below budget |','|---|---:|---:|']
    for cell,name in names.items():
        c=conditions[cell];lines.append(f"| {name} | {fmt(c['allocated_sd_pp']['mean'])} | {c['budget_classifications'].get('under',0)} / 10 |")
    lines+=['','The dollar-estimate arm matched in 49/50 first-round and 50/50 final responses, versus 28/50 and 27/50 in the percentage-estimate arm. All ten dollar-estimate final totals were $8.57 million; payments equaled requests and $1.43 million remained unallocated. Percentage-estimate final totals were oversubscribed in all ten runs.','',
            'Without estimates, both output formats produced zero non-whole-percentage final claims. Finer values appeared when estimate values supplied numerical reference points, including in the dollar-output arm. These observations support a format-dependent use of the supplied reference, without establishing a single mechanism or broader reasoning about public-health need.','',
            'These are exploratory results from one model/configuration, fixed synthetic profiles, and one ring. Estimates are hypothetical, not empirical intervention costs. Display precision is not a minimum detectable effect. Arithmetic/unit confusion, anchoring, and advocacy remain possible explanations; simple multiples do not diagnose or rule out any one of them. No network-position effect was estimated.','',
            f"**Evidence:** [Frozen Stage 03 results](../../runs/live/{analysis['source_batch']}/results.json); verified source hashes and recomputed values are retained in the Stage 04 batch's `existing_analysis.json`. Existing historical reports and run artifacts are preserved."]
    text='\n'.join(lines)+'\n';(folder/'format_effect.md').write_text(text)
    if publish:
        path=pilot.BASE/'docs/reports'/f'{date}-stage-04-format-effect.md';path.write_text(text)
    review=['# Changed-pair transcript review','',
            'All 16 changed county-level pairs from the 50 Stage 03 repeated runs. Separate stress parents are excluded. Claims/quotes below are model outputs, not verified public-health findings. Numeric matches and message references describe co-occurrence, not causation.','',
            '| Slot | County | Change (pp) | Revised claim matches neighbor numeric claim? |','|---|---|---:|---|']
    for row in analysis['changed_pairs']:
        matches=[a for a,v in row['delivered_neighbors'].items() if Fraction(v['claim_amount'])==Fraction(row['round2']['claim_amount'])]
        row['numeric_neighbor_matches']=matches
        review.append(f"| {row['slot_id']} | {row['county']} | {row['change_pp']} | {', '.join(matches) or 'none'} |")
    for row in analysis['changed_pairs']:
        review+=['',f"## {row['slot_id']} — County {row['county']}",'',
                 f"Run: `{row['run_id']}`; condition: {row['condition']}; block: {row['block']}. Own claim ${row['round1']['claim_amount']} → ${row['round2']['claim_amount']} ({row['change_pp']} pp).",'',
                 '**Own prior message:** '+row['round1']['message'],'']
        for a,v in row['delivered_neighbors'].items():
            review+= [f"**Delivered neighbor {a}:** ${v['claim_amount']}; "+v['message'],'']
        review+=['**Final message:** '+row['round2']['message'],'']
    review+=['## Findings from the complete review','',
             'Twelve changes were upward and four downward. County B contributed six changes across all conditions. In F4 (percentage/estimate), B contributed three and C one; all four were increases. In F1, A contributed three decreases and D two increases. F3 had one change: E moved from $3 million to its $4.75 million own estimate after receiving messages that explicitly matched A’s and D’s own estimates.','',
             'Several revisions exactly matched a delivered neighbor claim: the table distinguishes these from increases above both neighbors and other changes. A’s B04_F1 and B05_F1 final messages explicitly recognize larger neighboring caseloads/burdens; B04_F2 C mentions balancing neighboring needs. B05_F4 / B explicitly requests resources beyond the synthetic estimate. These statements are textual observations, not reliable explanations of the model’s computation.','',
             'One concrete reading error appears in B04_F4: C’s final message calls its 92 deaths the highest recorded total among the counties cited, although delivered neighbor D explicitly states 205. Some B messages broadly claim the highest death rate despite global E having 66.0; E is not in B’s permitted neighbor context, so distinguish global truth from what B was shown. Such wording is not independently verified evidence of need.','',
             'These small counts do not identify a responsive county type or a causal message effect. They justify preserving signs and examining the stronger-message probe against repeated ordinary responses.']
    (folder/'changed_pairs.md').write_text('\n'.join(review)+'\n')
    pilot.write_json(folder/'changed_pairs.json',analysis['changed_pairs'])


def report_batch(root, folder, manifest, analysis, guard, publish=True):
    result=write_results(root,folder,manifest,analysis,guard);t=result['operational_totals_only']
    simulated=manifest['mode']=='demo';date=manifest['report_date'];rel=Path(os.path.relpath(folder,pilot.BASE/'docs/reports')).as_posix()
    phase_status=result['phase_status_counts'];complete=all(s['status']=='completed' for s in manifest['slots']) and manifest['phase']=='all'
    lines=['# Stage 04 — Format and communication follow-up report','',
           f'**Date:** {date}.  ', '**Stage:** 04.  ',
           '**Status:** '+('SIMULATED; not research evidence.' if simulated else 'All scheduled phases complete.' if complete else 'Partial execution; phase status and missing requirements are recorded below.'),
           f"**Plan:** [Stage 04 plan](../plans/2026-11-08-stage-04-format-communication-implementation.md).  ",
           f"**Batch:** `{manifest['batch_id']}`; source Stage 03 batch: `{analysis['source_batch']}`.",'',
           '## 1. Standalone format result and existing-data analysis','',
           '**What:** Reconciled all 56 Stage 03 run summaries and accepted outputs against their logs and frozen sources, recomputed measurements, wrote a standalone format result, and reviewed the 16 changed pairs.','',
           '**Why:** The professor asked to highlight the format result and inspect existing movement before spending on additional probes.','',
           '**How:** Read preserved artifacts, parsed the original raw output units, checked delivered neighbor records, and recomputed exact ratios and dispersion. No historical model output was regenerated.','',
           '**Results:** Dollar-estimate matches were 49/50 then 50/50; percentage-estimate matches were 28/50 then 27/50. Final raw SDs averaged 16.34143 and 12.52238 pp. Twelve of 16 changes were upward; B contributed six changes overall and three of four F4 changes. All four F4 changes increased claims.','',
           f"The [standalone format result]({date}-stage-04-format-effect.md) has the full measurements. The [complete transcript review]({rel}/changed_pairs.md) includes all 16 own-prior, neighbor, and final messages; [machine-readable rows]({rel}/changed_pairs.json) retain their IDs and original Round 2 requests.",'',
           '**Meaning:** Formats differ in how supplied reference values are used. Some revised claims coincide with neighbor numbers and some messages explicitly discuss neighbors, but reading errors and model variability prevent treating this as causal communication evidence. The earlier inverse-ordering investigation is retired.','',
           '## 2. Repeated communication probe','',
           '**What:** Scheduled 20 ordinary and 20 stronger-message calls from each of the three original Round 1 states (120 fresh focal requests).','',
           '**Why:** One earlier focal difference cannot distinguish message sensitivity from ordinary stochastic variation.','',
           '**How:** Twenty seeded blocks each contain six shuffled state/arm combinations. Every call independently uses the same permitted state, original dollar/no-estimate protocol, and primary model/settings. Only the stronger arm appends the frozen sentence to E’s unchanged message. New responses never become context.','',
           '**Primary outcome fixed before dispatch:** '+OUTCOME+'. Within each state, the stronger-minus-ordinary difference compares mean signed changes. The earlier positive 5 pp contrast was relative to the ordinary response; the stronger response itself equaled A’s Round 1 claim.','',
           f"**Results:** Replay slot statuses: {phase_status['replay']}. Stop reason: {result['stop_reason'] or 'none'}.",'',
           '| State | Arm | Valid n | Mean change (pp) | Median | SD | Range | Positive / zero / negative | Observed change frequencies |',
           '|---|---|---:|---:|---:|---:|---:|---|---|']
    for state,arms in result['replay'].items():
        if state != '1':
            lines += ['| State | Arm | Valid n | Mean change (pp) | Median | SD | Range | Positive / zero / negative | Observed change frequencies |',
                      '|---|---|---:|---:|---:|---:|---:|---|---|']
        for arm in ('ordinary','stronger'):
            s=arms[arm]
            if not s:
                lines.append(f'| {state} | {arm} | 0 | NA | NA | NA | NA | NA | NA |');continue
            lines.append(f"| {state} | {arm} | {s['n']} | {fmt(s['mean'])} | {fmt(s['median'])} | {fmt(s['population_sd'])} | {fmt(s['range'])} | {s['positive']} / {s['zero']} / {s['negative']} | {s['frequency']} |")
        lines+=['',f"State {state}: stronger-minus-ordinary mean difference = **{fmt(arms['stronger_minus_ordinary_mean_pp'])} pp**.",'']
    lines+=['**Meaning:** Interpret each state against its ordinary response distribution. A positive arm contrast, a positive change from Round 1, and compliance with a request to reduce a claim are distinct outcomes. These fixed-state exploratory repetitions do not establish effects across arbitrary county profiles or network positions; no allocation is fabricated from focal responses.','',
            '## 3. Second-model format comparison','',
            '**What:** Implemented ten five-agent/two-round runs per dollar/percentage estimate arm on Groq-hosted `openai/gpt-oss-120b` (200 planned calls).','',
            '**Why:** The percentage arm checks behavior on a second model; the matched dollar arm is necessary to compare the format contrast.','',
            '**How:** The same profiles, own dollar estimates, count shown, ring, advocacy text, strict parser, and allocator are used. The provider adapter uses Chat Completions with low reasoning, temperature 1.0, and a 2,048-token cap in both arms; the primary configuration uses Responses, reasoning none, omitted temperature, and 512 tokens. `include_reasoning=false` requests final content only without rewriting prompts or repairing output. Original provider bodies are retained. Hosting/quantization and generation differences limit any cross-model attribution.','',
            f"**Results:** Second-model slot statuses: {phase_status['second_model']}.", '']
    for cell in ('F3','F4'):
        for rd in ('1','2'):
            q=result['second_model'][cell]['rounds'][rd]
            lines.append(f"- {'Dollars' if cell=='F3' else 'Percentages'}, Round {rd}: {q['complete_rounds']} complete rounds; exact matches {q['exact_matches']}/{q['compliance_denominator']}; mean raw SD {fmt(q['raw_sd_pp']['mean']) if q['raw_sd_pp'] else 'NA'} pp.")
    reasons=sorted({s.get('reason','') for s in manifest['slots'] if s['phase']=='second_model' and s['status']!='completed' and s.get('reason')})
    if reasons:lines+=['','Missing requirements / failures: '+'; '.join(reasons)+'.']
    lines+=['','**Meaning:** Pending or simulated slots are not cross-model evidence. A live cross-model claim requires valid access and recorded outcomes in both second-model arms. Even a completed two-model comparison supports limited generality, not universality.','',
            '## 4. Implementation, verification, and accounting','',
            '**What:** Extended the existing focal path for ordinary replay and added one explicit provider path. The Stage 04 runner reuses parsing, retries, metrics, logging, exact allocation, and the persistent guard.','',
            '**Why:** Shared machinery preserves comparability and avoids adding a separate experimental framework.','',
            '**How:** Manifests freeze source/state/config hashes, signed outcome, prompts derivable from saved states, schedule and run IDs. Slots are persisted before dispatch. SDK retries are disabled; bounded transient retries are per logical call. Failures are retained without replacement; unknown usage keeps its reservation. Continuation skips completed slots, validates unchanged inputs/sources, and permits only the existing primary empty-404 recovery when eligible. A pending second phase can be activated later with its key.','',
            f"**Results:** {t['total_api_attempts']} response attempts, {sum(s['summary']['completed_logical_calls'] for s in result['runs'])} accepted outputs, {t['retry_count']} retries, {t['api_failed_attempts']} API failures, {t['unusable_response_count']} unusable responses. Known estimated new cost: ${t['known_usage_cost_usd']}; complete cost coverage: {t['cost_complete']}; unknown-usage attempts: {t['unknown_usage_attempts']}.",
            f"Token-based total cost bounds: ${t.get('estimated_total_cost_lower_bound_usd')} to ${t.get('estimated_total_cost_upper_bound_usd')}; complete bound coverage: {t.get('cost_bounds_complete',False)}. These are bounds, not an exact cache-split estimate.",'',
            f"Shared ledger known total: ${guard.data['known_cost_usd']}; retained reservations: ${sum(Decimal(v) for v in guard.data['reservations'].values())}. Reservations are precautions, not known charges or account balances.",'',
            f"[Manifest]({rel}/manifest.json), [full results]({rel}/results.json), [source analysis]({rel}/existing_analysis.json). Any offline tests and independent verification are saved alongside these artifacts.",'',
            '**Meaning:** Engineering success does not imply successful persuasion. Access-pending phases remain incomplete. Dollar estimates remain a comparison arm; percentage estimates are the working direction for later star studies. The star study and its profile/position/message-count design are outside this stage.','',
            '## Provider references and execution','',
            'Prices were checked 2026-11-08 against the [primary model documentation](https://developers.openai.com/api/docs/models/gpt-5.6-luna) and [Groq model documentation](https://console.groq.com/docs/model/openai/gpt-oss-120b). The [published weights](https://huggingface.co/openai/gpt-oss-120b) identify an Apache-2.0 open-weight model. Groq lists $0.15 ordinary input, $0.075 cache reads, and $0.60 output per million tokens, with no additional cache-write charge. Unsupported/missing usage categories remain unknown. Account access and charges are not inferred from public documentation.','',
            '```bash','.venv/bin/python -B stage4.py --analysis',
            '.venv/bin/python -B stage4.py --demo',
            '.venv/bin/python -B stage4.py --live --env-file .env',
            '# Activate pending phases without repeating completed slots, if sources/config still match:',
            '.venv/bin/python -B stage4.py --live --env-file .env --continue-batch runs/live/update4_BATCH_ID',
            '```','',
            'Fresh live invocations create new paid campaigns. If sources have changed since the saved replay batch, run only `--phase second-model` in a new versioned batch when its key is available; do not repeat the completed replay phase. To rebuild prose from an existing batch without calls, use `stage4.py --report-batch PATH`. Future source changes require a new versioned batch.']
    text='\n'.join(lines)+'\n';(folder/'report.md').write_text(text)
    if publish and not simulated:
        (pilot.BASE/'docs/reports'/f'{date}-stage-04-follow-up-report.md').write_text(text)
    return result


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--analysis',action='store_true');mode.add_argument('--demo',action='store_true');mode.add_argument('--live',action='store_true')
    mode.add_argument('--report-batch',type=Path)
    parser.add_argument('--phase',choices=('all','replay','second-model'),default='all')
    parser.add_argument('--env-file',type=Path);parser.add_argument('--continue-batch',type=Path)
    args=parser.parse_args(argv)
    if args.report_batch:
        folder=args.report_batch.resolve();root=folder.parent
        manifest=pilot.load_json((folder/'manifest.json').read_text());analysis=pilot.load_json((folder/'existing_analysis.json').read_text())
        saved_ledger=pilot.load_json((folder/'ledger_after.json').read_text())
        guard=type('SavedLedger',(),{'data':saved_ledger})()
        report_batch(root,folder,manifest,analysis,guard,publish=False)
        return 0
    design=pilot.load_json((pilot.BASE/'stage4_config.json').read_text());validate_design(design)
    configs=model_configs(design);analysis=validated_sources(design)
    for state in analysis['states']:
        original={k:v for k,v in state['source_settings'].items() if k != 'pricing'}
        current={k:v for k,v in configs['replay'].items() if k != 'pricing'}
        if original != current:
            raise ValueError('Replay settings differ from the saved-state study; freeze an explicit new design')
    if args.env_file:
        from dotenv import load_dotenv
        if not args.env_file.is_file():parser.error('Environment file missing')
        load_dotenv(args.env_file,override=False)
    mode_name='demo' if args.demo else 'live' if args.live else 'analysis'
    root=pilot.BASE/'runs'/mode_name;root.mkdir(parents=True,exist_ok=True)
    if args.continue_batch and not args.live:parser.error('Explicit continuation is live only')
    with (root/'.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:parser.error('Another runner holds the shared lock')
        guard=pilot.SpendGuard(root,configs['replay']['api_spend_limit_usd'])
        if args.continue_batch:
            folder=args.continue_batch.resolve();manifest=pilot.load_json((folder/'manifest.json').read_text())
            validate_saved(root,folder,manifest,design,configs,analysis,mode_name)
            tag=uuid.uuid4().hex[:8]
            for name in ('manifest.json','results.json','report.md','ledger_after.json'):
                if (folder/name).exists():(folder/('before_continuation_'+tag+'_'+name)).write_bytes((folder/name).read_bytes())
            manifest['continuations'].append({'at_utc':pilot.utc(),'archive_tag':tag})
        else:
            folder,manifest=create_batch(root,design,configs,analysis,args.phase,mode_name)
            manifest['ledger_before']=copy.deepcopy(guard.data)
        # Existing-data report and all transcript records are written before any paid dispatch.
        write_existing_reports(folder,manifest,analysis,publish=not args.demo)
        pilot.write_json(folder/'existing_analysis.json',analysis)
        if not args.analysis:
            envs=('OPENAI_API_KEY',design['second_model']['credential_variable'])
            secrets={key:os.environ.get(key,'') for key in envs}
            execute_batch(root,folder,manifest,analysis,guard,secrets,continuing=bool(args.continue_batch))
        else:
            manifest['stop_reason']='analysis_only_no_model_calls';pilot.write_json(folder/'manifest.json',manifest)
        report_batch(root,folder,manifest,analysis,guard,publish=args.live)
        print('Report:',folder/'report.md')
        if args.analysis:return 0
        return 0 if all(s['status']=='completed' for s in manifest['slots']) else 1


if __name__=='__main__':
    try:sys.exit(main())
    except (ValueError,KeyError,OSError) as exc:
        print('Stage 04 setup/artifact error:',type(exc).__name__,str(exc),file=sys.stderr);sys.exit(2)
