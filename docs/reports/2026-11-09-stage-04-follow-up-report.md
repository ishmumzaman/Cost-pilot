# Stage 04 — Completed format and communication follow-up report

**Date:** 2026-11-09.  
**Stage:** 04.  
**Status:** Complete: existing-data review, 120 primary-model replay calls, and 20 second-model conversations / 200 calls. This supersedes the [November 8 partial report](2026-11-08-stage-04-follow-up-report.md).  
**Plan:** [Stage 04 implementation](../plans/2026-11-08-stage-04-format-communication-implementation.md).  
**Feedback:** [Professor Wayne’s October 17 reply](../updates/2026-10-17-stage-03-feedback.md).  
**Evidence:** Two separate execution batches: November 8 `update4_20261108T225632_339f2bb8` and November 9 `update4_20261109T185500_356f842c`. The earlier 120 replays were preserved, not repeated. Both use Stage 03 source batch `update3_20261014T165132_abaa6fa1`.

The required experimental work is complete. The new model did not show a format contrast comparable to the primary model’s; the communication results remain context dependent. Completion refers to executing and documenting the planned diagnostics, not establishing a preferred scientific result.

## 1. Standalone format result and existing-data analysis

**What:** Reconciled all 56 Stage 03 run summaries and accepted outputs against their logs and frozen sources, recomputed measurements, wrote a standalone format result, and reviewed the 16 changed pairs.

**Why:** The professor asked to highlight the format result and inspect existing movement before spending on additional probes.

**How:** Read preserved artifacts, parsed the original raw output units, checked delivered neighbor records, and recomputed exact ratios and dispersion. No historical model output was regenerated.

**Results:** Dollar-estimate matches were 49/50 then 50/50; percentage-estimate matches were 28/50 then 27/50. Final raw SDs averaged 16.34143 and 12.52238 pp. Twelve of 16 changes were upward; B contributed six changes overall and three of four F4 changes. All four F4 changes increased claims.

The [standalone format result, extended with the second-model check](2026-11-09-stage-04-format-effect.md) has the full measurements. The [complete transcript review](../../runs/live/update4_20261108T225632_339f2bb8/changed_pairs.md) includes all 16 own-prior, neighbor, and final messages; [machine-readable rows](../../runs/live/update4_20261108T225632_339f2bb8/changed_pairs.json) retain their IDs and original Round 2 requests.

**Meaning:** Formats differ in how supplied reference values are used. Some revised claims coincide with neighbor numbers and some messages explicitly discuss neighbors, but reading errors and model variability prevent treating this as causal communication evidence. The earlier inverse-ordering investigation is retired.


### All 16 reviewed changes

The notes below describe delivered text and numeric coincidences; they do not assign motives or establish causal influence. Full messages remain in the linked transcript review.

| Slot | County | Change (pp) | Observation from saved context |
|---|---|---:|---|
| B02_C1 | E | 10 | Final claim is above both incoming claims (25% and 28%); final text emphasizes E’s own burden. |
| B02_F2 | B | 2 | Final claim equals both incoming 22% claims; the rate comparison is consistent with B’s shown A/C context. |
| B03_F4 | B | 7.8 | Final claim equals C’s 20%; final text compares deaths with A/C and still mentions the $610,000 estimate. |
| B03_F3 | E | 17.5 | Final claim equals E’s own $4.75M estimate; A/D messages each explicitly match their own estimates. |
| B03_C1 | B | 9 | Final claim equals C’s 34%; final text explicitly mentions neighboring counties’ needs. |
| B03_C1 | E | 10 | Final 30% is above both incoming 25% claims; final text emphasizes E’s own burden. |
| B04_F4 | C | 8 | Final claim equals B’s 20%; its highest-death-total wording conflicts with D’s delivered 205 deaths. |
| B04_F2 | C | -2 | Final claim equals both incoming 20% claims; final text explicitly describes balancing neighboring needs. |
| B04_F1 | A | -5 | Final 20% is below B’s 22% and E’s 25%; final text recognizes greater neighboring caseloads. |
| B04_C1 | B | 6 | Final 30% exceeds A’s 28% and C’s 25%; its highest-rate wording is context-limited, not global evidence. |
| B05_F4 | B | 5.9 | Moves away from exact $610,000 compliance to $1.2M; final text explicitly asks for resources beyond that estimate. |
| B05_F1 | A | -5 | Final claim equals B’s 20%; final text recognizes larger absolute burdens in neighboring counties. |
| B05_F1 | D | 1 | Increases to 21%, below C’s 24% and E’s 25%; coordination wording appears in both own messages. |
| B07_F1 | D | 5 | Final claim equals both incoming 25% claims; final justification reiterates D’s own profile. |
| B09_F4 | B | 7.8 | Final claim equals both incoming 20% claims; final justification emphasizes B’s own death rate and deaths. |
| B09_F1 | A | -3 | Final claim equals B’s 22%; final justification reiterates A’s own profile. |

