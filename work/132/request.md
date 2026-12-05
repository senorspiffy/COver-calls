# Work item 132
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
Pin two untested parts of scripts/mutants.py: the row id-set compare and the pyproject.toml hash.
(g2): a row `def test_g():` -> `def test_g2():` on tests/test_mod.py gives `IDS CHANGED (-1 +1)`, exit 1.
(d2): a fixture with a tracked pyproject.toml made stale by a post-checkout hook gives `STALE: pyproject.toml ...`, exit 2, no BASE.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-30-124.md (branch daily-fixes/2026-11-29) Findings and Follow-up 2: A1 rows a1 (`set(results) != set(base)` -> `len(...) != len(...)`) and a5 (`pyproject.toml` dropped from the probed names) SURVIVE tests/test_mutants.py at 8634ca6.
## Root cause and prevention guardrail (BUG only)
Root cause: 04's Coverage mapped each R-part to one case; (g) changes only the count; the fixture has no pyproject.toml on purpose (C7), so its hash never runs.
Guardrail: cases g2 and d2 in tests/test_mutants.py; 05 mutant table shows a1 and a5 KILLED.
## Recurring issue link (RI-#, if any)
RI-016 (near miss, not counted).
## Done looks like
a1 and a5 killed by named tests (g2, d2).
