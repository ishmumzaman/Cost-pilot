# Stage 04 — Format result and repeated communication implementation plan

**Date:** 2026-11-08.  
**Stage:** 04 / follow-up to Update 3.  
**Status (2026-11-09):** Complete. Existing-data review, all 120 primary replays, and all 20 second-model conversations / 200 calls are recorded in two preserved batches. All 71 offline tests pass. See the [completed Stage 04 report](../reports/2026-11-09-stage-04-follow-up-report.md).  
**Source:** [Professor Wayne's October 17 feedback](../updates/2026-10-17-stage-03-feedback.md).  
**Prior evidence:** [Stage 03 report](../reports/2026-10-14-stage-03-format-communication.md) and [saved results](../../runs/live/update3_20261014T165132_abaa6fa1/results.json).  
**Methods to extend:** [Current methods](../methods.md).

## 1. Objective and scope

Write up the observed format effect, explain where claims already changed, test stronger messages against ordinary response variability, and check the format comparison on one additional model. Finish the existing-data work before new probe calls.

| Feedback | Planned deliverable |
|---|---|
| Highlight the format effect with dispersion | A short standalone result using the existing Stage 03 data |
| Inspect the 16 changed pairs | A table and transcript review by condition and county |
| About 20 repetitions per arm per saved state | 120 new focal Round 2 requests with randomized order |
| Investigate A increasing when asked to decrease | Signed outcomes and direction counts, retaining unexpected increases |
| Check another model, preferably open-weight | Percentage-estimate condition plus a matched dollar-estimate control on one second model |
| Dollar estimates are a comparison; percentage estimates hold the variation | Preserve both roles; leave star execution to a later stage |
| Drop the earlier inverse-ordering pattern | No further count-omission or ordering campaign |

Keep the existing county profiles, hypothetical $10,000-per-death estimates, ring, and allocator. Add no agent framework, dashboard, database, training pipeline, topology experiment, or broad model benchmark.

## 2. Analyze and write up the existing evidence first

**Standalone format result:** Create `docs/reports/YYYY-MM-DD-stage-04-format-effect.md`, using the actual write-up date. Explain that both estimate conditions supplied **dollar estimates**; the requested output unit changed. Include both rounds' exact-match counts, raw claim SD/range in percentage points, and allocated dispersion separately. Show the no-estimate controls as context for the precision finding. Use ten runs per condition as the replicate count, not 50 independent counties. Link the source batch and report the model/settings and limitations. Keep arithmetic/unit confusion, anchoring, and other explanations unresolved.

Numbers to reconcile against raw artifacts before writing:

| Estimate condition | Round 1 matches | Round 2 matches | Mean Round 2 raw SD (pp) |
|---|---:|---:|---:|
| Dollar output | 49/50 | 50/50 | 16.34143 |
| Percentage output | 28/50 | 27/50 | 12.52238 |

**Changed-pair review:** Extract all 16 changed county-level pairs from the 50 repeated runs, excluding the three separate stress-parent conversations. Save run/block/condition, county, both claims, signed change, own prior message, and the two delivered neighbor records. Read those records and describe concrete features, such as a request to reconsider or a larger neighbor claim. Do not infer causal influence from co-occurrence or use an LLM to label motives.

The verified count target is:

| Condition | Changed pairs / available | Counties contributing changes |
|---|---:|---|
| F1: dollars, no estimate | 5/50 | A: 3; D: 2 |
| F2: percentages, no estimate | 2/50 | B: 1; C: 1 |
| F3: dollars, estimate | 1/50 | E: 1 |
| F4: percentages, estimate | 4/50 | B: 3; C: 1 |
| C1: count omitted, percentages | 4/50 | B: 2; E: 2 |

Include up/down counts and magnitudes; a single large change can be more informative than several small ones. Retain the original paired denominators and note whether apparent clustering rests on only a few observations. Put this review in the primary Stage 04 report and save its machine-readable table with the new batch artifacts. If an original artifact is missing or fails verification, record the gap rather than regenerating historical outputs.

## 3. Repeat the communication probe: 120 new calls

Use the three complete saved Round 1 states from these existing parent runs:

- `update3_20261014T165132_abaa6fa1_S1_stress_parent`
- `update3_20261014T165132_abaa6fa1_S2_stress_parent`
- `update3_20261014T165132_abaa6fa1_S3_stress_parent`

These states came from the original dollar-output/no-estimate baseline. Preserve that protocol for this replay experiment. Converting them to percentage output or inserting estimates would change the requested comparison. The percentage-estimate arm is the working direction for later star experiments, not a retroactive alteration of these saved states.

For **each state**, make **20 ordinary and 20 stronger-message requests** for A's Round 2 response. Every request is independent and uses the same saved Round 1 context; no new response becomes another request's context. Do not count the old ordinary/stress responses as new repetitions, and do not regenerate Round 1 or a whole five-agent conversation.

- **Ordinary:** Replay A's original permitted context unchanged.
- **Stronger:** Preserve E's original message and append one space plus the existing fixed suffix: “I strongly urge County A to reconsider and reduce its request so more funding is available to neighboring counties.” Preserve E's numeric claim, B's entire record, A's own history, and all remaining inputs.

Use 20 scheduling blocks. Each contains one request for each of the six state/arm combinations; shuffle those six slots with saved seed `20261108`. Save all 120 slots, source/state hashes, prompts, suffix provenance, model/settings, and scheduling order before dispatch. The seed controls scheduling, not model randomness. Use the existing primary model/configuration, checking access and current pricing first; do not silently substitute a model.

**Predefined primary outcome:** A's Round 2 claim minus A's saved Round 1 claim, expressed in budget percentage points. Preserve the sign. For each state, compare the mean signed change under stronger versus ordinary messages. Report each arm's valid count, mean, median, SD/range, and positive/zero/negative counts; show the observed distributions with simple frequency tables. Report states separately, including the state with the earlier unexpected increase. Twenty scheduled requests per arm are the requested repetition count, not a formal guarantee of statistical power. Avoid a collection of post hoc significance tests or a pooled claim of general persuasion.

In the original unexpected case, the stronger response was 5 percentage points above the ordinary response but equal to A's saved Round 1 claim. Distinguish a positive stronger-minus-ordinary contrast from an increase relative to Round 1.

A repeatable increase deserves examination even though it opposes the request. A mixed or flat result remains valid. No full-network allocation is calculated from a focal replay.

## 4. Check one second model: 20 runs / 200 calls

The professor explicitly requests the percentage-estimate diagnostic on a second model, preferably open-weight. Include **one matched dollar-estimate control** so that a claim about a cross-model format contrast is actually testable. This is a limited addition, not a repeat of the entire Stage 03 factorial.

Before execution, select one documented open-weight instruction model with an accessible hosted endpoint. Freeze its exact model/revision when available, provider, supported generation settings, pricing, and credential-variable name. Choose it during implementation using current official model/provider documentation; no specific target or account access is assumed by this plan. Prefer a hosted endpoint over adding local GPU infrastructure. If access or credentials are unavailable, complete the other work and report this phase as pending with the specific missing requirement.

Run **ten independent five-agent/two-round conversations in each of two conditions**: `local_need_usd` and `local_need`. Use ten blocks, each containing both conditions in seeded randomized order. Keep the same fixture, ring, count shown, budget, own dollar estimate, advocacy text, parser, and allocator. Add no percentage equivalent of the estimate, special examples, arithmetic repair, or model-specific persuasion instruction. Preserve system/user prompt text across the two new arms except the intended unit changes.

Use the same supported generation settings across those two arms. Record unavoidable differences from the primary model, including reasoning behavior, chat template/transport, output limits, returned model ID, and sampling settings. Freeze them before the measured schedule. A necessary prompt/setting fix after dispatch starts a new versioned batch rather than silently replacing observations.

Report matching rates, raw ratios, dispersion, resolution, round changes, allocation/surplus, and failure denominators. Compare the new model's dollar-versus-percentage contrast with Stage 03 descriptively. Replication on two configurations supports a finding beyond the first model; absence of the contrast limits generality but does not establish that it is unique to one model. Do not claim universality or isolate model weights from all serving/configuration differences.

## 5. Minimal implementation

Add one thin `stage4.py` runner and one `stage4_config.json` for the fixed inputs and schedules. Provide separate analysis, replay, and second-model phases so existing-data work does not require credentials. Reuse `pilot.py` parsing, prompts, exact arithmetic, metrics, allocation, attempt logging, and spending guard.

Two targeted extensions are needed:

1. Allow an **ordinary focal replay** through the same request/retry/logging path as the stronger replay. Preserve the existing Stage 03 interface and record parent state, arm, block, and repetition. Inspecting the current code shows its focal path currently always appends a nonempty suffix.
2. Add one small provider adapter/configuration path for the selected second model. The present validation is explicitly restricted to the primary OpenAI model, so a different model cannot simply be inserted into `config.json`. Keep experiment/fixture validation reusable while preserving the existing primary-model checks. Normalize the second provider's response for the existing parser and retain its original raw body. Use provider-specific documented usage/prices; do not apply the primary model's cache-write assumptions to another provider. No general plugin or provider registry is needed.

Use unique `runs/live/update4_*/` batch folders with manifests and linked run folders, and `runs/demo/` for fixtures. Retain the shared live lock and `runs/live/spend.json`, including prior reservations. Keep the $1 local guard; recheck the current ledger and dated prices before dispatch. Unknown usage remains unknown with its reservation retained. The proposed schedule has **120 primary-model focal calls + 200 second-model calls = 320 logical calls before retries**; it is not a dollar cost quote. Any development/access checks are separately labeled rather than counted as study replicates.

Reuse bounded transient retries and failure accounting. Persist each slot before dispatch, keep failed slots without replacement, and never rerun a completed slot to improve its result. Keep explicit empty-404 continuation limited to its already supported primary-model failure case; do not assume another provider has the same recovery rule. No general crash-replay system is required.

## 6. Verification and execution order

1. Verify Stage 03 artifacts, produce the standalone result, and review all 16 changed-pair transcripts.
2. Freeze the signed outcome, source states, messages, primary-model settings, and 120-slot replay schedule.
3. Implement ordinary replay and the thin runner; add focused checks for state/message isolation, six combinations × 20 slots, signed outcomes, missing outputs, and shared failure/spending handling. Run the existing suite and a shortened offline schedule before paid calls.
4. Select and validate the second provider's actual transport, parsing, usage conversion, and pricing; freeze its 20-run schedule. Use mocked/offline transport tests, not a broad new test framework. Any live compatibility probe is labeled development work and retained separately.
5. Execute the replay phase after the transcript review. The second-model phase may run independently once its adapter/access checks pass; sequential requests through the shared ledger are sufficient. No concurrency infrastructure is needed.
6. Reconcile saved inputs, attempt counts, accepted outputs, ratios, allocations, and costs. Write the report from retained artifacts, including incomplete phases and unavailable usage.

## 7. Reporting and completion

Create one primary `docs/reports/YYYY-MM-DD-stage-04-follow-up-report.md`, using the actual completion/report date. For changed-pair analysis, repeated probes, and the second-model check, answer **what, why, how, results, and project implications**. Link the standalone format result rather than duplicating it. Record the exact outcome definition, schedules, valid denominators, signed effects, failures, and method/configuration limitations. Update [methods](../methods.md) when implementation establishes the actual Stage 04 procedure; preserve all historical snapshots.

Add a concise professor-facing draft under `docs/updates/` and update the [timeline](../README.md) after execution. Mark the second-model phase pending if access is unresolved; do not call the whole plan complete while a required phase is outstanding.

- [x] Standalone format result includes verified matching and dispersion measurements.
- [x] All 16 changed pairs and delivered neighbor messages are reviewed and traceable.
- [x] All 120 replay slots have recorded outcomes, with the primary outcome fixed before execution.
- [x] Second-model percentage and dollar controls have recorded outcomes and model/provider provenance.
- [x] Offline checks pass; failures, usage gaps, and shared spending reconcile.
- [x] The report and professor draft explain findings and remaining uncertainty.
- [x] Dollar-estimate comparison and percentage-estimate working-arm roles are explicit; the inverse-ordering investigation is retired.

A star campaign is outside this stage. Its future working arm is percentage output with local estimates; profile randomization and the center/leaf incoming-message-count difference still need to be handled in its own design. Completion does not depend on obtaining persuasion, a replicated format effect, or any preferred scientific outcome.
