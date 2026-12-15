# Stage 05 - Existing-data communication and neighbor-matching analysis

**Date:** 2026-11-25.\
**Stage:** 05; retrospective follow-up to Stage 04.\
**Status:** Analysis specification recorded before calculating the neighbor-matching reference distributions. The observed nine matches and communication counts were already known.\
**Source:** November 9 feedback shown in the screenshot supplied November 25.\
**Prior evidence:** [Stage 04 report](../reports/2026-11-09-stage-04-follow-up-report.md).

## Scope

Use saved evidence only. Make no new model calls, change no experimental prompts, and preserve historical artifacts and reports. Defer star experiments and additional live probing. Add one small offline `stage5.py`, focused exact-statistic tests, one dated report, a received-feedback summary, and an unsent professor update. No new dependencies or experiment framework.

## Analyses

1. Reconcile the original Stage 03 data and all 120 Stage 04 focal replay calls against frozen requests, raw outputs and source snapshots. Report missing, duplicate or inconsistent evidence as an error rather than regenerating it.
2. For each of the three saved states, compare reduction versus no reduction under stronger and ordinary messages using the probability-ordered, two-sided Fisher exact test. Preserve the predefined signed-claim outcome and full distributions; the binary reanalysis is retrospective. Report all three states and a simple three-comparison Bonferroni sensitivity, without treating nonsignificance as equivalence.
3. Audit every one of the 250 paired county observations from the 50 repeated Stage 03 runs. The primary descriptive subset is the 16 changed claims. A match means exact equality of the final canonical dollar claim to at least one delivered neighbor's Round 1 claim. Count an observation once even when both neighbors have that value. Record own prior/final claims, both neighbor claims/messages, the other two counties' claims, supplied estimate/compliance, and whether nonneighbors also carry the final value. Exclude separate stress conversations and Groq runs from this historical question.
4. Primary frequency-aware reference: within each run, hold all five Round 1 values, all final values and the observed changed set fixed. Enumerate the 12 distinct labeled undirected five-node rings (all nodes retain two neighbors; no self edges). For each ring count matching changed observations. Combine per-run count distributions by exact integer convolution, drawing an alternative ring independently for each run. Include equality in the upper-tail probability. This accounts for duplicate/rounded values and dependence between changed counties in the same run. It is a conditional reference model, not a design-based causal test: the actual graph was not randomized.
5. Fixed-ring sensitivity: apply each of those same 12 alternative labeled rings to every run together. This preserves the cross-run fixed-graph structure. Report its expectation, count distribution and upper-tail fraction alongside the primary reference; do not select whichever looks more favorable. Also report the equal-sized actual nonneighbor comparison descriptively. Profiles and positions are not randomized, so neither reference identifies copying or network effects causally.

## Deliverables and verification

Store an immutable analysis snapshot under `runs/analysis/stage5_<timestamp>_<id>/` with the source/input hashes, specification, exact probabilities, per-observation audit, distribution counts and script. Save the human-readable report under `docs/reports/2026-11-25-stage-05-neighbor-matching-report.md`, and received feedback plus an unsent response under `docs/updates/`. Append dated methods and update the timeline. Keep the November 9 report/PDF unchanged; explain the State 1 interpretation in the new report.

Verify Fisher enumeration against hand-checkable tables, ring uniqueness/degree/no-self properties, single/double-match counting, zero/all-match edge cases, exact convolution versus direct small enumeration, and the fixed-versus-independent distinction. Run the existing suite and an independent retained-artifact audit. Verify no change to source artifacts, source reports/PDF, live ledger or call logs. Findings and uncertainty determine the conclusion; obtaining evidence for copying is not a completion criterion.

## Completion - November 25, 2026

Completed the specified existing-data analyses, with no new model calls. All 78 offline tests and the independent artifact audit passed. The [report](../reports/2026-11-25-stage-05-neighbor-matching-report.md) records State 1's stronger statistical evidence and the lack of strong excess-neighbor-matching evidence under both specified references. The unsent update draft is kept locally. No star or fresh-state campaign was launched. The analysis artifact retains the pre-calculation specification; this completion note is a later status addition.