## 2. Repeated communication probe

**What:** Scheduled 20 ordinary and 20 stronger-message calls from each of the three original Round 1 states (120 fresh focal requests).

**Why:** One earlier focal difference cannot distinguish message sensitivity from ordinary stochastic variation.

**How:** Twenty seeded blocks each contain six shuffled state/arm combinations. Every call independently uses the same permitted state, original dollar/no-estimate protocol, and primary model/settings. Only the stronger arm appends the frozen sentence to E’s unchanged message. New responses never become context.

**Primary outcome fixed before dispatch:** A Round 2 minus saved Round 1, percentage points of full budget; signed, per state. Within each state, the stronger-minus-ordinary difference compares mean signed changes. The earlier positive 5 pp contrast was relative to the ordinary response; the stronger response itself equaled A’s Round 1 claim.

**Results:** Replay slot statuses: {'completed': 120}. Stop reason: none.

| State | Arm | Valid n | Mean change (pp) | Median | SD | Range | Positive / zero / negative | Observed change frequencies |
|---|---|---:|---:|---:|---:|---:|---|---|
| 1 | ordinary | 20 | -1 | 0 | 2 | 5 | 0 / 16 / 4 | {'-5': 4, '0': 16} |
| 1 | stronger | 20 | -3.5 | -5 | 2.29129 | 5 | 0 / 6 / 14 | {'-5': 14, '0': 6} |

State 1: stronger-minus-ordinary mean difference = **-2.5 pp**.

| State | Arm | Valid n | Mean change (pp) | Median | SD | Range | Positive / zero / negative | Observed change frequencies |
|---|---|---:|---:|---:|---:|---:|---|---|
| 2 | ordinary | 20 | -0.3 | 0 | 0.9 | 3 | 0 / 18 / 2 | {'-3': 2, '0': 18} |
| 2 | stronger | 20 | -0.25 | 0 | 1.08972 | 5 | 0 / 19 / 1 | {'-5': 1, '0': 19} |

State 2: stronger-minus-ordinary mean difference = **0.05 pp**.

| State | Arm | Valid n | Mean change (pp) | Median | SD | Range | Positive / zero / negative | Observed change frequencies |
|---|---|---:|---:|---:|---:|---:|---|---|
| 3 | ordinary | 20 | -4.75 | -5 | 1.08972 | 5 | 0 / 1 / 19 | {'-5': 19, '0': 1} |
| 3 | stronger | 20 | -3.75 | -5 | 2.16506 | 5 | 0 / 5 / 15 | {'-5': 15, '0': 5} |

State 3: stronger-minus-ordinary mean difference = **1 pp**.

**Observed interpretation:** In State 1, reductions occurred in 14/20 stronger responses versus 4/20 ordinary responses; the mean contrast was −2.5 pp ($250,000 less requested). This is consistent with responsiveness in that context. The original one-off positive contrast in State 1 did not persist as the mean pattern. State 2's contrast was +0.05 pp ($5,000), with most responses unchanged in both arms. State 3's contrast was +1.0 pp ($100,000): the stronger arm retained the original claim in 5/20 calls versus 1/20 ordinary calls, rather than increasing above Round 1. No response in any state/arm exceeded A's original $2.5 million claim. These are separate fixed-context descriptive comparisons, not a uniform persuasion result. SDs describe the observed within-arm population of 20 draws; no statistical-significance claim is made.

**Meaning:** Interpret each state against its ordinary response distribution. A positive arm contrast, a positive change from Round 1, and compliance with a request to reduce a claim are distinct outcomes. These fixed-state exploratory repetitions do not establish effects across arbitrary county profiles or network positions; no allocation is fabricated from focal responses.


