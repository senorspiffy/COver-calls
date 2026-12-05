# Work item 124
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-11-29
## What we want
Every mutant runner (I2, I3, A1) shows it ran against the build: worktree at the build sha, each probed file equal to the commit's copy, an unmutated `BASE:` row first that exits 0, every row collects the same ids as BASE, and a row counts as KILLED only by ids that pass in BASE. Prefer one shared `scripts/mutants.py` over hand-written per-item runners.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-29-120.md B-1/E-1 and work/120/06 r1 F-1 (3f19f62, branch daily-fixes/2026-11-28): 9 of 11 mutant rows ran 44 ids instead of 53 (stale test file in the runner's worktree), reported as kills. logs/audit/2026-11-29-122.md B-2/E-2 and work/122/05 r2: aborted runner pass marked e1-e3 KILLED by an unrelated failing repo test.
## Root cause and prevention guardrail (BUG only)
Root cause: no rule makes a runner prove its files are the build's and that kills come from tests passing in BASE; each agent writes its own runner.
Guardrail: shared runner prints a sha256 file check and BASE row; template `Mutant base:` field next to 122's `Mutant rows:`; a check flags a mismatch.
## Recurring issue link (RI-#, if any)
RI-016 (new, 2 near misses, not counted).
## Done looks like
A runner fed a stale file or a failing BASE stops with a named error; pinned by tests.
