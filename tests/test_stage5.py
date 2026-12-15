import copy
import itertools
import math
import unittest
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from unittest.mock import patch

import stage5


class Stage5ExactTests(unittest.TestCase):
    def fixture(self, final=10, others=(10,20,30,40)):
        first={a:{'claim_amount':str(v),'message':a} for a,v in zip('ABCDE',(0,)+others)}
        second=copy.deepcopy(first);second['A']['claim_amount']=str(final)
        return first,second

    def run_row(self):
        first,second=self.fixture()
        row=stage5.observation('A',first,second,['B','E'])
        return {'slot_id':'synthetic','condition':'F1',
                'round1_usd':{a:v['claim_amount'] for a,v in first.items()},'observations':[row]}

    def test_fisher_probability_ordered_known_tables_and_symmetry(self):
        # Hypergeometric weights 21,210,525,420,105,6; observed weight 105.
        self.assertEqual(stage5.fisher_two_sided(6,2,1,4),F(4,39))
        p=stage5.fisher_two_sided(14,6,4,16)
        self.assertAlmostEqual(float(p),0.003641027048678062)
        self.assertEqual(p,stage5.fisher_two_sided(4,16,14,6))
        self.assertEqual(p,stage5.fisher_two_sided(6,14,16,4))
        self.assertEqual(stage5.fisher_two_sided(0,0,0,0),1)
        self.assertEqual(stage5.fisher_two_sided(0,20,0,20),1)
        with self.assertRaises(ValueError):stage5.fisher_two_sided(-1,2,3,4)
        with self.assertRaises(ValueError):stage5.fisher_two_sided(1.0,2,3,4)

    def test_rings_preserve_degree_and_count_all_labeled_cycles(self):
        rings=stage5.rings();self.assertEqual(len(rings),12)
        edges=[]
        for g in rings:
            e=set()
            for a,ns in g['neighbors'].items():
                self.assertEqual(len(ns),2);self.assertNotIn(a,ns)
                for n in ns:
                    self.assertIn(a,g['neighbors'][n]);e.add(tuple(sorted((a,n))))
            self.assertEqual(len(e),5);edges.append(frozenset(e))
        self.assertEqual(len(set(edges)),12)
        # Enumerating all 120 node permutations must give the same 12 cycles, each ten times.
        full=Counter()
        for order in itertools.permutations('ABCDE'):
            full[frozenset(tuple(sorted((order[i],order[(i+1)%5]))) for i in range(5))]+=1
        self.assertEqual(set(full),set(edges));self.assertEqual(set(full.values()),{10})

    def test_duplicate_neighbor_values_are_one_event_with_correct_chance(self):
        first,second=self.fixture(10,(10,20,30,10))
        row=stage5.observation('A',first,second,['B','E'])
        self.assertEqual(row['matching_neighbor_ids'],['B','E'])
        self.assertTrue(row['final_matches_neighbor'])
        self.assertEqual(row['individual_ring_match_probability']['exact'],'5/6')
        run={'slot_id':'x','condition':'F1','round1_usd':{a:v['claim_amount'] for a,v in first.items()},'observations':[row]}
        self.assertEqual(stage5.exact_references([run])['independent_rings_per_run']['observed'],1)

    def test_frequency_aware_zero_single_and_all_matches_and_estimate_flags(self):
        for k in range(5):
            values=tuple([10]*k+[20]*(4-k))
            first,second=self.fixture(10,values)
            row=stage5.observation('A',first,second,['B','E'],F(10))
            expected=F(1)-F(math.comb(4-k,2),6)
            self.assertEqual(F(row['individual_ring_match_probability']['exact']),expected)
            self.assertTrue(row['round2_equals_estimate']);self.assertFalse(row['round1_equals_estimate'])
            run={'slot_id':'x','condition':'F1','round1_usd':{a:v['claim_amount'] for a,v in first.items()},'observations':[row]}
            result=stage5.exact_references([run])['independent_rings_per_run']
            self.assertEqual(F(result['expected']['exact']),expected)
        with self.assertRaises(ValueError):stage5.observation('A',first,second,['B','B'])
        with self.assertRaises(ValueError):stage5.observation('A',first,second,['A','B'])

    def test_exact_convolution_matches_direct_two_run_enumeration(self):
        run=self.run_row();result=stage5.exact_references([run,copy.deepcopy(run)])
        counts=Counter()
        for a,b in itertools.product(stage5.rings(),repeat=2):
            counts[int('B' in a['neighbors']['A'])+int('B' in b['neighbors']['A'])]+=1
        expected={str(k):str(v) for k,v in sorted(counts.items())}
        self.assertEqual(result['independent_rings_per_run']['count_distribution'],expected)
        self.assertEqual(F(result['independent_rings_per_run']['upper_tail']['exact']),F(1,4))
        self.assertEqual(F(result['one_common_ring_across_runs']['upper_tail']['exact']),F(1,2))
        # Empty/unchanged sets contribute no matching event, not missing observations.
        run['observations'][0]['changed']=False
        zero=stage5.exact_references([run])['independent_rings_per_run']
        self.assertEqual(zero['expected']['exact'],'0');self.assertEqual(zero['upper_tail']['exact'],'1')

    def test_convolution_preserves_same_run_joint_outcomes(self):
        first,second=self.fixture();second['C']['claim_amount']='10'
        rows=[stage5.observation(a,first,second,stage5.pilot.NEIGHBORS[a]) for a in ('A','C')]
        run={'slot_id':'x','condition':'F1','round1_usd':{a:v['claim_amount'] for a,v in first.items()},'observations':rows}
        result=stage5.exact_references([run])['independent_rings_per_run']
        direct=Counter(sum('B' in g['neighbors'][a] for a in ('A','C')) for g in stage5.rings())
        self.assertEqual(result['count_distribution'],{str(k):str(v) for k,v in sorted(direct.items())})
        self.assertEqual(direct,Counter({0:2,1:8,2:2}))

    @unittest.skipUnless((stage5.BASE/'runs/live'/stage5.REPLAY_BATCH/'results.json').exists(),
                         'Historical integration check needs local Git-ignored evidence')
    def test_saved_evidence_reconciles_without_provider_access(self):
        with patch.object(stage5.pilot,'OpenAIProvider',side_effect=AssertionError('No API access allowed')):
            result=stage5.analyze(stage5.BASE/'runs/live')
        self.assertEqual(result['model_calls'],0)
        self.assertEqual(result['counts']['all_pairs']['pairs'],250)
        self.assertEqual(result['counts']['changed_pairs']['neighbor_matches'],9)
        self.assertEqual(result['counts']['changed_pairs']['nonneighbor_matches'],4)
        self.assertEqual(result['replay_outputs_verified'],120)
        x=result['neighbor_references']['independent_rings_per_run']
        self.assertEqual(F(x['expected']['exact']),F(22,3))
        self.assertAlmostEqual(x['upper_tail']['decimal'],0.2097800925925926)
        self.assertEqual(F(result['neighbor_references']['one_common_ring_across_runs']['upper_tail']['exact']),F(5,12))


if __name__=='__main__':unittest.main()
