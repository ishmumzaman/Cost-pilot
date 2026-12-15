# Cost Pilot documentation

**Last organized:** 2026-11-25.\
**Current research status:** Stage 05's existing-data follow-up is complete. State 1 has clear reduction-rate evidence; the nine neighbor matches do not show strong excess matching under the two specified references. No new model calls were made. Star experiments and additional probes are deferred. See the [Stage 05 report](reports/2026-11-25-stage-05-neighbor-matching-report.md) and [latest received feedback](updates/2026-11-09-stage-04-feedback.md).\
**Start here:** Use this page for the research timeline and next steps. Use the [project README](../README.md) for setup, executable commands, and artifact formats.

## Timeline

Dates refer to the event documented: experiment execution for reports, preparation for plans, and send/receive date for correspondence. A document's later editing date belongs in its header rather than changing its filename on every edit.

| Date | Stage | Document | Status |
|---|---|---|---|
| 2026-09-08 | 01 | [Pilot implementation plan](plans/2026-09-08-stage-01-pilot-implementation.md) | First tracked Git version; includes later amendments |
| 2026-09-09 | 01 | [Live pilot report](reports/2026-09-09-stage-01-pilot-report.md) · [Validation supplement](reports/2026-09-09-stage-01-validation.md) | Complete |
| 2026-09-17 | 02 | [Follow-up diagnostics / Update 2](reports/2026-09-17-stage-02-follow-up-diagnostics.md) | Complete; addresses September 9 feedback |
| 2026-09-23 | 03 | [Need and communication implementation plan](plans/2026-09-23-stage-03-need-communication-implementation.md) | Implemented October 14 |
| 2026-10-14 | 03 | [Format and communication diagnostics / Update 3](reports/2026-10-14-stage-03-format-communication.md) | Complete: 50 repeated runs, three paired probes, 533 accepted outputs |
| 2026-10-17 | 03 | [Sent professor update](updates/2026-10-17-stage-03-email.md) | Summary of sent email shown in the user-provided screenshot |
| 2026-10-17 | 03 → next | [Professor's reply and requested next work](updates/2026-10-17-stage-03-feedback.md) | Received; Stage 04 follow-up complete |
| 2026-11-08 | 04 | [Format result and repeated communication implementation plan](plans/2026-11-08-stage-04-format-communication-implementation.md) | Complete November 9; both phases executed |
| 2026-11-08 | 04 | [Standalone format result](reports/2026-11-08-stage-04-format-effect.md) · [Follow-up report](reports/2026-11-08-stage-04-follow-up-report.md) | Historical partial report; primary replay complete, second-model phase then pending |
| 2026-11-09 | 04 | [Completed follow-up report](reports/2026-11-09-stage-04-follow-up-report.md) · [Extended format result](reports/2026-11-09-stage-04-format-effect.md) · [PDF report](../output/pdf/2026-11-09-stage-04-format-communication-report.pdf) | Complete: 320 measured outputs; 71 tests passed then |
| 2026-11-09 | 04 | [Sent update summary](updates/2026-11-09-stage-04-email.md) · [Received feedback](updates/2026-11-09-stage-04-feedback.md) | Screenshot documented November 25; defines Stage 05 and defers further calls |
| 2026-11-25 | 05 | [Existing-data implementation plan](plans/2026-11-25-stage-05-neighbor-matching-implementation.md) · [Neighbor-matching report](reports/2026-11-25-stage-05-neighbor-matching-report.md) · [PDF report](../output/pdf/2026-11-25-stage-05-neighbor-matching-report.pdf) | Complete: zero new calls; 78 tests pass |

The original historical project context is in [the professor correspondence PDF](reference/original-professor-correspondence.pdf). The current documented executable procedure is in [methods](methods.md). The PDF does not include later messages supplied separately in chat.

## Current findings and next research boundary

The [November 9 feedback](updates/2026-11-09-stage-04-feedback.md), supplied November 25, supersedes the earlier suggestion to move toward a star campaign. The completed [Stage 05 plan](plans/2026-11-25-stage-05-neighbor-matching-implementation.md) uses only existing evidence:

1. Reanalyzed the three state-level reduction tables. State 1: 14/20 versus 4/20; Fisher p = 0.003641 and three-state Bonferroni sensitivity = 0.010923. States 2 and 3 do not establish an effect by the same test.
2. Audited 250 paired observations and confirmed nine neighbor matches among the 16 changed claims. Four changed claims also match a nonneighbor, including two matching both sets.
3. Preserved actual repeated/rounded values and enumerated all 12 labeled rings. Expected matching is 7.33; nine or more occurs with fraction 0.2098 under independent per-run rings and 0.4167 under one fixed ring across runs. These conditional references do not establish causal copying.
4. Preserved the historical Stage 04 report/PDF, source data and live ledger. All 78 tests and the independent raw-artifact audit pass; no new API spend.

The [detailed report](reports/2026-11-25-stage-05-neighbor-matching-report.md) contains the full 16-pair audit, denominators, exact methods and limits.

Do not begin a star experiment or additional probes under this stage. A later study may examine roughly 30 distinct states with few probes per state to learn which contexts are responsive; that design and collection are deferred. The inverse-ordering investigation remains closed.

## Where things belong

- **`updates/`:** Short professor-facing emails, received feedback, and later meeting summaries. Mark each as draft, sent, received, or a summary; do not label a reviewed draft as a verified sent transcript.
- **`reports/`:** Detailed work and results, including what was done, why, how, findings, limitations, and project implications. One primary report per stage; clearly label supporting validation documents.
- **`plans/`:** Proposed implementation scope, acceptance criteria, and completion tracking. Keep completed plans for traceability. Historical plans retain their original scope and should not be treated as the latest instructions.
- **`methods.md`:** The currently documented executable protocol. When a new stage changes methods, date the revision and link its plan/report. Executed runs retain their own frozen source and methods snapshots.
- **`reference/`:** Original background documents, preserving their content. New dated email summaries belong in `updates/`.
- **[`runs/`](../runs/):** Raw prompts, responses, manifests, source snapshots, verification output, and spend ledgers. Link to the existing batch IDs; preserve historical contents and paths.

## Naming and document headers

Use `YYYY-MM-DD-stage-NN-short-topic.md`. Stage numbers connect plans, reports, and correspondence even when their dates differ. Existing Update 2/3 labels remain in report titles and original protocol/run IDs for continuity. Use chronological filenames; archive a document by marking its status or linking its successor rather than moving it to another hierarchy.

Give new documents a short header: **Date**, **Stage**, **Status**, **Source/related feedback**, and **Related report or batch IDs**, as applicable. If the date is uncertain, state that explicitly. The initial plan uses its first tracked Git date; this is not a claim about its original creation time.

Keep email updates concise and link their full reports. Preserve historical observations when adding later corrections; identify the correction and its date. Avoid copying full reports into multiple folders. Correspondence summaries here are summaries, not mailbox exports, and screenshot sources supplied in chat have not been invented as local attachment files.

Commands shown in documents run from the repository root. Markdown links resolve relative to the document containing them. The diagnostics runner snapshots `docs/methods.md` under the same relative path in new batch folders; old batches keep their original layout and source hashes. Reorganization does not make an old batch eligible for continuation after code changes.

## Evidence and backups

`runs/` is Git-ignored. Committing the documentation alone does not preserve the raw evidence. Keep a separate backup of raw live batches and their linked run/source folders, including manifests and verification records; record the actual backup location here when one is established. **No external backup location has been verified during this reorganization.** Keep credentials in the ignored local environment file rather than in documentation or backups of research artifacts.

## Renamed files

This map preserves old references from earlier emails and editor tabs.

| Former root filename | Current location |
|---|---|
| `cost_pilot_implementation_plan.md` | [Stage 01 implementation plan](plans/2026-09-08-stage-01-pilot-implementation.md) |
| `live_test_report.md` | [Stage 01 report](reports/2026-09-09-stage-01-pilot-report.md) |
| `live_validation.md` | [Stage 01 validation](reports/2026-09-09-stage-01-validation.md) |
| `update2.md` | [Stage 02 report](reports/2026-09-17-stage-02-follow-up-diagnostics.md) |
| `need_and_communication_implementation.md` | [Stage 03 implementation plan](plans/2026-09-23-stage-03-need-communication-implementation.md) |
| `update3.md` | [Stage 03 report](reports/2026-10-14-stage-03-format-communication.md) |
| `methods.md` | [Methods](methods.md) |
| `Lehigh University Mail - Inquiry about Undergraduate Research Assistant Positions.pdf` | [Original correspondence PDF](reference/original-professor-correspondence.pdf) |
