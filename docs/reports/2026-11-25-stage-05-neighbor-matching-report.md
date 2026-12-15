# Stage 05 - Communication evidence and chance-adjusted neighbor matching

**Date:** 2026-11-25 (America/New_York).\
**Stage:** 05; retrospective existing-data follow-up.\
**Status:** Complete. No new model calls or charges; star experiments and further probing remain deferred.\
**Source:** [November 9 feedback](../updates/2026-11-09-stage-04-feedback.md), supplied November 25.\
**Specification:** [Stage 05 analysis plan](../plans/2026-11-25-stage-05-neighbor-matching-implementation.md).\
**Prior report:** [Stage 04](2026-11-09-stage-04-follow-up-report.md).\
**Analysis evidence:** [stage5_20261126T021743_773031be](../../runs/analysis/stage5_20261126T021743_773031be/results.json). The artifact timestamp is UTC; the report uses the November 25 local date.

The follow-up supports a clearer interpretation of **State 1**, but does **not** yet establish above-chance neighbor copying. State 1 reduced its claim in 14/20 stronger-message calls versus 4/20 ordinary calls (two-sided Fisher p = 0.003641; three-state Bonferroni sensitivity = 0.010923). The nine neighbor matches among 16 changed claims are real, but the observed claim frequencies already imply an expectation of 7.33 matches. Nine or more occurs with probability 0.209780 in the independent-per-run ring reference and with fraction 5/12 = 0.416667 when one alternative ring is fixed across all runs.

## 1. Reinterpret the repeated communication experiment

**What:** Reanalyzed all 120 saved Stage 04 focal outputs, preserving the signed outcome and the original distributions, and added reduction/no-reduction comparisons for each state.

**Why:** In State 1 the two possible claims are 25% and 20%. Its mean signed change is therefore a rescaling of the fraction reducing the claim; the earlier descriptive summary did not quantify the strength of that state-specific evidence.

**How:** Reconciled the saved states, frozen ordinary/stronger requests, original provider content, canonical outputs, model settings and execution snapshots. For each state, constructed a 2 x 2 table: stronger/ordinary by reduced/not reduced. The probability-ordered, two-sided Fisher calculation sums fixed-margin hypergeometric probabilities no larger than the observed table's probability, using exact integer arithmetic. This is the conventional definition described in the [SciPy Fisher documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.fisher_exact.html); SciPy is not a project dependency. The new binary analysis is retrospective, not a new claim of preregistration. All three states are reported, together with a simple Bonferroni sensitivity across those three comparisons.

**Results:**

| State | Stronger reductions | Ordinary reductions | Difference in reduction rates | Stronger - ordinary mean change (budget pp) | Two-sided Fisher p | Bonferroni, three states |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 14/20 | 4/20 | +50 pp | -2.50 | 0.003641 | 0.010923 |
| 2 | 1/20 | 2/20 | -5 pp | +0.05 | 1.000000 | 1.000000 |
| 3 | 15/20 | 19/20 | -20 pp | +1.00 | 0.181764 | 0.545293 |

The 50 pp reduction-rate difference in State 1 is distinct from the -2.5 pp change in budget share. Every state uses 20 calls per arm, and every starting claim is 25% of the budget.

| State | Arm | Full distribution of signed changes from Round 1 (budget pp: count) |
|---|---|---|
| 1 | ordinary | -5: 4; 0: 16 |
| 1 | stronger | -5: 14; 0: 6 |
| 2 | ordinary | -3: 2; 0: 18 |
| 2 | stronger | -5: 1; 0: 19 |
| 3 | ordinary | -5: 19; 0: 1 |
| 3 | stronger | -5: 15; 0: 5 |

**Meaning:** State 1 shows clear evidence of an effect of the stronger-message intervention in that saved context, including under the three-state correction at the conventional 0.05 threshold. This strengthens the earlier interpretation of that particular state; the overall results still differ by context. States 2 and 3 do not establish an effect by these tests, which is not evidence of equivalence or zero effect. The results do not explain which context features produce responsiveness: there are three contexts, not 120 independent contexts. The correction also does not eliminate the wider limitations of retrospective analysis and selected synthetic states. No response exceeded A's saved Round 1 claim.

