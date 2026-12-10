# Work item 144
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
Small test pins left by the 2026-11-30 run (survivors and unpinned clauses).
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
133 I3: survivor l13 (`\b` dropped from the run-heading pattern in `_last_run_rows`); 133 A1: `_in` on node.lineno for multi-line nodes (x4), opener-line row (x2). 134 A1: `^` in the refuses match (two-digit count fixture) and the three-match case. 135 A1 F1 + I3 R-5: test_added_docstrings misses print(msg) and field-first f-strings; docstring guard list lacks the ls-tree failure clause.
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY).
## Recurring issue link (RI-#, if any)
RI-002 / RI-012 (near misses).
## Done looks like
Each named survivor is killed by a new test; suite green apart from the known red test.

## Run asked (person, 2026-12-08)
Person asked to run 140-145 (thread "Covered-call daily audit", 2026-12-08 02:42 UTC). Under the 2026-12-04 rule (max 3/day): 140, 141, 142 in the 2026-12-08 run (after 148); 143, 144, 145 in the 2026-12-09 run. 143 still needs the person's OK on its rule text before I2.
