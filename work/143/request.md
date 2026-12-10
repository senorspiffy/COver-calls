# Work item 143
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
Two rule-text changes (need the person's OK): widen the item-071 expected-failure exception, and make each round's run section repeat the full mutant table.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
138 I2: the item-071 exception names only I3 FAIL / A1 FAIL lines, so the pre-existing LOOP LIMIT 122 and UNTRACKED CHANGE ab4effa lines on a stacked branch make every I2 deviate from S0 (all 9 builds on 2026-11-30). 133 I1 C3: build-report/verification rounds reference earlier tables instead of repeating them, so a reader of round 2 cannot see every row.
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY).
## Recurring issue link (RI-#, if any)
-
## Done looks like
run-item.md/i2: exception covers any check_pipeline line identical at the parent commit; templates build-report.md and verification.md ask each round to repeat the full mutant table and equivalent lines. Pinned by tests. Person OK recorded in request.md before I2.

## Run asked (person, 2026-12-08)
Person asked to run 140-145 (thread "Covered-call daily audit", 2026-12-08 02:42 UTC). Under the 2026-12-04 rule (max 3/day): 140, 141, 142 in the 2026-12-08 run (after 148); 143, 144, 145 in the 2026-12-09 run. 143 still needs the person's OK on its rule text before I2.

Person OK: rule text changes approved (person, 2026-12-08, decision card "OK 143").
