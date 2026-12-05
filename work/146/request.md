# Work item 146
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-12-05
## What we want
`scripts/probe_guardrails.py` must still run the 5 probes on `tests/test_pipeline_check.py` when that file's baseline has a failure that is a known, person-accepted line (today: `test_repo_pipeline_has_no_skipped_items`, failing because parked item 122 shows `I3 FAIL: 122` / `LOOP LIMIT: 122` on main). A probe must still never HOLD on a baseline where its own target fails, and an unknown baseline failure must still be an ERROR.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
- Daily audit 2026-12-05, `python3 scripts/probe_guardrails.py --ref origin/main` (cf59d3b): `TOTAL: 10 probes, 5 hold, 0 not held, 0 anchor missing, 5 error`, exit 1. Each ERROR: `pytest not run; ... ERROR (baseline: exit 1, 1 failed, 817 passed, 0 errors, 0 skipped)` for RI-007-064-work-py, RI-009-037-clash-line, RI-010-049-rules-line, RI-011-052-merge-tree, RI-006-082-suite.
- Baseline failure: `tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items` (asserts check_pipeline exit 0 on the live repo; output names `122: I3 FAIL` and `LOOP LIMIT: 122`).
- 2026-12-04 at 65e40e1 (before #42 brought 122 onto main): 10 probes, 10 hold.
- Full suite on main cf59d3b: `1 failed, 1663 passed, 1 skipped` (only that test).
## Root cause and prevention guardrail (BUG only)
Root cause: `_baseline` (scripts/probe_guardrails.py) treats any failed/error test in the probe's test file as a dirty baseline and refuses every probe on that file. One live-repo test in the same file reads main's pipeline state, so a person-accepted known line (122 parked, 2026-12-05) blinds 5 of 10 guardrail probes with no per-probe reason.
Guardrail: the baseline check only needs the probe's own target (and the tests it compares) to be clean; a known baseline failure is named, not silent. Options for R1/I1 to weigh: (a) exclude the live-repo test(s) from the probe baseline/mutant runs by node id; (b) allow baseline failures outside the target and judge HOLD on the target plus "no new failure besides target"; (c) make `test_repo_pipeline_has_no_skipped_items` accept person-parked items (request.md `## Parked (person, <date>)`). A test must show a baseline failure in an unrelated test no longer turns a probe into ERROR, while a failing target still does.
## Recurring issue link (RI-#, if any)
New RI-017 (guardrail probe blinded by an unrelated known failure), 1 occurrence.
## Done looks like
`probe_guardrails.py --ref origin/main` on main with 122 parked prints 10 probes, 10 hold (or names each skipped baseline test); tests pin: unrelated baseline failure -> probe still runs; target failing at baseline -> ERROR; unknown extra failure under mutation handled as today.
