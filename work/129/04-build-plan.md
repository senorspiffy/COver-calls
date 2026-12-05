# 04 Build plan - 129
Fit verdict: FIT WITH CHANGES

Fit check. This item adds a read-only audit helper, its tests, one A1 job-B bullet and one daily-audit template section. It does not touch ccbot/, config/, the strategy, the screen, orders or the broker, so the ~$3k account and the 001 rules are not affected. config/holidays.json and `ccbot.expiries.business_days` / `load_holidays` are only read. No 001 rule the person follows (slack, tolerance, cap) changes, so no 001 text update or request is needed. I read the working tree on daily-fixes/2026-11-29 on 2026-11-29: `scripts/recap_check.py` and `tests/test_recap_check.py` do not exist. No "recap" text exists in .claude/, templates/, scripts/ or tests/ (03 row 14). `ccbot/expiries.py` L17-L27 has `business_days(start, end, holidays=None)` (bare Mon-Fri when `holidays` is None) and the cached `load_holidays()`. config/holidays.json has `covers` ["2026-01-01", "2028-12-31"], 29 `holidays` and 5 `early_closes` (2026-11-27 among them). The only existing scripts that import ccbot are scripts/make_synthetic.py (bare import). The orchestrator says no other open item edits a1-auditor.md or templates/daily-audit.md (130 edits run-item.md; 124/125/128 edit tests/test_pipeline_check.py), so there is no file overlap. Edits are still placed by text, never by line number.

RULE_PATHS: `.claude/agents/a1-auditor.md` and `templates/daily-audit.md` are rule files. The person approves the new text in PR review, and the PR body quotes the new bullet and section.

Changes to 03 (why the verdict is FIT WITH CHANGES and not FIT):
- C1. Map step 6 (probe entry) is DROPPED. The orchestrator asked for proportionate scope (script + a1 sentence + tests). 03 also missed a cost: `tests/test_probe_guardrails.py::test_shipped_probes_well_formed` pins `len(pg.PROBES) == 10` and the exact 10-target list (L252-L279). Every entry also needs a `recorded` value that fullmatches `RECORDED` and exactly one of `module` / `no_module_reason` (L255-L266). So the entry would change a second pinned test file, plus the daily A1 probe run. The rule is still not prose-only (RI-010). T1 and the M1/M2 mutants fail in the full suite that I2 and I3 run on every item, the template section asks for the pasted output, and T12 pins the agent text. If the person wants the daily probe, a follow-up item adds `RI-003-129-holidays` and updates the count and target list in `test_shipped_probes_well_formed`.
- C2. `--now` parsing. Python 3.10 `datetime.fromisoformat` accepts only what `isoformat()` emits, so `...Z` raises there (Extra research 1). pyproject says `>=3.10`, and 03 writes fixture times as `2026-11-29T12:00Z`. Rule: `--now` accepts a trailing `Z` by replacing it with `+00:00` before parsing. CLI tests use the `+00:00` form, plus one `Z` leg. Pure-function tests build aware datetimes directly.
- C3. Listing command. The script runs `git -C <repo> ls-tree -r -z --name-only --full-tree <ref> journal/recaps`, not 03's `git ls-tree --name-only <ref> journal/recaps/`. With `-z`, names come out verbatim and NUL-terminated, never quoted by `core.quotePath`. `--full-tree` makes the path independent of the cwd. `-r` lists the folder's contents (Extra research 2). Only `journal/recaps/<basename>` names with no further `/` are parsed. Deeper names count as OTHER. A `--ref` that starts with `-` is a usage error (exit 2), so it cannot be read as an option. A new `--repo <root>` (default: the repo root of the script, `Path(__file__).resolve().parents[1]`) lets T8-T10 use a temp repo.
- C4. Count invariant (RI-006). 03 leaves "present <n>" undefined for a file on a not-yet-due day or a future date. Definitions: candidates = trading days in [start, ET(now)]; due set = candidates with `now >= due(D)`; expected = |due set|; present = |due set ∩ files|; absent = due set − files, so expected == present + absent always (asserted in T1-T5). not_yet_due = candidates with `now < due(D)`. Each line ends `, file present` or `, no file yet`. extra = file dates that are not trading days, or that are after ET(now). Start = min(file dates). If start > ET(now), the run prints `RECAP: not checked (no recap dated on or before <ET date>)`, exit 1. With an expected of 0, the summary says `(none due)` instead of a range.
- C5. Missing-input tests 03 listed but did not plan: config/holidays.json unreadable (T16), git not on PATH (T8 leg), and invalid names such as `2026-02-30.md`, `README.md`, `x2026-11-26.md` and `journal/recaps/sub/2026-11-26.md` (T7). A feasibility pin is added for the trading-day counts (T14) and for the weekday-to-run mapping (T15).
- C6. The script puts the repo root on `sys.path` before `from ccbot import expiries`. So `python3 scripts/recap_check.py` works whether or not the package is installed, and it uses the checkout's own ccbot.

