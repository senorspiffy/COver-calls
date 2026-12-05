# Work item 135
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
(a) In `test_added_docstrings` (127 C1), also assert that every `print` in `added_report` whose text starts with `ADDED:` and contains `not computed` ends in `(item 117)` or `(item 121)`.
(b) Add `0` and empty-string ids for the 117 diff-env loop (`GIT_EXTERNAL_DIFF`, `GIT_DIFF_OPTS`; today's fixture sets only `x`), matching 127's `any_value` test.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-30-127.md (branch daily-fixes/2026-11-29) F-1, F-2 and Follow-ups: mutants MNEW-untagged, MNEW-items, D-nonempty (`os.environ.get(var)`) and D-notx survive. Fail-closed only: with `--added`'s flags an empty or `0` value gives the same diff on git 2.43.0 (Tests 3).
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY). Root cause as 127/R-121: a rule clause pinned only on its positive edge.
## Recurring issue link (RI-#, if any)
RI-012 (no occurrence).
## Done looks like
MNEW-untagged, MNEW-items, D-nonempty and D-notx killed by named tests.
