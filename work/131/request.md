# Work item 131
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
`read_junit` (scripts/probe_guardrails.py, shared by scripts/mutants.py) refuses a `<testcase>` with no `name` or no `classname`. BASE then prints `BASE ERROR (no junit result)`; a row prints `ERROR (no junit result)`. probe_guardrails' own probes still HOLD.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-30-124.md (branch daily-fixes/2026-11-29) Tests 5 and Follow-up 1; work/124/06 r2 R2-a. A fixture test calling `pytest.exit('stop', returncode=0)` between two passing tests gives `BASE exit 0 | 2 ids | ... | 2 passed`, `k1 SURVIVED | 0 failed of 2 ids`, `ROWS 1`, code 0. The later test never ran; the nameless testcase counts as passed id `('', '')`.
## Root cause and prevention guardrail (BUG only)
Root cause: junit read as complete without checking every element names a test.
Guardrail: `read_junit` raises JunitError on a nameless testcase; pin with the exit-0 fixture in tests/test_mutants.py; 05 re-runs probe_guardrails and shows every probe HOLDS.
## Recurring issue link (RI-#, if any)
RI-016 (near miss, not counted; before merge). Also RI-002 shape (an unknown read as passed).
## Done looks like
The exit-0 fixture gives BASE ERROR, exit 2; a mutant that drops the check is killed by a named test.
