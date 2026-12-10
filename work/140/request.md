# Work item 140
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
mutants.py misses rows that only add test ids, setup/teardown/hook aborts, a missing --scratch dir, and has no per-row memory cap.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
132 A1 F1 (logs/audit/2026-12-01-132.md): mutant a1m survives; no g3 case where a row only adds ids. 131 I3: a setup/teardown/hook abort is unseen because BASE ids are not compared with a `--collect-only -q` list. 132 A1 F2: mutants.py fails when the --scratch dir does not exist. 139 I3/I2: mutant c23 exhausted memory; the run needed `ulimit -v 3000000` by hand.
## Root cause and prevention guardrail (BUG only)
Root cause: the runner (124) checks files and BASE exit, but not that BASE collected every test pytest would collect, and it trusts its environment (scratch dir, memory).
Guardrail: g3 fixture row that only adds ids -> `IDS CHANGED (-0 +1)`; BASE ids compared with `pytest --collect-only -q` ids (`BASE ERROR` on mismatch); --scratch created if missing; per-row RLIMIT_AS (default 3 GB, flag to change) with a row over it reported `ERROR (memory)`, never KILLED. Mutants for each.
## Recurring issue link (RI-#, if any)
RI-016 (near misses, not counted).
## Done looks like
Tests for all four pass; a1m killed; a row hitting the memory cap is ERROR, not KILLED.

## Run asked (person, 2026-12-08)
Person asked to run 140-145 (thread "Covered-call daily audit", 2026-12-08 02:42 UTC). Under the 2026-12-04 rule (max 3/day): 140, 141, 142 in the 2026-12-08 run (after 148); 143, 144, 145 in the 2026-12-09 run. 143 still needs the person's OK on its rule text before I2.