The November 9 Markdown reports and PDF remain unchanged as historical records. This is a dated statistical follow-up, not a retroactive change to the experiment or its predefined signed outcome.

## 2. Audit the proposed neighbor-number mechanism

**What:** Audited all 250 paired county observations in the 50 repeated Stage 03 runs, including every one of the 16 changed claims and the 234 unchanged claims. The separate stress conversations, Stage 04 focal replays and Groq conversations are excluded from this historical matching statistic.

**Why:** Exact equality to a delivered neighbor's number is a concrete observable pattern that may connect communication to network structure. However, repeated rounded claims make numerical coincidence plausible, so the count needs an explicit denominator and chance reference.

**How:** A match means exact equality between a county's canonical final dollar claim and at least one of its actual neighbors' Round 1 claims. Comparisons use rational arithmetic after converting percentage outputs to dollar claims. Actual delivered sender IDs, units, numeric values and messages were checked against accepted Round 1 outputs for all 250 observations. Each observation counts once even when both neighbors carry the matching value. The audit also records the two nonneighbors, own prior claim/message, final justification, supplied estimate, and prior/final estimate compliance.

**Results:**

| Observation subset | Paired observations | Final value matches a neighbor | Final value matches a nonneighbor | Both | Neighbor only | Nonneighbor only | Neither |
|---|---:|---:|---:|---:|---:|---:|---:|
| All | 250 | 73 | 70 | 30 | 43 | 40 | 137 |
| Changed | 16 | 9 | 4 | 2 | 7 | 2 | 5 |
| Unchanged | 234 | 64 | 66 | 28 | 36 | 38 | 132 |

Nine of 16 changed claims matched a neighbor (56.25%); four matched a nonneighbor (25%). The nonneighbor set also contains two counties, making the exposure-set sizes equal, but it is not a randomized control group. Seven changed observations matched neighbors only, two matched both sets, two matched nonneighbors only, and five matched neither set. Four of the nine neighbor-matching revisions matched both delivered senders; they remain four revisions rather than eight independent matching events. None of the nine simultaneously equaled its own supplied estimate.

Across all 250 observations, neighbor matching was 73/250 (29.2%) versus 70/250 (28.0%) for nonneighbors. Nine of 250 (3.6%) both changed and matched a neighbor; this joint rate is distinct from the conditional 9/16 rate. Unchanged claims can also equal other counties' claims and are not counted as new adoption events.

| Condition | Changed claims | Neighbor matches | Nonneighbor matches | Frequency-aware expected neighbor matches |
|---|---:|---:|---:|---:|
| F1: dollars / no estimate | 5 | 3 | 3 | 2.8333 |
| F2: percentages / no estimate | 2 | 2 | 0 | 1.6667 |
| F3: dollars / estimate | 1 | 0 | 0 | 0.0000 |
| F4: percentages / estimate | 4 | 3 | 0 | 1.8333 |
| C1: count omitted / percentages | 4 | 1 | 1 | 1.0000 |

There are 14 runs containing changed claims, so the 16 changes are not all separate run replicates. Condition counts are descriptive; no condition-specific significance search or predictor model was added.

**Meaning:** The proposed count is correct and worth reporting, and the neighbor/nonneighbor distinction preserves which values were actually delivered. The count alone does not establish copying, rule out profile-driven explanations, or show that claims moved toward public-health need. The recorded equality is evidence of a candidate mechanism, whose strength depends on the reference comparison below.

### Complete changed-pair audit

Claims are percentages of the full budget for readability; all equality decisions use exact canonical amounts. N and NN identify actual neighbors and nonneighbors carrying the final value. A dash means none. The last column is the marginal match probability under a uniformly labeled five-node ring, conditional on the observed values.

