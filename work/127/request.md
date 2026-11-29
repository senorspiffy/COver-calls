# Work item 127
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-29
## What we want
(a) Add a `[colon-inside]` id (`a:b.txt`) to `test_added_real_path_args_pass_precheck`, and fix the "(item 117) line" docstring wording in `added_report` (guards now print item 121). (b) Add a pathspec-env id with value `0` or empty, pinning 03 step 6's "any value" clause.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-29-121.md E-1, E-2: mutants I-colon-anywhere and A-truthy survive (fail-closed only).
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY). Same root cause as R-121: a rule clause with no fixture.
## Recurring issue link (RI-#, if any)
RI-012 (no occurrence).
## Done looks like
Both mutants killed by named tests.