## Extra research (with sources)
1. Python `datetime.fromisoformat`: "Changed in version 3.11: Previously, this method only supported formats that could be emitted by date.isoformat() or datetime.isoformat()." (https://docs.python.org/3/library/datetime.html). `isoformat()` never emits `Z`, so `2026-11-29T12:00Z` fails on 3.10, which pyproject still supports (RI-008) → C2. The same page says aware datetimes with different tzinfo compare "as comparands were first converted to UTC", and naive vs aware ordering "raises TypeError". So `now >= due(D)` with `now` in UTC and `due` in America/New_York is a correct instant comparison, and a naive `--now` must be refused (T13), not compared.
2. git ls-tree: "-z: \0 line termination on output and do not quote filenames"; "Without the -z option, pathnames with "unusual" characters are quoted as explained for the configuration variable core.quotePath"; paths are "taken as relative to the current working directory ... the current working directory can be ignored by passing --full-tree"; the doc's folder-contents example is `git ls-tree -r HEAD dir` (https://git-scm.com/docs/git-ls-tree) → C3.
3. DST edge (no new source; 03 rows 38, 52). US clocks change at 02:00 local, so 05:30 local is never in a gap or fold, and `datetime.combine(..., tzinfo=ZoneInfo(...))` needs no `fold` handling. T5 pins the EDT case, and T3/T11 pin the EST cases.

## Files to create/change
1. New `scripts/recap_check.py` (read-only; it writes no file). Module docstring: item 129, RI-003, usage `python3 scripts/recap_check.py --ref <ref> [--now <ISO with offset>] [--repo <root>]`, exit codes 0 checked / 1 not checked / 2 usage.
   - `REPO = Path(__file__).resolve().parents[1]`; `sys.path.insert(0, str(REPO))` when not present; `from ccbot import expiries`.
   - `NY = "America/New_York"`, `WEEKDAYS = ("Mon","Tue","Wed","Thu","Fri","Sat","Sun")`, `NAME = re.compile(r"(\d{4}-\d{2}-\d{2})\.md")`, `PREFIX = "journal/recaps/"`.
   - `class NotChecked(Exception)`: its message is the `<reason>`.
   - `parse_listing(names) -> (set[date], list[str])`: a name goes to dates only if it starts with PREFIX, the rest has no `/`, `NAME.fullmatch(rest)` matches and `date.fromisoformat` succeeds. Everything else goes to other.
   - `due(d, tz) -> datetime`: `datetime.combine(d + timedelta(days=1), time(5, 30), tzinfo=tz)`.
   - `recap_status(files, now, table, tz) -> dict` with keys `start, candidates, expected, present, absent, not_yet_due, extra`. `now` must be aware (else `ValueError`). It raises `NotChecked` for no files, start > ET(now), start < covers[0], or ET(now) > covers[1], with the 03 Missing-inputs texts. Candidates come from the one call `expiries.business_days(start, et_now, table["holidays"])`. `early_closes` is never read.
   - `fmt_utc(dt)` → `YYYY-MM-DD HH:MM UTC`; `wd(d)` → `WEEKDAYS[d.weekday()]` (never `strftime`).
   - `_git(repo, *args)`: `subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, encoding="utf-8", errors="replace")`. `FileNotFoundError` / `OSError` → `NotChecked("git <cmd> failed: <error class>")`. A non-zero exit → `NotChecked("git <cmd> failed: <first stderr line or exit n>")`.
   - `main(argv=None) -> int`: argparse with `--ref` (required, must not start with `-`), `--now`, `--repo`. Argparse errors exit 2. A naive or unparsable `--now` prints `--now needs a UTC offset` to stderr and exits 2. Steps: zoneinfo load (`ZoneInfoNotFoundError` → not checked), `expiries.load_holidays()` (`OSError`/`ValueError`/`KeyError` → `config/holidays.json unreadable (<class>)`), `rev-parse --short <ref>`, the C3 ls-tree, then `recap_status`. Output lines are in the 03 step-2 order: summary, then the ABSENT lines or `RECAP ABSENT: none`, then NOT YET DUE (C4 suffix), EXTRA, and OTHER. On any `NotChecked` it prints only `RECAP: not checked (<reason>)` and returns 1.
2. New `tests/test_recap_check.py`. It loads the script with `importlib.util.spec_from_file_location("recap_check", REPO / "scripts" / "recap_check.py")` (REPO from conftest, so it also works in a worktree). `NO_GIT = pytest.mark.skipif(shutil.which("git") is None, reason="git not on PATH")`, the same as the other test files. Tests T1-T16 are listed below. Git fixtures `git init` a tmp repo with `-c user.name=t -c user.email=t@t` and commit files under journal/recaps/.
3. `.claude/agents/a1-auditor.md`, job B. Find the bullet that starts with `   - Run \`python3 scripts/check_pipeline.py\` after \`git fetch origin\`.` and insert this new bullet right after it, before the bullet `   - Open pull requests (item 034, RI-009)`. The text is exact, and T12 pins it as `A1_RECAP`:
   `   - Recap branch (item 129, RI-003): after \`git fetch origin\`, run \`python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k\` and paste its whole output under "Recap branch" (templates/daily-audit.md). A recap is due only for an NYSE trading day (Mon-Fri, not in config/holidays.json \`holidays\`; an \`early_closes\` day is a trading day), at 05:30 America/New_York the next day (journal/RECAP_INSTRUCTIONS.md on that branch: runs Tue-Sat, covers the previous trading day). Recompute every day with the script; never carry forward the previous report's list or type a date's weekday. Only \`RECAP ABSENT:\` lines go under "For the person"; \`RECAP NOT YET DUE:\`, \`RECAP EXTRA:\` and \`RECAP OTHER:\` are information. \`RECAP: not checked (...)\` is reported as not checked, never as none. If a recap says an absent day was a market closure, keep the day listed, quote the line, and open an item to add the date to config/holidays.json.`
   (The backslashes above only escape the backticks inside this inline span. The file gets plain backticks.)
4. `templates/daily-audit.md`: right after the line that starts `## Log integrity`, insert two lines, pinned by T12:
   `## Recap branch (item 129)`
   `<!-- Paste the whole output of python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k. "RECAP: not checked (...)" is never written as none; only RECAP ABSENT lines go under "For the person". -->`

Not changed: scripts/probe_guardrails.py, tests/test_probe_guardrails.py (C1), ccbot/, config/. Do not plan or make edits for other items. If another item has changed the anchor bullets by build time, I2 inserts at the same place as found and names the difference in 05.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

S1 (gate, 03 step 1, before any edit). After `git fetch origin`, I2 pastes `git rev-parse --short origin/claude/project-thread-f64g3k` and `git ls-tree -r --name-only --full-tree origin/claude/project-thread-f64g3k journal/recaps`, each with its exit code. Prediction: 12 names, `journal/recaps/2026-11-11.md` .. `2026-11-27.md` (11-11..13, 16..20, 23..25, 27), with no 2026-11-26.md. Files dated after 2026-11-27 may have arrived since; name them, they do not break the gate. If the 11-11..11-27 set or the path form differs, I2 stops and writes back to I1.

Tests in tests/test_recap_check.py. "files" is the set of file dates. "Twelve" means the 12 dates in S1.
- T1 `test_twelve_recaps_none_absent`: files = twelve, now 2026-11-29T12:00+00:00 → expected 12, present 12, absent [], not_yet_due [], extra []. The output has `RECAP ABSENT: none` and no `NOT YET DUE` line, and "2026-11-21" and "2026-11-26" appear in no output line.
- T2 `test_early_close_day_is_due`: files = twelve − {11-27}, now 2026-11-28T23:00+00:00 → absent [2026-11-27]. Line `RECAP ABSENT: 2026-11-27 (Fri), due 2026-11-28 10:30 UTC`. Expected 12 = present 11 + absent 1.
- T3 `test_due_boundary` (parametrized): with the same files as T2, `10:29:59+00:00` → absent [], not_yet_due [11-27], line ending `, no file yet`. `10:30:00+00:00` → absent [11-27].
- T4 `test_real_addendum_2026_11_25`: files = the 9 trading days 11-11..11-23, now 2026-11-25T01:40+00:00 → expected 9, absent [], not_yet_due [2026-11-24] (due 2026-11-25 10:30 UTC). Second leg: add an 11-24 file → present 9, and the 11-24 NOT YET DUE line ends `, file present`.
- T5 `test_dst_due_0930_utc`: files {2027-03-12}, now 2027-03-16T09:45+00:00 → absent [2027-03-15], line `RECAP ABSENT: 2027-03-15 (Mon), due 2027-03-16 09:30 UTC`.
- T6 `test_holiday_file_is_extra`: T1 plus 2026-11-26 → `RECAP EXTRA: 2026-11-26 (Thu)`, present still 12, absent none. A file dated 2026-12-02 with T1's now → EXTRA (future).
- T7 `test_parse_listing_names`: `README.md`, `journal/recaps/2026-02-30.md`, `journal/recaps/x2026-11-26.md`, `journal/recaps/2026-11-26.md.bak`, `journal/recaps/sub/2026-11-26.md` and `other/2026-11-26.md` → all other, no date. Through main: `RECAP OTHER: 6 file(s)`. Twelve − {11-27} plus those names → 11-27 still ABSENT (names only, no file text read).
- T8 `test_git_failure_not_checked` (NO_GIT; legs `missing-ref`, `no-git-on-path` via monkeypatched subprocess.run raising FileNotFoundError): only one line, `RECAP: not checked (git ... failed: ...)`, exit 1, no `RECAP ABSENT`.
- T9 `test_single_branch_ref_not_checked` (NO_GIT): a tmp clone with `--single-branch` of a repo that has a second branch; `--ref origin/<second>` → not checked, exit 1.
- T10 `test_no_dated_file_not_checked` (NO_GIT): the ref has `journal/recaps/README.md` only, and a second leg has no journal/ at all → `RECAP: not checked (no journal/recaps/<date>.md on <ref>)`, exit 1.
- T11 `test_covers_edges_and_tz` (parametrized): start 2025-12-31 → not checked. now 2029-01-01T04:59+00:00 with files {2028-12-28} → checked (exit 0). now 2029-01-01T05:00+00:00 → not checked naming 2029. A monkeypatched `ZoneInfo` raising `ZoneInfoNotFoundError` → `RECAP: not checked (no tz data for America/New_York)`, with no offset fallback. Also start > ET(now) → not checked (C4).
- T12 `test_recap_rule_texts`: `A1_RECAP` occurs exactly once in a1-auditor.md, and both template lines occur exactly once in templates/daily-audit.md, after the `## Log integrity` line.
- T13 `test_usage_errors` (parametrized): naive `--now 2026-11-29T12:00:00` → exit 2, stderr `--now needs a UTC offset`. `--ref -x` → exit 2. No `--ref` → exit 2. A `Z` leg, `--now 2026-11-29T12:00:00Z` with a monkeypatched listing, → exit 0, the same as `+00:00` (C2).
- T14 `test_trading_day_counts_match_nyse_pdf`: `business_days` over each year with `load_holidays()["holidays"]` gives 251 / 251 / 251, 753 in total. Nov/Dec 2026 = 20/22, 2027 = 21/22, 2028 = 21/20. 2026-11-11..11-27 = 12 (03 Self-check 1-3).
- T15 `test_due_is_next_day_0530_new_york`: for each of 2026-11-16..20 (Mon-Fri), `due(D)` is D+1 (Tue-Sat) at 05:30 America/New_York and 10:30 UTC.
- T16 `test_holidays_unreadable_not_checked`: monkeypatched `expiries.load_holidays` raising `OSError`, and a second leg raising `json.JSONDecodeError` → `RECAP: not checked (config/holidays.json unreadable (<class>))`, exit 1.

Runs (I2, re-run by I3):
- `python3 -m pytest -q -p no:cacheprovider -rs tests/test_recap_check.py`: all pass, 0 skipped (git is present).
- Full suite before and after: the collected delta equals the new ids, the summary line is pasted, and named item-071 exceptions only.
- `python3.11 -m py_compile scripts/recap_check.py tests/test_recap_check.py` where available (RI-008).
- Real run: `python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k --now 2026-11-29T23:59:00+00:00` → `expected 12 (2026-11-11..2026-11-27), present 12, absent 0`, `RECAP ABSENT: none`, exit 0. Any file dated after 2026-11-29 appears as EXTRA (information). Also run it once without `--now` and paste the output as is.
- Mutants: run in a scratch worktree, each command with `PYTHONDONTWRITEBYTECODE=1` and a fresh `PYTHONPYCACHEPREFIX`, with the env-check line pasted (RI-015). A BASE row exits 0 with the same collected ids as every row, the files equal the build commit, and kills count only for ids that pass in BASE (RI-016). Copy the runner's `ROWS <n>` onto `Mutant rows:` (item 122).

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Map 1: measure listing + sha before any edit; stop on mismatch | S1 (command changed to `-r --full-tree`, C3) |
| Map 2: `parse_listing` fullmatch + fromisoformat, rest = other | Files 1; T7; M10, M11 |
| Map 2: `due(D)` = 05:30 America/New_York on D+1, zoneinfo | Files 1; T3, T5, T15; M4 |
| Map 2: `recap_status` start = min, candidates [start, ET(now)], expected `now >= due` | Files 1, C4; T1-T4; M5, M7, M8, M9 |
| Map 2: trading day = `business_days(..., holidays)`, early_closes never subtracted | Files 1; T1, T2, T14; M1, M2, M3 |
| Map 2: covers refusal, never Mon-Fri fallback | Files 1; T11; M12, M13 |
| Map 2: own `git rev-parse` / `ls-tree`; any failure → only `not checked`, exit 1 | Files 1, C3; T8-T10; M6 |
| Map 2: output lines (summary, ABSENT/none, NOT YET DUE, EXTRA, OTHER) and exit 0/1/2 | Files 1, C4; T1-T7, T13 |
| Map 2/names: weekday from tuple, never strftime | Files 1; T2, T5 line asserts; M14 |
| Map 2/names: due printed `YYYY-MM-DD HH:MM UTC` | T2, T5 |
| Map 2/names: `--now` aware ISO, default now(UTC) | Files 1, C2; T13; real run without `--now` |
| Map 3: tests T1-T13 | T1-T13 as listed (T7, T8, T10, T11 extended); T14-T16 added (C5) |
| Map 4: a1-auditor.md job B bullet | Files 3 (text exact, adds `RECAP OTHER:` as information); T12 |
| Map 5: daily-audit.md `## Recap branch` section after Log integrity | Files 4; T12; test_pipeline_check.py INBOX tests stay green (the full suite) |
| Map 6: probe_guardrails `RI-003-129-holidays` | DROPPED: proportionate scope (orchestrator); it would also change the pinned `test_shipped_probes_well_formed` (count 10 + target list, 03 missed). T1 + M1/M2 run in every I2/I3 full suite; follow-up item if the person wants a daily probe (C1) |
| Map 7: mutants M1-M7, BASE row, env line | Tests and checks, Mutants; M1-M14 below |
| Missing: holidays.json unreadable | T16 |
| Missing: covers range | T11 |
| Missing: ref / git missing / non-zero exit | T8, T9 |
| Missing: 0 dated files | T10 |
| Missing: invalid file name | T7 |
| Missing: file on non-trading day | T6 |
| Missing: tz database | T11 tz leg |
| Missing: naive `--now` | T13 |
| Missing: unscheduled closure not in table | T7 (stays ABSENT); a1 bullet last sentence (T12) |
| Self-check 1-3 (12; 251 ×3; monthly) | T1, T14 |
| Self-check 4-7 (UTC due, boundary, addendum, DST) | T15, T3, T4, T5 |
| Self-check 8 (scan_calendar 2028-09-03) | information only; scan_calendar unchanged, recap_check uses a backward window and its own covers check (T11) |
| Self-check 9-10 (covers edges) | T11 |
| Self-check 11 (M1-M3 kills) | M1-M3 |
| Self-check 12 (weekdays) | T2, T5, T6 line asserts |
| Self-check 13-14 (Asian time quotes, totals) | information only (check_handoff PASS) |
| Rule text vs fixtures clauses (03 L155-L163) | T1-T13 as mapped there; T12 pins the process clauses |

## Guardrail tests
- Feasibility: trading-day rule 753 of 1,096 days in covers (251/251/251, = NYSE Trading_Days.pdf), and 12 of 17 days for 2026-11-11..11-27 → T14 and T1. Due mapping 5 of 5 weekdays → a Tue-Sat run at 05:30 America/New_York → T15. Start rule: 1 candidate when ≥ 1 dated file, predicted 12 files (S1, measured before the build); 0 files → T10.
- Missing inputs: holidays.json → T16; covers → T11; git ref / git binary → T8, T9; no dated file → T10; bad names → T7; non-trading-day file → T6; tz data → T11; naive `--now` → T13; unscheduled closure → T7 + T12.
- Compound checks: the absent condition in `recap_status` (trading day ∧ start ≤ D ∧ D ≤ ET(now) ∧ now ≥ due(D) ∧ D not in files) gets one mutant per conjunct:
  - trading day: M1 (holidays=None → Mon-Fri; T1 fails, 11-26 absent) and M2 (calendar days; T1 fails, 5 extra absent);
  - start ≤ D: M7 (candidates from covers[0]; T1 fails, absent before 11-11);
  - D ≤ ET(now): M8 (candidates to covers[1]; T1 fails on its no-NOT-YET-DUE assert);
  - now ≥ due: M5 (`>`; T3 at 10:30:00 fails) and M9 (due check dropped, all candidates due; T3 at 10:29:59 and T4 fail);
  - D not in files: M15 (absent = due set; T1 fails).
  - Covers: M12 (`start < lo` dropped; T11 start leg fails) and M13 (`et_now > hi` dropped; T11 05:00 leg fails).
  - parse_listing: M10 (`.search` for `.fullmatch`; T7 `x2026-11-26.md` and `.bak` fail) and M11 (prefix/no-slash check dropped; T7 `sub/` and `other/` legs fail).
  - early_closes: M3 (early_closes added to closed days; T2 fails).
  - Zone: M4 (fixed `timezone(timedelta(hours=-5))`; T5 fails).
  - Failure path: M6 (a NotChecked from git prints `RECAP ABSENT: none`, exit 0; T8 fails).
  - Weekday: M14 (`strftime("%a")` under a non-English locale; T2 fails). It is marked "not run" with the reason if no such locale is installed (`locale -a`).
- Info rows: the S1 listing and the real-run output are recorded in 05. A measured result that contradicts 03's fixed text (12 dates, no 11-26 file, 10:30 UTC) is a Deviation and goes back to R3.
- Guard flags: none (no tuple of override flags is added).
- Mutant ids: M1, M2, M3, M4, M5, M6, M7, M8, M9, M10, M11, M12, M13, M14, M15.

## Expected result
- `python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k --now 2026-11-29T23:59:00+00:00` prints `RECAP: origin/claude/project-thread-f64g3k @<sha>: expected 12 (2026-11-11..2026-11-27), present 12, absent 0` and `RECAP ABSENT: none`, exit 0. 2026-11-21 and 2026-11-26 are never listed as absent.
- A missing early-close recap is listed (`RECAP ABSENT: 2026-11-27 (Fri), due 2026-11-28 10:30 UTC`). A recap not yet due is listed only as NOT YET DUE. Any read failure gives only `RECAP: not checked (...)`, exit 1.
- tests/test_recap_check.py passes with 0 skips. The full suite gains only the new ids and passes, apart from the named item-071 exceptions. Each mutant except M14 is KILLED by its named test, and M14 is KILLED or "not run" with its reason.
- a1-auditor.md job B has the recap bullet once. daily-audit.md has the `## Recap branch (item 129)` section once. The PR body quotes both for the person.
- 4 files: 2 new (scripts/recap_check.py, tests/test_recap_check.py) and 2 edited (.claude/agents/a1-auditor.md, templates/daily-audit.md).

Recurring issues checked (item 013):
- RI-001 (ESCALATED): every window/filter rule has a dated, non-zero count pinned by a test: 753/251 ×3 (T14), 12 of 17 (T1, T14), 5 of 5 weekdays (T15), 12 files (S1 measured before the build). The empty cases have named `not checked` results (T10, T11).
- RI-014 (OPEN): `ls-tree` reads the tip tree only, so a shallow clone gives the same result. A single-branch clone → not checked (T9).
- RI-016 (OPEN): the mutant BASE row exits 0 with equal collected ids, the files equal the build commit, and kills count only for ids that pass in BASE.
- GUARDED entries also checked:
  - RI-002: no missing input becomes a value. Every absent input has a not-checked test (T8-T11, T16), and the Z/naive `--now` cases are handled (C2).
  - RI-003: holidays come from config/holidays.json (M1/M2 killed by T1). The probe is dropped with its reason (C1).
  - RI-004/005: the T2-T5 lines were re-derived from `now >= due`, and T4 adds the file-present leg.
  - RI-006: expected == present + absent is asserted. Mutant count only from ROWS.
  - RI-007: Scope FULL, all of I1-I3 run.
  - RI-008: C2 (3.10 fromisoformat) and py_compile on 3.11.
  - RI-009: edits are found by text, and foreign paths are named in 05.
  - RI-010: the script, tests, template section and text pin all exist, not only agent text.
  - RI-012: fullmatch on the basename plus fromisoformat, with the substring negatives in T7 (M10).
  - RI-015: the env line is pasted for every mutant run.
- Not applicable: RI-011 (no branch diff), RI-013 (no realtest change).

Log fields: FIT WITH CHANGES | 4 files planned
