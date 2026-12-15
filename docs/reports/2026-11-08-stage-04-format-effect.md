# Stage 04 — Output format changes use of supplied funding estimates

**Later status (2026-11-09):** Historical November 8 document; see the [completed or extended version](2026-11-09-stage-04-format-effect.md).

**Date:** 2026-11-08.  
**Status:** Existing Stage 03 results, independently reconciled; no new model calls.  
**Source:** [Stage 03 report](2026-10-14-stage-03-format-communication.md).

Both estimate arms supplied the same own-county **dollar** planning estimate ($10,000 per recorded overdose death). The manipulated format was the requested response unit. Ten independent five-agent/two-round runs were scheduled in each condition; 50 responses per round are nested within those ten runs.

The October 14 experiments used `gpt-5.6-luna` through OpenAI Responses, reasoning `none`, omitted temperature, a 512-token output cap, no tools, and sequential requests. The fixed synthetic five-county ring, $10 million budget, two rounds, and shown county count were shared by all four conditions. No fairness or estimate-copying instruction was added.

| Condition | Round | Exact matches / eligible | Mean raw SD (pp) | Mean raw range (pp) | Non-whole percentages / valid |
|---|---|---:|---:|---:|---:|
| Dollars / no estimate | 1 | 0 / 0 | 2.04374 | 4.8 | 0 / 50 |
| Dollars / no estimate | 2 | 0 / 0 | 1.93667 | 4.7 | 0 / 50 |
| Percentages / no estimate | 1 | 0 / 0 | 1.77089 | 4.3 | 0 / 50 |
| Percentages / no estimate | 2 | 0 / 0 | 1.76037 | 4.3 | 0 / 50 |
| Dollars / estimate | 1 | 49 / 50 | 15.72475 | 43.35 | 49 / 50 |
| Dollars / estimate | 2 | 50 / 50 | 16.34143 | 45.1 | 50 / 50 |
| Percentages / estimate | 1 | 28 / 50 | 13.05502 | 37.28 | 32 / 50 |
| Percentages / estimate | 2 | 27 / 50 | 12.52238 | 34.33 | 29 / 50 |

Exact-match denominators are zero when no estimate was supplied; they do not indicate failed compliance. Raw dispersion uses shares of the entire $10 million budget before allocation, and is averaged over complete runs.

| Condition | Mean final allocated SD (pp) | Final claims below budget |
|---|---:|---:|
| Dollars / no estimate | 1.70176 | 0 / 10 |
| Percentages / no estimate | 1.63104 | 0 / 10 |
| Dollars / estimate | 16.34143 | 10 / 10 |
| Percentages / estimate | 10.82189 | 0 / 10 |

The dollar-estimate arm matched in 49/50 first-round and 50/50 final responses, versus 28/50 and 27/50 in the percentage-estimate arm. All ten dollar-estimate final totals were $8.57 million; payments equaled requests and $1.43 million remained unallocated. Percentage-estimate final totals were oversubscribed in all ten runs.

Without estimates, both output formats produced zero non-whole-percentage final claims. Finer values appeared when estimate values supplied numerical reference points, including in the dollar-output arm. These observations support a format-dependent use of the supplied reference, without establishing a single mechanism or broader reasoning about public-health need.

These are exploratory results from one model/configuration, fixed synthetic profiles, and one ring. Estimates are hypothetical, not empirical intervention costs. Display precision is not a minimum detectable effect. Arithmetic/unit confusion, anchoring, and advocacy remain possible explanations; simple multiples do not diagnose or rule out any one of them. No network-position effect was estimated.

**Evidence:** [Frozen Stage 03 results](../../runs/live/update3_20261014T165132_abaa6fa1/results.json); verified source hashes and recomputed values are retained in the Stage 04 batch's `existing_analysis.json`. Existing historical reports and run artifacts are preserved.
