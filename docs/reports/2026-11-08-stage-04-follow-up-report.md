# Stage 04 — Format and communication follow-up report

**Later status (2026-11-09):** Historical November 8 document; see the [completed or extended version](2026-11-09-stage-04-follow-up-report.md).

**Date:** 2026-11-08.  
**Stage:** 04.  
**Status:** Implementation, existing-data review, and all 120 primary-model replays completed. The second-model live experiment is pending `GROQ_API_KEY`; the whole experimental stage is not yet complete.
**Plan:** [Stage 04 plan](../plans/2026-11-08-stage-04-format-communication-implementation.md).  
**Batch:** `update4_20261108T225632_339f2bb8`; source Stage 03 batch: `update3_20261014T165132_abaa6fa1`.

## 1. Standalone format result and existing-data analysis

**What:** Reconciled all 56 Stage 03 run summaries and accepted outputs against their logs and frozen sources, recomputed measurements, wrote a standalone format result, and reviewed the 16 changed pairs.

**Why:** The professor asked to highlight the format result and inspect existing movement before spending on additional probes.

**How:** Read preserved artifacts, parsed the original raw output units, checked delivered neighbor records, and recomputed exact ratios and dispersion. No historical model output was regenerated.

**Results:** Dollar-estimate matches were 49/50 then 50/50; percentage-estimate matches were 28/50 then 27/50. Final raw SDs averaged 16.34143 and 12.52238 pp. Twelve of 16 changes were upward; B contributed six changes overall and three of four F4 changes. All four F4 changes increased claims.

The [standalone format result](2026-11-08-stage-04-format-effect.md) has the full measurements. The [complete transcript review](../../runs/live/update4_20261108T225632_339f2bb8/changed_pairs.md) includes all 16 own-prior, neighbor, and final messages; [machine-readable rows](../../runs/live/update4_20261108T225632_339f2bb8/changed_pairs.json) retain their IDs and original Round 2 requests.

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

## 3. Second-model format comparison

**What:** Implemented ten five-agent/two-round runs per dollar/percentage estimate arm on Groq-hosted `openai/gpt-oss-120b` (200 planned calls).

**Why:** The percentage arm checks behavior on a second model; the matched dollar arm is necessary to compare the format contrast.

**How:** The same profiles, own dollar estimates, count shown, ring, advocacy text, strict parser, and allocator are used. The provider adapter uses Chat Completions with low reasoning, temperature 1.0, and a 2,048-token cap in both arms; the primary configuration uses Responses, reasoning none, omitted temperature, and 512 tokens. `include_reasoning=false` requests final content only without rewriting prompts or repairing output. Original provider bodies are retained. Hosting/quantization and generation differences limit any cross-model attribution.

**Results:** Second-model slot statuses: {'pending_credentials': 20}.

- Dollars, Round 1: 0 complete rounds; exact matches 0/0; mean raw SD NA pp.
- Dollars, Round 2: 0 complete rounds; exact matches 0/0; mean raw SD NA pp.
- Percentages, Round 1: 0 complete rounds; exact matches 0/0; mean raw SD NA pp.
- Percentages, Round 2: 0 complete rounds; exact matches 0/0; mean raw SD NA pp.

Missing requirements / failures: Missing GROQ_API_KEY.

**Meaning:** Pending or simulated slots are not cross-model evidence. A live cross-model claim requires valid access and recorded outcomes in both second-model arms. Even a completed two-model comparison supports limited generality, not universality.

## 4. Implementation, verification, and accounting

**What:** Extended the existing focal path for ordinary replay and added one explicit provider path. The Stage 04 runner reuses parsing, retries, metrics, logging, exact allocation, and the persistent guard.

**Why:** Shared machinery preserves comparability and avoids adding a separate experimental framework.

**How:** Manifests freeze source/state/config hashes, signed outcome, prompts derivable from saved states, schedule and run IDs. Slots are persisted before dispatch. SDK retries are disabled; bounded transient retries are per logical call. Failures are retained without replacement; unknown usage keeps its reservation. Continuation skips completed slots, validates unchanged inputs/sources, and permits only the existing primary empty-404 recovery when eligible. A pending second phase can be activated later with its key.

**Results:** 120 response attempts, 120 accepted outputs, 0 retries, 0 API failures, 0 unusable responses. Known estimated new cost: $0.0218380; complete cost coverage: True; unknown-usage attempts: 0.

Shared ledger known total: $0.1162192; retained reservations: $0.02. Reservations are precautions, not known charges or account balances.

[Manifest](../../runs/live/update4_20261108T225632_339f2bb8/manifest.json), [full results](../../runs/live/update4_20261108T225632_339f2bb8/results.json), [source analysis](../../runs/live/update4_20261108T225632_339f2bb8/existing_analysis.json). [Offline tests](../../runs/live/update4_20261108T225632_339f2bb8/offline_tests.log) passed **69 tests**, including the original 59. A shortened demo completed **52 simulated calls** (12 focal replays and four ten-call model runs). The new provider transport was tested with mocked HTTP through the installed SDK, including raw-response retention, cache accounting, refusal, tools, wrong roles, and truncation. Missing-credential handling, no-replacement failures, signed outcomes, spending stops, and bounded continuation were also tested. Tests use a small pinned synthetic-state fixture so ordinary offline tests do not require local historical evidence; the additional historical integration check is skipped when those Git-ignored artifacts are absent.

The [independent artifact audit](../../runs/live/update4_20261108T225632_339f2bb8/verification.json) verified all **120 frozen requests, 120 raw replay outputs, six distributions and mean contrasts, 120 usage-cost records, source snapshots, and the shared ledger**. No new unknown-cost reservation was added; the two historical reservations totaling $0.02 remain. Public documentation snapshots are in the batch.

The final report was rendered after a reporting-only layout correction. The batch retains the original execution source; [report-generation provenance](../../runs/live/update4_20261108T225632_339f2bb8/report_generation.json) identifies the later renderer. No model calls or experimental outcomes were changed. Because the strict continuation rule also hashes the runner source, use a **new `--phase second-model` batch** when its key is available; it will not rerun the completed 120 probes.

**Meaning:** Engineering success does not imply successful persuasion. Access-pending phases remain incomplete. Dollar estimates remain a comparison arm; percentage estimates are the working direction for later star studies. The star study and its profile/position/message-count design are outside this stage.

## Provider references and execution

Prices were checked 2026-11-08 against the [primary model documentation](https://developers.openai.com/api/docs/models/gpt-5.6-luna) and [Groq model documentation](https://console.groq.com/docs/model/openai/gpt-oss-120b). The [published weights](https://huggingface.co/openai/gpt-oss-120b) identify an Apache-2.0 open-weight model. Groq lists $0.15 ordinary input, $0.075 cache reads, and $0.60 output per million tokens, with no additional cache-write charge. Unsupported/missing usage categories remain unknown. Account access and charges are not inferred from public documentation.

```bash
.venv/bin/python -B stage4.py --analysis
.venv/bin/python -B stage4.py --demo
.venv/bin/python -B stage4.py --live --env-file .env
# Activate pending phases without repeating completed slots, if sources/config still match:
.venv/bin/python -B stage4.py --live --env-file .env --continue-batch runs/live/update4_BATCH_ID
```

Fresh live invocations create new paid campaigns. If sources have changed since the saved replay batch, run only `--phase second-model` in a new versioned batch when its key is available; do not repeat the completed replay phase. To rebuild prose from an existing batch without calls, use `stage4.py --report-batch PATH`. Future source changes require a new versioned batch.
