#!/usr/bin/env python3
"""Stage 05: offline exact reanalysis of preserved communication and neighbor claims."""
import argparse
import copy
import hashlib
import itertools
import json
import math
import uuid
from collections import Counter, defaultdict
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

import pilot
import stage4

BASE = Path(__file__).resolve().parent
SOURCE_BATCH = 'update3_20261014T165132_abaa6fa1'
REPLAY_BATCH = 'update4_20261108T225632_339f2bb8'
IDS = tuple('ABCDE')
CONDITIONS = ('F1', 'F2', 'F3', 'F4', 'C1')
SPEC = BASE/'docs/plans/2026-11-25-stage-05-neighbor-matching-implementation.md'
ANALYSIS_SOURCES = ('stage5.py', 'stage4.py', 'pilot.py', 'diagnostics.py', 'requirements.txt')


def load(path):
    return json.loads(path.read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ratio(value):
    value = Fraction(value)
    return {'exact': str(value), 'decimal': float(value)}


def fisher_two_sided(a, b, c, d):
    """Probability-ordering definition; enumerate fixed-margin hypergeometric tables."""
    if any(type(x) is not int or x < 0 for x in (a, b, c, d)):
        raise ValueError('Fisher counts must be nonnegative integers')
    n, row, col = a+b+c+d, a+b, a+c
    denominator = math.comb(n, row)
    weights = {x: math.comb(col, x)*math.comb(n-col, row-x)
               for x in range(max(0, row-(n-col)), min(row, col)+1)}
    observed = weights[a]
    return Fraction(sum(w for w in weights.values() if w <= observed), denominator)


def rings(ids=IDS):
    """Labeled undirected Hamiltonian cycles, quotienting rotation and reflection."""
    ids = tuple(sorted(ids))
    if len(ids) < 3 or len(set(ids)) != len(ids):
        raise ValueError('Need at least three distinct node IDs')
    out = []
    for tail in itertools.permutations(ids[1:]):
        if tail[0] > tail[-1]:
            continue
        order = (ids[0],)+tail
        neighbors = {a: sorted((order[(i-1) % len(ids)], order[(i+1) % len(ids)]))
                     for i, a in enumerate(order)}
        out.append({'order': list(order), 'neighbors': neighbors})
    return out


def convolution(left, right):
    out = Counter()
    for x, n in left.items():
        for y, m in right.items():
            out[x+y] += n*m
    return out


def distribution_summary(counts, observed):
    total = sum(counts.values())
    if total <= 0:
        raise ValueError('Empty distribution')
    return {'observed': observed, 'expected': ratio(Fraction(sum(k*v for k,v in counts.items()), total)),
            'upper_tail': ratio(Fraction(sum(v for k,v in counts.items() if k >= observed), total)),
            'arrangements': str(total),
            'count_distribution': {str(k): str(v) for k,v in sorted(counts.items())}}


def exact_references(run_rows):
    alternatives = rings()
    per_run = []
    independent = Counter({0: 1})
    common_totals = [0]*len(alternatives)
    observed = 0
    for run in run_rows:
        rows = [r for r in run['observations'] if r['changed']]
        observed += sum(r['final_matches_neighbor'] for r in rows)
        counts = []
        for i, graph in enumerate(alternatives):
            score = sum(any(Fraction(r['round2_usd']) == Fraction(run['round1_usd'][n])
                            for n in graph['neighbors'][r['county']]) for r in rows)
            counts.append(score)
            common_totals[i] += score
        distribution = Counter(counts)
        independent = convolution(independent, distribution)
        per_run.append({'slot_id': run['slot_id'], 'condition': run['condition'],
                        'changed_pairs': len(rows), 'ring_scores': counts,
                        'distribution': {str(k):v for k,v in sorted(distribution.items())}})
    return {'rings': alternatives, 'per_run': per_run,
            'independent_rings_per_run': distribution_summary(independent, observed),
            'one_common_ring_across_runs': {**distribution_summary(Counter(common_totals), observed),
                                           'ring_scores': common_totals}}


def verify_snapshots(folder):
    manifest = load(folder/'manifest.json')
    for name, expected in manifest['source_hashes'].items():
        if digest(folder/name) != expected:
            raise ValueError('Historical source snapshot changed: '+str(folder/name))
    return manifest


def input_files(live):
    paths = []
    for name in (SOURCE_BATCH, REPLAY_BATCH):
        folder = live/name
        m = load(folder/'manifest.json')
        paths += [folder/'manifest.json', folder/'results.json']
        paths += [folder/n for n in m['source_hashes']]
        for slot in m['slots']:
            if not slot['run_id']:
                continue
            run = live/slot['run_id']
            config = load(run/'config.json')
            paths += [run/'summary.json', run/'calls.jsonl', run/'config.json', run/config['source_file']]
    return sorted(set(paths))


def observation(a, first, second, neighbors, supplied_estimate=None):
    if (set(first) != set(IDS) or set(second) != set(IDS) or a not in IDS
            or len(neighbors) != 2 or len(set(neighbors)) != 2
            or a in neighbors or not set(neighbors).issubset(IDS)):
        raise ValueError('Expected complete five-county claims and two distinct other neighbors')
    before, after = Fraction(first[a]['claim_amount']), Fraction(second[a]['claim_amount'])
    nonneighbors = [n for n in IDS if n != a and n not in neighbors]
    match = [n for n in neighbors if Fraction(first[n]['claim_amount']) == after]
    other = [n for n in nonneighbors if Fraction(first[n]['claim_amount']) == after]
    prior_match = [n for n in neighbors if Fraction(first[n]['claim_amount']) == before]
    k = len(match)+len(other)
    return {'county': a, 'round1_usd': str(before), 'round2_usd': str(after),
            'change_usd': str(after-before), 'change_pp': str((after-before)/100000),
            'changed': before != after,
            'own_round1_message': first[a]['message'], 'round2_message': second[a]['message'],
            'delivered_neighbors': {n: copy.deepcopy(first[n]) for n in neighbors},
            'nonneighbor_round1_claims_usd': {n:str(Fraction(first[n]['claim_amount'])) for n in nonneighbors},
            'matching_neighbor_ids': match, 'matching_nonneighbor_ids': other,
            'prior_matching_neighbor_ids': prior_match,
            'final_matches_neighbor': bool(match), 'final_matches_nonneighbor': bool(other),
            'prior_matches_neighbor': bool(prior_match),
            'matching_other_counties': k,
            'individual_ring_match_probability': ratio(1-Fraction(math.comb(4-k, 2), 6)),
            'supplied_estimate_usd': None if supplied_estimate is None else str(supplied_estimate),
            'round1_equals_estimate': None if supplied_estimate is None else before == supplied_estimate,
            'round2_equals_estimate': None if supplied_estimate is None else after == supplied_estimate}


def verify_delivered(rec, agent, first):
    """Check actual delivered units and text, including unchanged observations."""
    text = rec['request']['input'][0]['content']
    decoder = json.JSONDecoder(parse_float=str)
    own = decoder.raw_decode(text.split('Your previous output:\n', 1)[1])[0]
    incoming = decoder.raw_decode(text.split('Messages from directly connected counties:\n', 1)[1])[0]
    expected = pilot.NEIGHBORS[agent]
    if own['agent_id'] != agent or [x['agent_id'] for x in incoming] != expected:
        raise ValueError('Unexpected delivered senders')
    for item in [own]+incoming:
        prior = first[item['agent_id']]
        unit = 'claim_percent' if 'claim_percent' in prior else 'claim_amount'
        if Fraction(str(item[unit])) != Fraction(str(prior[unit])) or item['message'] != prior['message']:
            raise ValueError('Delivered prior record differs from accepted Round 1 output')
    return incoming


def historical_rows(live, analysis):
    if load(live/SOURCE_BATCH/'manifest.json')['settings']['allocation_budget_usd'] != 10000000:
        raise ValueError('This analysis specification uses the original $10 million budget')
    result = load(live/SOURCE_BATCH/'results.json')
    counties = {c['id']:c for c in analysis['fixture']['counties']}
    output = []
    for item in result['runs']:
        ident, summary = item['identity'], item['summary']
        if ident['condition'] is None:
            continue
        if ident['condition'] not in CONDITIONS or summary['run_status'] != 'completed':
            raise ValueError('Unexpected historical repeated run')
        first, second = (summary['rounds'][r]['claims'] for r in ('1','2'))
        if set(first) != set(IDS) or set(second) != set(IDS):
            raise ValueError('Incomplete historical pair set')
        records = stage4.calls(live/summary['run_id'])
        accepted = {(str(r['round']),r['agent_id']):r for r in records if r['usable']}
        if len(accepted) != 10 or len([r for r in records if r['usable']]) != 10:
            raise ValueError('Duplicate or missing historical accepted output')
        rows = []
        multiplier = pilot.PROTOCOLS[summary['protocol']]['cost_per_death_usd']
        for agent in IDS:
            rec = accepted[('2',agent)]
            verify_delivered(rec, agent, first)
            # Read provider output, not only the separately saved parsed fields.
            for rd in ('1','2'):
                original = accepted[(rd,agent)]
                inspected = pilot.inspect_response(original['raw_response'], summary['protocol'], 10000000)
                if not inspected['usable'] or pilot.load_json(pilot.dumps(inspected['parsed_output'])) != original['parsed_output'] or inspected['raw_text'] != original['raw_text']:
                    raise ValueError('Historical raw provider content does not reconcile')
            estimate = None if multiplier is None else Fraction(multiplier)*counties[agent]['overdose_deaths']
            row = observation(agent, first, second, pilot.NEIGHBORS[agent], estimate)
            row.update(slot_id=ident['slot_id'], run_id=summary['run_id'],
                       condition=ident['condition'], block=ident['block'],
                       round2_request_sha256=hashlib.sha256(pilot.dumps(rec['request']).encode()).hexdigest())
            rows.append(row)
        output.append({'slot_id':ident['slot_id'], 'run_id':summary['run_id'], 'condition':ident['condition'],
                       'round1_usd':{a:str(Fraction(first[a]['claim_amount'])) for a in IDS},
                       'observations':rows})
    if len(output) != 50 or Counter(x['condition'] for x in output) != Counter({c:10 for c in CONDITIONS}):
        raise ValueError('Expected exactly ten runs in each of five historical conditions')
    actual = {(r['run_id'],r['county']) for run in output for r in run['observations'] if r['changed']}
    expected = {(r['run_id'],r['county']) for r in analysis['changed_pairs']}
    if actual != expected or len(actual) != 16:
        raise ValueError('Changed-pair subset does not reconcile')
    return output


def replay_reanalysis(live, analysis):
    folder = live/REPLAY_BATCH
    m = verify_snapshots(folder)
    saved = load(folder/'results.json')
    if m['mode'] != 'live' or m['primary_outcome'] != stage4.OUTCOME:
        raise ValueError('Unexpected replay mode/outcome')
    if m['configs']['replay']['allocation_budget_usd'] != 10000000:
        raise ValueError('Unexpected replay budget')
    expected_requests = stage4.frozen_replay_requests(analysis, m['configs']['replay'], m['design']['stress_suffix'])
    if m['frozen_replay_requests'] != expected_requests:
        raise ValueError('Replay requests differ from original states/fixed manipulation')
    states = {s['state_id']:s for s in analysis['states']}
    saved_rows = {r['summary']['run_id']:r for r in saved['runs']}
    values = defaultdict(list)
    audit = []
    slots = [s for s in m['slots'] if s['phase'] == 'replay']
    if len(slots) != 120 or len({s['run_id'] for s in slots}) != 120:
        raise ValueError('Expected 120 unique replay slots')
    for slot in slots:
        if slot['status'] != 'completed':
            raise ValueError('Incomplete replay slot')
        run = live/slot['run_id'];s = load(run/'summary.json');cfg = load(run/'config.json')
        records = stage4.calls(run)
        ident = stage4.identity(m,slot)
        if s != saved_rows[slot['run_id']]['summary'] or s['experiment_identity'] != ident:
            raise ValueError('Saved replay summary/identity differs')
        if digest(run/cfg['source_file']) != cfg['source_sha256'] or cfg['settings'] != m['configs']['replay']:
            raise ValueError('Replay execution source/settings differ')
        if len(records) != 1 or s['total_api_attempts'] != 1 or not records[0]['usable']:
            raise ValueError('Expected one accepted attempt for every retained replay')
        rec = records[0];state = states[slot['state_id']]
        expected = expected_requests[str(slot['state_id'])][slot['arm']]
        inspected = pilot.inspect_response(rec['raw_response'], 'baseline', 10000000)
        if rec['request'] != expected or rec['experiment_identity'] != ident or not inspected['usable']:
            raise ValueError('Replay raw request/output differs')
        if pilot.load_json(pilot.dumps(inspected['parsed_output'])) != rec['parsed_output'] or inspected['raw_text'] != rec['raw_text']:
            raise ValueError('Replay raw provider output differs')
        if rec['parsed_output'] != s['rounds']['2']['claims']['A'] or s['focal']['original_round1'] != state['original_round1']:
            raise ValueError('Replay canonical output/state differs')
        before = Fraction(state['original_round1']['A']['claim_amount'])
        after = Fraction(rec['parsed_output']['claim_amount'])
        delta = (after-before)/100000
        values[(slot['state_id'],slot['arm'])].append(delta)
        audit.append({'slot_id':slot['slot_id'], 'run_id':slot['run_id'], 'state_id':slot['state_id'],
                      'arm':slot['arm'], 'block':slot['block'], 'change_pp':str(delta),
                      'reduced':delta < 0, 'request_sha256':hashlib.sha256(pilot.dumps(rec['request']).encode()).hexdigest()})
    results = []
    for state in (1,2,3):
        arms = {}
        for arm in ('stronger','ordinary'):
            vs = values[(state,arm)]
            if len(vs) != 20:
                raise ValueError('Unbalanced replay group')
            arms[arm] = {'n':20,'reductions':sum(v < 0 for v in vs),'no_reduction':sum(v >= 0 for v in vs),
                         'frequency_pp':dict(sorted(Counter(str(v) for v in vs).items())),
                         'mean_change_pp':ratio(sum(vs)/len(vs))}
        a,b = arms['stronger'],arms['ordinary']
        p = fisher_two_sided(a['reductions'],a['no_reduction'],b['reductions'],b['no_reduction'])
        results.append({'state_id':state,'arms':arms,
                        'reduction_rate_difference':ratio(Fraction(a['reductions'],20)-Fraction(b['reductions'],20)),
                        'signed_mean_contrast_pp':ratio(Fraction(a['mean_change_pp']['exact'])-Fraction(b['mean_change_pp']['exact'])),
                        'fisher_two_sided':ratio(p),'bonferroni_three_states':ratio(min(1,3*p))})
    return results, audit


def descriptive(rows):
    changed = [r for r in rows if r['changed']]
    def counts(subset):
        return {'pairs':len(subset),'neighbor_matches':sum(r['final_matches_neighbor'] for r in subset),
                'nonneighbor_matches':sum(r['final_matches_nonneighbor'] for r in subset),
                'both':sum(r['final_matches_neighbor'] and r['final_matches_nonneighbor'] for r in subset),
                'neighbor_only':sum(r['final_matches_neighbor'] and not r['final_matches_nonneighbor'] for r in subset),
                'nonneighbor_only':sum(not r['final_matches_neighbor'] and r['final_matches_nonneighbor'] for r in subset),
                'neither':sum(not r['final_matches_neighbor'] and not r['final_matches_nonneighbor'] for r in subset)}
    return {'all_pairs':counts(rows),'changed_pairs':counts(changed),'unchanged_pairs':counts([r for r in rows if not r['changed']]),
            'by_condition':{c:counts([r for r in changed if r['condition']==c]) for c in CONDITIONS},
            'changed_matching_other_counties':dict(sorted(Counter(str(r['matching_other_counties']) for r in changed).items())),
            'changed_neighbor_match_also_estimate':sum(r['final_matches_neighbor'] and r['round2_equals_estimate'] is True for r in changed),
            'changed_neighbor_matches_with_both_senders':sum(len(r['matching_neighbor_ids'])==2 for r in changed),
            'changed_prior_neighbor_matches':sum(r['prior_matches_neighbor'] for r in changed)}


def analyze(live):
    analysis = stage4.validated_sources({'source_batch':SOURCE_BATCH}, root=live)
    runs = historical_rows(live,analysis)
    replay, replay_rows = replay_reanalysis(live,analysis)
    rows = [r for run in runs for r in run['observations']]
    return {'analysis_version':1,'source_batch':SOURCE_BATCH,'replay_batch':REPLAY_BATCH,
            'model_calls':0,'new_api_cost_usd':'0','historical_source_runs_verified':len(analysis['source_runs_verified']),
            'replay_outputs_verified':len(replay_rows),'counts':descriptive(rows),
            'communication':replay,'neighbor_references':exact_references(runs),
            'runs':runs,'replay_rows':replay_rows}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-root',type=Path,default=BASE/'runs/analysis')
    args = parser.parse_args(argv)
    live = BASE/'runs/live'
    inputs = input_files(live)
    before = {str(p.relative_to(BASE)):digest(p) for p in inputs}
    dependencies = {name:digest(BASE/name) for name in ANALYSIS_SOURCES}
    ledger = live/'spend.json';ledger_before = digest(ledger)
    specification = SPEC.read_text()
    result = analyze(live)
    if (any(digest(BASE/name) != h for name,h in {**before, **dependencies}.items())
            or digest(ledger) != ledger_before):
        raise ValueError('Source evidence or live ledger changed during analysis')
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')
    folder = args.output_root/f'stage5_{stamp}_{uuid.uuid4().hex[:8]}'
    folder.mkdir(parents=True)
    (folder/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    for name in ANALYSIS_SOURCES:
        (folder/name).write_bytes((BASE/name).read_bytes())
    (folder/'analysis_specification.md').write_text(specification)
    (folder/'observations.json').write_text(json.dumps([r for run in result['runs'] for r in run['observations']],indent=2)+'\n')
    (folder/'changed_pairs.json').write_text(json.dumps(
        [r for run in result['runs'] for r in run['observations'] if r['changed']],indent=2)+'\n')
    manifest = {'report_date':'2026-11-25','analysis_created_at_utc':datetime.now(timezone.utc).isoformat(),
                'model_calls':0,'source_hashes':before,'specification_sha256':digest(SPEC),
                'analysis_dependency_hashes':dependencies,
                'analysis_code_sha256':digest(Path(__file__)),'live_ledger_before_sha256':ledger_before,
                'live_ledger_after_sha256':digest(ledger),
                'result_sha256':digest(folder/'results.json'),
                'scope':'Retrospective fixed-data reference comparisons; no design-based causal inference'}
    (folder/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print('Analysis:',folder)
    print('Counts:',json.dumps(result['counts']))
    for row in result['communication']:
        print('State',row['state_id'],'Fisher',row['fisher_two_sided']['decimal'],'Bonferroni',row['bonferroni_three_states']['decimal'])
    for label in ('independent_rings_per_run','one_common_ring_across_runs'):
        x=result['neighbor_references'][label]
        print(label,'observed',x['observed'],'expected',x['expected']['decimal'],'upper tail',x['upper_tail']['decimal'])
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
