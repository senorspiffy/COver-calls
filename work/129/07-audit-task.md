# 07 Audit task - 129
I3 PASS (round 1) at build commit fdeaf6a. Things to look at:
1. First live use. In the next daily report, check that A1 runs `python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k` after `git fetch origin` and pastes the whole output under `## Recap branch (item 129)`. Check also that only `RECAP ABSENT:` lines go under "For the person" and that no earlier report's list is carried forward. On 2026-11-30 at 00:13 UTC the output was `expected 12 (2026-11-11..2026-11-27), present 12, absent 0` / `RECAP ABSENT: none` (06).
2. The daily probe was dropped (04 C1, at the orchestrator's request, not the person's). The regression guard is T1 plus M1/M2 in every full suite. Name the cut in the PR body. If the person wants a daily `RI-003-129-holidays` probe, open a follow-up item; it must also update the count and target list in `tests/test_probe_guardrails.py::test_shipped_probes_well_formed` (L252-L253).
3. Leading edge by design: start = the earliest recap file (03 R1 Q3 option 1). Missing recaps before the first file are never reported. If the earliest file is deleted or renamed, the window shrinks and no line says so. The trailing edge and interior gaps are reported (06 real run at 2026-12-02).
4. A malformed date inside config/holidays.json `holidays` (06 P4) ends in a pandas ValueError traceback instead of `RECAP: not checked (...)`. It fails loud, never `none`, and test_holiday_table_matches_nyse pins the table. Decide whether it is worth an EFFICIENCY item that validates each holiday date in `_check`.
5. C2 (`Z` → `+00:00` for Python 3.10) is in the code, but no test here can fail without it: 3.11+ accepts `Z` (06 X3, equivalent here). Check it if a python3.10 runner appears. It only affects `--now`, which A1 does not pass.
6. Two branches are now probed but have no fixture: `(none due)` (06 P1/P2) and the `TypeError` table leg (P3). Both give defined lines.
7. RULE_PATHS: the new a1-auditor.md job-B bullet and the two templates/daily-audit.md lines need the person's OK in PR review. Quote them in the PR body.
8. M14 (locale weekday) was not run: only C/C.utf8/POSIX are installed.
9. The repo check is red only because of 122's I3 FAIL (item 071). Re-run `test_repo_pipeline_has_no_skipped_items` after 122 passes.
A1 result: PASS (2026-11-30, logs/audit/2026-11-30-129.md)
