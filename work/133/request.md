# Work item 133
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
Three pins in scripts/conjuncts.py and its tests (from 125):
(a) rule c7: a multi-line `if (\n    a\n):` test cut by `--lines` (window on the test node, not the statement line), and one bare NamedExpr, Constant and BinOp test (`while (y := a.next):`, `while True:`, `if a + 1:` each give one `test@...:negate` key).
(b) `--check` reads only the latest round's `Mutant rows:` table in 05, or the template says old tables are renamed when atoms renumber.
(c) pin the `|key|` (no space) row form, or the docstring says a row needs `| ` at column 0.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-30-125.md (branch daily-fixes/2026-11-29) Round 3 Follow-ups 1, 2, 4: 06 r3 i3x1, i3x7, i3x8, i3x9 and A1 a1r3-i3x7-namedexpr SURVIVED (fail-open in narrow shapes; build correct today, A1 r3 probe p2). 125 Deviation 13: old `.22:drop` was `@`, new `.22:drop` is `test`. a1-pipe-space SURVIVED (fail-closed).
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY). Shapes handled right but unpinned.
## Recurring issue link (RI-#, if any)
RI-010, RI-002 (no occurrence).
## Done looks like
i3x1, i3x7, i3x8, i3x9 and a1-pipe-space killed by named tests; a stale row from an older table no longer covers a new key.
