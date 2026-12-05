# Work item 137
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
Two test fixes around check_pipeline.py:
(a) a 130-specific `--log` per-agent test: work/999 with 3 I2 lines, 2 I3 lines, no Loop limit line; `--log I3 999` must be written (I3 round 3).
(b) the tests that spawn check_pipeline pass PYTHONDONTWRITEBYTECODE=1 in the child env, so a full suite leaves no .pyc in the worktree.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
(a) logs/audit/2026-11-30-130.md (branch daily-fixes/2026-11-29) Follow-up 1: mutant `x-log-count-all-agents` survives the 39-test loop subset; killed only by three older tests (work/130/06 table 2).
(b) logs/audit/2026-11-30-126.md Round 3 Tests 5 and Follow-up 2: with `-B` on the parent, the suite still left `scripts/__pycache__/check_pipeline.cpython-313.pyc` in `wt`; child processes do not inherit `-B`.
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY).
## Recurring issue link (RI-#, if any)
RI-015 (b, near miss, not counted); RI-007 (a, no occurrence).
## Done looks like
x-log-count-all-agents killed inside 130's own test set; `git status --short --ignored scripts/` shows no new .pyc after a full suite.