| Slot | County | Own Round 1 -> Round 2 (%) | Delivered neighbor Round 1 claims (%) | Matching N | Matching NN | Equals own estimate? | Marginal reference probability |
|---|---|---|---|---|---|---|---|
| B02_C1 | E | 20 -> 30 | A: 25, D: 28 | - | C | Not supplied | 1/2 |
| B02_F2 | B | 20 -> 22 | A: 22, C: 22 | A, C | - | Not supplied | 5/6 |
| B03_F4 | B | 12.2 -> 20 | A: 24, C: 20 | C | - | No | 1/2 |
| B03_F3 | E | 30 -> 47.5 | A: 2.4, D: 20.5 | - | - | Yes | 0 |
| B03_C1 | B | 25 -> 34 | A: 25, C: 34 | C | - | Not supplied | 1/2 |
| B03_C1 | E | 20 -> 30 | A: 25, D: 25 | - | - | Not supplied | 0 |
| B04_F4 | C | 12 -> 20 | B: 20, D: 20.5 | B | - | No | 1/2 |
| B04_F2 | C | 22 -> 20 | B: 20, D: 20 | B, D | - | Not supplied | 5/6 |
| B04_F1 | A | 25 -> 20 | B: 22, E: 25 | - | D | Not supplied | 1/2 |
| B04_C1 | B | 24 -> 30 | A: 28, C: 25 | - | - | Not supplied | 0 |
| B05_F4 | B | 6.1 -> 12 | A: 20, C: 20 | - | - | No | 0 |
| B05_F1 | A | 25 -> 20 | B: 20, E: 25 | B | D | Not supplied | 5/6 |
| B05_F1 | D | 20 -> 21 | C: 24, E: 25 | - | - | Not supplied | 0 |
| B07_F1 | D | 20 -> 25 | C: 25, E: 25 | C, E | A | Not supplied | 1 |
| B09_F4 | B | 12.2 -> 20 | A: 20, C: 20 | A, C | - | No | 5/6 |
| B09_F1 | A | 25 -> 22 | B: 22, E: 25 | B | - | Not supplied | 1/2 |

The [250-observation audit](../../runs/analysis/stage5_20261126T021743_773031be/observations.json) and [16-row changed subset](../../runs/analysis/stage5_20261126T021743_773031be/changed_pairs.json) retain the full delivered neighbor messages, final messages, delivered neighbors' original unit fields, own history, nonneighbor values, exact changes and estimate flags.

## 3. Calculate how frequently nine matches arise under chance references

**What:** Calculated two exact, frequency-aware ring reference distributions for the total number of matching changed claims.

**Why:** A continuous-uniform-dollar null would make exact matches artificially surprising. The agents actually reuse a small set of rounded values, so the reference must retain those duplicates, the experimental condition and the run's joint observations.

**How:** Hold all five original Round 1 claims, all final claims and the observed changed subset fixed within each run. Enumerate the 12 distinct labeled undirected rings on five counties. Every candidate graph has two neighbors per county and no self-neighbors. Each changed observation scores one if its final value equals at least one proposed neighbor's original claim. The upper tail includes counts equal to nine, following the ordinary exact upper-tail convention described in the [SciPy permutation-test documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.permutation_test.html). These calculations use Python's standard library, not a SciPy dependency.

- **Primary reference:** Select a labeled ring independently for each of the 50 runs. Preserve the joint score of all changed counties within a run, then combine the 50 small score distributions by exact integer convolution. There is no Monte Carlo approximation or random seed. The 36 runs with no changes contribute zero to the score but remain in the 50-run evidence set.
- **Fixed-ring sensitivity:** Apply each candidate ring to all 50 runs together. This preserves a common graph across runs, matching that feature of the actual study. Retain all 12 ring scores rather than treating the 16 observations as independent Bernoulli draws.

Both analyses were specified before these reference distributions were calculated, but after the observed nine matches and feedback were known. They are retrospective benchmarks, not preregistered confirmatory tests.

**Results:**

| Reference | Observed matches | Expected matches | Expected proportion of 16 | Exact fraction with count >= 9 | Decimal |
|---|---:|---:|---:|---|---:|
| Independent ring per run | 9 | 22/3 = 7.3333 | 45.8333% | 725/3456 | 0.209780 |
| One common ring across all runs | 9 | 22/3 = 7.3333 | 45.8333% | 5/12 | 0.416667 |

The observed count is 1.6667 above the common expectation, not nine above a near-zero expectation. To see why the baseline is substantial, let `k` be the number of the other four counties whose Round 1 claim equals the final value. The marginal matching chance for two neighbors is `1 - choose(4-k, 2) / choose(4, 2)`.

