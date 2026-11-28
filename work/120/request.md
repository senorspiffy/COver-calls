# Work item 120
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-11-28
## What we want
Each git diff guard flag in 117's `_ADDED_FLAGS` (`--no-color`, `--no-ext-diff`, `--no-textconv`, ...) has a fixture and a mutant, using the repo config that flag guards against.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-28-117.md F-1 (PR #41): only `--no-renames` is pinned; removing `--no-color` or `--no-ext-diff` leaves all 37 117 tests passing, and with `color.ui=always` or an external diff driver that prints nothing `--added` reports k = 0 (exit 0) where the true count is 1 (unsafe side: code removed).
## Root cause and prevention guardrail (BUG only)
Root cause: the plan treated the flag tuple as one rule and gave it one mutant.
Guardrail: one fixture + mutant per flag; template/I1 line "a tuple of guard flags gets one mutant per entry".
## Recurring issue link (RI-#, if any)
RI-002 (near miss, found before merge, not counted).
## Done looks like
Dropping any one flag fails a named test.