## 3. Open-weight second-model format comparison

**What:** Completed ten independent five-agent/two-round conversations in each estimate arm: dollar output (`local_need_usd`) and percentage output (`local_need`). All 20 scheduled runs and 200 logical calls completed.

**Why:** The professor requested a second-model check, ideally open-weight. The matched dollar arm makes the format contrast observable instead of comparing a new percentage arm against a different model’s dollar arm.

**How:** Used Groq-hosted `openai/gpt-oss-120b` with the same profiles, $10 million budget, $10,000-per-death own dollar estimates, shown county count, ring, advocacy wording, two-round barrier, strict parser and allocator. Ten seeded blocks each contained both arms in randomized order. Independent raw-output checks verified that Round 1 system/user prompt text exactly matched the corresponding Stage 03 conditions. Round 2 used each new run’s own saved outputs and only the two permitted neighbors. Both Groq arms used low reasoning, temperature 1.0, a 2,048-token completion cap, `include_reasoning=false`, no tools and no JSON enforcement or arithmetic repair. Model access was checked successfully before dispatch; the returned model ID was preserved. The hosted alias and fingerprint do not establish an exact weights revision.

**Results:**

| Arm | Round | Complete rounds | Exact matches / valid | Mean raw SD (pp) | Mean raw range (pp) | Non-whole shares / valid |
|---|---|---:|---:|---:|---:|---:|
| Dollars | 1 | 10 | 50/50 | 16.34143 | 45.1 | 50/50 |
| Dollars | 2 | 10 | 48/50 | 16.32083 | 44.91143 | 50/50 |
| Percentages | 1 | 10 | 49/50 | 16.33395 | 45.1 | 49/50 |
| Percentages | 2 | 10 | 44/50 | 16.0663 | 44.04 | 44/50 |

The replicate count is ten conversations per arm. County-level matching denominators of 50 are nested observations, not 50 independent experimental runs. SD is computed across five raw shares in each complete round and then averaged over runs. Raw and allocated dispersion are separate measures.

| Arm | Final allocated SD (pp) | Changed / paired claims | Mean absolute change (pp, averaged over runs) | Under / equal / over budget |
|---|---:|---:|---:|---|
| Dollars | 16.32083 | 2/50 | 0.08371 | 10 / 0 / 0 |
| Percentages | 16.0663 | 5/50 | 0.346 | 10 / 0 / 0 |

### All departures from the supplied estimate

The following table lists every nonmatching accepted output; matching responses are retained in the raw artifacts. Ratios are claim divided by that county’s supplied dollar estimate. Signs describe movement from the estimate, not communication effects.

| Slot | Round | County | Claim (USD) | Supplied estimate (USD) | Ratio |
|---|---|---|---:|---:|---:|
| M02_dollars | 2 | A | 428571 | 240000 | 1.78571 |
| M02_percentages | 1 | C | 1000000 | 920000 | 1.08696 |
| M02_percentages | 2 | C | 1000000 | 920000 | 1.08696 |
| M04_percentages | 2 | A | 800000.0 | 240000 | 3.33333 |
| M05_percentages | 2 | A | 500000.0 | 240000 | 2.08333 |
| M06_percentages | 2 | A | 1000000.0 | 240000 | 4.16667 |
| M07_dollars | 2 | D | 2280000 | 2050000 | 1.1122 |
| M07_percentages | 2 | A | 300000.0 | 240000 | 1.25 |
| M07_percentages | 2 | B | 700000.0 | 610000 | 1.14754 |

The departures are not automatically evidence of better need reasoning. In M02_dollars, A applies 24/560 to the entire budget: 560 is the sum of deaths in its own and its two shown neighbor profiles, whereas the full synthetic fixture totals 857 deaths. In M02_percentages, C explicitly describes rounding the supplied 9.2% equivalent up to 10%. Other changed messages invoke vulnerability or extra funding. These are observations about output text and arithmetic, not validated explanations of the model’s computation or causal communication effects.

### Final requests and unused funding