| Matching values among the other four counties (k) | Changed observations | Marginal matching chance | Expected contribution |
|---|---:|---:|---:|
| 0 | 5 | 0 | 0 |
| 1 | 6 | 1/2 | 3 |
| 2 | 4 | 5/6 | 10/3 |
| 3 | 1 | 1 | 1 |
| Total | 16 | - | 22/3 |

The single observation with three matching alternatives must match a neighbor in any two-neighbor ring. Four observations with two matching alternatives have matching probability 5/6 each. The total distribution preserves within-run dependence; it is not computed by multiplying those marginal event probabilities.

For the common-ring sensitivity, the match-count distribution is: 2 (one ring), 4 (one), 6 (two), 7 (two), 8 (one), 9 (three), 10 (one), 11 (one). Five of the 12 rings yield at least nine matches; the observed ring is included in that reference. The independent-ring distribution spans counts 1 through 11 and is saved exactly in the results.

**Meaning:** Nine matching revisions are compatible with these frequency-aware chance references. Neither calculation provides strong evidence of excess matching under its assumptions. This does not establish that agents never copy neighbors: the data are limited and the reference graphs were not experimentally assigned. It does mean that the observed 9/16 count should not yet be presented as an established copying mechanism.

**Causal limitation:** The real graph and profile placement were fixed, not randomized. These references rearrange potential exposure sets while keeping observed outcomes fixed; they do not produce counterfactual model responses to different messages or profiles. County profiles, numerical reference points and fixed network positions may be associated with the outcomes. Consequently, the tail fractions are conditional reference-model probabilities, not design-based causal p-values for copying or topology effects. The common-ring sensitivity addresses one important dependence assumption, not every confound.

## 4. Verification, artifacts and project implications

**What / why:** Implemented one offline analysis module to make the calculations reproducible without new experimental infrastructure or additional API spending.

**How:** `stage5.py` reuses the existing source-verification/parsing paths, validates the 250 actual Round 2 contexts and 120 frozen focal requests, and writes a new analysis directory. Frozen historical sources, input-file hashes, current analysis dependencies, specification, full results and audits are retained. Source documents and the live ledger are preserved.

**Results:** All **78 offline tests passed** (71 existing plus seven focused Stage 05 tests). The tests cover Fisher definitions and symmetry, all 12 valid rings, duplicate-match counting, no-match/all-match edge cases, exact convolution versus direct enumeration, dependence between two changes in the same run, and current historical integration without provider access. An independent audit used every one of the **120 node permutations**, rather than the implementation's 12 symmetry-reduced rings, and independently reproduced both entire reference distributions, all 250 paired observations, 500 raw historical outputs, 120 raw replay outputs and three Fisher comparisons.

**New model calls: 0. New API cost: $0.** The live ledger, original source logs and preserved historical reports/PDF are unchanged. The analysis folder records UTC execution times; report dates use America/New_York.

Evidence: [manifest/input hashes](../../runs/analysis/stage5_20261126T021743_773031be/manifest.json), [full results](../../runs/analysis/stage5_20261126T021743_773031be/results.json), [independent verification](../../runs/analysis/stage5_20261126T021743_773031be/verification.json), [independent audit script](../../runs/analysis/stage5_20261126T021743_773031be/verify_artifacts.py), [offline test log](../../runs/analysis/stage5_20261126T021743_773031be/offline_tests.log), and [protected historical documents](../../runs/analysis/stage5_20261126T021743_773031be/protected_documents.json). Raw evidence remains under the existing Git-ignored `runs/` structure.

```bash
# Requires the preserved local Stage 03/04 artifacts; never loads credentials or calls a provider.
.venv/bin/python -B stage5.py

# Offline tests; integration checks skip if local historical artifacts are unavailable.
.venv/bin/python -B -m unittest discover -s tests -v
```

**Project implications:** Report State 1 as clear evidence of an intervention effect in one fixed context, while preserving the lack of established effects in States 2 and 3. Report the neighbor-match count and both chance references together. Number copying remains a candidate mechanism to investigate, not the strongest established result solely on the basis of nine matches. Hold off on the star campaign and additional probing as requested. A later design can consider roughly 30 distinct states with few matched probes each to study context features, but no fresh-state campaign, predictor model or regression was added here. The existing-data follow-up is complete regardless of whether its outcome supports the initial copying interpretation.
