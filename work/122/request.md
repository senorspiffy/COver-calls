# Work item 122
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-11-28
## What we want
Mutant-table row counts in 04/05/06 come from the runner's pasted `ROWS n` line, never typed, and I3/A1 compare it with the table by script.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-28-115.md F-2 (PR #41): "24 rows" for 114's mutant table in 114/04, 114/05 ("21 of 24"), 114/06 and 115/04; the real count is 23. 114's A1 missed it; 115's I2 caught it; no row was dropped.
## Root cause and prevention guardrail (BUG only)
Root cause: a hand-typed count copied from step to step (same cause as RI-006).
Guardrail: runner prints `ROWS n`; a check (script or test) compares it with the table rows in 05/06.
## Recurring issue link (RI-#, if any)
RI-006 (occurrence 2).
## Done looks like
A 05/06 whose stated row count differs from its table is flagged by a check.
## Parked (person, 2026-12-05)
Person chose "Merge all, park 122" on the decision card (2026-12-05 02:46 UTC). Not run again; no round 4. Its partial build is on main via PR #42. `I3 FAIL: 122` and `LOOP LIMIT: 122` are known lines: not errors, not to be asked about again. Reopen only if the person asks.
