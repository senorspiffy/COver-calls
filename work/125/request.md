# Work item 125
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-11-29
## What we want
The conjunct list behind templates/build-plan.md "Compound checks" (one mutant per and/or operand, comparison, if/while test, regex part) comes from a script (`scripts/conjuncts.py`, AST pass), not typed by hand.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
Item 122 (branch daily-fixes/2026-11-28): 11 untested rule parts found over 3 send-backs: 06 r1 x6/x7; logs/audit/2026-11-29-122.md A-mkstate/A-strip/A-eof; 06 r3 r1/r3/r4/r5/r8/r9.
## Root cause and prevention guardrail (BUG only)
Root cause: a hand-written conjunct list, checked by nothing.
Guardrail: script lists every conjunct of a named function; 05 pastes it; each listed conjunct maps to a mutant row or an "equivalent: <reason>" line.
## Recurring issue link (RI-#, if any)
RI-010 (near miss, not counted); RI-002 near misses (x6, A-mkstate fail open).
## Done looks like
Script output for mutant_rows_problems lists every part 122's reviewers found; a row missing for a listed conjunct is flagged.