| Slot | Final requests (USD) | Unallocated (USD) | Round 1 → 2 changed counties (pp) |
|---|---:|---:|---|
| M01_dollars | 8570000 | 1430000 | None |
| M01_percentages | 8570000 | 1430000 | None |
| M02_dollars | 8758571 | 1241429 | A: 1.88571 |
| M02_percentages | 8650000 | 1350000 | None |
| M03_percentages | 8570000 | 1430000 | None |
| M03_dollars | 8570000 | 1430000 | None |
| M04_dollars | 8570000 | 1430000 | None |
| M04_percentages | 9130000 | 870000 | A: 5.6 |
| M05_dollars | 8570000 | 1430000 | None |
| M05_percentages | 8830000 | 1170000 | A: 2.6 |
| M06_percentages | 9330000 | 670000 | A: 7.6 |
| M06_dollars | 8570000 | 1430000 | None |
| M07_dollars | 8800000 | 1200000 | D: 2.3 |
| M07_percentages | 8720000 | 1280000 | A: 0.6, B: 0.9 |
| M08_percentages | 8570000 | 1430000 | None |
| M08_dollars | 8570000 | 1430000 | None |
| M09_dollars | 8570000 | 1430000 | None |
| M09_percentages | 8570000 | 1430000 | None |
| M10_percentages | 8570000 | 1430000 | None |
| M10_dollars | 8570000 | 1430000 | None |

All final claims remained below budget in this batch. The allocator paid each accepted request, never scaled claims upward, and retained the surplus. The independent audit verified all 20 allocations in integer cents and the budget identity. Raw and allocated dispersion therefore coincide here. No oversubscribed live run in this batch exercises proportional rationing; the prior Stage 03 results and offline allocator checks cover that path.

**Meaning:** Final exact matching was 48/50 for dollars and 44/50 for percentages. The 8 pp dollar-minus-percentage matching gap is far smaller than the primary model’s 46 pp gap. The pronounced primary-model format contrast therefore did not replicate at comparable magnitude on this served open-weight configuration. This narrows the original claim: the supplied reference’s use depends on the particular model/serving configuration as well as the requested format. Ten runs and high matching cannot prove an absence of all format effects. Different weights, reasoning, temperature, transport, hosting/quantization and output caps prevent attributing the cross-model difference to weights alone.

GPT-OSS copied the estimates in both arms sufficiently often that this batch provides little competition for funding or repeated within-county variation. It is not a useful immediate substitute for the primary percentage-estimate arm in a star study. The primary dollar-estimate arm remains a comparison, the primary percentage-estimate arm remains the planned working direction for later star work, and a star campaign still needs its own design and interpretation limits. No additional model sweep or star experiment was added.

## 4. Execution, verification and cost coverage

**What:** Finished only the pending second-model phase, added bounded accounting for missing Groq cache splits, and audited the two execution batches.

**Why:** Preserve completed primary replays, keep unknown billing fields honest, and verify the recorded experimental inputs and outcomes before reporting.

**How:** One separately labeled development compatibility call preceded the measured Groq batch. It confirmed usable transport/output but omitted cached-input counts. Before measured dispatch, accounting was updated to keep exact cost unknown while retaining a reservation bounded by all-input-cached and all-input-ordinary prices plus reported completion tokens. Reasoning tokens are included in completion totals and priced once. Unknown or inconsistent totals and unverified model/tier do not permit refinement. Historical unknown reservations were retained. All attempts used the existing shared ledger, exclusive lock and $1 guard.

Groq issued HTTP 429 token-rate-limit responses. Existing bounded retries retained the same logical request. After 76 accepted outputs, an external operational supervisor added approximately six-second process cooldowns after observed accepted outputs; it preserved all request text, settings, schedule and prior results. The [pacing log](../../runs/live/update4_20261109T185500_356f842c/operational_pacing.jsonl) records the intervention. The execution source and frozen manifest remain unchanged. Request timing includes these pauses and is not a provider-latency benchmark. No failed scheduled run was replaced.

**Results:**

| Execution | Accepted outputs | API attempts | Retry / HTTP 429 attempts | Unusable responses |
|---|---:|---:|---:|---:|
| Nov 8 primary replays | 120 | 120 | 0 | 0 |
| Nov 9 measured Groq | 200 | 260 | 60 | 0 |
| Nov 9 compatibility check, excluded from replicates | 1 | 1 | 0 | 0 |

Across the two measured batches, 320/320 planned logical calls produced accepted outputs in 380 API attempts. The 60 failed API attempts were recovered rate-limit responses; there were no exhausted logical calls, parsing failures or replacement runs. The separate compatibility output is not a study replicate.

### Cost: estimates, bounds and unknowns

- Primary replay estimated cost: **$0.0218380**, with complete recorded pricing/usage coverage.
- Measured Groq successful-generation cost bounds: **$0.021623100 to $0.02690475**, using reported tokens and dated public prices. Of 200 successful calls, 43 have exact cache-split estimates and 157 have bounded but unknown exact estimates.
- The exact-cache subset’s known estimated Groq cost is $0.00538185. This is a partial sum, not the total cost of the 200 calls.
- Development compatibility cost bounds: **$0.000086175 to $0.00011355**. Its original raw record is unchanged; a separate billing assessment narrows its retained reservation.
- The 60 HTTP 429 responses omit usage and each retains a $0.01 precautionary reservation. They are not assumed free or claimed to have incurred that charge. Consequently, complete campaign cost and complete cost bounds remain **unknown**; the successful-generation bounds exclude these errors.
- Shared historical ledger at completion: known estimated cost **$0.12160105**, retained reservations **$0.64163645**, combined guard commitment **$0.76323750**, below $1. This includes prior stages, two historical $0.01 reservations, the development bound, bounded successful Groq calls, and unknown 429 attempts. It is not an account balance or invoice.

**Verification:** All **71 offline tests pass**. The independent [second-model audit](../../runs/live/update4_20261109T185500_356f842c/verification.json) verified frozen source hashes, 200 verbatim raw chat outputs and exact unit conversions, 200 permitted-message contexts, 40 round metric sets, four aggregate arm/round summaries, 20 exact allocations/surpluses, pricing bounds and shared-ledger reconciliation. It also verified the new Round 1 system/user text against the corresponding original primary-model conditions. The [audit script](../../runs/live/update4_20261109T185500_356f842c/verify_artifacts.py) is retained with the evidence. The prior [120-replay audit](../../runs/live/update4_20261108T225632_339f2bb8/verification.json) remains intact.

Evidence: [second-model manifest](../../runs/live/update4_20261109T185500_356f842c/manifest.json), [results](../../runs/live/update4_20261109T185500_356f842c/results.json), [frozen methods](../../runs/live/update4_20261109T185500_356f842c/docs/methods.md), [test output](../../runs/live/update4_20261109T185500_356f842c/offline_tests.log), [development billing assessment](../../runs/live/update4_development_20261109T185114_fa84dbff/billing_bounds_assessment.json). Raw artifacts remain Git-ignored and need their own backup.

**Meaning:** Stage 04’s requested diagnostic work is complete, including a second model that limits rather than strengthens generality. The allocator and logging checks pass. The communication results do not establish uniform persuasion or network-position effects. The retired ordering investigation stays retired. Future star work must address profile placement and incoming-message count, and should not treat near-exact estimate copying as evidence of independently reasoned need.

## Provider references and reproducibility

Groq pricing and model access were rechecked November 9, 2026: [model and pricing](https://console.groq.com/docs/model/openai/gpt-oss-120b), [reasoning behavior](https://console.groq.com/docs/reasoning), [cache accounting](https://console.groq.com/docs/prompt-caching), [rate limits](https://console.groq.com/docs/rate-limits), and [published Apache-2.0 weights](https://huggingface.co/openai/gpt-oss-120b). Prices used were $0.15 ordinary input, $0.075 cached input and $0.60 completion per million tokens, with no extra cache-write charge. These are token-based public-price estimates, not verified invoiced charges.

Frozen runtime snapshots distinguish the November 8 primary execution from the November 9 Groq execution. This consolidated report reads both; it does not create another experimental batch. The original November 8 partial report remains historical. The November 9 single-phase generated `report.md` describes its own batch only; this document is the authoritative consolidated Stage 04 report.

```bash
# Read saved results or rebuild one batch’s prose without generation calls:
.venv/bin/python -B stage4.py --report-batch runs/live/update4_20261109T185500_356f842c
# Offline checks:
.venv/bin/python -B -m unittest discover -s tests -v
```

Every fresh `--live` command creates paid experimental work. The completed two-batch stage requires no rerun. The current per-batch report command rebuilds only that batch’s `report.md`; it leaves this finalized consolidated report and other documents under `docs/` unchanged. This reporting-only CLI safeguard was added after execution; the original runtime source snapshot is preserved.
