# 05 Build report - 149
Scratch dir: /tmp/scratchpad/i2-149-r1-dbigry6k
Scratch dir: /tmp/scratchpad/i2-149-r2-a85qm4n9
Scratch dir: /tmp/scratchpad/i2-149-r2-f679wyhk

Build status: code and tests built as 04 Files 1-4 say. Commits this round: afbdc41 (code, tests, this file's build part); 2d07b5b (tests only: the cases that kill the first fetcher run's non-equivalent survivors, Deviations 2); then this file and the I2 log line. The code files are unchanged since afbdc41 (`git diff --stat afbdc41 2d07b5b` lists only tests/test_fetch_real_data.py, tests/test_realtest.py and this file).

## Changes made (file: what changed)
- scripts/fetch_real_data.py:
  - Module docstring: FRED source, puts file, rates file, the 0-row puts rule, the `--verify-puts` SPEC forms and pass rule, "run from the repo root" (03 step 5).
  - Constants `PUT_VALUE = "Put"` (with the source comment), `DTB3_URL`, `DTB3_HEADER`, `UNEXPECTED = "unexpected response: "`, `VERIFY_KEYS`.
  - `_norm_sql(q)`: strip, remove one trailing ";", strip.
  - `sql(db, q, tries=4, strict=False)`: with `strict=True` the status must be `Success`, `_norm_sql(str(sql_query)) == _norm_sql(q)`, and rows a list of dicts, else `RuntimeError("unexpected response: status <s>" | "echo <first 80 chars>" | "rows not a list of objects")`. The retry loop and the old L58 status check are byte-identical and still run after the strict block.
  - `paged(db, q_base, order, strict=False)` passes `strict` to `sql`.
  - `fetch_ticker`: the calls `return` became `if not (opath.exists() and not force):` around the unchanged calls block (query literal text unchanged, pinned by v5), then `fetch_puts(tk, s, start, force)`.
  - New `_calls_rows`, `fetch_puts` (own exists-check; strict pages + strict `SELECT COUNT(*) AS n` per 20-day chunk; `puts: <first> chunk has <got> rows, COUNT <n>`; progress line `<T>: puts <first> (+n, total m)`; writes only when rows; 0 rows: calls rows > 0 raise `puts: 0 rows while calls file has <n> rows (check PUT_VALUE)`, else print `<T>: puts: 0 rows (calls 0)`; no 0-row file either way).
  - New `parse_dtb3` (exact header, 2 fields, ISO date strictly increasing, "" / "." skipped and counted, other values must parse as finite floats, 0 rows an error, all as `ValueError("dtb3: ...")`), `fetch_rates` (own exists-check, `write()` via `.part` + rename, prints `rates: DTB3 <first>..<last>, <n> rows, <m> blank skipped`).
  - New `_calls_dates`, `_verify_dates`, `verify_pair`, `verify_puts` (03 step 2 query, rules (i)-(v) in order, line formats, reasons, exit codes).
  - `main()`: `--verify-puts SPEC` (`action="append"`) handled right after `parse_args`, before `start`, `OUT.mkdir`, SCHEMAS, BXM, tickers and rates; rates job after the ticker loop, any exception prints `DTB3: FAILED <e>` and adds `DTB3` to `failed`; SOURCES.json gains `"dtb3": DTB3_URL`.
- ccbot/realtest.py:
  - Docstring input lines: options file has call_put and only "Call" rows are used; new puts line (read only by load_puts / --put-feasibility, never by run()).
  - REALTEST_MISSING rows `options_call_put`, `puts`, `puts_empty`, `puts_call_put` (03 steps 6-7 texts); comment names load_puts; `PUT_VALUE = "Put"`.
  - `load_ticker` options block (only when the frame is not empty): `ValueError("options: no call_put column")` when the column is missing; keep `oc["call_put"] == "Call"`; warning `options: <n> non-call rows dropped` when n > 0. Nothing else in the function changed.
  - New `@dataclass PutData(chain, quotes, rows_dropped, positive_delta_dropped, warnings)` (no numeric defaults), `load_puts(root, tk)` (reads `root / "puts" / f"{tk}.csv.gz"`), `put_feasibility(td, pd_, cfg, start)` (keys in 04 order with C2's `put_in_tolerance`, partition `assert`, `first`/`last` = `n/a` when no attempt day).
  - `main()`: `--put-feasibility` (store_true), branching after `tks` and before the SPY append (C1); header line, one line per ticker, `<T> n/a: <message>` on (FileNotFoundError, ValueError, KeyError), returns before `run()`.
- tests/test_fetch_real_data.py (new, 41 tests once parametrised): autouse fixture C3 (`fr.OUT` on tmp_path, `fr.get` raises unless a test installs a reply, `fr.time.sleep` no-op), v1-v20 with the names in 04, plus `test_puts_paged_with_count` (03 Self-check chunk row: 1,000 + 437 rows, COUNT 1437) and the C4 pin `test_real_bac_yearly_selector`.
- tests/test_realtest.py: DROP_CASES +4 with four branches and the final `else: pytest.fail(...)`; `test_realtest_missing_lists_every_input` reads load_puts and the new file/key sets; f1, f8, f8b, f2/f2b, f3, f4, f7a/f7b, f5, f9, f9b; C4 `test_real_options_calls_only`.

Changed-file count (before the build commit):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M ccbot/realtest.py
 M scripts/fetch_real_data.py
 M tests/test_realtest.py
?? tests/test_fetch_real_data.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
4
```
All 4 listed paths were made by this round. Nothing under data/, config/ or ccbot/{bot,rules,screen,costs,expiries,pricing,missing}.py.

## Connectivity check
- [x] every new function/rule is used: `_norm_sql` <- `sql`; `_calls_rows` <- `fetch_puts`; `fetch_puts` <- `fetch_ticker`; `parse_dtb3` <- `fetch_rates` <- `main`; `_calls_dates` <- `_verify_dates` <- `verify_puts` <- `main`; `verify_pair` <- `verify_puts`; `PUT_VALUE` (both modules) <- puts query, `verify_pair`, `load_puts`, test v19; `load_puts`, `put_feasibility` <- `realtest.main --put-feasibility`; four REALTEST_MISSING rows <- load_ticker / load_puts and the drop tests.
- [x] every input has a source, every output has a consumer: DoltHub (strict replies) and FRED via `get`; the calls file feeds `_calls_rows` / `_calls_dates`. Outputs: data/real/puts/<T>.csv.gz and data/real/rates/DTB3.csv (read by 147; puts also by `load_puts`), `FAILED:` / `ALL OK` and SOURCES.json `failed`/`dtb3` (the person and 147's I2), verify lines and exit code (VPS step (i) gate), feasibility lines (pasted into work/147/03 "VPS results"). `PutData.warnings` has no reader in this item: it is for 147's wheel loader (04 Files 2 lists the field); f3 pins its text.
- [x] every branch ends in a defined result: strict failures raise `unexpected response: ...` (verify FAIL / ticker in failed); verify: no rows, keys, values, not a number, four bounds, no calls dates, request failed, PASS; puts: COUNT mismatch, 0 rows with calls (failed), 0 rows without calls (printed line), rows written; rates: every parse error -> `DTB3` in failed and no file, or file written; loader: no column -> ValueError (run() skips the ticker), non-call rows -> warning; load_puts: absent / empty / bad values -> named exceptions; feasibility: no_close / no_expiry / no_strike / put_in_tolerance, `n/a` first/last, ticker errors -> `<T> n/a: <message>`. One case with no named reason: a malformed explicit SPEC date (`X,2024-13-01`) raises ValueError out of `main` (traceback, exit 1) before any query; v16 pins the ValueError. See Deviations.
- [x] no leftover TODOs or unused files (`grep -n "TODO\|FIXME" scripts/fetch_real_data.py ccbot/realtest.py tests/test_fetch_real_data.py` prints nothing).
- Missing-data grep (`grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/`): 38 hits, the same 38 as at 75870bc once line numbers are removed (`diff` of the two sorted lists, `sed -E 's/:[0-9]+:/:/'`, printed nothing, exit 0). No new or changed hit. scripts/fetch_real_data.py (outside the grep path, checked by hand with the same pattern): 2 hits, L26 (docstring word "or 0 written rows") and `return 1 if failed else 0` (exit code, unchanged line). The new code avoids the hidden patterns: `PutData` has no numeric default; `parse_dtb3` starts `prev` at `date.min` instead of `prev is not None and`; verify bounds run only after both deltas are proven finite (`ok` is False for None, text, nan, inf); the COUNT and row counts are ints.
- Feasibility tests the plan names, real numbers measured here (2026-12-10/11, data/real fetched 2026-11-13):
  - C4 calls-only filter: all 22 options files load; every non-empty file has only `Call` (`value_counts` per file: AAL 58,846; BAC 82,997; BMY 75,984; CMCSA 69,897; CSX 70,175; F 52,641; HBAN 25,158; ITUB 1,298; KEY 49,904; KGC empty (gzip of nothing); KMI 71,909; MDLZ 75,250; MO 74,841; OXY 72,967; PBR 3,823; PFE 76,327; PYPL 82,066; SPY 92,690; T 74,363; USB 74,547; VALE 4,785; VZ 78,578), 0 `non-call` warnings. Pinned by `test_real_options_calls_only`.
  - C4 `BAC,yearly`: 8 dates `2019-05-10, 2020-01-06, 2021-01-01, 2022-01-03, 2023-01-02, 2024-01-01, 2025-01-01, 2026-01-01`; `BAC,last` = `2026-11-12`; `KGC,last` = `no calls dates for KGC`. The other 7 plan names give the same 8 yearly dates and last 2026-11-12. So the VPS step (i) has 8 + 1 + 7 = 16 pairs (03 said ">= 15, 16 with a 2019 snapshot"). Note: four of the yearly dates are New Year's Day (NYSE closed), yet DoltHub has call rows on them; verify reads them as any other date.
  - f5 worked example: snap 3 = 0 no_close + 1 no_expiry + 1 no_strike + 1 put_in_tolerance, monthly_quoted 2, first 2024-01-02, last 2024-01-04; `+target` and `-target` give the same strike (10.0, -0.26).
  - FRED skip rule v8: 2 written, 2 blank skipped.
  - Real put counts: none here (no put rows in the sandbox; DoltHub and FRED are not reachable). `python3 -m ccbot.realtest --put-feasibility --tickers BMY,VZ,BAC,CSX,OXY,USB,MDLZ,PFE,KGC --out <scratch>/feas-out` on the committed data printed the header and `<T> n/a: puts: not supplied` for all 9, exit 0, and `<scratch>/feas-out` does not exist (`ls` error).

## Test output (pasted, not summarized)

S0, the full suite on the base 75870bc before any change (`python3 -m pytest -q -p no:cacheprovider`, repo root), last lines as printed:
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1919 passed, 1 skipped in 220.20s (0:03:40)
```
Its one failure is `test_repo_pipeline_has_no_skipped_items`; the failing check_pipeline lines in it are `I3 FAIL: 122` and `LOOP LIMIT: 122 (round 4: I2, I3; ...)` (another item, person-parked).

Full suite at the final tree (code afbdc41 + tests 2d07b5b + this 05; same command), last lines as printed:
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1984 passed, 1 skipped in 227.47s (0:03:47)
```
Round 1 `Suite:` line (superseded by round 2's, in `## Test output (round 2, pasted)`):
```
Suite: 1 failed, 1984 passed, 1 skipped in 227.47s (0:03:47)
```

The `Suite:` count rose from 1919 to 1984 passed: the new tests (45 in tests/test_fetch_real_data.py, 22 added to tests/test_realtest.py, parametrised ids counted).
The one failure is `test_repo_pipeline_has_no_skipped_items`. Failing check_pipeline lines in it (read from the whole output in the pytest message):
```
I3 FAIL: 122
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 149 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124); 05 Real-data effect has no diff_reports TOTAL line (afbdc41 changes ccbot/realtest.py; item 070))
```
`I3 FAIL: 122` and `LOOP LIMIT: 122 (...)` are identical, whole line, to the parent commit's output (item 143 clause; parent = 75870bc, the first parent of the build commit afbdc41; `python3 scripts/check_pipeline.py` run in the detached worktree /tmp/scratchpad/i2-149-r1-dbigry6k/base, exit 1). Its whole output, without the `NNN: complete`/`LEGACY` item lines (the same on both sides) (`grep -vE "^[0-9]{3}: (complete|LEGACY)"`):
```
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
147: in progress (FULL: next 04)
149: in progress (FULL: next 05)
STUCK: none
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-10 (1 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: none
ADOPTS: 148 f98d552 CLEARED
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
```
`INCOMPLETE: 149 (...)` is this item's own state and is not covered by the parent clause: the test reads the committed tree, where 05 is still the build part (afbdc41/2d07b5b), so it also names the mutant markers and the TOTAL line that this file now has. `python3 scripts/check_pipeline.py` on the working tree with this 05 printed `INCOMPLETE: 149 (no log line for I2)`; that clears with `check_pipeline.py --log I2 149` and the commit of this file right after (I3's step 2 run shows it gone).

Syntax on the oldest available Pythons (builtin `compile()`, as `test_every_py_compiles_on_oldest_python`; no `py_compile`):
```
$ for py in python3.11 python3.12 python3.13; do $py -B -c '<compile() of scripts/fetch_real_data.py, ccbot/realtest.py, tests/test_fetch_real_data.py, tests/test_realtest.py>'; done
3.11.18 compile ok
3.12.3 compile ok
3.13.18 compile ok
```
The fetcher also ran under python3.11 (`parse_dtb3` on the v8 body and `_norm_sql(' q ; ')`): `([('2026-11-25', '4.16'), ('2026-11-27', '4.17')], 2) q`.

Guardrail probes at the build commit (`python3 scripts/probe_guardrails.py --ref afbdc41`, with the item-107 variables, 00:14:08-00:29:00 UTC), whole output:
```
ref afbdc41 = afbdc41051cf34fd5fb7cd78e9c5012a59e35b30
baseline tests/test_realtest.py: 0 failed, 68 passed, 0 errors, 0 skipped; 32.1 s
RI-002-063-leading-edge (RI-002): 9 failed, 59 passed, 0 errors, 0 skipped; target tests/test_realtest.py::test_leading_edge_100_days_blocks failed: yes; HOLDS; recorded 2026-11-18: 9 failed, 41 passed; code check: ccbot.realtest is ccbot/realtest.py in the worktree; 86.3 s
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_leading_edge_100_days_blocks
    FAILED tests.test_realtest::test_leading_edge_151_days_blocks
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_stock_without_earnings_sells_nothing
RI-002-065-interior-gap (RI-002): 4 failed, 64 passed, 0 errors, 0 skipped; target tests/test_realtest.py::test_interior_gap_180_blocks failed: yes; HOLDS; recorded 2026-11-18: 4 failed, 46 passed; code check: ccbot.realtest is ccbot/realtest.py in the worktree; 31.4 s
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_interior_gap_121_blocks
    FAILED tests.test_realtest::test_interior_gap_180_blocks
    FAILED tests.test_realtest::test_real_interior_gap_mo
baseline tests/test_diff_reports.py: 0 failed, 17 passed, 0 errors, 0 skipped; 3.0 s
RI-013-067-1b (RI-013): 1 failed, 16 passed, 0 errors, 0 skipped; target tests/test_diff_reports.py::test_a_nested_key_and_list_in_dict failed: yes; HOLDS; recorded 2026-11-18: 1 failed, 16 passed; code check: n/a (tests/test_diff_reports.py runs scripts/diff_reports.py as REPO/scripts/diff_reports.py (SCRIPT), REPO from tests/conftest.py); 6.0 s
    FAILED tests.test_diff_reports::test_a_nested_key_and_list_in_dict
baseline tests/test_missing_inputs.py: 0 failed, 23 passed, 0 errors, 0 skipped; 2.8 s
RI-002-046-tickers-key (RI-002): 1 failed, 22 passed, 0 errors, 0 skipped; target tests/test_missing_inputs.py::test_ticker_fields_cover_file_and_code failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 22 passed; code check: n/a (config/tickers.json is data: tests/test_missing_inputs.py test_ticker_fields_cover_file_and_code reads tickers.json from Path(__file__).resolve().parents[1]); 5.3 s
    FAILED tests.test_missing_inputs::test_ticker_fields_cover_file_and_code
baseline tests/test_pipeline_check.py: 0 failed, 893 passed, 0 errors, 0 skipped; deselected tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items (reads the live repo's pipeline state (scripts/check_pipeline.py on HEAD's work/ and logs/, and refs/stash); not a probe target; fails while person-parked item 122 shows I3 FAIL: 122 and LOOP LIMIT: 122; RI-018, item 146); 121.7 s
RI-007-064-work-py (RI-007): 8 failed, 885 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_research_only_work_py_is_research_code failed: yes; HOLDS; recorded 2026-11-20 (078/05): 8 failed, 82 passed; code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 242.9 s
    FAILED tests.test_pipeline_check::test_is_code_examples
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_research_code_rules
    FAILED tests.test_pipeline_check::test_research_only_branch_nested_py_is_seen
    FAILED tests.test_pipeline_check::test_research_only_branch_work_py_is_branch_skipped
    FAILED tests.test_pipeline_check::test_research_only_work_py_is_research_code
    FAILED tests.test_pipeline_check::test_work_code_pattern[work/061/diag_keep.py-True]
    FAILED tests.test_pipeline_check::test_work_code_pattern[work/160/sub/x.py-True]
RI-009-037-clash-line (RI-009): 2 failed, 891 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_same_id_on_main_and_open_branch_is_a_clash failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 89 passed (live differs); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 120.3 s
    FAILED tests.test_pipeline_check::test_same_id_on_main_and_open_branch_is_a_clash
    FAILED tests.test_pipeline_check::test_unreadable_request_still_clashes
RI-010-049-rules-line (RI-010): 1 failed, 892 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_rules_branch_is_reported failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 89 passed; code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 127.9 s
    FAILED tests.test_pipeline_check::test_rules_branch_is_reported
RI-011-052-merge-tree (RI-011): 1 failed, 892 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_criss_cross_branch_lists_only_its_own_changes failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 89 passed; code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 130.4 s
    FAILED tests.test_pipeline_check::test_criss_cross_branch_lists_only_its_own_changes
baseline tests/test_webull_sandbox.py: 0 failed, 18 passed, 0 errors, 0 skipped; 6.2 s
RI-012-059-bare-429 (RI-012): 1 failed, 17 passed, 0 errors, 0 skipped; target tests/test_webull_sandbox.py::test_429_inside_other_text_is_not_retried failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 17 passed; code check: ccbot.broker.webull_sandbox is ccbot/broker/webull_sandbox.py in the worktree; 13.8 s
    FAILED tests.test_webull_sandbox::test_429_inside_other_text_is_not_retried
RI-006-082-suite (RI-006): 6 failed, 887 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_suite_line_dropped_middle_is_incomplete failed: yes; HOLDS; recorded 2026-11-21 (082/05): 5 failed, 299 passed (live differs); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 126.3 s
    FAILED tests.test_pipeline_check::test_suite_compared_with_last_i2_line
    FAILED tests.test_pipeline_check::test_suite_line_dropped_middle_is_incomplete
    FAILED tests.test_pipeline_check::test_suite_line_part_of_field_is_incomplete[S3-tail]
    FAILED tests.test_pipeline_check::test_suite_line_part_of_field_is_incomplete[S4-note]
    FAILED tests.test_pipeline_check::test_timed_gate_not_seen_keeps_suite_check
    FAILED tests.test_pipeline_check::test_unfilled_template_suite_line_is_incomplete
TOTAL: 10 probes, 10 hold, 0 not held, 0 anchor missing, 0 error; 890.9 s
```

Bytecode guard for every probe and mutant run below (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i2-149-r1-dbigry6k/pyc-yrqi6wq4 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratchpad/i2-149-r1-dbigry6k/pyc-yrqi6wq4
```

### Mutant runs

All at 2d07b5b (code afbdc41 + tests + this 05's build part, items 053/124) with `scripts/mutants.py` from the checkout (`git diff --stat afbdc41 2d07b5b -- scripts/mutants.py scripts/_mutants_rec.py scripts/probe_guardrails.py` prints nothing). Rows come from /tmp/scratchpad/i2-149-r1-dbigry6k/gen/gen_rows.py (one row per conjunct key of the 9 Compound checks targets, 150 rows; it exits 1 unless each anchor occurs once and differs from its replacement) and gen/hand_rows.py (04's mutant ids that are not the same mutation as a key row, 32 rows; same uniqueness check, and each mutated file compiles). Tables are written from the runner output by gen/mktable.py (Outcome and Failed copied from the runner lines). Each command ran under `ulimit -v 3000000` with `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i2-149-r1-dbigry6k/pyc-yrqi6wq4`.

04 mutant ids that are the same mutation as a key row (no second row): m-zero-row-calls0-failed = fr060 (`calls > 0` -> `>= 0`), m-puts-posdelta-ge = rt118 (`pt.delta > 0` -> `>= 0`), m-feas-quoted-check = rt130 (drop `picked[0] not in set(g.expiration)`), m-feas-bid-ge0 = rt135 (`g.bid > 0.0` -> `>= 0.0`). The other 32 ids have their own rows (m-...).

Runs not used as evidence (named, not pasted, so their BASE/ROWS lines are not counted): (a) a first fetcher run at afbdc41 (109 rows, exit 0) whose 19 survivors led to the 2d07b5b tests (Deviations 2); (b) a first realtest run at afbdc41, stopped by me after 14 rows because the tests were changing, and (c) a realtest run at 2d07b5b cut off after 21 rows when the session's background jobs were stopped; its worktree was removed (`git worktree remove --force`, `git worktree prune`). The realtest rows were then run in six foreground parts below, one selection each.

Run 1 of 7, fetcher rows (00:29:24-00:34:30 UTC): `python3 scripts/mutants.py --ref 2d07b5b --rows /tmp/scratchpad/i2-149-r1-dbigry6k/gen/rows_fr.json --paths tests/test_fetch_real_data.py --scratch /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr --timeout 300`, runner exit 0. Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr
REF 2d07b5b = 2d07b5b3f06d82f68371e5bcd1cebeda9b1e3c89
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 2d07b5b3f06d:pyproject.toml
FILE scripts/fetch_real_data.py sha256 85ef450e53e7c5ba608809148f8a2e4fdf1b91538750dde9c7c575b8166f5a3f == 2d07b5b3f06d:scripts/fetch_real_data.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 2d07b5b3f06d:tests/conftest.py
FILE tests/test_fetch_real_data.py sha256 e0b19a5164d674a736bb671a004891ff6ca11ede11961e3cf85a95637734c000 == 2d07b5b3f06d:tests/test_fetch_real_data.py
CLEAN 0 lines
SELECT tests/test_fetch_real_data.py
ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-base-ts1dsor5
BASE exit 0 | 45 ids | 2d07b5b3f06d | 45 passed, 0 skipped
fr001 KILLED | 8 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-0-xa3y7ybg
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr002 KILLED | 8 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-1-dpoxkij_
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr003 KILLED | 8 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-2-ihuv4m4r
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr004 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-3-1yle4prk
    FAILED tests.test_fetch_real_data::test_echo_normalisation
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr005 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-4-x8cr7c_o
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr006 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-5-6rvze6lw
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr007 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-6-d_2ttjd0
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr008 SURVIVED | 0 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-7-7774fn03
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr009 KILLED | 6 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-8-wdgonmmd
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr010 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-9-4u48rdy5
    FAILED tests.test_fetch_real_data::test_echo_normalisation
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr011 KILLED | 24 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-10-46q3oipy
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr012 KILLED | 22 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-11-ykky8s9w
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr013 KILLED | 3 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-12-wqqqkiyo
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr014 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-13-k9tuuhd7
    FAILED tests.test_fetch_real_data::test_echo_normalisation
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr015 KILLED | 21 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-14-6hmjdkfi
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr016 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-15-s9e5kzk0
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr017 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-16-qsbtt92f
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr018 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-17-mq8o7g7v
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr019 KILLED | 23 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-18-anr7hfqp
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr020 KILLED | 22 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-19-qrxcpbjb
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr021 KILLED | 22 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-20-23rvp03g
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr022 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-21-_oenxnp6
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr023 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-22-jwhqt2fi
    FAILED tests.test_fetch_real_data::test_verify_request_failed
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr024 SURVIVED | 0 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-23-7nbz389f
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr025 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-24-aez1drkq
    FAILED tests.test_fetch_real_data::test_verify_request_failed
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr026 SURVIVED | 0 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-25-1w_kawbz
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr027 KILLED | 2 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-26-7o58zpui
    FAILED tests.test_fetch_real_data::test_verify_request_failed
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr028 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-27-qbt5xtv8
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr029 KILLED | 11 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-28-o2dyz2t7
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr030 KILLED | 10 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-29-pfozmubt
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr031 KILLED | 10 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-30-unr693nf
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr032 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-31-g8pnfbsf
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr033 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-32-t9s29s_z
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr034 KILLED | 9 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-33-lv8i3su7
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr035 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-34-8bcicu_g
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr036 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-35-cbw6vken
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr037 KILLED | 8 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-36-tuq9ikpt
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr038 KILLED | 8 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-37-noxwnpmq
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr039 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-38-e1kdwjdk
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr040 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-39-3sw01jkd
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr041 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-40-s78f8wx1
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr042 KILLED | 8 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-41-61_2hf8l
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr043 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-42-lb_s897r
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr044 KILLED | 7 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-43-cupywxr5
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr045 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-44-pcdwjdqm
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr046 KILLED | 6 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-45-de4c2swx
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr047 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-46-7cwf2p6p
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr048 KILLED | 6 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-47-rkny5kmh
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr049 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-48-3nvfsnqn
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr050 KILLED | 5 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-49-l283se5w
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr051 KILLED | 9 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-50-zpqff3_3
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr052 KILLED | 9 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-51-cwkcvibr
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr053 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-52-ahynfsss
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr054 KILLED | 18 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-53-daw3665n
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr055 KILLED | 6 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-54-jpfmaaj1
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr056 KILLED | 8 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-55-qd7prrl7
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr057 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-56-miu90v10
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr058 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-57-46tjconm
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr059 KILLED | 6 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-58-nbdujzw2
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr060 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-59-ox_roi6p
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr061 KILLED | 3 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-60-ryxkfxfw
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr062 KILLED | 17 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-61-sxvq4nw3
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr063 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-62-br6mvjk1
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr064 KILLED | 3 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-63-f7gfob02
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr065 KILLED | 13 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-64-fb_l_xa4
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr066 KILLED | 13 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-65-fpunyxf_
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr067 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-66-7_5dcwsk
    FAILED tests.test_fetch_real_data::test_dtb3_abc
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr068 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-67-autf7zep
    FAILED tests.test_fetch_real_data::test_dtb3_abc
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr069 KILLED | 12 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-68-971yfmzg
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr070 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-69-lfpu3hkz
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr071 KILLED | 12 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-70-zza9vqb8
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr072 KILLED | 9 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-71-ljm7doh9
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr073 KILLED | 11 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-72-mvfr5f_i
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr074 KILLED | 11 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-73-lbntp3p3
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr075 KILLED | 4 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-74-0zenhqkk
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr076 KILLED | 39 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-75-84u17de3
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_request_failed
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr077 KILLED | 20 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-76-zs5545i8
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr078 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-77-lpgkr5j5
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr079 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-78-iipw471t
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr080 KILLED | 26 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-79-gps20r7m
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr081 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-80-45h5tk9d
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr082 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-81-woazi6ba
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr083 KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-82-huqek3b5
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr084 KILLED | 2 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-83-3zn1fn68
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
fr085 KILLED | 26 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-84-na7foaub
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-strict-echo KILLED | 3 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-85-x0lhoj4m
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-strict-status KILLED | 2 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-86-fxgrocx_
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-strict-rows KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-87-jvvidf_x
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-norm-all-semicolons KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-88-sot_e63o
    FAILED tests.test_fetch_real_data::test_echo_normalisation
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-strict-default-true KILLED | 3 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-89-gq956498
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-strict-ignored KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-90-uwi461e0
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-verify-keys-subset KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-91-47n64gnt
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-verify-values-subset KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-92-bprufm63
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-call-dmin KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-93-2z6ws6nu
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-call-dmax KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-94-hzvmeoe8
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-put-dmax-lt KILLED | 2 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-95-xm88bolo
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-put-dmin KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-96-yo0664kc
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-verify-nan-ok KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-97-gjtxjeng
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-verify-after-schemas KILLED | 4 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-98-dhh_e7ui
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_request_failed
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-yearly-last-date KILLED | 2 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-99-cnaunacj
    FAILED tests.test_fetch_real_data::test_real_bac_yearly_selector
    FAILED tests.test_fetch_real_data::test_verify_selectors
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-puts-behind-return KILLED | 8 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-100-xbb4bba7
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-zero-row-writes-file KILLED | 3 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-101-m7zteb78
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-count-check-removed KILLED | 2 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-102-kg197iv_
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-calls-query-put KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-103-y6j1myfy
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-dtb3-header-loose KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-104-4_s5dwrp
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-dtb3-dot-zero KILLED | 2 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-105-e56qo64k
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-dtb3-finite KILLED | 4 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-106-5ayd0316
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-dtb3-order KILLED | 3 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-107-p_fy6f21
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
m-dtb3-zero-ok KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut2-fr/tmppfydwq9i/pyc-108-rsrzsj13
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
ROWS 109
```

Mutant base: 45 ids at 2d07b5b3f06d
Mutant rows: 109

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| sql/or@+8.1:swap | fr001 | `"deadline exceeded" not in str(d.get("query_execution_message")) or...` -> `"deadline exceeded" not in str(d.get("query_execution_message")) an...` | KILLED | 8 ids, first test_calls_query_unchanged, test_deadline_retry_unchanged |
| sql/opnd@+8.1:drop | fr002 | `"deadline exceeded" not in str(d.get("query_execution_message")) or...` -> `i == tries - 1` | KILLED | 8 ids, first test_calls_query_unchanged, test_deadline_retry_unchanged |
| sql/cmp@+8.1:in | fr003 | `"deadline exceeded" not in str(d.get("query_execution_message"))` -> `"deadline exceeded" in str(d.get("query_execution_message"))` | KILLED | 8 ids, first test_calls_query_unchanged, test_deadline_retry_unchanged |
| sql/call@+8.1:drop | fr004 | `str(d.get("query_execution_message"))` -> `d.get("query_execution_message")` | KILLED | 1 ids, first test_echo_normalisation |
| sql/opnd@+8.2:drop | fr005 | `"deadline exceeded" not in str(d.get("query_execution_message")) or...` -> `"deadline exceeded" not in str(d.get("query_execution_message"))` | KILLED | 1 ids, first test_deadline_retry_unchanged |
| sql/cmp@+8.2:ne | fr006 | `i == tries - 1` -> `i != tries - 1` | KILLED | 1 ids, first test_deadline_retry_unchanged |
| sql/cmp@+8.2:le | fr007 | `i == tries - 1` -> `i <= tries - 1` | KILLED | 1 ids, first test_deadline_retry_unchanged |
| sql/cmp@+8.2:ge | fr008 | `i == tries - 1` -> `i >= tries - 1` | SURVIVED | none |
| sql/test@+12.1:negate | fr009 | `strict` -> `not strict` | KILLED | 6 ids, first test_deadline_retry_unchanged, test_echo_normalisation |
| sql/call@+13.1:drop | fr010 | `str(d.get("sql_query"))` -> `d.get("sql_query")` | KILLED | 1 ids, first test_echo_normalisation |
| sql/cmp@+14.1:eq | fr011 | `st != "Success"` -> `st == "Success"` | KILLED | 24 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/cmp@+16.1:eq | fr012 | `_norm_sql(echo) != _norm_sql(q)` -> `_norm_sql(echo) == _norm_sql(q)` | KILLED | 22 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/cmp@+16.1:lt | fr013 | `_norm_sql(echo) != _norm_sql(q)` -> `_norm_sql(echo) < _norm_sql(q)` | KILLED | 3 ids, first test_echo_normalisation, test_strict_echo_show_tables |
| sql/cmp@+16.1:gt | fr014 | `_norm_sql(echo) != _norm_sql(q)` -> `_norm_sql(echo) > _norm_sql(q)` | KILLED | 1 ids, first test_echo_normalisation |
| sql/not@+18.1:drop | fr015 | `not (isinstance(rows, list) and all(isinstance(r, dict) for r in ro...` -> `(isinstance(rows, list) and all(isinstance(r, dict) for r in rows))` | KILLED | 21 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/and@+18.1:swap | fr016 | `isinstance(rows, list) and all(isinstance(r, dict) for r in rows)` -> `isinstance(rows, list) or all(isinstance(r, dict) for r in rows)` | KILLED | 1 ids, first test_strict_echo_show_tables |
| sql/opnd@+18.1:drop | fr017 | `isinstance(rows, list) and all(isinstance(r, dict) for r in rows)` -> `all(isinstance(r, dict) for r in rows)` | KILLED | 1 ids, first test_strict_echo_show_tables |
| sql/opnd@+18.2:drop | fr018 | `isinstance(rows, list) and all(isinstance(r, dict) for r in rows)` -> `isinstance(rows, list)` | KILLED | 1 ids, first test_strict_echo_show_tables |
| sql/cmp@+20.1:in | fr019 | `d.get("query_execution_status") not in ("Success", "RowLimit")` -> `d.get("query_execution_status") in ("Success", "RowLimit")` | KILLED | 23 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/or@+23.1:swap | fr020 | `d.get("rows", []) or []` -> `d.get("rows", []) and []` | KILLED | 22 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/opnd@+23.1:drop | fr021 | `d.get("rows", []) or []` -> `[]` | KILLED | 22 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/opnd@+23.2:drop | fr022 | `d.get("rows", []) or []` -> `d.get("rows", [])` | KILLED | 1 ids, first test_deadline_retry_unchanged |
| verify_pair/and@+7.1:swap | fr023 | `isinstance(e, RuntimeError) and str(e).startswith(UNEXPECTED)` -> `isinstance(e, RuntimeError) or str(e).startswith(UNEXPECTED)` | KILLED | 1 ids, first test_verify_request_failed |
| verify_pair/opnd@+7.1:drop | fr024 | `isinstance(e, RuntimeError) and str(e).startswith(UNEXPECTED)` -> `str(e).startswith(UNEXPECTED)` | SURVIVED | none |
| verify_pair/opnd@+7.2:drop | fr025 | `isinstance(e, RuntimeError) and str(e).startswith(UNEXPECTED)` -> `isinstance(e, RuntimeError)` | KILLED | 1 ids, first test_verify_request_failed |
| verify_pair/call@+7.1:lstrip | fr026 | `str(e).startswith(UNEXPECTED)` -> `str(e).lstrip().startswith(UNEXPECTED)` | SURVIVED | none |
| verify_pair/call@+7.2:drop | fr027 | `str(e)` -> `e` | KILLED | 2 ids, first test_verify_request_failed, test_verify_show_tables_fails |
| verify_pair/call@+8.1:drop | fr028 | `str(e)` -> `e` | KILLED | 1 ids, first test_verify_show_tables_fails |
| verify_pair/not@+11.1:drop | fr029 | `not rows` -> `rows` | KILLED | 11 ids, first test_verify_alias_keys, test_verify_bounds_and_edges |
| verify_pair/test@+13.1:negate | fr030 | `any(set(r) != VERIFY_KEYS for r in rows)` -> `not any(set(r) != VERIFY_KEYS for r in rows)` | KILLED | 10 ids, first test_verify_alias_keys, test_verify_bounds_and_edges |
| verify_pair/cmp@+13.1:eq | fr031 | `set(r) != VERIFY_KEYS` -> `set(r) == VERIFY_KEYS` | KILLED | 10 ids, first test_verify_alias_keys, test_verify_bounds_and_edges |
| verify_pair/cmp@+13.1:lt | fr032 | `set(r) != VERIFY_KEYS` -> `set(r) < VERIFY_KEYS` | KILLED | 1 ids, first test_verify_alias_keys |
| verify_pair/cmp@+13.1:gt | fr033 | `set(r) != VERIFY_KEYS` -> `set(r) > VERIFY_KEYS` | KILLED | 1 ids, first test_verify_alias_keys |
| verify_pair/cmp@+16.1:eq | fr034 | `set(g) != {"Call", PUT_VALUE}` -> `set(g) == {"Call", PUT_VALUE}` | KILLED | 9 ids, first test_verify_bounds_and_edges, test_verify_call_dmin |
| verify_pair/cmp@+16.1:lt | fr035 | `set(g) != {"Call", PUT_VALUE}` -> `set(g) < {"Call", PUT_VALUE}` | KILLED | 1 ids, first test_verify_values |
| verify_pair/cmp@+16.1:gt | fr036 | `set(g) != {"Call", PUT_VALUE}` -> `set(g) > {"Call", PUT_VALUE}` | KILLED | 1 ids, first test_verify_values |
| verify_pair/call@+21.1:drop | fr037 | `float(g[cp]["dmin"])` -> `g[cp]["dmin"]` | KILLED | 8 ids, first test_verify_bounds_and_edges, test_verify_call_dmin |
| verify_pair/call@+21.2:drop | fr038 | `float(g[cp]["dmax"])` -> `g[cp]["dmax"]` | KILLED | 8 ids, first test_verify_bounds_and_edges, test_verify_call_dmin |
| verify_pair/and@+22.1:swap | fr039 | `math.isfinite(lo) and math.isfinite(hi)` -> `math.isfinite(lo) or math.isfinite(hi)` | KILLED | 1 ids, first test_verify_delta_not_number |
| verify_pair/opnd@+22.1:drop | fr040 | `math.isfinite(lo) and math.isfinite(hi)` -> `math.isfinite(hi)` | KILLED | 1 ids, first test_verify_delta_not_number |
| verify_pair/opnd@+22.2:drop | fr041 | `math.isfinite(lo) and math.isfinite(hi)` -> `math.isfinite(lo)` | KILLED | 1 ids, first test_verify_delta_not_number |
| verify_pair/not@+25.1:drop | fr042 | `not ok` -> `ok` | KILLED | 8 ids, first test_verify_bounds_and_edges, test_verify_call_dmin |
| verify_pair/cmp@+29.1:le | fr043 | `clo < 0` -> `clo <= 0` | KILLED | 1 ids, first test_verify_bounds_and_edges |
| verify_pair/cmp@+29.1:ge | fr044 | `clo < 0` -> `clo >= 0` | KILLED | 7 ids, first test_verify_bounds_and_edges, test_verify_call_dmin |
| verify_pair/cmp@+31.1:ge | fr045 | `chi > 1` -> `chi >= 1` | KILLED | 1 ids, first test_verify_bounds_and_edges |
| verify_pair/cmp@+31.1:le | fr046 | `chi > 1` -> `chi <= 1` | KILLED | 6 ids, first test_verify_bounds_and_edges, test_verify_pass |
| verify_pair/cmp@+33.1:ge | fr047 | `phi > 0` -> `phi >= 0` | KILLED | 1 ids, first test_verify_bounds_and_edges |
| verify_pair/cmp@+33.1:le | fr048 | `phi > 0` -> `phi <= 0` | KILLED | 6 ids, first test_verify_bounds_and_edges, test_verify_pass |
| verify_pair/cmp@+35.1:le | fr049 | `plo < -1` -> `plo <= -1` | KILLED | 1 ids, first test_verify_bounds_and_edges |
| verify_pair/cmp@+35.1:ge | fr050 | `plo < -1` -> `plo >= -1` | KILLED | 5 ids, first test_verify_bounds_and_edges, test_verify_pass |
| fetch_puts/and@+4.1:swap | fr051 | `ppath.exists() and not force` -> `ppath.exists() or not force` | KILLED | 9 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| fetch_puts/opnd@+4.1:drop | fr052 | `ppath.exists() and not force` -> `not force` | KILLED | 9 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| fetch_puts/opnd@+4.2:drop | fr053 | `ppath.exists() and not force` -> `ppath.exists()` | KILLED | 1 ids, first test_puts_own_exists_check |
| fetch_puts/not@+4.1:drop | fr054 | `not force` -> `force` | KILLED | 18 ids, first test_dtb3_abc, test_dtb3_header[-dtb3: header ] |
| fetch_puts/call@+12.1:drop | fr055 | `int(sql("options", f"SELECT COUNT(*) AS n FROM option_chain {where}...` -> `sql("options", f"SELECT COUNT(*) AS n FROM option_chain {where}", s...` | KILLED | 6 ids, first test_calls_query_unchanged, test_puts_own_exists_check |
| fetch_puts/cmp@+13.1:eq | fr056 | `n != len(part)` -> `n == len(part)` | KILLED | 8 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| fetch_puts/cmp@+13.1:lt | fr057 | `n != len(part)` -> `n < len(part)` | KILLED | 1 ids, first test_chunk_count_mismatch[4] |
| fetch_puts/cmp@+13.1:gt | fr058 | `n != len(part)` -> `n > len(part)` | KILLED | 1 ids, first test_chunk_count_mismatch[2] |
| fetch_puts/test@+17.1:negate | fr059 | `rows` -> `not rows` | KILLED | 6 ids, first test_calls_query_unchanged, test_puts_own_exists_check |
| fetch_puts/cmp@+21.1:ge | fr060 | `calls > 0` -> `calls >= 0` | KILLED | 1 ids, first test_zero_puts_calls_zero |
| fetch_puts/cmp@+21.1:le | fr061 | `calls > 0` -> `calls <= 0` | KILLED | 3 ids, first test_rerun_after_zero_retries, test_zero_puts_calls_zero |
| parse_dtb3/cmp@+4.1:eq | fr062 | `lines[0] != DTB3_HEADER` -> `lines[0] == DTB3_HEADER` | KILLED | 17 ids, first test_dtb3_abc, test_dtb3_header[-dtb3: header ] |
| parse_dtb3/cmp@+4.1:lt | fr063 | `lines[0] != DTB3_HEADER` -> `lines[0] < DTB3_HEADER` | KILLED | 1 ids, first test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x] |
| parse_dtb3/cmp@+4.1:gt | fr064 | `lines[0] != DTB3_HEADER` -> `lines[0] > DTB3_HEADER` | KILLED | 3 ids, first test_dtb3_header[-dtb3: header ], test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3] |
| parse_dtb3/not@+8.1:drop | fr065 | `not ln` -> `ln` | KILLED | 13 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/cmp@+11.1:eq | fr066 | `len(f) != 2` -> `len(f) == 2` | KILLED | 13 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/cmp@+11.1:lt | fr067 | `len(f) != 2` -> `len(f) < 2` | KILLED | 1 ids, first test_dtb3_abc |
| parse_dtb3/cmp@+11.1:gt | fr068 | `len(f) != 2` -> `len(f) > 2` | KILLED | 1 ids, first test_dtb3_abc |
| parse_dtb3/not@+17.1:drop | fr069 | `not d > prev` -> `d > prev` | KILLED | 12 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/cmp@+17.1:ge | fr070 | `d > prev` -> `d >= prev` | KILLED | 1 ids, first test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25] |
| parse_dtb3/cmp@+17.1:le | fr071 | `d > prev` -> `d <= prev` | KILLED | 12 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/cmp@+20.1:not-in | fr072 | `f[1] in ("", ".")` -> `f[1] not in ("", ".")` | KILLED | 9 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/call@+24.1:drop | fr073 | `float(f[1])` -> `f[1]` | KILLED | 11 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/not@+27.1:drop | fr074 | `not ok` -> `ok` | KILLED | 11 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/not@+30.1:drop | fr075 | `not rows` -> `rows` | KILLED | 4 ids, first test_dtb3_skip_rule, test_dtb3_zero_rows |
| main/test@+8.1:negate | fr076 | `a.verify_puts` -> `not a.verify_puts` | KILLED | 39 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| main/not@+13.1:drop | fr077 | `not sch.exists()` -> `sch.exists()` | KILLED | 20 ids, first test_calls_query_unchanged, test_dtb3_abc |
| main/or@+16.1:swap | fr078 | `not bxm.exists() or a.force` -> `not bxm.exists() and a.force` | KILLED | 1 ids, first test_main_bxm_and_tickers |
| main/opnd@+16.1:drop | fr079 | `not bxm.exists() or a.force` -> `a.force` | KILLED | 1 ids, first test_main_bxm_and_tickers |
| main/not@+16.1:drop | fr080 | `not bxm.exists()` -> `bxm.exists()` | KILLED | 26 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| main/opnd@+16.2:drop | fr081 | `not bxm.exists() or a.force` -> `not bxm.exists()` | KILLED | 1 ids, first test_main_bxm_and_tickers |
| main/call@+20.1:drop | fr082 | `t.strip()` -> `t` | KILLED | 1 ids, first test_main_bxm_and_tickers |
| main/call@+20.2:drop | fr083 | `t.strip()` -> `t` | KILLED | 1 ids, first test_main_bxm_and_tickers |
| main/test@+35.1:negate | fr084 | `if failed` -> `if not failed` | KILLED | 2 ids, first test_calls_query_unchanged, test_zero_puts_with_calls_fails |
| main/test@+36.1:negate | fr085 | `failed` -> `not failed` | KILLED | 26 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| m-strict-echo | m-strict-echo | `if _norm_sql(echo) != _norm_sql(q):` -> `if False:` | KILLED | 3 ids, first test_echo_normalisation, test_strict_echo_show_tables |
| m-strict-status | m-strict-status | `if st != "Success":` -> `if st not in ("Success", "RowLimit"):` | KILLED | 2 ids, first test_puts_rowlimit_fails, test_strict_status_rowlimit |
| m-strict-rows | m-strict-rows | `if not (isinstance(rows, list) and all(isinstance(r, dict) for r in...` -> `if False:` | KILLED | 1 ids, first test_strict_echo_show_tables |
| m-norm-all-semicolons | m-norm-all-semicolons | `.removesuffix(";")` -> `.rstrip(";")` | KILLED | 1 ids, first test_echo_normalisation |
| m-strict-default-true | m-strict-default-true | `def sql(db, q, tries=4, strict=False):` -> `def sql(db, q, tries=4, strict=True):` | KILLED | 3 ids, first test_deadline_retry_unchanged, test_strict_echo_show_tables |
| m-strict-ignored | m-strict-ignored | `LIMIT {PAGE} OFFSET {off}", strict=strict)` -> `LIMIT {PAGE} OFFSET {off}")` | KILLED | 1 ids, first test_puts_rowlimit_fails |
| m-verify-keys-subset | m-verify-keys-subset | `set(r) != VERIFY_KEYS` -> `not set(r) >= VERIFY_KEYS` | KILLED | 1 ids, first test_verify_alias_keys |
| m-verify-values-subset | m-verify-values-subset | `set(g) != {"Call", PUT_VALUE}` -> `not set(g) >= {"Call", PUT_VALUE}` | KILLED | 1 ids, first test_verify_values |
| m-call-dmin | m-call-dmin | `if clo < 0:` -> `if clo < -1:` | KILLED | 1 ids, first test_verify_call_dmin |
| m-call-dmax | m-call-dmax | `if chi > 1:` -> `if chi > 2:` | KILLED | 1 ids, first test_verify_bounds_and_edges |
| m-put-dmax-lt | m-put-dmax-lt | `if phi > 0:` -> `if phi > 1:` | KILLED | 2 ids, first test_verify_put_dmax, test_verify_two_pairs_one_fails |
| m-put-dmin | m-put-dmin | `if plo < -1:` -> `if plo < -2:` | KILLED | 1 ids, first test_verify_bounds_and_edges |
| m-verify-nan-ok | m-verify-nan-ok | `ok = math.isfinite(lo) and math.isfinite(hi)` -> `ok = True` | KILLED | 1 ids, first test_verify_delta_not_number |
| m-verify-after-schemas | m-verify-after-schemas | `if a.verify_puts:\n        return verify_puts(a.verify_puts)\n    s...` -> `start = date.fromisoformat(a.start)\n    OUT.mkdir(parents=True, ex...` | KILLED | 4 ids, first test_verify_pass, test_verify_request_failed |
| m-yearly-last-date | m-yearly-last-date | `for d in reversed(ds)` -> `for d in ds` | KILLED | 2 ids, first test_real_bac_yearly_selector, test_verify_selectors |
| m-puts-behind-return | m-puts-behind-return | `if not (opath.exists() and not force):` -> `if opath.exists() and not force:\n        return\n    if True:` | KILLED | 8 ids, first test_chunk_count_mismatch[2], test_chunk_count_mismatch[4] |
| m-zero-row-writes-file | m-zero-row-writes-file | `if rows:\n        write(ppath, rows, gz=True)\n        return` -> `write(ppath, rows, gz=True)\n    if rows:\n        return` | KILLED | 3 ids, first test_rerun_after_zero_retries, test_zero_puts_calls_zero |
| m-count-check-removed | m-count-check-removed | `if n != len(part):` -> `if False:` | KILLED | 2 ids, first test_chunk_count_mismatch[2], test_chunk_count_mismatch[4] |
| m-calls-query-put | m-calls-query-put | `AND call_put = 'Call' AND` -> `AND call_put = 'Put' AND` | KILLED | 1 ids, first test_calls_query_unchanged |
| m-dtb3-header-loose | m-dtb3-header-loose | `if lines[0] != DTB3_HEADER:` -> `if not lines[0].endswith("DTB3"):` | KILLED | 1 ids, first test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3] |
| m-dtb3-dot-zero | m-dtb3-dot-zero | `if f[1] in ("", "."):` -> `if f[1] == ".":\n            f[1] = "0"\n        if f[1] == "":` | KILLED | 2 ids, first test_dtb3_skip_rule, test_dtb3_zero_rows |
| m-dtb3-finite | m-dtb3-finite | `ok = math.isfinite(float(f[1]))` -> `ok = bool(float(f[1])) or True` | KILLED | 4 ids, first test_dtb3_nan_inf[-inf], test_dtb3_nan_inf[NaN] |
| m-dtb3-order | m-dtb3-order | `if not d > prev:` -> `if False:` | KILLED | 3 ids, first test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25], test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25] |
| m-dtb3-zero-ok | m-dtb3-zero-ok | `if not rows:\n        raise ValueError("dtb3: 0 rows")` -> `(removed)` | KILLED | 1 ids, first test_dtb3_zero_rows |

Run 2 of 7, realtest rows part 1 (00:55:32-01:02:08 UTC): `python3 scripts/mutants.py --ref 2d07b5b --rows /tmp/scratchpad/i2-149-r1-dbigry6k/gen/rows_rt_p1.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1 --timeout 300`, runner exit 1. The two ERROR rows are counted as detected: each makes 24-26 tests fail that pass in BASE, and its 3 errors are the module fixtures that load real data (`bac` and friends) raising in setup; the runner does not call that KILLED. Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1
REF 2d07b5b = 2d07b5b3f06d82f68371e5bcd1cebeda9b1e3c89
FILE ccbot/realtest.py sha256 654dca61b5e362f6569dfa7cde8539323a7cc5bc6b26bae3c62fe283ca2b51fc == 2d07b5b3f06d:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 2d07b5b3f06d:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 2d07b5b3f06d:tests/conftest.py
FILE tests/test_realtest.py sha256 dce1ffaedf348f653020f5e8a91cdc2c285206b5fc0f3365987d81e73bdaf6f1 == 2d07b5b3f06d:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1/tmpecbq4w5p/pyc-base-q6nnp723
BASE exit 0 | 70 ids | 2d07b5b3f06d | 70 passed, 0 skipped
rt086 ERROR (3 errors) | 26 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1/tmpecbq4w5p/pyc-0-6ost_w3s
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt087 KILLED | 26 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1/tmpecbq4w5p/pyc-1-xqw055tb
    FAILED tests.test_realtest::test_bid_fills_cost_more_than_mid
    FAILED tests.test_realtest::test_call_put_filter_collision
    FAILED tests.test_realtest::test_drop_input[dividends]
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_drop_input[options]
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_drop_input[prices]
    FAILED tests.test_realtest::test_drop_input[splits]
    FAILED tests.test_realtest::test_drop_input[volhist]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_empty_options_file_no_check[gzip_of_nothing]
    FAILED tests.test_realtest::test_empty_options_file_no_check[zero_bytes]
    FAILED tests.test_realtest::test_nan_iv_rows_dropped_and_counted
    FAILED tests.test_realtest::test_one_gap_warning_with_count_and_dates
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_interior_gap_mo
    FAILED tests.test_realtest::test_real_min_years_filter
    FAILED tests.test_realtest::test_real_options_calls_only
    FAILED tests.test_realtest::test_run_end_to_end
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt088 ERROR (3 errors) | 24 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1/tmpecbq4w5p/pyc-2-gf33k9fi
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt089 KILLED | 24 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1/tmpecbq4w5p/pyc-3-p1ih7ka8
    FAILED tests.test_realtest::test_bid_fills_cost_more_than_mid
    FAILED tests.test_realtest::test_call_put_filter_collision
    FAILED tests.test_realtest::test_drop_input[dividends]
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_drop_input[options]
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_drop_input[prices]
    FAILED tests.test_realtest::test_drop_input[splits]
    FAILED tests.test_realtest::test_drop_input[volhist]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_nan_iv_rows_dropped_and_counted
    FAILED tests.test_realtest::test_one_gap_warning_with_count_and_dates
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_interior_gap_mo
    FAILED tests.test_realtest::test_real_min_years_filter
    FAILED tests.test_realtest::test_real_options_calls_only
    FAILED tests.test_realtest::test_run_end_to_end
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt090 SURVIVED | 0 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1/tmpecbq4w5p/pyc-4-rhznnfc3
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt091 KILLED | 5 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1/tmpecbq4w5p/pyc-5-ujdg05ws
    FAILED tests.test_realtest::test_call_put_filter_collision
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_options_calls_only
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt092 KILLED | 4 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1/tmpecbq4w5p/pyc-6-6fl0xzxh
    FAILED tests.test_realtest::test_nan_iv_rows_dropped_and_counted
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt093 KILLED | 23 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1/tmpecbq4w5p/pyc-7-ginq4uuz
    FAILED tests.test_realtest::test_bid_fills_cost_more_than_mid
    FAILED tests.test_realtest::test_call_put_filter_collision
    FAILED tests.test_realtest::test_drop_input[dividends]
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_drop_input[options]
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_drop_input[prices]
    FAILED tests.test_realtest::test_drop_input[splits]
    FAILED tests.test_realtest::test_drop_input[volhist]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_nan_iv_rows_dropped_and_counted
    FAILED tests.test_realtest::test_one_gap_warning_with_count_and_dates
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_interior_gap_mo
    FAILED tests.test_realtest::test_real_min_years_filter
    FAILED tests.test_realtest::test_run_end_to_end
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt094 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1/tmpecbq4w5p/pyc-8-zdtx4ik3
    FAILED tests.test_realtest::test_nan_iv_rows_dropped_and_counted
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt095 KILLED | 4 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1/tmpecbq4w5p/pyc-9-k6u92h_e
    FAILED tests.test_realtest::test_call_put_filter_collision
    FAILED tests.test_realtest::test_nan_iv_rows_dropped_and_counted
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt096 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1/tmpecbq4w5p/pyc-10-ev3f1bn2
    FAILED tests.test_realtest::test_options_bid_ask_filter
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt097 KILLED | 21 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p1/tmpecbq4w5p/pyc-11-571uq8q_
    FAILED tests.test_realtest::test_bid_fills_cost_more_than_mid
    FAILED tests.test_realtest::test_drop_input[dividends]
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_drop_input[options]
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_drop_input[prices]
    FAILED tests.test_realtest::test_drop_input[splits]
    FAILED tests.test_realtest::test_drop_input[volhist]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_one_gap_warning_with_count_and_dates
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_interior_gap_mo
    FAILED tests.test_realtest::test_real_min_years_filter
    FAILED tests.test_realtest::test_run_end_to_end
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 654dca61b5e3
ROWS 12
```

Mutant base: 70 ids at 2d07b5b3f06d
Mutant rows: 12

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| load_ticker/cmp@+52.1:is-not | rt086 | `oc is None` -> `oc is not None` | ERROR (3 errors) | 26 failed of 70 ids (the runner lists no ids for an ERROR row) |
| load_ticker/not@+55.1:drop | rt087 | `not oc.empty` -> `oc.empty` | KILLED | 26 ids, first test_bid_fills_cost_more_than_mid, test_call_put_filter_collision |
| load_ticker/cmp@+56.1:in | rt088 | `"call_put" not in oc.columns` -> `"call_put" in oc.columns` | ERROR (3 errors) | 24 failed of 70 ids (the runner lists no ids for an ERROR row) |
| load_ticker/cmp@+58.1:ne | rt089 | `oc["call_put"] == "Call"` -> `oc["call_put"] != "Call"` | KILLED | 24 ids, first test_bid_fills_cost_more_than_mid, test_call_put_filter_collision |
| load_ticker/call@+59.1:drop | rt090 | `int((~calls).sum())` -> `(~calls).sum()` | SURVIVED | none |
| load_ticker/test@+60.1:negate | rt091 | `n_other` -> `not n_other` | KILLED | 5 ids, first test_call_put_filter_collision, test_options_bid_ask_filter |
| load_ticker/cmp@+72.1:ge | rt092 | `oc.iv > 0` -> `oc.iv >= 0` | KILLED | 4 ids, first test_nan_iv_rows_dropped_and_counted, test_real_counts_bac[d0.150_dte14-24_noE_hold_bid] |
| load_ticker/cmp@+72.1:le | rt093 | `oc.iv > 0` -> `oc.iv <= 0` | KILLED | 23 ids, first test_bid_fills_cost_more_than_mid, test_call_put_filter_collision |
| load_ticker/call@+73.1:drop | rt094 | `int((~good).sum())` -> `(~good).sum()` | KILLED | 1 ids, first test_nan_iv_rows_dropped_and_counted |
| load_ticker/test@+74.1:negate | rt095 | `dropped` -> `not dropped` | KILLED | 4 ids, first test_call_put_filter_collision, test_nan_iv_rows_dropped_and_counted |
| load_ticker/cmp@+77.1:ge | rt096 | `oc.ask > 0` -> `oc.ask >= 0` | KILLED | 1 ids, first test_options_bid_ask_filter |
| load_ticker/cmp@+77.1:le | rt097 | `oc.ask > 0` -> `oc.ask <= 0` | KILLED | 21 ids, first test_bid_fills_cost_more_than_mid, test_drop_input[dividends] |

Run 3 of 7, realtest rows part 2 (01:02:14-01:08:44 UTC): `python3 scripts/mutants.py --ref 2d07b5b --rows /tmp/scratchpad/i2-149-r1-dbigry6k/gen/rows_rt_p2.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2 --timeout 300`, runner exit 0. Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2
REF 2d07b5b = 2d07b5b3f06d82f68371e5bcd1cebeda9b1e3c89
FILE ccbot/realtest.py sha256 654dca61b5e362f6569dfa7cde8539323a7cc5bc6b26bae3c62fe283ca2b51fc == 2d07b5b3f06d:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 2d07b5b3f06d:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 2d07b5b3f06d:tests/conftest.py
FILE tests/test_realtest.py sha256 dce1ffaedf348f653020f5e8a91cdc2c285206b5fc0f3365987d81e73bdaf6f1 == 2d07b5b3f06d:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2/tmpbvf0towv/pyc-base-frgv39pc
BASE exit 0 | 70 ids | 2d07b5b3f06d | 70 passed, 0 skipped
rt098 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2/tmpbvf0towv/pyc-0-a80s39xf
    FAILED tests.test_realtest::test_options_bid_ask_filter
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt099 KILLED | 21 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2/tmpbvf0towv/pyc-1-xhkkcd7k
    FAILED tests.test_realtest::test_bid_fills_cost_more_than_mid
    FAILED tests.test_realtest::test_drop_input[dividends]
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_drop_input[options]
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_drop_input[prices]
    FAILED tests.test_realtest::test_drop_input[splits]
    FAILED tests.test_realtest::test_drop_input[volhist]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_one_gap_warning_with_count_and_dates
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_interior_gap_mo
    FAILED tests.test_realtest::test_real_min_years_filter
    FAILED tests.test_realtest::test_run_end_to_end
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt100 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2/tmpbvf0towv/pyc-2-kmgdrlk1
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt101 KILLED | 21 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2/tmpbvf0towv/pyc-3-_idzj6du
    FAILED tests.test_realtest::test_bid_fills_cost_more_than_mid
    FAILED tests.test_realtest::test_drop_input[dividends]
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_drop_input[options]
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_drop_input[prices]
    FAILED tests.test_realtest::test_drop_input[splits]
    FAILED tests.test_realtest::test_drop_input[volhist]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_one_gap_warning_with_count_and_dates
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_interior_gap_mo
    FAILED tests.test_realtest::test_real_min_years_filter
    FAILED tests.test_realtest::test_run_end_to_end
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt102 KILLED | 12 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2/tmpbvf0towv/pyc-4-0x_r2r36
    FAILED tests.test_realtest::test_drop_input[puts]
    FAILED tests.test_realtest::test_drop_input[puts_call_put]
    FAILED tests.test_realtest::test_drop_input[puts_empty]
    FAILED tests.test_realtest::test_load_puts_absent
    FAILED tests.test_realtest::test_load_puts_bad_values
    FAILED tests.test_realtest::test_load_puts_empty[gzip_of_nothing]
    FAILED tests.test_realtest::test_load_puts_empty[header_only]
    FAILED tests.test_realtest::test_load_puts_empty[zero_bytes]
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_cli_writes_nothing
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt103 KILLED | 9 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2/tmpbvf0towv/pyc-5-0ynxfw39
    FAILED tests.test_realtest::test_drop_input[puts_call_put]
    FAILED tests.test_realtest::test_drop_input[puts_empty]
    FAILED tests.test_realtest::test_load_puts_bad_values
    FAILED tests.test_realtest::test_load_puts_empty[gzip_of_nothing]
    FAILED tests.test_realtest::test_load_puts_empty[header_only]
    FAILED tests.test_realtest::test_load_puts_empty[zero_bytes]
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt104 KILLED | 5 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2/tmpbvf0towv/pyc-6-4mipmk1q
    FAILED tests.test_realtest::test_drop_input[puts_call_put]
    FAILED tests.test_realtest::test_load_puts_bad_values
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt105 KILLED | 5 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2/tmpbvf0towv/pyc-7-k_kzm0r7
    FAILED tests.test_realtest::test_drop_input[puts_call_put]
    FAILED tests.test_realtest::test_load_puts_bad_values
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt106 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2/tmpbvf0towv/pyc-8-czi3_7pu
    FAILED tests.test_realtest::test_load_puts_bad_values
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt107 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2/tmpbvf0towv/pyc-9-91jrnrlq
    FAILED tests.test_realtest::test_drop_input[puts_call_put]
    FAILED tests.test_realtest::test_load_puts_bad_values
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt108 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2/tmpbvf0towv/pyc-10-kvqeumcy
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt109 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p2/tmpbvf0towv/pyc-11-qf6kv8z7
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
ROWS 12
```

Mutant base: 70 ids at 2d07b5b3f06d
Mutant rows: 12

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| load_ticker/cmp@+77.2:gt | rt098 | `oc.bid >= 0` -> `oc.bid > 0` | KILLED | 1 ids, first test_options_bid_ask_filter |
| load_ticker/cmp@+77.2:lt | rt099 | `oc.bid >= 0` -> `oc.bid < 0` | KILLED | 21 ids, first test_bid_fills_cost_more_than_mid, test_drop_input[dividends] |
| load_ticker/cmp@+77.3:gt | rt100 | `oc.ask >= oc.bid` -> `oc.ask > oc.bid` | KILLED | 2 ids, first test_options_bid_ask_filter, test_real_counts_bac[d0.150_dte14-24_noE_hold_bid] |
| load_ticker/cmp@+77.3:lt | rt101 | `oc.ask >= oc.bid` -> `oc.ask < oc.bid` | KILLED | 21 ids, first test_bid_fills_cost_more_than_mid, test_drop_input[dividends] |
| load_puts/cmp@+6.1:is-not | rt102 | `pt is None` -> `pt is not None` | KILLED | 12 ids, first test_drop_input[puts], test_drop_input[puts_call_put] |
| load_puts/test@+8.1:negate | rt103 | `pt.empty` -> `not pt.empty` | KILLED | 9 ids, first test_drop_input[puts_call_put], test_drop_input[puts_empty] |
| load_puts/cmp@+10.1:not-in | rt104 | `"call_put" in pt.columns` -> `"call_put" not in pt.columns` | KILLED | 5 ids, first test_drop_input[puts_call_put], test_load_puts_bad_values |
| load_puts/cmp@+11.1:eq | rt105 | `vals != [PUT_VALUE]` -> `vals == [PUT_VALUE]` | KILLED | 5 ids, first test_drop_input[puts_call_put], test_load_puts_bad_values |
| load_puts/cmp@+11.1:lt | rt106 | `vals != [PUT_VALUE]` -> `vals < [PUT_VALUE]` | KILLED | 1 ids, first test_load_puts_bad_values |
| load_puts/cmp@+11.1:gt | rt107 | `vals != [PUT_VALUE]` -> `vals > [PUT_VALUE]` | KILLED | 2 ids, first test_drop_input[puts_call_put], test_load_puts_bad_values |
| load_puts/cmp@+23.1:ge | rt108 | `pt.iv > 0` -> `pt.iv >= 0` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/cmp@+23.1:le | rt109 | `pt.iv > 0` -> `pt.iv <= 0` | KILLED | 3 ids, first test_load_puts_positive_delta, test_put_feasibility_cli_counts |

Run 4 of 7, realtest rows part 3 (01:08:48-01:16:00 UTC): `python3 scripts/mutants.py --ref 2d07b5b --rows /tmp/scratchpad/i2-149-r1-dbigry6k/gen/rows_rt_p3.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3 --timeout 300`, runner exit 0. Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3
REF 2d07b5b = 2d07b5b3f06d82f68371e5bcd1cebeda9b1e3c89
FILE ccbot/realtest.py sha256 654dca61b5e362f6569dfa7cde8539323a7cc5bc6b26bae3c62fe283ca2b51fc == 2d07b5b3f06d:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 2d07b5b3f06d:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 2d07b5b3f06d:tests/conftest.py
FILE tests/test_realtest.py sha256 dce1ffaedf348f653020f5e8a91cdc2c285206b5fc0f3365987d81e73bdaf6f1 == 2d07b5b3f06d:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3/tmptnzgftfk/pyc-base-ocxvpkq8
BASE exit 0 | 70 ids | 2d07b5b3f06d | 70 passed, 0 skipped
rt110 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3/tmptnzgftfk/pyc-0-xr8ez9if
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt111 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3/tmptnzgftfk/pyc-1-j91aqi68
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt112 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3/tmptnzgftfk/pyc-2-1ajz0w28
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt113 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3/tmptnzgftfk/pyc-3-a1tramip
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt114 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3/tmptnzgftfk/pyc-4-8wz6izpn
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt115 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3/tmptnzgftfk/pyc-5-1l0g803z
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt116 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3/tmptnzgftfk/pyc-6-klz1extt
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt117 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3/tmptnzgftfk/pyc-7-ddsiryst
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt118 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3/tmptnzgftfk/pyc-8-l4sl2847
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt119 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3/tmptnzgftfk/pyc-9-55581jhe
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt120 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3/tmptnzgftfk/pyc-10-89e9g7io
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt121 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p3/tmptnzgftfk/pyc-11-k1a3mcvb
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 654dca61b5e3
ROWS 12
```

Mutant base: 70 ids at 2d07b5b3f06d
Mutant rows: 12

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| load_puts/call@+24.1:drop | rt110 | `int((~good).sum())` -> `(~good).sum()` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/test@+25.1:negate | rt111 | `dropped` -> `not dropped` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/cmp@+28.1:ge | rt112 | `pt.ask > 0` -> `pt.ask >= 0` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/cmp@+28.1:le | rt113 | `pt.ask > 0` -> `pt.ask <= 0` | KILLED | 3 ids, first test_load_puts_positive_delta, test_put_feasibility_cli_counts |
| load_puts/cmp@+28.2:gt | rt114 | `pt.bid >= 0` -> `pt.bid > 0` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/cmp@+28.2:lt | rt115 | `pt.bid >= 0` -> `pt.bid < 0` | KILLED | 3 ids, first test_load_puts_positive_delta, test_put_feasibility_cli_counts |
| load_puts/cmp@+28.3:gt | rt116 | `pt.ask >= pt.bid` -> `pt.ask > pt.bid` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/cmp@+28.3:lt | rt117 | `pt.ask >= pt.bid` -> `pt.ask < pt.bid` | KILLED | 3 ids, first test_load_puts_positive_delta, test_put_feasibility_cli_counts |
| load_puts/cmp@+29.1:ge | rt118 | `pt.delta > 0` -> `pt.delta >= 0` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/cmp@+29.1:le | rt119 | `pt.delta > 0` -> `pt.delta <= 0` | KILLED | 3 ids, first test_load_puts_positive_delta, test_put_feasibility_cli_counts |
| load_puts/call@+30.1:drop | rt120 | `int(pos.sum())` -> `pos.sum()` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/test@+31.1:negate | rt121 | `n_pos` -> `not n_pos` | KILLED | 1 ids, first test_load_puts_positive_delta |

Run 5 of 7, realtest rows part 4 (01:16:03-01:23:33 UTC): `python3 scripts/mutants.py --ref 2d07b5b --rows /tmp/scratchpad/i2-149-r1-dbigry6k/gen/rows_rt_p4.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4 --timeout 300`, runner exit 0. Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4
REF 2d07b5b = 2d07b5b3f06d82f68371e5bcd1cebeda9b1e3c89
FILE ccbot/realtest.py sha256 654dca61b5e362f6569dfa7cde8539323a7cc5bc6b26bae3c62fe283ca2b51fc == 2d07b5b3f06d:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 2d07b5b3f06d:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 2d07b5b3f06d:tests/conftest.py
FILE tests/test_realtest.py sha256 dce1ffaedf348f653020f5e8a91cdc2c285206b5fc0f3365987d81e73bdaf6f1 == 2d07b5b3f06d:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4/tmp1r_06snm/pyc-base-zsbhmz64
BASE exit 0 | 70 ids | 2d07b5b3f06d | 70 passed, 0 skipped
rt122 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4/tmp1r_06snm/pyc-0-f1kg2ve3
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt123 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4/tmp1r_06snm/pyc-1-51p79d8o
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt124 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4/tmp1r_06snm/pyc-2-e0yxlkyo
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt125 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4/tmp1r_06snm/pyc-3-gva3baz3
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt126 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4/tmp1r_06snm/pyc-4-p52kplgh
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt127 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4/tmp1r_06snm/pyc-5-ee0awcjj
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt128 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4/tmp1r_06snm/pyc-6-taze0itz
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt129 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4/tmp1r_06snm/pyc-7-f0ipl35m
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt130 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4/tmp1r_06snm/pyc-8-_k1guoqx
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt131 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4/tmp1r_06snm/pyc-9-5lw8x2fm
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt132 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4/tmp1r_06snm/pyc-10-x1jyseq6
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt133 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p4/tmp1r_06snm/pyc-11-u756yqpg
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
ROWS 12
```

Mutant base: 70 ids at 2d07b5b3f06d
Mutant rows: 12

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| put_feasibility/cmp@+7.1:lt | rt122 | `start <= d <= td.close.index[-1]` -> `start < d <= td.close.index[-1]` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+7.1:gt | rt123 | `start <= d <= td.close.index[-1]` -> `start > d <= td.close.index[-1]` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/cmp@+7.2:lt | rt124 | `start <= d <= td.close.index[-1]` -> `start <= d < td.close.index[-1]` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+7.2:gt | rt125 | `start <= d <= td.close.index[-1]` -> `start <= d > td.close.index[-1]` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/cmp@+12.1:in | rt126 | `d not in closes` -> `d in closes` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/or@+18.1:swap | rt127 | `picked is None or picked[0] not in set(g.expiration)` -> `picked is None and picked[0] not in set(g.expiration)` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/opnd@+18.1:drop | rt128 | `picked is None or picked[0] not in set(g.expiration)` -> `picked[0] not in set(g.expiration)` | KILLED | 1 ids, first test_put_feasibility_cli_counts |
| put_feasibility/cmp@+18.1:is-not | rt129 | `picked is None` -> `picked is not None` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/opnd@+18.2:drop | rt130 | `picked is None or picked[0] not in set(g.expiration)` -> `picked is None` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+18.2:in | rt131 | `picked[0] not in set(g.expiration)` -> `picked[0] in set(g.expiration)` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/cmp@+21.1:ne | rt132 | `g.expiration == picked[0]` -> `g.expiration != picked[0]` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+21.1:le | rt133 | `g.expiration == picked[0]` -> `g.expiration <= picked[0]` | KILLED | 1 ids, first test_put_feasibility_worked_example |

Run 6 of 7, realtest rows part 5 (01:23:37-01:31:00 UTC): `python3 scripts/mutants.py --ref 2d07b5b --rows /tmp/scratchpad/i2-149-r1-dbigry6k/gen/rows_rt_p5.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5 --timeout 300`, runner exit 0. Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5
REF 2d07b5b = 2d07b5b3f06d82f68371e5bcd1cebeda9b1e3c89
FILE ccbot/realtest.py sha256 654dca61b5e362f6569dfa7cde8539323a7cc5bc6b26bae3c62fe283ca2b51fc == 2d07b5b3f06d:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 2d07b5b3f06d:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 2d07b5b3f06d:tests/conftest.py
FILE tests/test_realtest.py sha256 dce1ffaedf348f653020f5e8a91cdc2c285206b5fc0f3365987d81e73bdaf6f1 == 2d07b5b3f06d:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5/tmpzrpzu76w/pyc-base-fcpps0ze
BASE exit 0 | 70 ids | 2d07b5b3f06d | 70 passed, 0 skipped
rt134 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5/tmpzrpzu76w/pyc-0-6p43pz9q
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt135 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5/tmpzrpzu76w/pyc-1-8wc05hn2
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt136 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5/tmpzrpzu76w/pyc-2-w2c8rel1
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt137 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5/tmpzrpzu76w/pyc-3-f8x_ege9
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt138 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5/tmpzrpzu76w/pyc-4-mz0u5r7h
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt139 SURVIVED | 0 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5/tmpzrpzu76w/pyc-5-ca79stzh
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt140 SURVIVED | 0 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5/tmpzrpzu76w/pyc-6-b6eqpf_o
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt141 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5/tmpzrpzu76w/pyc-7-i5koz6hy
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt142 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5/tmpzrpzu76w/pyc-8-kuhg7_8k
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt143 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5/tmpzrpzu76w/pyc-9-b7bkbcm2
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt144 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5/tmpzrpzu76w/pyc-10-4vwnne2f
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt145 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p5/tmpzrpzu76w/pyc-11-okrin996
    FAILED tests.test_realtest::test_main_spy_append
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_cli_writes_nothing
RESTORED ccbot/realtest.py sha256 654dca61b5e3
ROWS 12
```

Mutant base: 70 ids at 2d07b5b3f06d
Mutant rows: 12

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| put_feasibility/cmp@+21.1:ge | rt134 | `g.expiration == picked[0]` -> `g.expiration >= picked[0]` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+21.2:ge | rt135 | `g.bid > 0.0` -> `g.bid >= 0.0` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+21.2:le | rt136 | `g.bid > 0.0` -> `g.bid <= 0.0` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/cmp@+23.1:is-not | rt137 | `s is None` -> `s is not None` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/cmp@+25.1:ne | rt138 | `c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike...` -> `c["put_snap_days"] != c["no_close"] + c["no_expiry"] + c["no_strike...` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/cmp@+25.1:le | rt139 | `c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike...` -> `c["put_snap_days"] <= c["no_close"] + c["no_expiry"] + c["no_strike...` | SURVIVED | none |
| put_feasibility/cmp@+25.1:ge | rt140 | `c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike...` -> `c["put_snap_days"] >= c["no_close"] + c["no_expiry"] + c["no_strike...` | SURVIVED | none |
| put_feasibility/call@+27.1:drop | rt141 | `str(tried[0])` -> `tried[0]` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/test@+27.1:negate | rt142 | `if tried` -> `if not tried` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/call@+27.2:drop | rt143 | `str(tried[-1])` -> `tried[-1]` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/test@+27.2:negate | rt144 | `if tried` -> `if not tried` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| main/test@+10.1:negate | rt145 | `if a.tickers` -> `if not a.tickers` | KILLED | 3 ids, first test_main_spy_append, test_put_feasibility_cli_counts |

Run 7 of 7, realtest rows part 6 (01:31:04-01:38:57 UTC): `python3 scripts/mutants.py --ref 2d07b5b --rows /tmp/scratchpad/i2-149-r1-dbigry6k/gen/rows_rt_p6.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6 --timeout 300`, runner exit 0. Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6
REF 2d07b5b = 2d07b5b3f06d82f68371e5bcd1cebeda9b1e3c89
FILE ccbot/realtest.py sha256 654dca61b5e362f6569dfa7cde8539323a7cc5bc6b26bae3c62fe283ca2b51fc == 2d07b5b3f06d:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 2d07b5b3f06d:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 2d07b5b3f06d:tests/conftest.py
FILE tests/test_realtest.py sha256 dce1ffaedf348f653020f5e8a91cdc2c285206b5fc0f3365987d81e73bdaf6f1 == 2d07b5b3f06d:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-base-a62f694s
BASE exit 0 | 70 ids | 2d07b5b3f06d | 70 passed, 0 skipped
rt146 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-0-cjn74x20
    FAILED tests.test_realtest::test_main_spy_append
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_cli_writes_nothing
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt147 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-1-vgep83yi
    FAILED tests.test_realtest::test_main_spy_append
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt148 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-2-ijcsk2jt
    FAILED tests.test_realtest::test_main_spy_append
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt149 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-3-li5iizq0
    FAILED tests.test_realtest::test_main_spy_append
RESTORED ccbot/realtest.py sha256 654dca61b5e3
rt150 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-4-dlrzyvco
    FAILED tests.test_realtest::test_main_spy_append
RESTORED ccbot/realtest.py sha256 654dca61b5e3
m-loader-filter-removed KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-5-axn0btic
    FAILED tests.test_realtest::test_call_put_filter_collision
    FAILED tests.test_realtest::test_options_without_call_put
RESTORED ccbot/realtest.py sha256 654dca61b5e3
m-loader-nocol-default-call KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-6-rd5qt1sg
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_options_without_call_put
RESTORED ccbot/realtest.py sha256 654dca61b5e3
m-loader-empty-check KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-7-zo3cfw58
    FAILED tests.test_realtest::test_empty_options_file_no_check[gzip_of_nothing]
    FAILED tests.test_realtest::test_empty_options_file_no_check[zero_bytes]
    FAILED tests.test_realtest::test_real_options_calls_only
RESTORED ccbot/realtest.py sha256 654dca61b5e3
m-puts-values-any KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-8-6dqoj9sb
    FAILED tests.test_realtest::test_load_puts_bad_values
RESTORED ccbot/realtest.py sha256 654dca61b5e3
m-puts-empty-none KILLED | 4 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-9-tg7ekaz5
    FAILED tests.test_realtest::test_drop_input[puts_empty]
    FAILED tests.test_realtest::test_load_puts_empty[gzip_of_nothing]
    FAILED tests.test_realtest::test_load_puts_empty[header_only]
    FAILED tests.test_realtest::test_load_puts_empty[zero_bytes]
RESTORED ccbot/realtest.py sha256 654dca61b5e3
m-feas-no-early-return KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-10-wze_9hn6
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_cli_writes_nothing
RESTORED ccbot/realtest.py sha256 654dca61b5e3
m-feas-spy-append KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-11-vnkq2oar
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_cli_writes_nothing
RESTORED ccbot/realtest.py sha256 654dca61b5e3
m-drop-else KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r1-dbigry6k/mut3-rt-p6/tmpfbk32q92/pyc-12-v1dr93l3
    FAILED tests.test_realtest::test_drop_input[puts]
RESTORED tests/test_realtest.py sha256 dce1ffaedf34
ROWS 13
```

Mutant base: 70 ids at 2d07b5b3f06d
Mutant rows: 13

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| main/test@+11.1:negate | rt146 | `a.put_feasibility` -> `not a.put_feasibility` | KILLED | 3 ids, first test_main_spy_append, test_put_feasibility_cli_counts |
| main/and@+24.1:swap | rt147 | `"SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()` -> `"SPY" not in tks or (Path(a.data) / "prices" / "SPY.csv").exists()` | KILLED | 1 ids, first test_main_spy_append |
| main/opnd@+24.1:drop | rt148 | `"SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()` -> `(Path(a.data) / "prices" / "SPY.csv").exists()` | KILLED | 1 ids, first test_main_spy_append |
| main/cmp@+24.1:in | rt149 | `"SPY" not in tks` -> `"SPY" in tks` | KILLED | 1 ids, first test_main_spy_append |
| main/opnd@+24.2:drop | rt150 | `"SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()` -> `"SPY" not in tks` | KILLED | 1 ids, first test_main_spy_append |
| m-loader-filter-removed | m-loader-filter-removed | `oc = oc[calls]` -> `(removed)` | KILLED | 2 ids, first test_call_put_filter_collision, test_options_without_call_put |
| m-loader-nocol-default-call | m-loader-nocol-default-call | `if "call_put" not in oc.columns:\n            raise ValueError(REAL...` -> `if "call_put" not in oc.columns:\n            oc["call_put"] = "Call"` | KILLED | 2 ids, first test_drop_input[options_call_put], test_options_without_call_put |
| m-loader-empty-check | m-loader-empty-check | `chain, quotes, dropped = {}, {}, 0\n    if not oc.empty:` -> `chain, quotes, dropped = {}, {}, 0\n    if "call_put" not in oc.col...` | KILLED | 3 ids, first test_empty_options_file_no_check[gzip_of_nothing], test_empty_options_file_no_check[zero_bytes] |
| m-puts-values-any | m-puts-values-any | `if vals != [PUT_VALUE]:` -> `if PUT_VALUE not in vals:` | KILLED | 1 ids, first test_load_puts_bad_values |
| m-puts-empty-none | m-puts-empty-none | `if pt.empty:\n        raise ValueError(REALTEST_MISSING["puts_empty...` -> `if pt.empty:\n        return PutData({}, {}, 0, 0, [])` | KILLED | 4 ids, first test_drop_input[puts_empty], test_load_puts_empty[gzip_of_nothing] |
| m-feas-no-early-return | m-feas-no-early-return | `print(f"{tk} n/a: {e}", flush=True)\n        return` -> `print(f"{tk} n/a: {e}", flush=True)` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_cli_writes_nothing |
| m-feas-spy-append | m-feas-spy-append | `if a.put_feasibility:` -> `if "SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exist...` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_cli_writes_nothing |
| m-drop-else | m-drop-else | `elif kind == "puts":                                               ...` -> `(removed)` | KILLED | 1 ids, first test_drop_input[puts] |

Survivors: 6 SURVIVED rows (fr008, fr024, fr026, rt090, rt139, rt140), each with a column-0 `equivalent:` line below; every 04 mutant id is KILLED. No other row survived.

equivalent: sql/cmp@+8.2:ge `i` runs over `range(tries)`, so `i <= tries - 1` on every pass and `i >= tries - 1` is true exactly when `i == tries - 1` is (unchanged retry line).
equivalent: verify_pair/opnd@+7.1:drop dropping `isinstance(e, RuntimeError)` changes the result only for an exception that is not a RuntimeError but whose text starts with `unexpected response: `. Everything `sql()` can raise besides RuntimeError (json.JSONDecodeError from `json.loads`, AttributeError from `.get` on a non-object reply, UnicodeDecodeError, a ValueError from urllib for a bad URL) carries Python's own message, none of which starts with that text; only `sql()`'s own RuntimeErrors do.
equivalent: verify_pair/call@+7.1:lstrip `.lstrip()` changes the test only for a message with leading whitespace. The RuntimeErrors `sql()`/`get()` raise start with `unexpected response: `, `failed after ` or `<db>: `, never with whitespace.
equivalent: load_ticker/call@+59.1:drop `n_other` is used only in `if n_other:` and in an f-string; numpy's int64 from `.sum()` has the same truth value and prints the same digits as `int()` of it (`f"{numpy.int64(3)}" == "3"`).
equivalent: put_feasibility/cmp@+25.1:le every snapshot day adds 1 to exactly one counter (`no_close` then `continue`, `no_expiry` then `continue`, else `no_strike` or `put_in_tolerance`), so `put_snap_days` always equals the sum and `<=` is true whenever `==` is; the assert never fires on either side (rt138, `!=`, is KILLED: it fires on every call).
equivalent: put_feasibility/cmp@+25.1:ge the same partition as put_feasibility/cmp@+25.1:le: the two sides are always equal, so `>=` and `==` are both always true.

### Compound checks (conjuncts.py, item 125)

Windows: `load_ticker --lines 199-229` is its whole options block (from `oc = _read(...)` to the `quotes` comprehension); every other target is the whole function. Each listing (run at 2d07b5b; the code is afbdc41's) and its `--check work/149/05-build-report.md`:

```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py sql
sql/or@+8.1:swap "deadline exceeded" not in str(d.get("query_execution_message")) or i == tries - 1
sql/opnd@+8.1:drop "deadline exceeded" not in str(d.get("query_execution_message"))
sql/cmp@+8.1:in "deadline exceeded" not in str(d.get("query_execution_message"))
sql/call@+8.1:drop str(d.get("query_execution_message"))
sql/opnd@+8.2:drop i == tries - 1
sql/cmp@+8.2:ne i == tries - 1
sql/cmp@+8.2:le i == tries - 1
sql/cmp@+8.2:ge i == tries - 1
sql/test@+12.1:negate strict
sql/call@+13.1:drop str(d.get("sql_query"))
sql/cmp@+14.1:eq st != "Success"
sql/cmp@+16.1:eq _norm_sql(echo) != _norm_sql(q)
sql/cmp@+16.1:lt _norm_sql(echo) != _norm_sql(q)
sql/cmp@+16.1:gt _norm_sql(echo) != _norm_sql(q)
sql/not@+18.1:drop not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/and@+18.1:swap isinstance(rows, list) and all(isinstance(r, dict) for r in rows)
sql/opnd@+18.1:drop isinstance(rows, list)
sql/opnd@+18.2:drop all(isinstance(r, dict) for r in rows)
sql/cmp@+20.1:in d.get("query_execution_status") not in ("Success", "RowLimit")
sql/or@+23.1:swap d.get("rows", []) or []
sql/opnd@+23.1:drop d.get("rows", [])
sql/opnd@+23.2:drop []
NOT LISTED other-call 25
NOT LISTED subscript 1
NOT LISTED binop 7
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 22
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py sql --check work/149/05-build-report.md
sql/or@+8.1:swap "deadline exceeded" not in str(d.get("query_execution_message")) or i == tries - 1
sql/opnd@+8.1:drop "deadline exceeded" not in str(d.get("query_execution_message"))
sql/cmp@+8.1:in "deadline exceeded" not in str(d.get("query_execution_message"))
sql/call@+8.1:drop str(d.get("query_execution_message"))
sql/opnd@+8.2:drop i == tries - 1
sql/cmp@+8.2:ne i == tries - 1
sql/cmp@+8.2:le i == tries - 1
sql/cmp@+8.2:ge i == tries - 1
sql/test@+12.1:negate strict
sql/call@+13.1:drop str(d.get("sql_query"))
sql/cmp@+14.1:eq st != "Success"
sql/cmp@+16.1:eq _norm_sql(echo) != _norm_sql(q)
sql/cmp@+16.1:lt _norm_sql(echo) != _norm_sql(q)
sql/cmp@+16.1:gt _norm_sql(echo) != _norm_sql(q)
sql/not@+18.1:drop not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/and@+18.1:swap isinstance(rows, list) and all(isinstance(r, dict) for r in rows)
sql/opnd@+18.1:drop isinstance(rows, list)
sql/opnd@+18.2:drop all(isinstance(r, dict) for r in rows)
sql/cmp@+20.1:in d.get("query_execution_status") not in ("Success", "RowLimit")
sql/or@+23.1:swap d.get("rows", []) or []
sql/opnd@+23.1:drop d.get("rows", [])
sql/opnd@+23.2:drop []
NOT LISTED other-call 25
NOT LISTED subscript 1
NOT LISTED binop 7
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 22
CHECK 22 of 22 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py verify_pair
verify_pair/and@+7.1:swap isinstance(e, RuntimeError) and str(e).startswith(UNEXPECTED)
verify_pair/opnd@+7.1:drop isinstance(e, RuntimeError)
verify_pair/opnd@+7.2:drop str(e).startswith(UNEXPECTED)
verify_pair/call@+7.1:lstrip str(e).startswith(UNEXPECTED)
verify_pair/call@+7.2:drop str(e)
verify_pair/call@+8.1:drop str(e)
verify_pair/not@+11.1:drop not rows
verify_pair/test@+13.1:negate any(set(r) != VERIFY_KEYS for r in rows)
verify_pair/cmp@+13.1:eq set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:lt set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:gt set(r) != VERIFY_KEYS
verify_pair/cmp@+16.1:eq set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:lt set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:gt set(g) != {"Call", PUT_VALUE}
verify_pair/call@+21.1:drop float(g[cp]["dmin"])
verify_pair/call@+21.2:drop float(g[cp]["dmax"])
verify_pair/and@+22.1:swap math.isfinite(lo) and math.isfinite(hi)
verify_pair/opnd@+22.1:drop math.isfinite(lo)
verify_pair/opnd@+22.2:drop math.isfinite(hi)
verify_pair/not@+25.1:drop not ok
verify_pair/cmp@+29.1:le clo < 0
verify_pair/cmp@+29.1:ge clo < 0
verify_pair/cmp@+31.1:ge chi > 1
verify_pair/cmp@+31.1:le chi > 1
verify_pair/cmp@+33.1:ge phi > 0
verify_pair/cmp@+33.1:le phi > 0
verify_pair/cmp@+35.1:le plo < -1
verify_pair/cmp@+35.1:ge plo < -1
NOT LISTED other-call 15
NOT LISTED subscript 16
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 28
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py verify_pair --check work/149/05-build-report.md
verify_pair/and@+7.1:swap isinstance(e, RuntimeError) and str(e).startswith(UNEXPECTED)
verify_pair/opnd@+7.1:drop isinstance(e, RuntimeError)
verify_pair/opnd@+7.2:drop str(e).startswith(UNEXPECTED)
verify_pair/call@+7.1:lstrip str(e).startswith(UNEXPECTED)
verify_pair/call@+7.2:drop str(e)
verify_pair/call@+8.1:drop str(e)
verify_pair/not@+11.1:drop not rows
verify_pair/test@+13.1:negate any(set(r) != VERIFY_KEYS for r in rows)
verify_pair/cmp@+13.1:eq set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:lt set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:gt set(r) != VERIFY_KEYS
verify_pair/cmp@+16.1:eq set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:lt set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:gt set(g) != {"Call", PUT_VALUE}
verify_pair/call@+21.1:drop float(g[cp]["dmin"])
verify_pair/call@+21.2:drop float(g[cp]["dmax"])
verify_pair/and@+22.1:swap math.isfinite(lo) and math.isfinite(hi)
verify_pair/opnd@+22.1:drop math.isfinite(lo)
verify_pair/opnd@+22.2:drop math.isfinite(hi)
verify_pair/not@+25.1:drop not ok
verify_pair/cmp@+29.1:le clo < 0
verify_pair/cmp@+29.1:ge clo < 0
verify_pair/cmp@+31.1:ge chi > 1
verify_pair/cmp@+31.1:le chi > 1
verify_pair/cmp@+33.1:ge phi > 0
verify_pair/cmp@+33.1:le phi > 0
verify_pair/cmp@+35.1:le plo < -1
verify_pair/cmp@+35.1:ge plo < -1
NOT LISTED other-call 15
NOT LISTED subscript 16
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 28
CHECK 28 of 28 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py fetch_puts
fetch_puts/and@+4.1:swap ppath.exists() and not force
fetch_puts/opnd@+4.1:drop ppath.exists()
fetch_puts/opnd@+4.2:drop not force
fetch_puts/not@+4.1:drop not force
fetch_puts/call@+12.1:drop int(sql("options", f"SELECT COUNT(*) AS n FROM option_chain {where}", strict=True)[0]["n"])
fetch_puts/cmp@+13.1:eq n != len(part)
fetch_puts/cmp@+13.1:lt n != len(part)
fetch_puts/cmp@+13.1:gt n != len(part)
fetch_puts/test@+17.1:negate rows
fetch_puts/cmp@+21.1:ge calls > 0
fetch_puts/cmp@+21.1:le calls > 0
NOT LISTED other-call 15
NOT LISTED subscript 2
NOT LISTED binop 4
NOT LISTED augassign 1
NOT LISTED int-constant 3
CONJUNCTS 11
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py fetch_puts --check work/149/05-build-report.md
fetch_puts/and@+4.1:swap ppath.exists() and not force
fetch_puts/opnd@+4.1:drop ppath.exists()
fetch_puts/opnd@+4.2:drop not force
fetch_puts/not@+4.1:drop not force
fetch_puts/call@+12.1:drop int(sql("options", f"SELECT COUNT(*) AS n FROM option_chain {where}", strict=True)[0]["n"])
fetch_puts/cmp@+13.1:eq n != len(part)
fetch_puts/cmp@+13.1:lt n != len(part)
fetch_puts/cmp@+13.1:gt n != len(part)
fetch_puts/test@+17.1:negate rows
fetch_puts/cmp@+21.1:ge calls > 0
fetch_puts/cmp@+21.1:le calls > 0
NOT LISTED other-call 15
NOT LISTED subscript 2
NOT LISTED binop 4
NOT LISTED augassign 1
NOT LISTED int-constant 3
CONJUNCTS 11
CHECK 11 of 11 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py parse_dtb3
parse_dtb3/cmp@+4.1:eq lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:lt lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:gt lines[0] != DTB3_HEADER
parse_dtb3/not@+8.1:drop not ln
parse_dtb3/cmp@+11.1:eq len(f) != 2
parse_dtb3/cmp@+11.1:lt len(f) != 2
parse_dtb3/cmp@+11.1:gt len(f) != 2
parse_dtb3/not@+17.1:drop not d > prev
parse_dtb3/cmp@+17.1:ge d > prev
parse_dtb3/cmp@+17.1:le d > prev
parse_dtb3/cmp@+20.1:not-in f[1] in ("", ".")
parse_dtb3/call@+24.1:drop float(f[1])
parse_dtb3/not@+27.1:drop not ok
parse_dtb3/not@+30.1:drop not rows
NOT LISTED other-call 14
NOT LISTED subscript 13
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 16
CONJUNCTS 14
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py parse_dtb3 --check work/149/05-build-report.md
parse_dtb3/cmp@+4.1:eq lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:lt lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:gt lines[0] != DTB3_HEADER
parse_dtb3/not@+8.1:drop not ln
parse_dtb3/cmp@+11.1:eq len(f) != 2
parse_dtb3/cmp@+11.1:lt len(f) != 2
parse_dtb3/cmp@+11.1:gt len(f) != 2
parse_dtb3/not@+17.1:drop not d > prev
parse_dtb3/cmp@+17.1:ge d > prev
parse_dtb3/cmp@+17.1:le d > prev
parse_dtb3/cmp@+20.1:not-in f[1] in ("", ".")
parse_dtb3/call@+24.1:drop float(f[1])
parse_dtb3/not@+27.1:drop not ok
parse_dtb3/not@+30.1:drop not rows
NOT LISTED other-call 14
NOT LISTED subscript 13
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 16
CONJUNCTS 14
CHECK 14 of 14 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py main
main/test@+8.1:negate a.verify_puts
main/not@+13.1:drop not sch.exists()
main/or@+16.1:swap not bxm.exists() or a.force
main/opnd@+16.1:drop not bxm.exists()
main/not@+16.1:drop not bxm.exists()
main/opnd@+16.2:drop a.force
main/call@+20.1:drop t.strip()
main/call@+20.2:drop t.strip()
main/test@+35.1:negate failed
main/test@+36.1:negate failed
NOT LISTED other-call 32
NOT LISTED subscript 0
NOT LISTED binop 4
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 10
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py main --check work/149/05-build-report.md
main/test@+8.1:negate a.verify_puts
main/not@+13.1:drop not sch.exists()
main/or@+16.1:swap not bxm.exists() or a.force
main/opnd@+16.1:drop not bxm.exists()
main/not@+16.1:drop not bxm.exists()
main/opnd@+16.2:drop a.force
main/call@+20.1:drop t.strip()
main/call@+20.2:drop t.strip()
main/test@+35.1:negate failed
main/test@+36.1:negate failed
NOT LISTED other-call 32
NOT LISTED subscript 0
NOT LISTED binop 4
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 10
UNKNOWN main/test@+10.1:negate
UNKNOWN main/test@+11.1:negate
UNKNOWN main/and@+24.1:swap
UNKNOWN main/opnd@+24.1:drop
UNKNOWN main/cmp@+24.1:in
UNKNOWN main/opnd@+24.2:drop
CHECK 10 of 10 listed covered, 0 missing, 6 unknown
(exit 1)
```

```
$ python3 scripts/conjuncts.py ccbot/realtest.py load_ticker --lines 199-229
load_ticker/cmp@+52.1:is-not oc is None
load_ticker/not@+55.1:drop not oc.empty
load_ticker/cmp@+56.1:in "call_put" not in oc.columns
load_ticker/cmp@+58.1:ne oc["call_put"] == "Call"
load_ticker/call@+59.1:drop int((~calls).sum())
load_ticker/test@+60.1:negate n_other
load_ticker/cmp@+72.1:ge oc.iv > 0
load_ticker/cmp@+72.1:le oc.iv > 0
load_ticker/call@+73.1:drop int((~good).sum())
load_ticker/test@+74.1:negate dropped
load_ticker/cmp@+77.1:ge oc.ask > 0
load_ticker/cmp@+77.1:le oc.ask > 0
load_ticker/cmp@+77.2:gt oc.bid >= 0
load_ticker/cmp@+77.2:lt oc.bid >= 0
load_ticker/cmp@+77.3:gt oc.ask >= oc.bid
load_ticker/cmp@+77.3:lt oc.ask >= oc.bid
NOT LISTED other-call 30
NOT LISTED subscript 13
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 16
$ python3 scripts/conjuncts.py ccbot/realtest.py load_ticker --lines 199-229 --check work/149/05-build-report.md
load_ticker/cmp@+52.1:is-not oc is None
load_ticker/not@+55.1:drop not oc.empty
load_ticker/cmp@+56.1:in "call_put" not in oc.columns
load_ticker/cmp@+58.1:ne oc["call_put"] == "Call"
load_ticker/call@+59.1:drop int((~calls).sum())
load_ticker/test@+60.1:negate n_other
load_ticker/cmp@+72.1:ge oc.iv > 0
load_ticker/cmp@+72.1:le oc.iv > 0
load_ticker/call@+73.1:drop int((~good).sum())
load_ticker/test@+74.1:negate dropped
load_ticker/cmp@+77.1:ge oc.ask > 0
load_ticker/cmp@+77.1:le oc.ask > 0
load_ticker/cmp@+77.2:gt oc.bid >= 0
load_ticker/cmp@+77.2:lt oc.bid >= 0
load_ticker/cmp@+77.3:gt oc.ask >= oc.bid
load_ticker/cmp@+77.3:lt oc.ask >= oc.bid
NOT LISTED other-call 30
NOT LISTED subscript 13
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 16
CHECK 16 of 16 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py ccbot/realtest.py load_puts
load_puts/cmp@+6.1:is-not pt is None
load_puts/test@+8.1:negate pt.empty
load_puts/cmp@+10.1:not-in "call_put" in pt.columns
load_puts/cmp@+11.1:eq vals != [PUT_VALUE]
load_puts/cmp@+11.1:lt vals != [PUT_VALUE]
load_puts/cmp@+11.1:gt vals != [PUT_VALUE]
load_puts/cmp@+23.1:ge pt.iv > 0
load_puts/cmp@+23.1:le pt.iv > 0
load_puts/call@+24.1:drop int((~good).sum())
load_puts/test@+25.1:negate dropped
load_puts/cmp@+28.1:ge pt.ask > 0
load_puts/cmp@+28.1:le pt.ask > 0
load_puts/cmp@+28.2:gt pt.bid >= 0
load_puts/cmp@+28.2:lt pt.bid >= 0
load_puts/cmp@+28.3:gt pt.ask >= pt.bid
load_puts/cmp@+28.3:lt pt.ask >= pt.bid
load_puts/cmp@+29.1:ge pt.delta > 0
load_puts/cmp@+29.1:le pt.delta > 0
load_puts/call@+30.1:drop int(pos.sum())
load_puts/test@+31.1:negate n_pos
NOT LISTED other-call 37
NOT LISTED subscript 14
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 20
$ python3 scripts/conjuncts.py ccbot/realtest.py load_puts --check work/149/05-build-report.md
load_puts/cmp@+6.1:is-not pt is None
load_puts/test@+8.1:negate pt.empty
load_puts/cmp@+10.1:not-in "call_put" in pt.columns
load_puts/cmp@+11.1:eq vals != [PUT_VALUE]
load_puts/cmp@+11.1:lt vals != [PUT_VALUE]
load_puts/cmp@+11.1:gt vals != [PUT_VALUE]
load_puts/cmp@+23.1:ge pt.iv > 0
load_puts/cmp@+23.1:le pt.iv > 0
load_puts/call@+24.1:drop int((~good).sum())
load_puts/test@+25.1:negate dropped
load_puts/cmp@+28.1:ge pt.ask > 0
load_puts/cmp@+28.1:le pt.ask > 0
load_puts/cmp@+28.2:gt pt.bid >= 0
load_puts/cmp@+28.2:lt pt.bid >= 0
load_puts/cmp@+28.3:gt pt.ask >= pt.bid
load_puts/cmp@+28.3:lt pt.ask >= pt.bid
load_puts/cmp@+29.1:ge pt.delta > 0
load_puts/cmp@+29.1:le pt.delta > 0
load_puts/call@+30.1:drop int(pos.sum())
load_puts/test@+31.1:negate n_pos
NOT LISTED other-call 37
NOT LISTED subscript 14
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 20
CHECK 20 of 20 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py ccbot/realtest.py put_feasibility
put_feasibility/cmp@+7.1:lt start <= d <= td.close.index[-1]
put_feasibility/cmp@+7.1:gt start <= d <= td.close.index[-1]
put_feasibility/cmp@+7.2:lt start <= d <= td.close.index[-1]
put_feasibility/cmp@+7.2:gt start <= d <= td.close.index[-1]
put_feasibility/cmp@+12.1:in d not in closes
put_feasibility/or@+18.1:swap picked is None or picked[0] not in set(g.expiration)
put_feasibility/opnd@+18.1:drop picked is None
put_feasibility/cmp@+18.1:is-not picked is None
put_feasibility/opnd@+18.2:drop picked[0] not in set(g.expiration)
put_feasibility/cmp@+18.2:in picked[0] not in set(g.expiration)
put_feasibility/cmp@+21.1:ne g.expiration == picked[0]
put_feasibility/cmp@+21.1:le g.expiration == picked[0]
put_feasibility/cmp@+21.1:ge g.expiration == picked[0]
put_feasibility/cmp@+21.2:ge g.bid > 0.0
put_feasibility/cmp@+21.2:le g.bid > 0.0
put_feasibility/cmp@+23.1:is-not s is None
put_feasibility/cmp@+25.1:ne c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+25.1:le c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+25.1:ge c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/call@+27.1:drop str(tried[0])
put_feasibility/test@+27.1:negate tried
put_feasibility/call@+27.2:drop str(tried[-1])
put_feasibility/test@+27.2:negate tried
NOT LISTED other-call 16
NOT LISTED subscript 23
NOT LISTED binop 7
NOT LISTED augassign 3
NOT LISTED int-constant 15
CONJUNCTS 23
$ python3 scripts/conjuncts.py ccbot/realtest.py put_feasibility --check work/149/05-build-report.md
put_feasibility/cmp@+7.1:lt start <= d <= td.close.index[-1]
put_feasibility/cmp@+7.1:gt start <= d <= td.close.index[-1]
put_feasibility/cmp@+7.2:lt start <= d <= td.close.index[-1]
put_feasibility/cmp@+7.2:gt start <= d <= td.close.index[-1]
put_feasibility/cmp@+12.1:in d not in closes
put_feasibility/or@+18.1:swap picked is None or picked[0] not in set(g.expiration)
put_feasibility/opnd@+18.1:drop picked is None
put_feasibility/cmp@+18.1:is-not picked is None
put_feasibility/opnd@+18.2:drop picked[0] not in set(g.expiration)
put_feasibility/cmp@+18.2:in picked[0] not in set(g.expiration)
put_feasibility/cmp@+21.1:ne g.expiration == picked[0]
put_feasibility/cmp@+21.1:le g.expiration == picked[0]
put_feasibility/cmp@+21.1:ge g.expiration == picked[0]
put_feasibility/cmp@+21.2:ge g.bid > 0.0
put_feasibility/cmp@+21.2:le g.bid > 0.0
put_feasibility/cmp@+23.1:is-not s is None
put_feasibility/cmp@+25.1:ne c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+25.1:le c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+25.1:ge c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/call@+27.1:drop str(tried[0])
put_feasibility/test@+27.1:negate tried
put_feasibility/call@+27.2:drop str(tried[-1])
put_feasibility/test@+27.2:negate tried
NOT LISTED other-call 16
NOT LISTED subscript 23
NOT LISTED binop 7
NOT LISTED augassign 3
NOT LISTED int-constant 15
CONJUNCTS 23
CHECK 23 of 23 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py ccbot/realtest.py main
main/test@+10.1:negate a.tickers
main/test@+11.1:negate a.put_feasibility
main/and@+24.1:swap "SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()
main/opnd@+24.1:drop "SPY" not in tks
main/cmp@+24.1:in "SPY" not in tks
main/opnd@+24.2:drop (Path(a.data) / "prices" / "SPY.csv").exists()
NOT LISTED other-call 32
NOT LISTED subscript 13
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 8
CONJUNCTS 6
$ python3 scripts/conjuncts.py ccbot/realtest.py main --check work/149/05-build-report.md
main/test@+10.1:negate a.tickers
main/test@+11.1:negate a.put_feasibility
main/and@+24.1:swap "SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()
main/opnd@+24.1:drop "SPY" not in tks
main/cmp@+24.1:in "SPY" not in tks
main/opnd@+24.2:drop (Path(a.data) / "prices" / "SPY.csv").exists()
NOT LISTED other-call 32
NOT LISTED subscript 13
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 8
CONJUNCTS 6
UNKNOWN main/test@+8.1:negate
UNKNOWN main/not@+13.1:drop
UNKNOWN main/or@+16.1:swap
UNKNOWN main/opnd@+16.1:drop
UNKNOWN main/not@+16.1:drop
UNKNOWN main/opnd@+16.2:drop
UNKNOWN main/call@+20.1:drop
UNKNOWN main/call@+20.2:drop
UNKNOWN main/test@+35.1:negate
UNKNOWN main/test@+36.1:negate
CHECK 6 of 6 listed covered, 0 missing, 10 unknown
(exit 1)
```

NOT LISTED kinds (n > 0), per target; none gets a hand row, for the reason given:
- `sql` other-call 25, subscript 1, binop 7, int-constant 7: the new calls are `_norm_sql` (pinned by v10b: `"q;"`, `"  q "` accepted, `"q;;"` rejected), `str(...)`/`isinstance`/`all` (keyed as call/opnd rows fr010, fr015-fr018) and the error texts; `echo[:80]` (the one new subscript) only shortens a message. Binops and int constants are on the unchanged URL/retry lines (`10 * (i + 1)`, `tries - 1`, `0.4`), now pinned by `test_deadline_retry_unchanged` (sleeps `[10, 20, 30]`).
- `verify_pair` other-call 15, subscript 16, int-constant 4: the subscripts are `g[cp]["dmin"]`-style reads into reason texts, each pinned by an exact reason assertion (v3, v7, v11); the int constants are the bounds 0, 1, -1 keyed as cmp rows fr043-fr050 and m-call-dmin/m-call-dmax/m-put-dmax-lt/m-put-dmin.
- `fetch_puts` other-call 15, subscript 2, binop 4, augassign 1, int-constant 3: `[0]["n"]` and `int(...)` are pinned by v18 (both COUNT legs) and the 1,437-row paging test; `rows += part` by `test_puts_paged_with_count` (total 1437); the window constants 5/80/20 are the calls query's, pinned word for word by v5.
- `parse_dtb3` other-call 14, subscript 13, augassign 1, int-constant 16: `lines[0]`, `f[0]`, `f[1]` and the text caps `[:80]`/`[:20]` feed exact error texts (v8b-v8f); `blank += 1` is pinned by v8 (`2 blank skipped`).
- `main` (fetch_real_data) other-call 32, binop 4, int-constant 4: unchanged lines except the `--verify-puts` argument (v15: verify runs alone) and the rates block (v8-v8g); the binops build SOURCES.json and the FAILED line (pinned by `FAILED: X` / `ALL OK`).
- `load_ticker` (lines 199-229) other-call 30, subscript 13, binop 6, int-constant 5: the new `oc["call_put"]`, `oc[calls]` and `(~calls).sum()` are pinned by f1 (`1 non-call rows dropped`, equal chain and quotes) and m-loader-filter-removed; the rest are the unchanged frame build and filters, whose filters are keyed (rt092-rt101).
- `load_puts` other-call 37, subscript 14, binop 6, int-constant 5: the same frame build as load_ticker (copied); the filters are keyed (rt108-rt121) and f3 pins every kept strike and both counts.
- `put_feasibility` other-call 16, subscript 23, binop 7, augassign 3, int-constant 15: `c[...] += 1` and `c["put_monthly_quoted"]` are pinned by f5's whole-dict equality; `timedelta(days=90)` and `[-1]` (last close, last day) by f5's last-close leg; `-cfg["target_delta"]` by f5's same-strike assertion.
- `main` (realtest) other-call 32, subscript 13, binop 5, int-constant 8: the header's config reads are pinned by f9's exact header text; the `n/a` line by f9; the unchanged SPY lines by `test_main_spy_append`.

Same-prefix gap (Deviations 1): scripts/fetch_real_data.py and ccbot/realtest.py both have a target named `main`, so both listings use the prefix `main/`. Each `main --check` above therefore names the other file's `main/` rows as UNKNOWN and exits 1; MISSING is 0 for both. That is the known gap in conjuncts.py's docstring ("two files with one function name share a key prefix"); written back to I1.

## Test output (round 2, pasted)

### Round 2 build
Send-back: work/149/06-verification.md round 1 (I3 FAIL, cc53d41): F-1, F-2, advisories A-1 to A-3. Plan: work/149/04-build-plan.md `## Round 2` (I1, FIT WITH CHANGES, 418e4f6). Branch claude/wheel-realtest-147, HEAD at round 2 start `418e4f6`. Scratch dir (mkdtemp, I2 round 2): /tmp/scratchpad/i2-149-r2-a85qm4n9; worktrees only inside it (`git worktree add --detach`); no `git stash` was run.

Changes made (round 2), as 04 `## Round 2` R2 Files 1-4 say:
- scripts/fetch_real_data.py:
  - F-1: new `run_fetch(a)` just above `main`, holding fetcher `main`'s body from `if a.verify_puts:` to `return 1 if failed else 0`, moved without change, with the planned docstring. `main(argv=None)` keeps the parser lines and ends `return run_fetch(ap.parse_args(argv))`. Fetcher `main` now has no key; `run_fetch` is the conjuncts target.
  - F-2: `class UnexpectedResponse(RuntimeError)` with the planned docstring. The three strict raises in `sql` and the new count raise in `fetch_puts` raise it with the same texts. `verify_pair`: `except UnexpectedResponse as e: return False, [], str(e)` then `except Exception as e:` -> `request failed: <class>`; no text test is left.
  - A-2: strict rows check is `if rows is not None and not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows)):` with the planned comment; the docstring says absent/null rows is an empty page. `fetch_puts`: `cnt = sql(... COUNT(*) ..., strict=True)`, `if len(cnt) != 1: raise UnexpectedResponse(f"{UNEXPECTED}count rows {len(cnt)}")`, `n = int(cnt[0]["n"])`.
  - A-3: `verify_puts` catches ValueError from `_verify_dates` per spec and adds `<spec>: bad spec`; `_verify_dates` still raises.
  - Module docstring: the two planned sentences (bad spec; absent/null rows = empty page that must match COUNT(*) (0), COUNT reply must have exactly one row).
- ccbot/realtest.py, `put_feasibility` only (A-1): `last = td.close.index[-1]`; `days` uses `start <= d <= last`; `after = sum(1 for d in pd_.chain if start <= d and d > last)`; `c["put_days_after_last_close"] = after` right after `put_monthly_quoted`, so the key order is put_snap_days, no_close, no_expiry, no_strike, put_in_tolerance, put_monthly_quoted, put_days_after_last_close, rows_dropped, positive_delta, first, last. The partition `assert` is unchanged; docstring sentence added. `main` and `load_ticker` are not touched (`git diff -U0 418e4f6 -- ccbot/realtest.py` has three hunks, new lines 304-307, 309-310 and 328, all inside `put_feasibility`).
- tests/test_fetch_real_data.py: type asserts `type(e.value) is fr.UnexpectedResponse` in test_strict_echo_show_tables, test_strict_status_rowlimit, test_echo_normalisation (`as e` added where `match=` had none); bad-rows list now `("abc", [["a"]], [1, 2], "", 0, {})`; new test_strict_rows_absent_is_empty; test_verify_no_rows leg with no `rows` key; test_verify_request_failed legs (a), (b), (c); new test_verify_bad_spec; new test_puts_rows_absent legs (i)-(iv) as planned, plus leg (v) (Deviations, round 2). Leg (i)'s calls count is 1: `_seed(calls=["2024-01-02"])` writes one data row.
- tests/test_realtest.py, f5: `put_days_after_last_close=0` in the first dict, `list(c)[:7]` ending in the new key, closes[:3] leg `== 0`, td2 leg `== 2`, new td2 start-2024-01-04 leg `(1, 0)` for (after, put_snap_days). f9b not edited.

File listing (items 123/128), from the repo root before the round 2 build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M ccbot/realtest.py
 M scripts/fetch_real_data.py
 M tests/test_fetch_real_data.py
 M tests/test_realtest.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
4
$ git diff --stat
 ccbot/realtest.py             |  10 +++--
 scripts/fetch_real_data.py    |  62 +++++++++++++++++---------
 tests/test_fetch_real_data.py | 100 +++++++++++++++++++++++++++++++++++++++---
 tests/test_realtest.py        |  10 +++--
 4 files changed, 149 insertions(+), 33 deletions(-)
```
All 4 listed paths were made by this round; no listed path from another item. Log field: `4 files changed`. (The `+100` above is before leg (v)'s 5 lines were added; the count is the same 4 files.)

Connectivity (round 2):
- [x] every new function/rule is used: `UnexpectedResponse` <- raised in `sql` (3) and `fetch_puts` (1), caught in `verify_pair`; `run_fetch` <- `main`; `put_days_after_last_close` <- printed by `realtest.main --put-feasibility` (the `k=v` join of the dict; f9b compares the whole line).
- [x] every input has a source, every output has a consumer: the strict `rows` key comes from DoltHub's reply; an empty page goes to `fetch_puts`' COUNT check or `verify_pair`'s `no rows`; `bad spec` goes into the `VERIFY PUTS: FAIL (...)` line and exit 1; the new count goes to the feasibility line the person reads (VPS list (iii)).
- [x] every branch ends in a defined result: rows absent/null -> [] (empty page) -> COUNT 0 (0-row rule) or COUNT > 0 (mismatch, ticker FAILED) or verify `no rows`; rows another non-list -> `unexpected response: rows not a list of objects`; COUNT reply with 0 or 2+ rows -> `unexpected response: count rows <n>`; malformed SPEC -> `<spec>: bad spec`, other specs still run, exit 1; non-UnexpectedResponse exception -> `request failed: <class>`.
- [x] no leftover TODOs or unused files (`grep -n "TODO\|FIXME" scripts/fetch_real_data.py ccbot/realtest.py tests/test_fetch_real_data.py tests/test_realtest.py` prints nothing).
- Missing-data grep (`grep -rnE "<the i2 pattern>" ccbot/`): 38 hits; the line-number-free list of ccbot/realtest.py hits equals the one at 418e4f6 (`diff` exit 0), so no new or changed hit under ccbot/. scripts/fetch_real_data.py, same pattern: 3 hits, L26 (docstring "0 written rows", unchanged), L396 `return 1 if failed else 0` (unchanged exit code, moved into `run_fetch`), and the one new hit L109 `if rows is not None and not (...)`: reason: this is 04 R2 Files 1's A-2 rule; absent/null `rows` becomes an empty page only on a strict Success reply with the exact echo, and it is never trusted alone (COUNT(*) must be 0 in `fetch_puts`, `no rows` FAIL in `verify_pair`); falsy non-lists (`""`, `0`, `{}`) still raise (m-rows-falsy-empty). No dataclass field and no numeric default added. New `>`/`<` tests: `d > last` compares dates (no NaN), `len(cnt) != 1` compares ints.
- `--verify-puts X` (04 R2 expected result), run from my scratch dir with the item-107 variables: printed `VERIFY PUTS: FAIL (X: bad spec)`, `exit 1`, no traceback, no query sent (the bad spec is refused before `verify_pair`), nothing written (`ls` of that dir prints nothing).
- Feasibility counts (RI-001): f5 fixture `put_days_after_last_close` 0 (main f5), 0 (closes[:3], last close 2024-01-04), 2 (td2, start 2024-01-03), 1 (td2, start 2024-01-04), all measured by the passing f5 test (I1's hand trace agrees). Real count: the VPS `--put-feasibility` run; not computable here (no puts file in the sandbox).

Syntax on the oldest available Pythons (RI-008; builtin `compile()` of the 4 changed files, as `test_every_py_compiles_on_oldest_python`):
```
3.11.18 compile ok
3.12.3 compile ok
3.13.18 compile ok
```

Targeted tests before the build commit (item-107 variables): `python3 -m pytest -q -p no:cacheprovider tests/test_fetch_real_data.py tests/test_realtest.py` -> `118 passed in 31.53s` (before leg (v)); `tests/test_fetch_real_data.py` alone after leg (v) -> `48 passed in 1.78s`.

Pre-screen (not evidence, named so it is not counted): before the build commit I ran `scripts/mutants.py` on a throwaway commit f738476 made in a detached scratch worktree (`/tmp/scratchpad/i2-149-r2-a85qm4n9/pre`, removed with `git worktree remove --force` and `git worktree prune`; the commit is on no branch) with the same 4 files, for the 118 fetcher rows and the 8 new put_feasibility rows. Only fr2-008 (`sql/cmp@+9.2:ge`, round 1's equivalent) survived. The evidence runs are below, at the build commit.

### Round 2 checks (I2 continuation, 2026-12-11)
The round 2 build agent committed 065bca3 (code, tests and the build part above) and was cut off by a session restart while it ran the realtest mutant parts. This continuation did not redo the build: the code and tests are 065bca3's (`git diff --stat 065bca3 -- ccbot/ scripts/ tests/ config/` prints nothing on the tree this file is committed from). Its own scratch dir is /tmp/scratchpad/i2-149-r2b-45m50u7o (mkdtemp); it read, and did not write, the earlier agent's dir /tmp/scratchpad/i2-149-r2-a85qm4n9. Worktrees only inside the new dir (`git worktree add --detach`: `base` at 418e4f6, `head` at 065bca3); no `git stash` was run.

Bytecode guard (item 107) for every run made by this continuation (probes, mutant run 8, realtest batches, conjuncts, the parent check_pipeline run):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i2-149-r2b-45m50u7o/pyc-8pb9y9ol python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratchpad/i2-149-r2b-45m50u7o/pyc-8pb9y9ol
```
The earlier agent's check line for mutant runs 1-7, as saved in its dir (/tmp/scratchpad/i2-149-r2-a85qm4n9/envcheck.txt): `True /tmp/scratchpad/i2-149-r2-a85qm4n9/pyc-0w52zq_h`. Every runner row also prints its own child's `ENV True <prefix>` (RI-015).

#### Full suite (round 2)
`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i2-149-r2b-45m50u7o/pyc-8pb9y9ol python3 -m pytest -q -p no:cacheprovider` from the repo root (full suite, no `-k`, `-m` or paths), 04:08:02-04:13:24 UTC, on 065bca3's code and tests with this 05 in the working tree (Suite line not yet written), exit 1. Last lines as printed:
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1987 passed, 1 skipped in 320.50s (0:05:20)
```
Suite: 1 failed, 1987 passed, 1 skipped in 320.50s (0:05:20)

The pass count rose from round 1's 1984 to 1987: the 3 new test functions of 04 R2 (`test_strict_rows_absent_is_empty`, `test_puts_rows_absent`, `test_verify_bad_spec`), as 04 R2 Tests 1 expects; the other round 2 edits are legs inside existing tests. The one failure is `test_repo_pipeline_has_no_skipped_items`. Its failing check_pipeline lines, read from the whole output in the pytest message (item lines for 122, 147, 149 and every non-`none` summary line that is a failure; the other summary lines read `none`, `CLEARED` or the known 083/048 notes, as in the parent output below):
```
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
147: in progress (FULL: next 04)
149: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))
I3 FAIL: 122, 149
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 149 (05 has no 'Suite:' line (item 082))
```
- `I3 FAIL: 122, 149` and `LOOP LIMIT: 122 (...)`: identical, whole line, to the parent commit's output below (item 143; parent 418e4f6). `I3 FAIL: 149` is also this item's own expected state while 06 round 1 (FAIL, sent back to I1 I2) is the last 06 round (item 071): it clears only with a later I3 PASS round, not by this build.
- `INCOMPLETE: 149 (05 has no 'Suite:' line (item 082))`: not covered by the parent clause; this item's own state while this file was being written. It clears with the `Suite:` line above and the I2 `--log` line; the working-tree check_pipeline run below and I3's step 2 run show whether it is gone.

#### Guardrail probes (round 2, at 065bca3)

`python3 scripts/probe_guardrails.py --ref 065bca3` runs about 15 minutes (round 1: 890.9 s), longer than one 10-minute foreground call, and a detached run was refused in this session. So the same `main()` ran on three slices of its own `PROBES` list through /tmp/scratchpad/i2-149-r2b-45m50u7o/probe_part.py (it loads scripts/probe_guardrails.py with the builtin `compile()` and calls `main(["--ref", "065bca3", "--repo", <repo>], probes=PROBES[a:b])`; the `probes=` parameter is main's own). Slices [0:4], [4:6], [6:10] cover the 10 probes once each. Each slice made its own worktree (TMPDIR in the scratch dir) and its own per-file baseline. Item-107 variables on each command. Whole outputs, in order (03:29:10-03:31:25, 03:31:35-03:37:42, 03:47:32-03:56:14 UTC):
```
$ python3 probe_part.py /home/claude/cover-calls 065bca3 0 4
PART probes[0:4] = RI-002-063-leading-edge, RI-002-065-interior-gap, RI-013-067-1b, RI-002-046-tickers-key
ref 065bca3 = 065bca3ed7d996948571f04ed530c7970a80f0e1
baseline tests/test_realtest.py: 0 failed, 70 passed, 0 errors, 0 skipped; 31.6 s
RI-002-063-leading-edge (RI-002): 9 failed, 61 passed, 0 errors, 0 skipped; target tests/test_realtest.py::test_leading_edge_100_days_blocks failed: yes; HOLDS; recorded 2026-11-18: 9 failed, 41 passed; code check: ccbot.realtest is ccbot/realtest.py in the worktree; 86.9 s
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_leading_edge_100_days_blocks
    FAILED tests.test_realtest::test_leading_edge_151_days_blocks
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_stock_without_earnings_sells_nothing
RI-002-065-interior-gap (RI-002): 4 failed, 66 passed, 0 errors, 0 skipped; target tests/test_realtest.py::test_interior_gap_180_blocks failed: yes; HOLDS; recorded 2026-11-18: 4 failed, 46 passed; code check: ccbot.realtest is ccbot/realtest.py in the worktree; 35.2 s
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_interior_gap_121_blocks
    FAILED tests.test_realtest::test_interior_gap_180_blocks
    FAILED tests.test_realtest::test_real_interior_gap_mo
baseline tests/test_diff_reports.py: 0 failed, 17 passed, 0 errors, 0 skipped; 3.4 s
RI-013-067-1b (RI-013): 1 failed, 16 passed, 0 errors, 0 skipped; target tests/test_diff_reports.py::test_a_nested_key_and_list_in_dict failed: yes; HOLDS; recorded 2026-11-18: 1 failed, 16 passed; code check: n/a (tests/test_diff_reports.py runs scripts/diff_reports.py as REPO/scripts/diff_reports.py (SCRIPT), REPO from tests/conftest.py); 6.8 s
    FAILED tests.test_diff_reports::test_a_nested_key_and_list_in_dict
baseline tests/test_missing_inputs.py: 0 failed, 23 passed, 0 errors, 0 skipped; 2.6 s
RI-002-046-tickers-key (RI-002): 1 failed, 22 passed, 0 errors, 0 skipped; target tests/test_missing_inputs.py::test_ticker_fields_cover_file_and_code failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 22 passed; code check: n/a (config/tickers.json is data: tests/test_missing_inputs.py test_ticker_fields_cover_file_and_code reads tickers.json from Path(__file__).resolve().parents[1]); 5.6 s
    FAILED tests.test_missing_inputs::test_ticker_fields_cover_file_and_code
TOTAL: 4 probes, 4 hold, 0 not held, 0 anchor missing, 0 error; 134.8 s
(exit 0)
```
```
$ python3 probe_part.py /home/claude/cover-calls 065bca3 4 6
PART probes[4:6] = RI-007-064-work-py, RI-009-037-clash-line
ref 065bca3 = 065bca3ed7d996948571f04ed530c7970a80f0e1
baseline tests/test_pipeline_check.py: 0 failed, 893 passed, 0 errors, 0 skipped; deselected tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items (reads the live repo's pipeline state (scripts/check_pipeline.py on HEAD's work/ and logs/, and refs/stash); not a probe target; fails while person-parked item 122 shows I3 FAIL: 122 and LOOP LIMIT: 122; RI-018, item 146); 122.1 s
RI-007-064-work-py (RI-007): 8 failed, 885 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_research_only_work_py_is_research_code failed: yes; HOLDS; recorded 2026-11-20 (078/05): 8 failed, 82 passed; code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 244.9 s
    FAILED tests.test_pipeline_check::test_is_code_examples
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_research_code_rules
    FAILED tests.test_pipeline_check::test_research_only_branch_nested_py_is_seen
    FAILED tests.test_pipeline_check::test_research_only_branch_work_py_is_branch_skipped
    FAILED tests.test_pipeline_check::test_research_only_work_py_is_research_code
    FAILED tests.test_pipeline_check::test_work_code_pattern[work/061/diag_keep.py-True]
    FAILED tests.test_pipeline_check::test_work_code_pattern[work/160/sub/x.py-True]
RI-009-037-clash-line (RI-009): 2 failed, 891 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_same_id_on_main_and_open_branch_is_a_clash failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 89 passed (live differs); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 121.4 s
    FAILED tests.test_pipeline_check::test_same_id_on_main_and_open_branch_is_a_clash
    FAILED tests.test_pipeline_check::test_unreadable_request_still_clashes
TOTAL: 2 probes, 2 hold, 0 not held, 0 anchor missing, 0 error; 366.6 s
(exit 0)
```
```
$ python3 probe_part.py /home/claude/cover-calls 065bca3 6 10
PART probes[6:10] = RI-010-049-rules-line, RI-011-052-merge-tree, RI-012-059-bare-429, RI-006-082-suite
ref 065bca3 = 065bca3ed7d996948571f04ed530c7970a80f0e1
baseline tests/test_pipeline_check.py: 0 failed, 893 passed, 0 errors, 0 skipped; deselected tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items (reads the live repo's pipeline state (scripts/check_pipeline.py on HEAD's work/ and logs/, and refs/stash); not a probe target; fails while person-parked item 122 shows I3 FAIL: 122 and LOOP LIMIT: 122; RI-018, item 146); 125.4 s
RI-010-049-rules-line (RI-010): 1 failed, 892 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_rules_branch_is_reported failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 89 passed; code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 252.6 s
    FAILED tests.test_pipeline_check::test_rules_branch_is_reported
RI-011-052-merge-tree (RI-011): 1 failed, 892 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_criss_cross_branch_lists_only_its_own_changes failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 89 passed; code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 128.4 s
    FAILED tests.test_pipeline_check::test_criss_cross_branch_lists_only_its_own_changes
baseline tests/test_webull_sandbox.py: 0 failed, 18 passed, 0 errors, 0 skipped; 5.7 s
RI-012-059-bare-429 (RI-012): 1 failed, 17 passed, 0 errors, 0 skipped; target tests/test_webull_sandbox.py::test_429_inside_other_text_is_not_retried failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 17 passed; code check: ccbot.broker.webull_sandbox is ccbot/broker/webull_sandbox.py in the worktree; 13.2 s
    FAILED tests.test_webull_sandbox::test_429_inside_other_text_is_not_retried
RI-006-082-suite (RI-006): 6 failed, 887 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_suite_line_dropped_middle_is_incomplete failed: yes; HOLDS; recorded 2026-11-21 (082/05): 5 failed, 299 passed (live differs); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 127.0 s
    FAILED tests.test_pipeline_check::test_suite_compared_with_last_i2_line
    FAILED tests.test_pipeline_check::test_suite_line_dropped_middle_is_incomplete
    FAILED tests.test_pipeline_check::test_suite_line_part_of_field_is_incomplete[S3-tail]
    FAILED tests.test_pipeline_check::test_suite_line_part_of_field_is_incomplete[S4-note]
    FAILED tests.test_pipeline_check::test_timed_gate_not_seen_keeps_suite_check
    FAILED tests.test_pipeline_check::test_unfilled_template_suite_line_is_incomplete
TOTAL: 4 probes, 4 hold, 0 not held, 0 anchor missing, 0 error; 521.4 s
(exit 0)
```
Sum of the three TOTAL lines: 4 + 2 + 4 = 10 probes, 10 hold, 0 not held, 0 anchor missing, 0 error. The tests/test_realtest.py baseline is clean (0 failed, 70 passed; RI-018).

#### check_pipeline, parent-commit clause (item 143)

The round 2 build commit is 065bca3; its first parent is 418e4f6. `python3 scripts/check_pipeline.py` in the detached worktree /tmp/scratchpad/i2-149-r2b-45m50u7o/base (418e4f6, a full clone: no `shallow clone`, `single-branch clone` or `not checked (no git)` text in the output), whole output without the `NNN: complete`/`LEGACY` item lines (`grep -vE "^[0-9]{3}: (complete|LEGACY)"`; those lines are the same on both sides):
```
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
147: in progress (FULL: next 04)
149: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))
STUCK: none
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-10 (1 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122, 149
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: none
ADOPTS: 148 f98d552 CLEARED
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
(exit 1)
```
`python3 scripts/check_pipeline.py` on this checkout (065bca3 plus this 05 in the working tree, before the I2 `--log` line), item-107 variables, exit 1. It differs from the parent output above in one line only (`diff` of the two filtered outputs):
```
14c14
< INCOMPLETE: none
---
> INCOMPLETE: 149 (05 Suite line does not equal the last I2 log tests field (item 082): '1 failed, 1987 passed, 1 skipped in 320.50s (0:05:20)' vs '1 failed, 1984 passed, 1 skipped in 227.47s (0:03:47)'; 05 Scratch dir '/tmp/scratchpad/i2-149-r2b-45m50u7o' is not the mkdtemp form (item 097))
```
The `I3 FAIL: 122, 149` and `LOOP LIMIT: 122 (...)` lines are identical to the parent's, so the parent clause covers them. `INCOMPLETE: 149` is not covered. Its first part (Suite vs the last I2 log field) clears with this round's `--log I2 149` line. Its second part does not: the orchestrator told this continuation to make its scratch dir with the prefix `i2-149-r2b-`, but check_pipeline's SCRATCH_NAME (`(i2|i3)-(\d{3})-r\d+-[a-z0-9_]{8}`, item 097) accepts only `r<digits>-` before the 8 random characters. Every run made by this continuation is in that dir, so its `Scratch dir:` line stays as printed by mkdtemp and is not replaced by a typed name. This is written back to the orchestrator (Deviations R2-6). Until it is settled (for example, the runs repeated in an `i2-149-r2-` mkdtemp dir), check_pipeline keeps `INCOMPLETE: 149 (... 05 Scratch dir ... item 097)`.


#### Mutant runs (round 2, at 065bca3)
All at 065bca3 (round 2 code and tests plus this file's round 2 build part, items 053/124), with `scripts/mutants.py` from the checkout (`git diff --stat 418e4f6 065bca3 -- scripts/mutants.py scripts/_mutants_rec.py scripts/probe_guardrails.py` prints nothing). Rows: /tmp/scratchpad/i2-149-r2-a85qm4n9/gen/gen_rows.py (one row per conjunct key of the 9 targets, 159 rows, ids fr2-001..fr2-087 and rt2-088..rt2-159; it exits 1 unless each anchor occurs once and differs from its replacement) and gen/hand_rows.py (04's mutant ids that are not the same mutation as a key row, 40 rows). 159 + 40 = 199 rows; ROWS over the 8 runs below: 118 + 12 + 12 + 12 + 12 + 11 + 11 + 11 = 199. Tables made by gen/mktable.py from the runner output (copied into this continuation's dir as gen/).

04 mutant ids that are the same mutation as a key row (no second row): m-rows-none-error = fr2-016 (`sql/opnd@+21.1:drop`, `rows is not None and` removed), m-feas-after-ge = rt2-133 (`put_feasibility/cmp@+10.2:ge`), m-feas-after-nostart = rt2-129 (`put_feasibility/opnd@+10.1:drop`), m-zero-row-calls0-failed = fr2-062 (`fetch_puts/cmp@+24.1:ge`), m-puts-posdelta-ge = rt2-120 (`load_puts/cmp@+29.1:ge`), m-feas-quoted-check = rt2-139 (`put_feasibility/opnd@+21.2:drop`), m-feas-bid-ge0 = rt2-144 (`put_feasibility/cmp@+24.2:ge`). Every other 04 id (round 1 and round 2 lists) has its own row with that id.

Runs not used as evidence (named, not pasted, so their BASE/ROWS lines are not counted): (a) the earlier agent's pre-screen at throwaway commit f738476 (pre-fr, pre-rt; named in the build part above); (b) the earlier agent's realtest part 7 (/tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p7.txt), cut off by the session restart after 10 of its 11 rows with no `ROWS` line; its worktree was removed by the orchestrator. Part 7 was re-run whole by this continuation (run 8). Runs 1-7 completed with BASE and ROWS lines and are pasted from the earlier agent's output files, whole except the wall-clock line the agent's shell wrote before and the `runner exit`/clock lines after (those are given in each run's sentence).

Run 2's exit 1 comes from its two ERROR rows. As in round 1, they are counted as detected: each makes 24-26 tests fail that pass in BASE, and its 3 errors are module fixtures that load real data raising in setup.


Run 1 of 8, fetcher rows (all 118: key rows of sql, verify_pair, fetch_puts, parse_dtb3, run_fetch, then hand rows) (02:25:03-02:30:39 UTC, times from its output file): `scripts/mutants.py --ref 065bca3` with `--rows /tmp/scratchpad/i2-149-r2-a85qm4n9/gen/rows_fr.json --paths tests/test_fetch_real_data.py --scratch /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr`, runner exit 0. Run by the earlier round 2 agent (its output file /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr.txt; its full command line, e.g. its `--timeout`, is not recorded there). Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr
REF 065bca3 = 065bca3ed7d996948571f04ed530c7970a80f0e1
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 065bca3ed7d9:pyproject.toml
FILE scripts/fetch_real_data.py sha256 18199320e46cfa867e9d84c8e8c49ca0d0fd3b89c2b7ec383b90c034432cd27c == 065bca3ed7d9:scripts/fetch_real_data.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 065bca3ed7d9:tests/conftest.py
FILE tests/test_fetch_real_data.py sha256 b8be2fbfb91f77fa41e195e0f05ad568341680b56d7920a6880da0f6cd858a40 == 065bca3ed7d9:tests/test_fetch_real_data.py
CLEAN 0 lines
SELECT tests/test_fetch_real_data.py
ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-base-8as5g0v1
BASE exit 0 | 48 ids | 065bca3ed7d9 | 48 passed, 0 skipped
fr2-001 KILLED | 9 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-0-145xi7bv
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-002 KILLED | 9 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-1-b52y61ot
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-003 KILLED | 9 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-2-lg57oje6
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-004 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-3-adnae8k_
    FAILED tests.test_fetch_real_data::test_echo_normalisation
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-005 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-4-7swrwpai
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-006 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-5-tzcdh7ey
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-007 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-6-noys2mia
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-008 SURVIVED | 0 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-7-d4culn31
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-009 KILLED | 7 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-8-i3q6tik0
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-010 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-9-mg45m4vm
    FAILED tests.test_fetch_real_data::test_echo_normalisation
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-011 KILLED | 27 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-10-n18ygs37
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-012 KILLED | 25 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-11-6y6eiatp
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-013 KILLED | 4 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-12-7jttf6va
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-014 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-13-yx6dtc10
    FAILED tests.test_fetch_real_data::test_echo_normalisation
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-015 KILLED | 23 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-14-089wehla
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-016 KILLED | 3 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-15-5bufacib
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
    FAILED tests.test_fetch_real_data::test_verify_no_rows
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-017 KILLED | 4 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-16-p61vc49e
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
    FAILED tests.test_fetch_real_data::test_verify_no_rows
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-018 KILLED | 22 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-17-4nbp0ge7
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-019 KILLED | 23 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-18-b79q2r32
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-020 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-19-dulsttpd
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-021 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-20-e1ghy9nm
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-022 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-21-_4q5n5a7
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-023 KILLED | 26 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-22-xdlxc4vr
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-024 KILLED | 25 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-23-pqj0pzq8
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-025 KILLED | 24 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-24-wsx8_3g0
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-026 KILLED | 2 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-25-cavk61oo
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-027 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-26-59zcw5o4
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-028 KILLED | 12 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-27-k3fib_gw
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-029 KILLED | 11 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-28-1mq5svfm
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-030 KILLED | 11 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-29-_3w7q8df
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-031 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-30-r9vp0yjb
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-032 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-31-7c9txn9z
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-033 KILLED | 10 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-32-9ylhayu6
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-034 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-33-l9rhb8la
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-035 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-34-ycrxwoka
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-036 KILLED | 9 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-35-nzdlsaqw
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-037 KILLED | 9 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-36-lxh4h620
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-038 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-37-bet27a8m
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-039 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-38-46kow5pm
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-040 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-39-y3v14x2s
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-041 KILLED | 9 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-40-qwdfpxyo
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-042 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-41-ibzsnbht
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-043 KILLED | 8 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-42-bc79pwlq
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-044 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-43-hd1xnuy2
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-045 KILLED | 7 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-44-cmrxewgy
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-046 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-45-dddtkz25
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-047 KILLED | 7 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-46-fj10vs1s
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-048 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-47-fwx7jesh
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-049 KILLED | 6 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-48-zdt_d0jf
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-050 KILLED | 10 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-49-9z33j6bm
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-051 KILLED | 10 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-50-voipx4ng
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-052 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-51-_qq921yz
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-053 KILLED | 18 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-52-fzi8fpe_
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-054 KILLED | 9 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-53-6xxkbuy0
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-055 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-54-g9u9urax
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-056 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-55-aniok3v1
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-057 KILLED | 7 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-56-6tq9ji3z
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-058 KILLED | 9 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-57-omb8wybo
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-059 KILLED | 2 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-58-b8g2ubaj
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-060 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-59-kr3vekw0
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-061 KILLED | 7 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-60-_dmg_0xc
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-062 KILLED | 2 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-61-vj5rdqr9
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-063 KILLED | 4 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-62-bs025aqy
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-064 KILLED | 17 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-63-5gcnrjjk
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-065 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-64-g17ow6pj
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-066 KILLED | 3 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-65-kc6dvdrf
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-067 KILLED | 13 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-66-ne40ixa3
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-068 KILLED | 13 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-67-qr0qtziq
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-069 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-68-_i7wl1ec
    FAILED tests.test_fetch_real_data::test_dtb3_abc
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-070 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-69-do0uw_o3
    FAILED tests.test_fetch_real_data::test_dtb3_abc
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-071 KILLED | 12 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-70-nnzo4abw
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-072 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-71-teptrel1
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-073 KILLED | 12 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-72-wy6h0ym0
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-074 KILLED | 9 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-73-30xc6r1c
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-075 KILLED | 11 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-74-akyj1rd2
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-076 KILLED | 11 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-75-lefapma1
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-077 KILLED | 4 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-76-hn2y9pje
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-078 KILLED | 41 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-77-h7etucg6
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
    FAILED tests.test_fetch_real_data::test_verify_no_rows
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_request_failed
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
    FAILED tests.test_fetch_real_data::test_verify_values
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-079 KILLED | 20 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-78-ci4tm3dy
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-080 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-79-50qi2gk0
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-081 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-80-7kdz4w1u
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-082 KILLED | 27 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-81-a43y84vl
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-083 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-82-kuar7mka
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-084 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-83-e8zydm6m
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-085 KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-84-wlt5to7y
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-086 KILLED | 2 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-85-vrj1_78r
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
fr2-087 KILLED | 27 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-86-seoj1svd
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_dtb3_abc
    FAILED tests.test_fetch_real_data::test_dtb3_header[-dtb3: header ]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,VALUE\n2026-11-25,4.16\n-dtb3: header DATE,VALUE]
    FAILED tests.test_fetch_real_data::test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n11/25/2026,4.16\n-dtb3: date 11/25/2026]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
    FAILED tests.test_fetch_real_data::test_main_bxm_and_tickers
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_sources_has_dtb3
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-strict-echo KILLED | 4 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-87-jysnk2_j
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-strict-status KILLED | 3 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-88-plrcm0ws
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-strict-rows KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-89-ehuj0x5r
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-norm-all-semicolons KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-90-xn7t3j8m
    FAILED tests.test_fetch_real_data::test_echo_normalisation
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-strict-default-true KILLED | 3 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-91-ixybt83u
    FAILED tests.test_fetch_real_data::test_deadline_retry_unchanged
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-strict-ignored KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-92-jl96yl06
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-verify-keys-subset KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-93-6aq0a6f4
    FAILED tests.test_fetch_real_data::test_verify_alias_keys
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-verify-values-subset KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-94-ui4llb9w
    FAILED tests.test_fetch_real_data::test_verify_values
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-call-dmin KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-95-xv_2h6bk
    FAILED tests.test_fetch_real_data::test_verify_call_dmin
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-call-dmax KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-96-7ym9bqpe
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-put-dmax-lt KILLED | 2 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-97-afnl81i9
    FAILED tests.test_fetch_real_data::test_verify_put_dmax
    FAILED tests.test_fetch_real_data::test_verify_two_pairs_one_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-put-dmin KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-98-ybhnltp3
    FAILED tests.test_fetch_real_data::test_verify_bounds_and_edges
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-verify-nan-ok KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-99-ap8ksl3l
    FAILED tests.test_fetch_real_data::test_verify_delta_not_number
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-verify-after-schemas KILLED | 5 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-100-0i3663yv
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
    FAILED tests.test_fetch_real_data::test_verify_pass
    FAILED tests.test_fetch_real_data::test_verify_request_failed
    FAILED tests.test_fetch_real_data::test_verify_runs_first
    FAILED tests.test_fetch_real_data::test_verify_selectors
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-yearly-last-date KILLED | 2 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-101-47jro2u5
    FAILED tests.test_fetch_real_data::test_real_bac_yearly_selector
    FAILED tests.test_fetch_real_data::test_verify_selectors
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-puts-behind-return KILLED | 9 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-102-yn00uffz
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
    FAILED tests.test_fetch_real_data::test_puts_paged_with_count
    FAILED tests.test_fetch_real_data::test_puts_rowlimit_fails
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-zero-row-writes-file KILLED | 4 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-103-hxwd5085
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
    FAILED tests.test_fetch_real_data::test_rerun_after_zero_retries
    FAILED tests.test_fetch_real_data::test_zero_puts_calls_zero
    FAILED tests.test_fetch_real_data::test_zero_puts_with_calls_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-count-check-removed KILLED | 3 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-104-5vusq2q0
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-calls-query-put KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-105-bzwibmzc
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-dtb3-header-loose KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-106-bodwu9vb
    FAILED tests.test_fetch_real_data::test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3]
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-dtb3-dot-zero KILLED | 2 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-107-v6c9fs1e
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-dtb3-finite KILLED | 4 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-108-gclosgbd
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[-inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[NaN]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[inf]
    FAILED tests.test_fetch_real_data::test_dtb3_nan_inf[nan]
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-dtb3-order KILLED | 3 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-109-vfm99sgs
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25]
    FAILED tests.test_fetch_real_data::test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25]
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-dtb3-zero-ok KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-110-xgzlx2oj
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-unexp-substring KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-111-nbyotlab
    FAILED tests.test_fetch_real_data::test_verify_request_failed
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-unexp-startswith KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-112-oj5tj54y
    FAILED tests.test_fetch_real_data::test_verify_request_failed
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-unexp-catch-runtime KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-113-wkflt5m0
    FAILED tests.test_fetch_real_data::test_verify_request_failed
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-unexp-raise-plain KILLED | 5 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-114-dn4yu1td
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
    FAILED tests.test_fetch_real_data::test_strict_status_rowlimit
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-rows-falsy-empty KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-115-q16lpe4n
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-count-rows-check-off KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-116-slkj8uor
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
m-spec-catch-off KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-fr/tmptebd6rav/pyc-117-4uyp0k2g
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
ROWS 118
```

Mutant base: 48 ids at 065bca3ed7d9
Mutant rows: 118

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| sql/or@+9.1:swap | fr2-001 | `"deadline exceeded" not in str(d.get("query_execution_message")) or...` -> `"deadline exceeded" not in str(d.get("query_execution_message")) an...` | KILLED | 9 ids, first test_calls_query_unchanged, test_deadline_retry_unchanged |
| sql/opnd@+9.1:drop | fr2-002 | `"deadline exceeded" not in str(d.get("query_execution_message")) or...` -> `i == tries - 1` | KILLED | 9 ids, first test_calls_query_unchanged, test_deadline_retry_unchanged |
| sql/cmp@+9.1:in | fr2-003 | `"deadline exceeded" not in str(d.get("query_execution_message"))` -> `"deadline exceeded" in str(d.get("query_execution_message"))` | KILLED | 9 ids, first test_calls_query_unchanged, test_deadline_retry_unchanged |
| sql/call@+9.1:drop | fr2-004 | `str(d.get("query_execution_message"))` -> `d.get("query_execution_message")` | KILLED | 1 ids, first test_echo_normalisation |
| sql/opnd@+9.2:drop | fr2-005 | `"deadline exceeded" not in str(d.get("query_execution_message")) or...` -> `"deadline exceeded" not in str(d.get("query_execution_message"))` | KILLED | 1 ids, first test_deadline_retry_unchanged |
| sql/cmp@+9.2:ne | fr2-006 | `i == tries - 1` -> `i != tries - 1` | KILLED | 1 ids, first test_deadline_retry_unchanged |
| sql/cmp@+9.2:le | fr2-007 | `i == tries - 1` -> `i <= tries - 1` | KILLED | 1 ids, first test_deadline_retry_unchanged |
| sql/cmp@+9.2:ge | fr2-008 | `i == tries - 1` -> `i >= tries - 1` | SURVIVED | none |
| sql/test@+13.1:negate | fr2-009 | `strict` -> `not strict` | KILLED | 7 ids, first test_deadline_retry_unchanged, test_echo_normalisation |
| sql/call@+14.1:drop | fr2-010 | `str(d.get("sql_query"))` -> `d.get("sql_query")` | KILLED | 1 ids, first test_echo_normalisation |
| sql/cmp@+15.1:eq | fr2-011 | `st != "Success"` -> `st == "Success"` | KILLED | 27 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/cmp@+17.1:eq | fr2-012 | `_norm_sql(echo) != _norm_sql(q)` -> `_norm_sql(echo) == _norm_sql(q)` | KILLED | 25 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/cmp@+17.1:lt | fr2-013 | `_norm_sql(echo) != _norm_sql(q)` -> `_norm_sql(echo) < _norm_sql(q)` | KILLED | 4 ids, first test_echo_normalisation, test_strict_echo_show_tables |
| sql/cmp@+17.1:gt | fr2-014 | `_norm_sql(echo) != _norm_sql(q)` -> `_norm_sql(echo) > _norm_sql(q)` | KILLED | 1 ids, first test_echo_normalisation |
| sql/and@+21.1:swap | fr2-015 | `rows is not None and not (isinstance(rows, list) and all(isinstance...` -> `rows is not None or not (isinstance(rows, list) and all(isinstance(...` | KILLED | 23 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/opnd@+21.1:drop | fr2-016 | `rows is not None and not (isinstance(rows, list) and all(isinstance...` -> `not (isinstance(rows, list) and all(isinstance(r, dict) for r in ro...` | KILLED | 3 ids, first test_puts_rows_absent, test_strict_rows_absent_is_empty |
| sql/cmp@+21.1:is | fr2-017 | `rows is not None` -> `rows is None` | KILLED | 4 ids, first test_puts_rows_absent, test_strict_echo_show_tables |
| sql/opnd@+21.2:drop | fr2-018 | `rows is not None and not (isinstance(rows, list) and all(isinstance...` -> `rows is not None` | KILLED | 22 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/not@+21.1:drop | fr2-019 | `not (isinstance(rows, list) and all(isinstance(r, dict) for r in ro...` -> `(isinstance(rows, list) and all(isinstance(r, dict) for r in rows))` | KILLED | 23 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/and@+21.2:swap | fr2-020 | `isinstance(rows, list) and all(isinstance(r, dict) for r in rows)` -> `isinstance(rows, list) or all(isinstance(r, dict) for r in rows)` | KILLED | 1 ids, first test_strict_echo_show_tables |
| sql/opnd@+21.3:drop | fr2-021 | `isinstance(rows, list) and all(isinstance(r, dict) for r in rows)` -> `all(isinstance(r, dict) for r in rows)` | KILLED | 1 ids, first test_strict_echo_show_tables |
| sql/opnd@+21.4:drop | fr2-022 | `isinstance(rows, list) and all(isinstance(r, dict) for r in rows)` -> `isinstance(rows, list)` | KILLED | 1 ids, first test_strict_echo_show_tables |
| sql/cmp@+23.1:in | fr2-023 | `d.get("query_execution_status") not in ("Success", "RowLimit")` -> `d.get("query_execution_status") in ("Success", "RowLimit")` | KILLED | 26 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/or@+26.1:swap | fr2-024 | `d.get("rows", []) or []` -> `d.get("rows", []) and []` | KILLED | 25 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/opnd@+26.1:drop | fr2-025 | `d.get("rows", []) or []` -> `[]` | KILLED | 24 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| sql/opnd@+26.2:drop | fr2-026 | `d.get("rows", []) or []` -> `d.get("rows", [])` | KILLED | 2 ids, first test_deadline_retry_unchanged, test_strict_rows_absent_is_empty |
| verify_pair/call@+7.1:drop | fr2-027 | `str(e)` -> `e` | KILLED | 1 ids, first test_verify_show_tables_fails |
| verify_pair/not@+11.1:drop | fr2-028 | `not rows` -> `rows` | KILLED | 12 ids, first test_verify_alias_keys, test_verify_bad_spec |
| verify_pair/test@+13.1:negate | fr2-029 | `any(set(r) != VERIFY_KEYS for r in rows)` -> `not any(set(r) != VERIFY_KEYS for r in rows)` | KILLED | 11 ids, first test_verify_alias_keys, test_verify_bad_spec |
| verify_pair/cmp@+13.1:eq | fr2-030 | `set(r) != VERIFY_KEYS` -> `set(r) == VERIFY_KEYS` | KILLED | 11 ids, first test_verify_alias_keys, test_verify_bad_spec |
| verify_pair/cmp@+13.1:lt | fr2-031 | `set(r) != VERIFY_KEYS` -> `set(r) < VERIFY_KEYS` | KILLED | 1 ids, first test_verify_alias_keys |
| verify_pair/cmp@+13.1:gt | fr2-032 | `set(r) != VERIFY_KEYS` -> `set(r) > VERIFY_KEYS` | KILLED | 1 ids, first test_verify_alias_keys |
| verify_pair/cmp@+16.1:eq | fr2-033 | `set(g) != {"Call", PUT_VALUE}` -> `set(g) == {"Call", PUT_VALUE}` | KILLED | 10 ids, first test_verify_bad_spec, test_verify_bounds_and_edges |
| verify_pair/cmp@+16.1:lt | fr2-034 | `set(g) != {"Call", PUT_VALUE}` -> `set(g) < {"Call", PUT_VALUE}` | KILLED | 1 ids, first test_verify_values |
| verify_pair/cmp@+16.1:gt | fr2-035 | `set(g) != {"Call", PUT_VALUE}` -> `set(g) > {"Call", PUT_VALUE}` | KILLED | 1 ids, first test_verify_values |
| verify_pair/call@+21.1:drop | fr2-036 | `float(g[cp]["dmin"])` -> `g[cp]["dmin"]` | KILLED | 9 ids, first test_verify_bad_spec, test_verify_bounds_and_edges |
| verify_pair/call@+21.2:drop | fr2-037 | `float(g[cp]["dmax"])` -> `g[cp]["dmax"]` | KILLED | 9 ids, first test_verify_bad_spec, test_verify_bounds_and_edges |
| verify_pair/and@+22.1:swap | fr2-038 | `math.isfinite(lo) and math.isfinite(hi)` -> `math.isfinite(lo) or math.isfinite(hi)` | KILLED | 1 ids, first test_verify_delta_not_number |
| verify_pair/opnd@+22.1:drop | fr2-039 | `math.isfinite(lo) and math.isfinite(hi)` -> `math.isfinite(hi)` | KILLED | 1 ids, first test_verify_delta_not_number |
| verify_pair/opnd@+22.2:drop | fr2-040 | `math.isfinite(lo) and math.isfinite(hi)` -> `math.isfinite(lo)` | KILLED | 1 ids, first test_verify_delta_not_number |
| verify_pair/not@+25.1:drop | fr2-041 | `not ok` -> `ok` | KILLED | 9 ids, first test_verify_bad_spec, test_verify_bounds_and_edges |
| verify_pair/cmp@+29.1:le | fr2-042 | `clo < 0` -> `clo <= 0` | KILLED | 1 ids, first test_verify_bounds_and_edges |
| verify_pair/cmp@+29.1:ge | fr2-043 | `clo < 0` -> `clo >= 0` | KILLED | 8 ids, first test_verify_bad_spec, test_verify_bounds_and_edges |
| verify_pair/cmp@+31.1:ge | fr2-044 | `chi > 1` -> `chi >= 1` | KILLED | 1 ids, first test_verify_bounds_and_edges |
| verify_pair/cmp@+31.1:le | fr2-045 | `chi > 1` -> `chi <= 1` | KILLED | 7 ids, first test_verify_bad_spec, test_verify_bounds_and_edges |
| verify_pair/cmp@+33.1:ge | fr2-046 | `phi > 0` -> `phi >= 0` | KILLED | 1 ids, first test_verify_bounds_and_edges |
| verify_pair/cmp@+33.1:le | fr2-047 | `phi > 0` -> `phi <= 0` | KILLED | 7 ids, first test_verify_bad_spec, test_verify_bounds_and_edges |
| verify_pair/cmp@+35.1:le | fr2-048 | `plo < -1` -> `plo <= -1` | KILLED | 1 ids, first test_verify_bounds_and_edges |
| verify_pair/cmp@+35.1:ge | fr2-049 | `plo < -1` -> `plo >= -1` | KILLED | 6 ids, first test_verify_bad_spec, test_verify_bounds_and_edges |
| fetch_puts/and@+4.1:swap | fr2-050 | `ppath.exists() and not force` -> `ppath.exists() or not force` | KILLED | 10 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| fetch_puts/opnd@+4.1:drop | fr2-051 | `ppath.exists() and not force` -> `not force` | KILLED | 10 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| fetch_puts/opnd@+4.2:drop | fr2-052 | `ppath.exists() and not force` -> `ppath.exists()` | KILLED | 1 ids, first test_puts_own_exists_check |
| fetch_puts/not@+4.1:drop | fr2-053 | `not force` -> `force` | KILLED | 18 ids, first test_dtb3_abc, test_dtb3_header[-dtb3: header ] |
| fetch_puts/cmp@+13.1:eq | fr2-054 | `len(cnt) != 1` -> `len(cnt) == 1` | KILLED | 9 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| fetch_puts/cmp@+13.1:lt | fr2-055 | `len(cnt) != 1` -> `len(cnt) < 1` | KILLED | 1 ids, first test_puts_rows_absent |
| fetch_puts/cmp@+13.1:gt | fr2-056 | `len(cnt) != 1` -> `len(cnt) > 1` | KILLED | 1 ids, first test_puts_rows_absent |
| fetch_puts/call@+15.1:drop | fr2-057 | `int(cnt[0]["n"])` -> `cnt[0]["n"]` | KILLED | 7 ids, first test_calls_query_unchanged, test_puts_own_exists_check |
| fetch_puts/cmp@+16.1:eq | fr2-058 | `n != len(part)` -> `n == len(part)` | KILLED | 9 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| fetch_puts/cmp@+16.1:lt | fr2-059 | `n != len(part)` -> `n < len(part)` | KILLED | 2 ids, first test_chunk_count_mismatch[4], test_puts_rows_absent |
| fetch_puts/cmp@+16.1:gt | fr2-060 | `n != len(part)` -> `n > len(part)` | KILLED | 1 ids, first test_chunk_count_mismatch[2] |
| fetch_puts/test@+20.1:negate | fr2-061 | `rows` -> `not rows` | KILLED | 7 ids, first test_calls_query_unchanged, test_puts_own_exists_check |
| fetch_puts/cmp@+24.1:ge | fr2-062 | `calls > 0` -> `calls >= 0` | KILLED | 2 ids, first test_puts_rows_absent, test_zero_puts_calls_zero |
| fetch_puts/cmp@+24.1:le | fr2-063 | `calls > 0` -> `calls <= 0` | KILLED | 4 ids, first test_puts_rows_absent, test_rerun_after_zero_retries |
| parse_dtb3/cmp@+4.1:eq | fr2-064 | `lines[0] != DTB3_HEADER` -> `lines[0] == DTB3_HEADER` | KILLED | 17 ids, first test_dtb3_abc, test_dtb3_header[-dtb3: header ] |
| parse_dtb3/cmp@+4.1:lt | fr2-065 | `lines[0] != DTB3_HEADER` -> `lines[0] < DTB3_HEADER` | KILLED | 1 ids, first test_dtb3_header[observation_date,DTB3,x\n2026-11-25,4.16\n-dtb3: header observation_date,DTB3,x] |
| parse_dtb3/cmp@+4.1:gt | fr2-066 | `lines[0] != DTB3_HEADER` -> `lines[0] > DTB3_HEADER` | KILLED | 3 ids, first test_dtb3_header[-dtb3: header ], test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3] |
| parse_dtb3/not@+8.1:drop | fr2-067 | `not ln` -> `ln` | KILLED | 13 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/cmp@+11.1:eq | fr2-068 | `len(f) != 2` -> `len(f) == 2` | KILLED | 13 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/cmp@+11.1:lt | fr2-069 | `len(f) != 2` -> `len(f) < 2` | KILLED | 1 ids, first test_dtb3_abc |
| parse_dtb3/cmp@+11.1:gt | fr2-070 | `len(f) != 2` -> `len(f) > 2` | KILLED | 1 ids, first test_dtb3_abc |
| parse_dtb3/not@+17.1:drop | fr2-071 | `not d > prev` -> `d > prev` | KILLED | 12 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/cmp@+17.1:ge | fr2-072 | `d > prev` -> `d >= prev` | KILLED | 1 ids, first test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n-dtb3: 2026-11-25 not after 2026-11-25] |
| parse_dtb3/cmp@+17.1:le | fr2-073 | `d > prev` -> `d <= prev` | KILLED | 12 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/cmp@+20.1:not-in | fr2-074 | `f[1] in ("", ".")` -> `f[1] not in ("", ".")` | KILLED | 9 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/call@+24.1:drop | fr2-075 | `float(f[1])` -> `f[1]` | KILLED | 11 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/not@+27.1:drop | fr2-076 | `not ok` -> `ok` | KILLED | 11 ids, first test_dtb3_abc, test_dtb3_nan_inf[-inf] |
| parse_dtb3/not@+30.1:drop | fr2-077 | `not rows` -> `rows` | KILLED | 4 ids, first test_dtb3_skip_rule, test_dtb3_zero_rows |
| run_fetch/test@+3.1:negate | fr2-078 | `a.verify_puts` -> `not a.verify_puts` | KILLED | 41 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| run_fetch/not@+8.1:drop | fr2-079 | `not sch.exists()` -> `sch.exists()` | KILLED | 20 ids, first test_calls_query_unchanged, test_dtb3_abc |
| run_fetch/or@+11.1:swap | fr2-080 | `not bxm.exists() or a.force` -> `not bxm.exists() and a.force` | KILLED | 1 ids, first test_main_bxm_and_tickers |
| run_fetch/opnd@+11.1:drop | fr2-081 | `not bxm.exists() or a.force` -> `a.force` | KILLED | 1 ids, first test_main_bxm_and_tickers |
| run_fetch/not@+11.1:drop | fr2-082 | `not bxm.exists()` -> `bxm.exists()` | KILLED | 27 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| run_fetch/opnd@+11.2:drop | fr2-083 | `not bxm.exists() or a.force` -> `not bxm.exists()` | KILLED | 1 ids, first test_main_bxm_and_tickers |
| run_fetch/call@+15.1:drop | fr2-084 | `t.strip()` -> `t` | KILLED | 1 ids, first test_main_bxm_and_tickers |
| run_fetch/call@+15.2:drop | fr2-085 | `t.strip()` -> `t` | KILLED | 1 ids, first test_main_bxm_and_tickers |
| run_fetch/test@+30.1:negate | fr2-086 | `if failed` -> `if not failed` | KILLED | 2 ids, first test_calls_query_unchanged, test_zero_puts_with_calls_fails |
| run_fetch/test@+31.1:negate | fr2-087 | `failed` -> `not failed` | KILLED | 27 ids, first test_calls_query_unchanged, test_chunk_count_mismatch[2] |
| m-strict-echo | m-strict-echo | `if _norm_sql(echo) != _norm_sql(q):` -> `if False:` | KILLED | 4 ids, first test_echo_normalisation, test_strict_echo_show_tables |
| m-strict-status | m-strict-status | `if st != "Success":` -> `if st not in ("Success", "RowLimit"):` | KILLED | 3 ids, first test_puts_rowlimit_fails, test_strict_rows_absent_is_empty |
| m-strict-rows | m-strict-rows | `if rows is not None and not (isinstance(rows, list) and all(isinsta...` -> `if False:` | KILLED | 1 ids, first test_strict_echo_show_tables |
| m-norm-all-semicolons | m-norm-all-semicolons | `.removesuffix(";")` -> `.rstrip(";")` | KILLED | 1 ids, first test_echo_normalisation |
| m-strict-default-true | m-strict-default-true | `def sql(db, q, tries=4, strict=False):` -> `def sql(db, q, tries=4, strict=True):` | KILLED | 3 ids, first test_deadline_retry_unchanged, test_strict_echo_show_tables |
| m-strict-ignored | m-strict-ignored | `LIMIT {PAGE} OFFSET {off}", strict=strict)` -> `LIMIT {PAGE} OFFSET {off}")` | KILLED | 1 ids, first test_puts_rowlimit_fails |
| m-verify-keys-subset | m-verify-keys-subset | `set(r) != VERIFY_KEYS` -> `not set(r) >= VERIFY_KEYS` | KILLED | 1 ids, first test_verify_alias_keys |
| m-verify-values-subset | m-verify-values-subset | `set(g) != {"Call", PUT_VALUE}` -> `not set(g) >= {"Call", PUT_VALUE}` | KILLED | 1 ids, first test_verify_values |
| m-call-dmin | m-call-dmin | `if clo < 0:` -> `if clo < -1:` | KILLED | 1 ids, first test_verify_call_dmin |
| m-call-dmax | m-call-dmax | `if chi > 1:` -> `if chi > 2:` | KILLED | 1 ids, first test_verify_bounds_and_edges |
| m-put-dmax-lt | m-put-dmax-lt | `if phi > 0:` -> `if phi > 1:` | KILLED | 2 ids, first test_verify_put_dmax, test_verify_two_pairs_one_fails |
| m-put-dmin | m-put-dmin | `if plo < -1:` -> `if plo < -2:` | KILLED | 1 ids, first test_verify_bounds_and_edges |
| m-verify-nan-ok | m-verify-nan-ok | `ok = math.isfinite(lo) and math.isfinite(hi)` -> `ok = True` | KILLED | 1 ids, first test_verify_delta_not_number |
| m-verify-after-schemas | m-verify-after-schemas | `if a.verify_puts:\n        return verify_puts(a.verify_puts)\n    s...` -> `start = date.fromisoformat(a.start)\n    OUT.mkdir(parents=True, ex...` | KILLED | 5 ids, first test_verify_bad_spec, test_verify_pass |
| m-yearly-last-date | m-yearly-last-date | `for d in reversed(ds)` -> `for d in ds` | KILLED | 2 ids, first test_real_bac_yearly_selector, test_verify_selectors |
| m-puts-behind-return | m-puts-behind-return | `if not (opath.exists() and not force):` -> `if opath.exists() and not force:\n        return\n    if True:` | KILLED | 9 ids, first test_chunk_count_mismatch[2], test_chunk_count_mismatch[4] |
| m-zero-row-writes-file | m-zero-row-writes-file | `if rows:\n        write(ppath, rows, gz=True)\n        return` -> `write(ppath, rows, gz=True)\n    if rows:\n        return` | KILLED | 4 ids, first test_puts_rows_absent, test_rerun_after_zero_retries |
| m-count-check-removed | m-count-check-removed | `if n != len(part):` -> `if False:` | KILLED | 3 ids, first test_chunk_count_mismatch[2], test_chunk_count_mismatch[4] |
| m-calls-query-put | m-calls-query-put | `AND call_put = 'Call' AND` -> `AND call_put = 'Put' AND` | KILLED | 1 ids, first test_calls_query_unchanged |
| m-dtb3-header-loose | m-dtb3-header-loose | `if lines[0] != DTB3_HEADER:` -> `if not lines[0].endswith("DTB3"):` | KILLED | 1 ids, first test_dtb3_header[DATE,DTB3\n2026-11-25,4.16\n-dtb3: header DATE,DTB3] |
| m-dtb3-dot-zero | m-dtb3-dot-zero | `if f[1] in ("", "."):` -> `if f[1] == ".":\n            f[1] = "0"\n        if f[1] == "":` | KILLED | 2 ids, first test_dtb3_skip_rule, test_dtb3_zero_rows |
| m-dtb3-finite | m-dtb3-finite | `ok = math.isfinite(float(f[1]))` -> `ok = bool(float(f[1])) or True` | KILLED | 4 ids, first test_dtb3_nan_inf[-inf], test_dtb3_nan_inf[NaN] |
| m-dtb3-order | m-dtb3-order | `if not d > prev:` -> `if False:` | KILLED | 3 ids, first test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n-dtb3: 2026-11-24 not after 2026-11-25], test_dtb3_order[observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n-dtb3: 2026-11-24 not after 2026-11-25] |
| m-dtb3-zero-ok | m-dtb3-zero-ok | `if not rows:\n        raise ValueError("dtb3: 0 rows")` -> `(removed)` | KILLED | 1 ids, first test_dtb3_zero_rows |
| m-unexp-substring | m-unexp-substring | `except UnexpectedResponse as e:\n        return False, [], str(e)\n...` -> `except Exception as e:\n        if UNEXPECTED in str(e):\n         ...` | KILLED | 1 ids, first test_verify_request_failed |
| m-unexp-startswith | m-unexp-startswith | `except UnexpectedResponse as e:\n        return False, [], str(e)\n...` -> `except Exception as e:\n        if isinstance(e, RuntimeError) and ...` | KILLED | 1 ids, first test_verify_request_failed |
| m-unexp-catch-runtime | m-unexp-catch-runtime | `except UnexpectedResponse as e:\n        return False, [], str(e)` -> `except RuntimeError as e:\n        return False, [], str(e)` | KILLED | 1 ids, first test_verify_request_failed |
| m-unexp-raise-plain | m-unexp-raise-plain | `raise UnexpectedResponse(f"{UNEXPECTED}status {st}")\n        if _n...` -> `raise RuntimeError(f"{UNEXPECTED}status {st}")\n        if _norm_sq...` | KILLED | 5 ids, first test_echo_normalisation, test_strict_echo_show_tables |
| m-rows-falsy-empty | m-rows-falsy-empty | `str(d.get("sql_query")), d.get("rows")` -> `str(d.get("sql_query")), d.get("rows") or []` | KILLED | 1 ids, first test_strict_echo_show_tables |
| m-count-rows-check-off | m-count-rows-check-off | `if len(cnt) != 1:\n            raise UnexpectedResponse(f"{UNEXPECT...` -> `(removed)` | KILLED | 1 ids, first test_puts_rows_absent |
| m-spec-catch-off | m-spec-catch-off | `try:\n            tk, ds = _verify_dates(spec)\n        except Valu...` -> `tk, ds = _verify_dates(spec)` | KILLED | 1 ids, first test_verify_bad_spec |

Run 2 of 8, realtest rows part 1 (02:30:43-02:37:23 UTC, times from its output file): `scripts/mutants.py --ref 065bca3` with `--rows /tmp/scratchpad/i2-149-r2-a85qm4n9/gen/rows_rt_p1.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1`, runner exit 1. Run by the earlier round 2 agent (its output file /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1.txt; its full command line, e.g. its `--timeout`, is not recorded there). Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1
REF 065bca3 = 065bca3ed7d996948571f04ed530c7970a80f0e1
FILE ccbot/realtest.py sha256 8399ccf4f5ab906c4dc66866a77ee6a956d41bc66090c7598e1ebe5e54ca7eda == 065bca3ed7d9:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 065bca3ed7d9:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 065bca3ed7d9:tests/conftest.py
FILE tests/test_realtest.py sha256 7a650fa5306b575e506f81df050ccab9f07bea44de0e667eb28ed8a270487085 == 065bca3ed7d9:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1/tmph5uzh5wi/pyc-base-1n0snxt8
BASE exit 0 | 70 ids | 065bca3ed7d9 | 70 passed, 0 skipped
rt2-088 ERROR (3 errors) | 26 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1/tmph5uzh5wi/pyc-0-jlnj8egn
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-089 KILLED | 26 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1/tmph5uzh5wi/pyc-1-9r0uq1tz
    FAILED tests.test_realtest::test_bid_fills_cost_more_than_mid
    FAILED tests.test_realtest::test_call_put_filter_collision
    FAILED tests.test_realtest::test_drop_input[dividends]
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_drop_input[options]
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_drop_input[prices]
    FAILED tests.test_realtest::test_drop_input[splits]
    FAILED tests.test_realtest::test_drop_input[volhist]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_empty_options_file_no_check[gzip_of_nothing]
    FAILED tests.test_realtest::test_empty_options_file_no_check[zero_bytes]
    FAILED tests.test_realtest::test_nan_iv_rows_dropped_and_counted
    FAILED tests.test_realtest::test_one_gap_warning_with_count_and_dates
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_interior_gap_mo
    FAILED tests.test_realtest::test_real_min_years_filter
    FAILED tests.test_realtest::test_real_options_calls_only
    FAILED tests.test_realtest::test_run_end_to_end
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-090 ERROR (3 errors) | 24 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1/tmph5uzh5wi/pyc-2-umz8yk43
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-091 KILLED | 24 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1/tmph5uzh5wi/pyc-3-4cm325hd
    FAILED tests.test_realtest::test_bid_fills_cost_more_than_mid
    FAILED tests.test_realtest::test_call_put_filter_collision
    FAILED tests.test_realtest::test_drop_input[dividends]
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_drop_input[options]
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_drop_input[prices]
    FAILED tests.test_realtest::test_drop_input[splits]
    FAILED tests.test_realtest::test_drop_input[volhist]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_nan_iv_rows_dropped_and_counted
    FAILED tests.test_realtest::test_one_gap_warning_with_count_and_dates
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_interior_gap_mo
    FAILED tests.test_realtest::test_real_min_years_filter
    FAILED tests.test_realtest::test_real_options_calls_only
    FAILED tests.test_realtest::test_run_end_to_end
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-092 SURVIVED | 0 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1/tmph5uzh5wi/pyc-4-8w1gunqy
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-093 KILLED | 5 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1/tmph5uzh5wi/pyc-5-pxeg2t3p
    FAILED tests.test_realtest::test_call_put_filter_collision
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_options_calls_only
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-094 KILLED | 4 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1/tmph5uzh5wi/pyc-6-__ww0z8t
    FAILED tests.test_realtest::test_nan_iv_rows_dropped_and_counted
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-095 KILLED | 23 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1/tmph5uzh5wi/pyc-7-6z8cj4kv
    FAILED tests.test_realtest::test_bid_fills_cost_more_than_mid
    FAILED tests.test_realtest::test_call_put_filter_collision
    FAILED tests.test_realtest::test_drop_input[dividends]
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_drop_input[options]
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_drop_input[prices]
    FAILED tests.test_realtest::test_drop_input[splits]
    FAILED tests.test_realtest::test_drop_input[volhist]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_nan_iv_rows_dropped_and_counted
    FAILED tests.test_realtest::test_one_gap_warning_with_count_and_dates
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_interior_gap_mo
    FAILED tests.test_realtest::test_real_min_years_filter
    FAILED tests.test_realtest::test_run_end_to_end
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-096 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1/tmph5uzh5wi/pyc-8-zd2o_zgu
    FAILED tests.test_realtest::test_nan_iv_rows_dropped_and_counted
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-097 KILLED | 4 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1/tmph5uzh5wi/pyc-9-q3l3s0mz
    FAILED tests.test_realtest::test_call_put_filter_collision
    FAILED tests.test_realtest::test_nan_iv_rows_dropped_and_counted
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-098 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1/tmph5uzh5wi/pyc-10-prjs0mxl
    FAILED tests.test_realtest::test_options_bid_ask_filter
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-099 KILLED | 21 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p1/tmph5uzh5wi/pyc-11-46buv310
    FAILED tests.test_realtest::test_bid_fills_cost_more_than_mid
    FAILED tests.test_realtest::test_drop_input[dividends]
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_drop_input[options]
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_drop_input[prices]
    FAILED tests.test_realtest::test_drop_input[splits]
    FAILED tests.test_realtest::test_drop_input[volhist]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_one_gap_warning_with_count_and_dates
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_interior_gap_mo
    FAILED tests.test_realtest::test_real_min_years_filter
    FAILED tests.test_realtest::test_run_end_to_end
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
ROWS 12
```

Mutant base: 70 ids at 065bca3ed7d9
Mutant rows: 12

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| load_ticker/cmp@+52.1:is-not | rt2-088 | `oc is None` -> `oc is not None` | ERROR (3 errors) | 26 failed of 70 ids (the runner lists no ids for an ERROR row) |
| load_ticker/not@+55.1:drop | rt2-089 | `not oc.empty` -> `oc.empty` | KILLED | 26 ids, first test_bid_fills_cost_more_than_mid, test_call_put_filter_collision |
| load_ticker/cmp@+56.1:in | rt2-090 | `"call_put" not in oc.columns` -> `"call_put" in oc.columns` | ERROR (3 errors) | 24 failed of 70 ids (the runner lists no ids for an ERROR row) |
| load_ticker/cmp@+58.1:ne | rt2-091 | `oc["call_put"] == "Call"` -> `oc["call_put"] != "Call"` | KILLED | 24 ids, first test_bid_fills_cost_more_than_mid, test_call_put_filter_collision |
| load_ticker/call@+59.1:drop | rt2-092 | `int((~calls).sum())` -> `(~calls).sum()` | SURVIVED | none |
| load_ticker/test@+60.1:negate | rt2-093 | `n_other` -> `not n_other` | KILLED | 5 ids, first test_call_put_filter_collision, test_options_bid_ask_filter |
| load_ticker/cmp@+72.1:ge | rt2-094 | `oc.iv > 0` -> `oc.iv >= 0` | KILLED | 4 ids, first test_nan_iv_rows_dropped_and_counted, test_real_counts_bac[d0.150_dte14-24_noE_hold_bid] |
| load_ticker/cmp@+72.1:le | rt2-095 | `oc.iv > 0` -> `oc.iv <= 0` | KILLED | 23 ids, first test_bid_fills_cost_more_than_mid, test_call_put_filter_collision |
| load_ticker/call@+73.1:drop | rt2-096 | `int((~good).sum())` -> `(~good).sum()` | KILLED | 1 ids, first test_nan_iv_rows_dropped_and_counted |
| load_ticker/test@+74.1:negate | rt2-097 | `dropped` -> `not dropped` | KILLED | 4 ids, first test_call_put_filter_collision, test_nan_iv_rows_dropped_and_counted |
| load_ticker/cmp@+77.1:ge | rt2-098 | `oc.ask > 0` -> `oc.ask >= 0` | KILLED | 1 ids, first test_options_bid_ask_filter |
| load_ticker/cmp@+77.1:le | rt2-099 | `oc.ask > 0` -> `oc.ask <= 0` | KILLED | 21 ids, first test_bid_fills_cost_more_than_mid, test_drop_input[dividends] |

Run 3 of 8, realtest rows part 2 (02:37:29-02:44:17 UTC, times from its output file): `scripts/mutants.py --ref 065bca3` with `--rows /tmp/scratchpad/i2-149-r2-a85qm4n9/gen/rows_rt_p2.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2`, runner exit 0. Run by the earlier round 2 agent (its output file /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2.txt; its full command line, e.g. its `--timeout`, is not recorded there). Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2
REF 065bca3 = 065bca3ed7d996948571f04ed530c7970a80f0e1
FILE ccbot/realtest.py sha256 8399ccf4f5ab906c4dc66866a77ee6a956d41bc66090c7598e1ebe5e54ca7eda == 065bca3ed7d9:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 065bca3ed7d9:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 065bca3ed7d9:tests/conftest.py
FILE tests/test_realtest.py sha256 7a650fa5306b575e506f81df050ccab9f07bea44de0e667eb28ed8a270487085 == 065bca3ed7d9:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2/tmpwepd1kbf/pyc-base-4jjkt87r
BASE exit 0 | 70 ids | 065bca3ed7d9 | 70 passed, 0 skipped
rt2-100 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2/tmpwepd1kbf/pyc-0-pfngusvc
    FAILED tests.test_realtest::test_options_bid_ask_filter
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-101 KILLED | 21 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2/tmpwepd1kbf/pyc-1-vp2j_y48
    FAILED tests.test_realtest::test_bid_fills_cost_more_than_mid
    FAILED tests.test_realtest::test_drop_input[dividends]
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_drop_input[options]
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_drop_input[prices]
    FAILED tests.test_realtest::test_drop_input[splits]
    FAILED tests.test_realtest::test_drop_input[volhist]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_one_gap_warning_with_count_and_dates
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_interior_gap_mo
    FAILED tests.test_realtest::test_real_min_years_filter
    FAILED tests.test_realtest::test_run_end_to_end
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-102 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2/tmpwepd1kbf/pyc-2-7g_haiew
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-103 KILLED | 21 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2/tmpwepd1kbf/pyc-3-1plowhzz
    FAILED tests.test_realtest::test_bid_fills_cost_more_than_mid
    FAILED tests.test_realtest::test_drop_input[dividends]
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_drop_input[options]
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_drop_input[prices]
    FAILED tests.test_realtest::test_drop_input[splits]
    FAILED tests.test_realtest::test_drop_input[volhist]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_one_gap_warning_with_count_and_dates
    FAILED tests.test_realtest::test_options_bid_ask_filter
    FAILED tests.test_realtest::test_options_without_call_put
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_interior_gap_mo
    FAILED tests.test_realtest::test_real_min_years_filter
    FAILED tests.test_realtest::test_run_end_to_end
    FAILED tests.test_realtest::test_simulate_no_lookahead_and_accounting
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-104 KILLED | 12 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2/tmpwepd1kbf/pyc-4-hj0kgs37
    FAILED tests.test_realtest::test_drop_input[puts]
    FAILED tests.test_realtest::test_drop_input[puts_call_put]
    FAILED tests.test_realtest::test_drop_input[puts_empty]
    FAILED tests.test_realtest::test_load_puts_absent
    FAILED tests.test_realtest::test_load_puts_bad_values
    FAILED tests.test_realtest::test_load_puts_empty[gzip_of_nothing]
    FAILED tests.test_realtest::test_load_puts_empty[header_only]
    FAILED tests.test_realtest::test_load_puts_empty[zero_bytes]
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_cli_writes_nothing
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-105 KILLED | 9 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2/tmpwepd1kbf/pyc-5-0zky3543
    FAILED tests.test_realtest::test_drop_input[puts_call_put]
    FAILED tests.test_realtest::test_drop_input[puts_empty]
    FAILED tests.test_realtest::test_load_puts_bad_values
    FAILED tests.test_realtest::test_load_puts_empty[gzip_of_nothing]
    FAILED tests.test_realtest::test_load_puts_empty[header_only]
    FAILED tests.test_realtest::test_load_puts_empty[zero_bytes]
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-106 KILLED | 5 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2/tmpwepd1kbf/pyc-6-jy8185y2
    FAILED tests.test_realtest::test_drop_input[puts_call_put]
    FAILED tests.test_realtest::test_load_puts_bad_values
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-107 KILLED | 5 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2/tmpwepd1kbf/pyc-7-hvxajdya
    FAILED tests.test_realtest::test_drop_input[puts_call_put]
    FAILED tests.test_realtest::test_load_puts_bad_values
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-108 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2/tmpwepd1kbf/pyc-8-0u_g6i6e
    FAILED tests.test_realtest::test_load_puts_bad_values
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-109 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2/tmpwepd1kbf/pyc-9-uqtmxnes
    FAILED tests.test_realtest::test_drop_input[puts_call_put]
    FAILED tests.test_realtest::test_load_puts_bad_values
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-110 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2/tmpwepd1kbf/pyc-10-p7z6xkpr
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-111 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p2/tmpwepd1kbf/pyc-11-bazderr7
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
ROWS 12
```

Mutant base: 70 ids at 065bca3ed7d9
Mutant rows: 12

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| load_ticker/cmp@+77.2:gt | rt2-100 | `oc.bid >= 0` -> `oc.bid > 0` | KILLED | 1 ids, first test_options_bid_ask_filter |
| load_ticker/cmp@+77.2:lt | rt2-101 | `oc.bid >= 0` -> `oc.bid < 0` | KILLED | 21 ids, first test_bid_fills_cost_more_than_mid, test_drop_input[dividends] |
| load_ticker/cmp@+77.3:gt | rt2-102 | `oc.ask >= oc.bid` -> `oc.ask > oc.bid` | KILLED | 2 ids, first test_options_bid_ask_filter, test_real_counts_bac[d0.150_dte14-24_noE_hold_bid] |
| load_ticker/cmp@+77.3:lt | rt2-103 | `oc.ask >= oc.bid` -> `oc.ask < oc.bid` | KILLED | 21 ids, first test_bid_fills_cost_more_than_mid, test_drop_input[dividends] |
| load_puts/cmp@+6.1:is-not | rt2-104 | `pt is None` -> `pt is not None` | KILLED | 12 ids, first test_drop_input[puts], test_drop_input[puts_call_put] |
| load_puts/test@+8.1:negate | rt2-105 | `pt.empty` -> `not pt.empty` | KILLED | 9 ids, first test_drop_input[puts_call_put], test_drop_input[puts_empty] |
| load_puts/cmp@+10.1:not-in | rt2-106 | `"call_put" in pt.columns` -> `"call_put" not in pt.columns` | KILLED | 5 ids, first test_drop_input[puts_call_put], test_load_puts_bad_values |
| load_puts/cmp@+11.1:eq | rt2-107 | `vals != [PUT_VALUE]` -> `vals == [PUT_VALUE]` | KILLED | 5 ids, first test_drop_input[puts_call_put], test_load_puts_bad_values |
| load_puts/cmp@+11.1:lt | rt2-108 | `vals != [PUT_VALUE]` -> `vals < [PUT_VALUE]` | KILLED | 1 ids, first test_load_puts_bad_values |
| load_puts/cmp@+11.1:gt | rt2-109 | `vals != [PUT_VALUE]` -> `vals > [PUT_VALUE]` | KILLED | 2 ids, first test_drop_input[puts_call_put], test_load_puts_bad_values |
| load_puts/cmp@+23.1:ge | rt2-110 | `pt.iv > 0` -> `pt.iv >= 0` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/cmp@+23.1:le | rt2-111 | `pt.iv > 0` -> `pt.iv <= 0` | KILLED | 3 ids, first test_load_puts_positive_delta, test_put_feasibility_cli_counts |

Run 4 of 8, realtest rows part 3 (02:44:21-02:51:36 UTC, times from its output file): `scripts/mutants.py --ref 065bca3` with `--rows /tmp/scratchpad/i2-149-r2-a85qm4n9/gen/rows_rt_p3.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3`, runner exit 0. Run by the earlier round 2 agent (its output file /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3.txt; its full command line, e.g. its `--timeout`, is not recorded there). Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3
REF 065bca3 = 065bca3ed7d996948571f04ed530c7970a80f0e1
FILE ccbot/realtest.py sha256 8399ccf4f5ab906c4dc66866a77ee6a956d41bc66090c7598e1ebe5e54ca7eda == 065bca3ed7d9:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 065bca3ed7d9:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 065bca3ed7d9:tests/conftest.py
FILE tests/test_realtest.py sha256 7a650fa5306b575e506f81df050ccab9f07bea44de0e667eb28ed8a270487085 == 065bca3ed7d9:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3/tmphg6nz69i/pyc-base-tp8h2w6z
BASE exit 0 | 70 ids | 065bca3ed7d9 | 70 passed, 0 skipped
rt2-112 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3/tmphg6nz69i/pyc-0-hjddc4bj
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-113 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3/tmphg6nz69i/pyc-1-emfxxm8z
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-114 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3/tmphg6nz69i/pyc-2-ufq8cali
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-115 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3/tmphg6nz69i/pyc-3-ift0fb57
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-116 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3/tmphg6nz69i/pyc-4-3omfzh5m
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-117 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3/tmphg6nz69i/pyc-5-5azzt9rj
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-118 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3/tmphg6nz69i/pyc-6-wb7afee1
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-119 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3/tmphg6nz69i/pyc-7-lwji0fpz
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-120 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3/tmphg6nz69i/pyc-8-i2p2xhw9
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-121 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3/tmphg6nz69i/pyc-9-ap_54a9i
    FAILED tests.test_realtest::test_load_puts_positive_delta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-122 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3/tmphg6nz69i/pyc-10-4h7cx4p7
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-123 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p3/tmphg6nz69i/pyc-11-d6v66gbd
    FAILED tests.test_realtest::test_load_puts_positive_delta
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
ROWS 12
```

Mutant base: 70 ids at 065bca3ed7d9
Mutant rows: 12

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| load_puts/call@+24.1:drop | rt2-112 | `int((~good).sum())` -> `(~good).sum()` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/test@+25.1:negate | rt2-113 | `dropped` -> `not dropped` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/cmp@+28.1:ge | rt2-114 | `pt.ask > 0` -> `pt.ask >= 0` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/cmp@+28.1:le | rt2-115 | `pt.ask > 0` -> `pt.ask <= 0` | KILLED | 3 ids, first test_load_puts_positive_delta, test_put_feasibility_cli_counts |
| load_puts/cmp@+28.2:gt | rt2-116 | `pt.bid >= 0` -> `pt.bid > 0` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/cmp@+28.2:lt | rt2-117 | `pt.bid >= 0` -> `pt.bid < 0` | KILLED | 3 ids, first test_load_puts_positive_delta, test_put_feasibility_cli_counts |
| load_puts/cmp@+28.3:gt | rt2-118 | `pt.ask >= pt.bid` -> `pt.ask > pt.bid` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/cmp@+28.3:lt | rt2-119 | `pt.ask >= pt.bid` -> `pt.ask < pt.bid` | KILLED | 3 ids, first test_load_puts_positive_delta, test_put_feasibility_cli_counts |
| load_puts/cmp@+29.1:ge | rt2-120 | `pt.delta > 0` -> `pt.delta >= 0` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/cmp@+29.1:le | rt2-121 | `pt.delta > 0` -> `pt.delta <= 0` | KILLED | 3 ids, first test_load_puts_positive_delta, test_put_feasibility_cli_counts |
| load_puts/call@+30.1:drop | rt2-122 | `int(pos.sum())` -> `pos.sum()` | KILLED | 1 ids, first test_load_puts_positive_delta |
| load_puts/test@+31.1:negate | rt2-123 | `n_pos` -> `not n_pos` | KILLED | 1 ids, first test_load_puts_positive_delta |

Run 5 of 8, realtest rows part 4 (02:51:40-02:59:00 UTC, times from its output file): `scripts/mutants.py --ref 065bca3` with `--rows /tmp/scratchpad/i2-149-r2-a85qm4n9/gen/rows_rt_p4.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4`, runner exit 0. Run by the earlier round 2 agent (its output file /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4.txt; its full command line, e.g. its `--timeout`, is not recorded there). Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4
REF 065bca3 = 065bca3ed7d996948571f04ed530c7970a80f0e1
FILE ccbot/realtest.py sha256 8399ccf4f5ab906c4dc66866a77ee6a956d41bc66090c7598e1ebe5e54ca7eda == 065bca3ed7d9:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 065bca3ed7d9:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 065bca3ed7d9:tests/conftest.py
FILE tests/test_realtest.py sha256 7a650fa5306b575e506f81df050ccab9f07bea44de0e667eb28ed8a270487085 == 065bca3ed7d9:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4/tmposrq86kw/pyc-base-t7rk21s6
BASE exit 0 | 70 ids | 065bca3ed7d9 | 70 passed, 0 skipped
rt2-124 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4/tmposrq86kw/pyc-0-63d5f71w
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-125 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4/tmposrq86kw/pyc-1-ite7nx7n
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-126 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4/tmposrq86kw/pyc-2-a1cvbaal
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-127 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4/tmposrq86kw/pyc-3-ys1q9kqb
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-128 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4/tmposrq86kw/pyc-4-gmqgwp0y
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-129 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4/tmposrq86kw/pyc-5-e2aar90x
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-130 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4/tmposrq86kw/pyc-6-w66ax9py
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-131 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4/tmposrq86kw/pyc-7-15fswik_
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-132 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4/tmposrq86kw/pyc-8-zz82_x9a
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-133 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4/tmposrq86kw/pyc-9-g3mdax6s
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-134 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4/tmposrq86kw/pyc-10-7b1ddcvu
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-135 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p4/tmposrq86kw/pyc-11-f8as0slm
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
ROWS 12
```

Mutant base: 70 ids at 065bca3ed7d9
Mutant rows: 12

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| put_feasibility/cmp@+9.1:lt | rt2-124 | `start <= d <= last` -> `start < d <= last` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+9.1:gt | rt2-125 | `start <= d <= last` -> `start > d <= last` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/cmp@+9.2:lt | rt2-126 | `start <= d <= last` -> `start <= d < last` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+9.2:gt | rt2-127 | `start <= d <= last` -> `start <= d > last` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/and@+10.1:swap | rt2-128 | `start <= d and d > last` -> `start <= d or d > last` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/opnd@+10.1:drop | rt2-129 | `start <= d and d > last` -> `d > last` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+10.1:lt | rt2-130 | `start <= d` -> `start < d` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+10.1:gt | rt2-131 | `start <= d` -> `start > d` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/opnd@+10.2:drop | rt2-132 | `start <= d and d > last` -> `start <= d` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+10.2:ge | rt2-133 | `d > last` -> `d >= last` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+10.2:le | rt2-134 | `d > last` -> `d <= last` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+15.1:in | rt2-135 | `d not in closes` -> `d in closes` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |

Run 6 of 8, realtest rows part 5 (02:59:04-03:06:04 UTC, times from its output file): `scripts/mutants.py --ref 065bca3` with `--rows /tmp/scratchpad/i2-149-r2-a85qm4n9/gen/rows_rt_p5.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5`, runner exit 0. Run by the earlier round 2 agent (its output file /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5.txt; its full command line, e.g. its `--timeout`, is not recorded there). Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5
REF 065bca3 = 065bca3ed7d996948571f04ed530c7970a80f0e1
FILE ccbot/realtest.py sha256 8399ccf4f5ab906c4dc66866a77ee6a956d41bc66090c7598e1ebe5e54ca7eda == 065bca3ed7d9:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 065bca3ed7d9:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 065bca3ed7d9:tests/conftest.py
FILE tests/test_realtest.py sha256 7a650fa5306b575e506f81df050ccab9f07bea44de0e667eb28ed8a270487085 == 065bca3ed7d9:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5/tmpzc1tig7d/pyc-base-5caofge_
BASE exit 0 | 70 ids | 065bca3ed7d9 | 70 passed, 0 skipped
rt2-136 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5/tmpzc1tig7d/pyc-0-m4br4dh0
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-137 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5/tmpzc1tig7d/pyc-1-y9venuta
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-138 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5/tmpzc1tig7d/pyc-2-w_ibp9eb
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-139 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5/tmpzc1tig7d/pyc-3-fq9hwqkb
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-140 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5/tmpzc1tig7d/pyc-4-jalky80a
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-141 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5/tmpzc1tig7d/pyc-5-b83wz4h_
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-142 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5/tmpzc1tig7d/pyc-6-810ko8m7
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-143 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5/tmpzc1tig7d/pyc-7-p7mfsjx0
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-144 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5/tmpzc1tig7d/pyc-8-2qoes0vt
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-145 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5/tmpzc1tig7d/pyc-9-kfgc7rd1
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-146 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p5/tmpzc1tig7d/pyc-10-5rzg8m2d
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
ROWS 11
```

Mutant base: 70 ids at 065bca3ed7d9
Mutant rows: 11

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| put_feasibility/or@+21.1:swap | rt2-136 | `picked is None or picked[0] not in set(g.expiration)` -> `picked is None and picked[0] not in set(g.expiration)` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/opnd@+21.1:drop | rt2-137 | `picked is None or picked[0] not in set(g.expiration)` -> `picked[0] not in set(g.expiration)` | KILLED | 1 ids, first test_put_feasibility_cli_counts |
| put_feasibility/cmp@+21.1:is-not | rt2-138 | `picked is None` -> `picked is not None` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/opnd@+21.2:drop | rt2-139 | `picked is None or picked[0] not in set(g.expiration)` -> `picked is None` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+21.2:in | rt2-140 | `picked[0] not in set(g.expiration)` -> `picked[0] in set(g.expiration)` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/cmp@+24.1:ne | rt2-141 | `g.expiration == picked[0]` -> `g.expiration != picked[0]` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+24.1:le | rt2-142 | `g.expiration == picked[0]` -> `g.expiration <= picked[0]` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+24.1:ge | rt2-143 | `g.expiration == picked[0]` -> `g.expiration >= picked[0]` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+24.2:ge | rt2-144 | `g.bid > 0.0` -> `g.bid >= 0.0` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/cmp@+24.2:le | rt2-145 | `g.bid > 0.0` -> `g.bid <= 0.0` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/cmp@+26.1:is-not | rt2-146 | `s is None` -> `s is not None` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |

Run 7 of 8, realtest rows part 6 (03:06:08-03:12:52 UTC, times from its output file): `scripts/mutants.py --ref 065bca3` with `--rows /tmp/scratchpad/i2-149-r2-a85qm4n9/gen/rows_rt_p6.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6`, runner exit 0. Run by the earlier round 2 agent (its output file /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6.txt; its full command line, e.g. its `--timeout`, is not recorded there). Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6
REF 065bca3 = 065bca3ed7d996948571f04ed530c7970a80f0e1
FILE ccbot/realtest.py sha256 8399ccf4f5ab906c4dc66866a77ee6a956d41bc66090c7598e1ebe5e54ca7eda == 065bca3ed7d9:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 065bca3ed7d9:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 065bca3ed7d9:tests/conftest.py
FILE tests/test_realtest.py sha256 7a650fa5306b575e506f81df050ccab9f07bea44de0e667eb28ed8a270487085 == 065bca3ed7d9:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6/tmpz_u7yy_t/pyc-base-kivbin1_
BASE exit 0 | 70 ids | 065bca3ed7d9 | 70 passed, 0 skipped
rt2-147 KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6/tmpz_u7yy_t/pyc-0-0xqq1p62
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-148 SURVIVED | 0 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6/tmpz_u7yy_t/pyc-1-enqqiave
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-149 SURVIVED | 0 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6/tmpz_u7yy_t/pyc-2-rwsh7yg7
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-150 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6/tmpz_u7yy_t/pyc-3-p6fwvja6
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-151 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6/tmpz_u7yy_t/pyc-4-s8un13y0
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-152 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6/tmpz_u7yy_t/pyc-5-h9cxolga
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-153 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6/tmpz_u7yy_t/pyc-6-nhc5lbry
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-154 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6/tmpz_u7yy_t/pyc-7-bqoleh4r
    FAILED tests.test_realtest::test_main_spy_append
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_cli_writes_nothing
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-155 KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6/tmpz_u7yy_t/pyc-8-m14n6c6d
    FAILED tests.test_realtest::test_main_spy_append
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_cli_writes_nothing
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-156 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6/tmpz_u7yy_t/pyc-9-9_ksv7h4
    FAILED tests.test_realtest::test_main_spy_append
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-157 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2-a85qm4n9/mut-rt-p6/tmpz_u7yy_t/pyc-10-mbmt6k1j
    FAILED tests.test_realtest::test_main_spy_append
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
ROWS 11
```

Mutant base: 70 ids at 065bca3ed7d9
Mutant rows: 11

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| put_feasibility/cmp@+29.1:ne | rt2-147 | `c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike...` -> `c["put_snap_days"] != c["no_close"] + c["no_expiry"] + c["no_strike...` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_worked_example |
| put_feasibility/cmp@+29.1:le | rt2-148 | `c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike...` -> `c["put_snap_days"] <= c["no_close"] + c["no_expiry"] + c["no_strike...` | SURVIVED | none |
| put_feasibility/cmp@+29.1:ge | rt2-149 | `c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike...` -> `c["put_snap_days"] >= c["no_close"] + c["no_expiry"] + c["no_strike...` | SURVIVED | none |
| put_feasibility/call@+31.1:drop | rt2-150 | `str(tried[0])` -> `tried[0]` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/test@+31.1:negate | rt2-151 | `if tried` -> `if not tried` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/call@+31.2:drop | rt2-152 | `str(tried[-1])` -> `tried[-1]` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| put_feasibility/test@+31.2:negate | rt2-153 | `if tried` -> `if not tried` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| main/test@+10.1:negate | rt2-154 | `if a.tickers` -> `if not a.tickers` | KILLED | 3 ids, first test_main_spy_append, test_put_feasibility_cli_counts |
| main/test@+11.1:negate | rt2-155 | `a.put_feasibility` -> `not a.put_feasibility` | KILLED | 3 ids, first test_main_spy_append, test_put_feasibility_cli_counts |
| main/and@+24.1:swap | rt2-156 | `"SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()` -> `"SPY" not in tks or (Path(a.data) / "prices" / "SPY.csv").exists()` | KILLED | 1 ids, first test_main_spy_append |
| main/opnd@+24.1:drop | rt2-157 | `"SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()` -> `(Path(a.data) / "prices" / "SPY.csv").exists()` | KILLED | 1 ids, first test_main_spy_append |

Run 8 of 8, realtest rows part 7 (re-run by this continuation; the earlier part 7 was cut off) (03:20:53-03:27:53 UTC): `python3 scripts/mutants.py --ref 065bca3 --rows /tmp/scratchpad/i2-149-r2b-45m50u7o/gen/rows_rt_p7.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7 --timeout 300` (with the item-107 variables below), runner exit 0. Whole runner output:
```
SCRATCH created /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7
REF 065bca3 = 065bca3ed7d996948571f04ed530c7970a80f0e1
FILE ccbot/realtest.py sha256 8399ccf4f5ab906c4dc66866a77ee6a956d41bc66090c7598e1ebe5e54ca7eda == 065bca3ed7d9:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 065bca3ed7d9:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 065bca3ed7d9:tests/conftest.py
FILE tests/test_realtest.py sha256 7a650fa5306b575e506f81df050ccab9f07bea44de0e667eb28ed8a270487085 == 065bca3ed7d9:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7/tmpmmyyd31r/pyc-base-m4q8fbmx
BASE exit 0 | 70 ids | 065bca3ed7d9 | 70 passed, 0 skipped
rt2-158 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7/tmpmmyyd31r/pyc-0-o7oiv3nf
    FAILED tests.test_realtest::test_main_spy_append
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
rt2-159 KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7/tmpmmyyd31r/pyc-1-thgs3pz6
    FAILED tests.test_realtest::test_main_spy_append
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
m-feas-after-zero KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7/tmpmmyyd31r/pyc-2-y3x4rdsz
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
m-loader-filter-removed KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7/tmpmmyyd31r/pyc-3-15hkgwm9
    FAILED tests.test_realtest::test_call_put_filter_collision
    FAILED tests.test_realtest::test_options_without_call_put
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
m-loader-nocol-default-call KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7/tmpmmyyd31r/pyc-4-rrir_ksg
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_options_without_call_put
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
m-loader-empty-check KILLED | 3 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7/tmpmmyyd31r/pyc-5-zy7ih2n9
    FAILED tests.test_realtest::test_empty_options_file_no_check[gzip_of_nothing]
    FAILED tests.test_realtest::test_empty_options_file_no_check[zero_bytes]
    FAILED tests.test_realtest::test_real_options_calls_only
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
m-puts-values-any KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7/tmpmmyyd31r/pyc-6-ketiildo
    FAILED tests.test_realtest::test_load_puts_bad_values
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
m-puts-empty-none KILLED | 4 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7/tmpmmyyd31r/pyc-7-kywncx_b
    FAILED tests.test_realtest::test_drop_input[puts_empty]
    FAILED tests.test_realtest::test_load_puts_empty[gzip_of_nothing]
    FAILED tests.test_realtest::test_load_puts_empty[header_only]
    FAILED tests.test_realtest::test_load_puts_empty[zero_bytes]
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
m-feas-no-early-return KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7/tmpmmyyd31r/pyc-8-q8a1jy6z
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_cli_writes_nothing
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
m-feas-spy-append KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7/tmpmmyyd31r/pyc-9-jsgefipu
    FAILED tests.test_realtest::test_put_feasibility_cli_counts
    FAILED tests.test_realtest::test_put_feasibility_cli_writes_nothing
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
m-drop-else KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i2-149-r2b-45m50u7o/mut-rt-p7/tmpmmyyd31r/pyc-10-adle9sk6
    FAILED tests.test_realtest::test_drop_input[puts]
RESTORED tests/test_realtest.py sha256 7a650fa5306b
ROWS 11
```

Mutant base: 70 ids at 065bca3ed7d9
Mutant rows: 11

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| main/cmp@+24.1:in | rt2-158 | `"SPY" not in tks` -> `"SPY" in tks` | KILLED | 1 ids, first test_main_spy_append |
| main/opnd@+24.2:drop | rt2-159 | `"SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()` -> `"SPY" not in tks` | KILLED | 1 ids, first test_main_spy_append |
| m-feas-after-zero | m-feas-after-zero | `after = sum(1 for d in pd_.chain if start <= d and d > last)` -> `after = 0` | KILLED | 1 ids, first test_put_feasibility_worked_example |
| m-loader-filter-removed | m-loader-filter-removed | `oc = oc[calls]` -> `(removed)` | KILLED | 2 ids, first test_call_put_filter_collision, test_options_without_call_put |
| m-loader-nocol-default-call | m-loader-nocol-default-call | `if "call_put" not in oc.columns:\n            raise ValueError(REAL...` -> `if "call_put" not in oc.columns:\n            oc["call_put"] = "Call"` | KILLED | 2 ids, first test_drop_input[options_call_put], test_options_without_call_put |
| m-loader-empty-check | m-loader-empty-check | `chain, quotes, dropped = {}, {}, 0\n    if not oc.empty:` -> `chain, quotes, dropped = {}, {}, 0\n    if "call_put" not in oc.col...` | KILLED | 3 ids, first test_empty_options_file_no_check[gzip_of_nothing], test_empty_options_file_no_check[zero_bytes] |
| m-puts-values-any | m-puts-values-any | `if vals != [PUT_VALUE]:` -> `if PUT_VALUE not in vals:` | KILLED | 1 ids, first test_load_puts_bad_values |
| m-puts-empty-none | m-puts-empty-none | `if pt.empty:\n        raise ValueError(REALTEST_MISSING["puts_empty...` -> `if pt.empty:\n        return PutData({}, {}, 0, 0, [])` | KILLED | 4 ids, first test_drop_input[puts_empty], test_load_puts_empty[gzip_of_nothing] |
| m-feas-no-early-return | m-feas-no-early-return | `print(f"{tk} n/a: {e}", flush=True)\n        return` -> `print(f"{tk} n/a: {e}", flush=True)` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_cli_writes_nothing |
| m-feas-spy-append | m-feas-spy-append | `if a.put_feasibility:` -> `if "SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exist...` | KILLED | 2 ids, first test_put_feasibility_cli_counts, test_put_feasibility_cli_writes_nothing |
| m-drop-else | m-drop-else | `elif kind == "puts":                                               ...` -> `(removed)` | KILLED | 1 ids, first test_drop_input[puts] |


Survivors: 4 SURVIVED rows (fr2-008, rt2-092, rt2-148, rt2-149), each with a column-0 `equivalent:` line below; they are round 1's fr008, rt090, rt139 and rt140 with the same mutation. Round 1's fr024/fr026 (`verify_pair` startswith/lstrip on the old except line) are gone with that code (04 R2 Tests 2). 2 ERROR rows (rt2-088, rt2-090) detected as described above. Every 04 mutant id (round 1 and round 2) is KILLED, including m-unexp-substring (SURVIVED as i3-unexp-substring in 06).

equivalent: sql/cmp@+9.2:ge `i` runs over `range(tries)`, so `i <= tries - 1` on every pass and `i >= tries - 1` is true exactly when `i == tries - 1` is (unchanged retry line).
equivalent: load_ticker/call@+59.1:drop `n_other` is used only in `if n_other:` and in an f-string; numpy's int64 from `.sum()` has the same truth value and prints the same digits as `int()` of it (`f"{numpy.int64(3)}" == "3"`).
equivalent: put_feasibility/cmp@+29.1:le every day in `days` (start <= d <= last) adds 1 to exactly one counter (`no_close` then `continue`, `no_expiry` then `continue`, else `no_strike` or `put_in_tolerance`), and `put_days_after_last_close` is outside the sum, so `put_snap_days` always equals the sum and `<=` is true whenever `==` is; the assert never fires on either side (rt2-147, `!=`, is KILLED: it fires on every call).
equivalent: put_feasibility/cmp@+29.1:ge the same partition as put_feasibility/cmp@+29.1:le: the two sides are always equal, so `>=` and `==` are both always true.


#### Compound checks (round 2, conjuncts.py, item 125)

Windows: `load_ticker --lines 199-229` is still its whole options block (from `oc = _read(...)` at L199 to the `quotes` comprehension ending L228; round 2 changes no line above L300: `git diff -U0 418e4f6 065bca3 -- ccbot/realtest.py` has hunks only at new lines 304-307, 309-310 and 328). Every other target is the whole function. The fetcher's `main` is no longer a target: its body after argument parsing is `run_fetch` (04 R2 F-1), so the only `main/` keys are realtest's 6 and round 1's same-prefix gap (Deviations 1) is gone. Each listing below was run at 065bca3 by this continuation and is byte-equal to the earlier agent's listing in /tmp/scratchpad/i2-149-r2-a85qm4n9/conj (`cmp`, 9 of 9 the same). Each block ends with the exit code in brackets.

```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py sql
sql/or@+9.1:swap "deadline exceeded" not in str(d.get("query_execution_message")) or i == tries - 1
sql/opnd@+9.1:drop "deadline exceeded" not in str(d.get("query_execution_message"))
sql/cmp@+9.1:in "deadline exceeded" not in str(d.get("query_execution_message"))
sql/call@+9.1:drop str(d.get("query_execution_message"))
sql/opnd@+9.2:drop i == tries - 1
sql/cmp@+9.2:ne i == tries - 1
sql/cmp@+9.2:le i == tries - 1
sql/cmp@+9.2:ge i == tries - 1
sql/test@+13.1:negate strict
sql/call@+14.1:drop str(d.get("sql_query"))
sql/cmp@+15.1:eq st != "Success"
sql/cmp@+17.1:eq _norm_sql(echo) != _norm_sql(q)
sql/cmp@+17.1:lt _norm_sql(echo) != _norm_sql(q)
sql/cmp@+17.1:gt _norm_sql(echo) != _norm_sql(q)
sql/and@+21.1:swap rows is not None and not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/opnd@+21.1:drop rows is not None
sql/cmp@+21.1:is rows is not None
sql/opnd@+21.2:drop not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/not@+21.1:drop not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/and@+21.2:swap isinstance(rows, list) and all(isinstance(r, dict) for r in rows)
sql/opnd@+21.3:drop isinstance(rows, list)
sql/opnd@+21.4:drop all(isinstance(r, dict) for r in rows)
sql/cmp@+23.1:in d.get("query_execution_status") not in ("Success", "RowLimit")
sql/or@+26.1:swap d.get("rows", []) or []
sql/opnd@+26.1:drop d.get("rows", [])
sql/opnd@+26.2:drop []
NOT LISTED other-call 25
NOT LISTED subscript 1
NOT LISTED binop 7
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 26
(exit 0)
```
```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py sql --check work/149/05-build-report.md
sql/or@+9.1:swap "deadline exceeded" not in str(d.get("query_execution_message")) or i == tries - 1
sql/opnd@+9.1:drop "deadline exceeded" not in str(d.get("query_execution_message"))
sql/cmp@+9.1:in "deadline exceeded" not in str(d.get("query_execution_message"))
sql/call@+9.1:drop str(d.get("query_execution_message"))
sql/opnd@+9.2:drop i == tries - 1
sql/cmp@+9.2:ne i == tries - 1
sql/cmp@+9.2:le i == tries - 1
sql/cmp@+9.2:ge i == tries - 1
sql/test@+13.1:negate strict
sql/call@+14.1:drop str(d.get("sql_query"))
sql/cmp@+15.1:eq st != "Success"
sql/cmp@+17.1:eq _norm_sql(echo) != _norm_sql(q)
sql/cmp@+17.1:lt _norm_sql(echo) != _norm_sql(q)
sql/cmp@+17.1:gt _norm_sql(echo) != _norm_sql(q)
sql/and@+21.1:swap rows is not None and not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/opnd@+21.1:drop rows is not None
sql/cmp@+21.1:is rows is not None
sql/opnd@+21.2:drop not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/not@+21.1:drop not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/and@+21.2:swap isinstance(rows, list) and all(isinstance(r, dict) for r in rows)
sql/opnd@+21.3:drop isinstance(rows, list)
sql/opnd@+21.4:drop all(isinstance(r, dict) for r in rows)
sql/cmp@+23.1:in d.get("query_execution_status") not in ("Success", "RowLimit")
sql/or@+26.1:swap d.get("rows", []) or []
sql/opnd@+26.1:drop d.get("rows", [])
sql/opnd@+26.2:drop []
NOT LISTED other-call 25
NOT LISTED subscript 1
NOT LISTED binop 7
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 26
CHECK 26 of 26 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py verify_pair
verify_pair/call@+7.1:drop str(e)
verify_pair/not@+11.1:drop not rows
verify_pair/test@+13.1:negate any(set(r) != VERIFY_KEYS for r in rows)
verify_pair/cmp@+13.1:eq set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:lt set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:gt set(r) != VERIFY_KEYS
verify_pair/cmp@+16.1:eq set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:lt set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:gt set(g) != {"Call", PUT_VALUE}
verify_pair/call@+21.1:drop float(g[cp]["dmin"])
verify_pair/call@+21.2:drop float(g[cp]["dmax"])
verify_pair/and@+22.1:swap math.isfinite(lo) and math.isfinite(hi)
verify_pair/opnd@+22.1:drop math.isfinite(lo)
verify_pair/opnd@+22.2:drop math.isfinite(hi)
verify_pair/not@+25.1:drop not ok
verify_pair/cmp@+29.1:le clo < 0
verify_pair/cmp@+29.1:ge clo < 0
verify_pair/cmp@+31.1:ge chi > 1
verify_pair/cmp@+31.1:le chi > 1
verify_pair/cmp@+33.1:ge phi > 0
verify_pair/cmp@+33.1:le phi > 0
verify_pair/cmp@+35.1:le plo < -1
verify_pair/cmp@+35.1:ge plo < -1
NOT LISTED other-call 14
NOT LISTED subscript 16
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 23
(exit 0)
```
```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py verify_pair --check work/149/05-build-report.md
verify_pair/call@+7.1:drop str(e)
verify_pair/not@+11.1:drop not rows
verify_pair/test@+13.1:negate any(set(r) != VERIFY_KEYS for r in rows)
verify_pair/cmp@+13.1:eq set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:lt set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:gt set(r) != VERIFY_KEYS
verify_pair/cmp@+16.1:eq set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:lt set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:gt set(g) != {"Call", PUT_VALUE}
verify_pair/call@+21.1:drop float(g[cp]["dmin"])
verify_pair/call@+21.2:drop float(g[cp]["dmax"])
verify_pair/and@+22.1:swap math.isfinite(lo) and math.isfinite(hi)
verify_pair/opnd@+22.1:drop math.isfinite(lo)
verify_pair/opnd@+22.2:drop math.isfinite(hi)
verify_pair/not@+25.1:drop not ok
verify_pair/cmp@+29.1:le clo < 0
verify_pair/cmp@+29.1:ge clo < 0
verify_pair/cmp@+31.1:ge chi > 1
verify_pair/cmp@+31.1:le chi > 1
verify_pair/cmp@+33.1:ge phi > 0
verify_pair/cmp@+33.1:le phi > 0
verify_pair/cmp@+35.1:le plo < -1
verify_pair/cmp@+35.1:ge plo < -1
NOT LISTED other-call 14
NOT LISTED subscript 16
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 23
CHECK 23 of 23 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py fetch_puts
fetch_puts/and@+4.1:swap ppath.exists() and not force
fetch_puts/opnd@+4.1:drop ppath.exists()
fetch_puts/opnd@+4.2:drop not force
fetch_puts/not@+4.1:drop not force
fetch_puts/cmp@+13.1:eq len(cnt) != 1
fetch_puts/cmp@+13.1:lt len(cnt) != 1
fetch_puts/cmp@+13.1:gt len(cnt) != 1
fetch_puts/call@+15.1:drop int(cnt[0]["n"])
fetch_puts/cmp@+16.1:eq n != len(part)
fetch_puts/cmp@+16.1:lt n != len(part)
fetch_puts/cmp@+16.1:gt n != len(part)
fetch_puts/test@+20.1:negate rows
fetch_puts/cmp@+24.1:ge calls > 0
fetch_puts/cmp@+24.1:le calls > 0
NOT LISTED other-call 18
NOT LISTED subscript 2
NOT LISTED binop 4
NOT LISTED augassign 1
NOT LISTED int-constant 4
CONJUNCTS 14
(exit 0)
```
```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py fetch_puts --check work/149/05-build-report.md
fetch_puts/and@+4.1:swap ppath.exists() and not force
fetch_puts/opnd@+4.1:drop ppath.exists()
fetch_puts/opnd@+4.2:drop not force
fetch_puts/not@+4.1:drop not force
fetch_puts/cmp@+13.1:eq len(cnt) != 1
fetch_puts/cmp@+13.1:lt len(cnt) != 1
fetch_puts/cmp@+13.1:gt len(cnt) != 1
fetch_puts/call@+15.1:drop int(cnt[0]["n"])
fetch_puts/cmp@+16.1:eq n != len(part)
fetch_puts/cmp@+16.1:lt n != len(part)
fetch_puts/cmp@+16.1:gt n != len(part)
fetch_puts/test@+20.1:negate rows
fetch_puts/cmp@+24.1:ge calls > 0
fetch_puts/cmp@+24.1:le calls > 0
NOT LISTED other-call 18
NOT LISTED subscript 2
NOT LISTED binop 4
NOT LISTED augassign 1
NOT LISTED int-constant 4
CONJUNCTS 14
CHECK 14 of 14 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py parse_dtb3
parse_dtb3/cmp@+4.1:eq lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:lt lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:gt lines[0] != DTB3_HEADER
parse_dtb3/not@+8.1:drop not ln
parse_dtb3/cmp@+11.1:eq len(f) != 2
parse_dtb3/cmp@+11.1:lt len(f) != 2
parse_dtb3/cmp@+11.1:gt len(f) != 2
parse_dtb3/not@+17.1:drop not d > prev
parse_dtb3/cmp@+17.1:ge d > prev
parse_dtb3/cmp@+17.1:le d > prev
parse_dtb3/cmp@+20.1:not-in f[1] in ("", ".")
parse_dtb3/call@+24.1:drop float(f[1])
parse_dtb3/not@+27.1:drop not ok
parse_dtb3/not@+30.1:drop not rows
NOT LISTED other-call 14
NOT LISTED subscript 13
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 16
CONJUNCTS 14
(exit 0)
```
```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py parse_dtb3 --check work/149/05-build-report.md
parse_dtb3/cmp@+4.1:eq lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:lt lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:gt lines[0] != DTB3_HEADER
parse_dtb3/not@+8.1:drop not ln
parse_dtb3/cmp@+11.1:eq len(f) != 2
parse_dtb3/cmp@+11.1:lt len(f) != 2
parse_dtb3/cmp@+11.1:gt len(f) != 2
parse_dtb3/not@+17.1:drop not d > prev
parse_dtb3/cmp@+17.1:ge d > prev
parse_dtb3/cmp@+17.1:le d > prev
parse_dtb3/cmp@+20.1:not-in f[1] in ("", ".")
parse_dtb3/call@+24.1:drop float(f[1])
parse_dtb3/not@+27.1:drop not ok
parse_dtb3/not@+30.1:drop not rows
NOT LISTED other-call 14
NOT LISTED subscript 13
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 16
CONJUNCTS 14
CHECK 14 of 14 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py run_fetch
run_fetch/test@+3.1:negate a.verify_puts
run_fetch/not@+8.1:drop not sch.exists()
run_fetch/or@+11.1:swap not bxm.exists() or a.force
run_fetch/opnd@+11.1:drop not bxm.exists()
run_fetch/not@+11.1:drop not bxm.exists()
run_fetch/opnd@+11.2:drop a.force
run_fetch/call@+15.1:drop t.strip()
run_fetch/call@+15.2:drop t.strip()
run_fetch/test@+30.1:negate failed
run_fetch/test@+31.1:negate failed
NOT LISTED other-call 25
NOT LISTED subscript 0
NOT LISTED binop 4
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 10
(exit 0)
```
```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py run_fetch --check work/149/05-build-report.md
run_fetch/test@+3.1:negate a.verify_puts
run_fetch/not@+8.1:drop not sch.exists()
run_fetch/or@+11.1:swap not bxm.exists() or a.force
run_fetch/opnd@+11.1:drop not bxm.exists()
run_fetch/not@+11.1:drop not bxm.exists()
run_fetch/opnd@+11.2:drop a.force
run_fetch/call@+15.1:drop t.strip()
run_fetch/call@+15.2:drop t.strip()
run_fetch/test@+30.1:negate failed
run_fetch/test@+31.1:negate failed
NOT LISTED other-call 25
NOT LISTED subscript 0
NOT LISTED binop 4
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 10
CHECK 10 of 10 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py ccbot/realtest.py load_ticker --lines 199-229
load_ticker/cmp@+52.1:is-not oc is None
load_ticker/not@+55.1:drop not oc.empty
load_ticker/cmp@+56.1:in "call_put" not in oc.columns
load_ticker/cmp@+58.1:ne oc["call_put"] == "Call"
load_ticker/call@+59.1:drop int((~calls).sum())
load_ticker/test@+60.1:negate n_other
load_ticker/cmp@+72.1:ge oc.iv > 0
load_ticker/cmp@+72.1:le oc.iv > 0
load_ticker/call@+73.1:drop int((~good).sum())
load_ticker/test@+74.1:negate dropped
load_ticker/cmp@+77.1:ge oc.ask > 0
load_ticker/cmp@+77.1:le oc.ask > 0
load_ticker/cmp@+77.2:gt oc.bid >= 0
load_ticker/cmp@+77.2:lt oc.bid >= 0
load_ticker/cmp@+77.3:gt oc.ask >= oc.bid
load_ticker/cmp@+77.3:lt oc.ask >= oc.bid
NOT LISTED other-call 30
NOT LISTED subscript 13
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 16
(exit 0)
```
```
$ python3 scripts/conjuncts.py ccbot/realtest.py load_ticker --lines 199-229 --check work/149/05-build-report.md
load_ticker/cmp@+52.1:is-not oc is None
load_ticker/not@+55.1:drop not oc.empty
load_ticker/cmp@+56.1:in "call_put" not in oc.columns
load_ticker/cmp@+58.1:ne oc["call_put"] == "Call"
load_ticker/call@+59.1:drop int((~calls).sum())
load_ticker/test@+60.1:negate n_other
load_ticker/cmp@+72.1:ge oc.iv > 0
load_ticker/cmp@+72.1:le oc.iv > 0
load_ticker/call@+73.1:drop int((~good).sum())
load_ticker/test@+74.1:negate dropped
load_ticker/cmp@+77.1:ge oc.ask > 0
load_ticker/cmp@+77.1:le oc.ask > 0
load_ticker/cmp@+77.2:gt oc.bid >= 0
load_ticker/cmp@+77.2:lt oc.bid >= 0
load_ticker/cmp@+77.3:gt oc.ask >= oc.bid
load_ticker/cmp@+77.3:lt oc.ask >= oc.bid
NOT LISTED other-call 30
NOT LISTED subscript 13
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 16
CHECK 16 of 16 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py ccbot/realtest.py load_puts
load_puts/cmp@+6.1:is-not pt is None
load_puts/test@+8.1:negate pt.empty
load_puts/cmp@+10.1:not-in "call_put" in pt.columns
load_puts/cmp@+11.1:eq vals != [PUT_VALUE]
load_puts/cmp@+11.1:lt vals != [PUT_VALUE]
load_puts/cmp@+11.1:gt vals != [PUT_VALUE]
load_puts/cmp@+23.1:ge pt.iv > 0
load_puts/cmp@+23.1:le pt.iv > 0
load_puts/call@+24.1:drop int((~good).sum())
load_puts/test@+25.1:negate dropped
load_puts/cmp@+28.1:ge pt.ask > 0
load_puts/cmp@+28.1:le pt.ask > 0
load_puts/cmp@+28.2:gt pt.bid >= 0
load_puts/cmp@+28.2:lt pt.bid >= 0
load_puts/cmp@+28.3:gt pt.ask >= pt.bid
load_puts/cmp@+28.3:lt pt.ask >= pt.bid
load_puts/cmp@+29.1:ge pt.delta > 0
load_puts/cmp@+29.1:le pt.delta > 0
load_puts/call@+30.1:drop int(pos.sum())
load_puts/test@+31.1:negate n_pos
NOT LISTED other-call 37
NOT LISTED subscript 14
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 20
(exit 0)
```
```
$ python3 scripts/conjuncts.py ccbot/realtest.py load_puts --check work/149/05-build-report.md
load_puts/cmp@+6.1:is-not pt is None
load_puts/test@+8.1:negate pt.empty
load_puts/cmp@+10.1:not-in "call_put" in pt.columns
load_puts/cmp@+11.1:eq vals != [PUT_VALUE]
load_puts/cmp@+11.1:lt vals != [PUT_VALUE]
load_puts/cmp@+11.1:gt vals != [PUT_VALUE]
load_puts/cmp@+23.1:ge pt.iv > 0
load_puts/cmp@+23.1:le pt.iv > 0
load_puts/call@+24.1:drop int((~good).sum())
load_puts/test@+25.1:negate dropped
load_puts/cmp@+28.1:ge pt.ask > 0
load_puts/cmp@+28.1:le pt.ask > 0
load_puts/cmp@+28.2:gt pt.bid >= 0
load_puts/cmp@+28.2:lt pt.bid >= 0
load_puts/cmp@+28.3:gt pt.ask >= pt.bid
load_puts/cmp@+28.3:lt pt.ask >= pt.bid
load_puts/cmp@+29.1:ge pt.delta > 0
load_puts/cmp@+29.1:le pt.delta > 0
load_puts/call@+30.1:drop int(pos.sum())
load_puts/test@+31.1:negate n_pos
NOT LISTED other-call 37
NOT LISTED subscript 14
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 20
CHECK 20 of 20 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py ccbot/realtest.py put_feasibility
put_feasibility/cmp@+9.1:lt start <= d <= last
put_feasibility/cmp@+9.1:gt start <= d <= last
put_feasibility/cmp@+9.2:lt start <= d <= last
put_feasibility/cmp@+9.2:gt start <= d <= last
put_feasibility/and@+10.1:swap start <= d and d > last
put_feasibility/opnd@+10.1:drop start <= d
put_feasibility/cmp@+10.1:lt start <= d
put_feasibility/cmp@+10.1:gt start <= d
put_feasibility/opnd@+10.2:drop d > last
put_feasibility/cmp@+10.2:ge d > last
put_feasibility/cmp@+10.2:le d > last
put_feasibility/cmp@+15.1:in d not in closes
put_feasibility/or@+21.1:swap picked is None or picked[0] not in set(g.expiration)
put_feasibility/opnd@+21.1:drop picked is None
put_feasibility/cmp@+21.1:is-not picked is None
put_feasibility/opnd@+21.2:drop picked[0] not in set(g.expiration)
put_feasibility/cmp@+21.2:in picked[0] not in set(g.expiration)
put_feasibility/cmp@+24.1:ne g.expiration == picked[0]
put_feasibility/cmp@+24.1:le g.expiration == picked[0]
put_feasibility/cmp@+24.1:ge g.expiration == picked[0]
put_feasibility/cmp@+24.2:ge g.bid > 0.0
put_feasibility/cmp@+24.2:le g.bid > 0.0
put_feasibility/cmp@+26.1:is-not s is None
put_feasibility/cmp@+29.1:ne c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+29.1:le c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+29.1:ge c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/call@+31.1:drop str(tried[0])
put_feasibility/test@+31.1:negate tried
put_feasibility/call@+31.2:drop str(tried[-1])
put_feasibility/test@+31.2:negate tried
NOT LISTED other-call 17
NOT LISTED subscript 23
NOT LISTED binop 7
NOT LISTED augassign 3
NOT LISTED int-constant 15
CONJUNCTS 30
(exit 0)
```
```
$ python3 scripts/conjuncts.py ccbot/realtest.py put_feasibility --check work/149/05-build-report.md
put_feasibility/cmp@+9.1:lt start <= d <= last
put_feasibility/cmp@+9.1:gt start <= d <= last
put_feasibility/cmp@+9.2:lt start <= d <= last
put_feasibility/cmp@+9.2:gt start <= d <= last
put_feasibility/and@+10.1:swap start <= d and d > last
put_feasibility/opnd@+10.1:drop start <= d
put_feasibility/cmp@+10.1:lt start <= d
put_feasibility/cmp@+10.1:gt start <= d
put_feasibility/opnd@+10.2:drop d > last
put_feasibility/cmp@+10.2:ge d > last
put_feasibility/cmp@+10.2:le d > last
put_feasibility/cmp@+15.1:in d not in closes
put_feasibility/or@+21.1:swap picked is None or picked[0] not in set(g.expiration)
put_feasibility/opnd@+21.1:drop picked is None
put_feasibility/cmp@+21.1:is-not picked is None
put_feasibility/opnd@+21.2:drop picked[0] not in set(g.expiration)
put_feasibility/cmp@+21.2:in picked[0] not in set(g.expiration)
put_feasibility/cmp@+24.1:ne g.expiration == picked[0]
put_feasibility/cmp@+24.1:le g.expiration == picked[0]
put_feasibility/cmp@+24.1:ge g.expiration == picked[0]
put_feasibility/cmp@+24.2:ge g.bid > 0.0
put_feasibility/cmp@+24.2:le g.bid > 0.0
put_feasibility/cmp@+26.1:is-not s is None
put_feasibility/cmp@+29.1:ne c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+29.1:le c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+29.1:ge c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/call@+31.1:drop str(tried[0])
put_feasibility/test@+31.1:negate tried
put_feasibility/call@+31.2:drop str(tried[-1])
put_feasibility/test@+31.2:negate tried
NOT LISTED other-call 17
NOT LISTED subscript 23
NOT LISTED binop 7
NOT LISTED augassign 3
NOT LISTED int-constant 15
CONJUNCTS 30
CHECK 30 of 30 listed covered, 0 missing, 0 unknown
(exit 0)
```

```
$ python3 scripts/conjuncts.py ccbot/realtest.py main
main/test@+10.1:negate a.tickers
main/test@+11.1:negate a.put_feasibility
main/and@+24.1:swap "SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()
main/opnd@+24.1:drop "SPY" not in tks
main/cmp@+24.1:in "SPY" not in tks
main/opnd@+24.2:drop (Path(a.data) / "prices" / "SPY.csv").exists()
NOT LISTED other-call 32
NOT LISTED subscript 13
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 8
CONJUNCTS 6
(exit 0)
```
```
$ python3 scripts/conjuncts.py ccbot/realtest.py main --check work/149/05-build-report.md
main/test@+10.1:negate a.tickers
main/test@+11.1:negate a.put_feasibility
main/and@+24.1:swap "SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()
main/opnd@+24.1:drop "SPY" not in tks
main/cmp@+24.1:in "SPY" not in tks
main/opnd@+24.2:drop (Path(a.data) / "prices" / "SPY.csv").exists()
NOT LISTED other-call 32
NOT LISTED subscript 13
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 8
CONJUNCTS 6
CHECK 6 of 6 listed covered, 0 missing, 0 unknown
(exit 0)
```


NOT LISTED kinds (n > 0), per target, round 2; none gets a hand row, for the reason given:
- `sql` other-call 25, subscript 1, binop 7, int-constant 7 (same counts as round 1): the calls are `_norm_sql` (v10b), `str(...)`/`isinstance`/`all` (keyed rows fr2-015 to fr2-018 and their call rows), `UnexpectedResponse(...)` with the round 1 texts (pinned by the type asserts in test_strict_*, m-unexp-raise-plain KILLED) and the error texts; `echo[:80]` only shortens a message. Binops and int constants are on the unchanged URL/retry lines, pinned by `test_deadline_retry_unchanged`.
- `verify_pair` other-call 14 (round 1: 15; `isinstance(e, RuntimeError)` left with the old except line), subscript 16, int-constant 4: the subscripts are reads into reason texts, each pinned by an exact reason assertion (v3, v7, v11); the int constants are the bounds 0, 1, -1, keyed as cmp rows and m-call-dmin/m-call-dmax/m-put-dmax-lt/m-put-dmin. `type(e).__name__` in the `request failed` text is pinned by test_verify_request_failed (c) (`ValueError`).
- `fetch_puts` other-call 18 (round 1: 15; new: `len(cnt)` twice and `UnexpectedResponse(...)`), subscript 2, binop 4, augassign 1, int-constant 4 (new: the `1` in `len(cnt) != 1`, keyed as fetch_puts/cmp@+13.1 rows fr2-054 to fr2-056): `cnt[0]["n"]` and `int(...)` are pinned by v18 and test_puts_rows_absent (iii); the `count rows <n>` text by legs (iv) and (v); `rows += part` by `test_puts_paged_with_count` (total 1437); the window constants 5/80/20 are the calls query's, pinned word for word by v5.
- `parse_dtb3` other-call 14, subscript 13, augassign 1, int-constant 16 (unchanged from round 1): `lines[0]`, `f[0]`, `f[1]` and the text caps `[:80]`/`[:20]` feed exact error texts (v8b-v8f); `blank += 1` is pinned by v8 (`2 blank skipped`).
- `run_fetch` other-call 25, binop 4, int-constant 4: round 1's fetcher `main` body after `parse_args`, moved without change (its parser calls stay in `main` and are not in this window); the binops build SOURCES.json and the FAILED line (pinned by `FAILED: X` / `ALL OK`); `verify_puts(...)` first is pinned by v15 (m-verify-after-schemas KILLED).
- `load_ticker` (lines 199-229) other-call 30, subscript 13, binop 6, int-constant 5 (unchanged): the `oc["call_put"]`, `oc[calls]` and `(~calls).sum()` are pinned by f1 and m-loader-filter-removed; the rest are the unchanged frame build and filters, whose filters are keyed.
- `load_puts` other-call 37, subscript 14, binop 6, int-constant 5 (unchanged): the same frame build as load_ticker; the filters are keyed and f3 pins every kept strike and both counts.
- `put_feasibility` other-call 17 (round 1: 16; new: the `sum(...)` of the after count), subscript 23, binop 7, augassign 3, int-constant 15: `c[...] += 1`, `c["put_monthly_quoted"]` and `c["put_days_after_last_close"]` are pinned by f5's whole-dict equality and its after-count legs (0, 0, 2, 1); `timedelta(days=90)` and `[-1]` (last close, last day) by f5's last-close leg; `-cfg["target_delta"]` by f5's same-strike assertion.
- `main` (realtest) other-call 32, subscript 13, binop 5, int-constant 8 (unchanged, byte-equal to round 1): the header's config reads are pinned by f9's exact header text; the `n/a` line by f9; the SPY lines by `test_main_spy_append`.

## Real-data effect (diff_reports output, pasted)
RI-013, 04 step 9. Before: base 75870bc (worktree /tmp/scratchpad/i2-149-r1-dbigry6k/base), 23:51:49-00:03:14 UTC. After: build afbdc41 (worktree /tmp/scratchpad/i2-149-r1-dbigry6k/head), 00:07:25-00:19:05 UTC; ccbot/ and config/ are byte-equal at afbdc41 and 2d07b5b (`git diff --stat afbdc41 2d07b5b -- ccbot/ config/` prints nothing). Both runs used the same data dir `--data /home/claude/cover-calls/data/real`, unchanged by this item; its content hash `(cd data/real && find . -type f | sort | xargs sha256sum | sha256sum)` = `fa29a0e8ca1d448c424c6dc4041d98f7fae44e003b4e8517ee9c98ae337798ba`. Python 3.13.18, pandas 3.0.5 (`python3 -c "import sys, pandas; print(sys.version.split()[0], pandas.__version__)"`), both runs with `PYTHONDONTWRITEBYTECODE=1` and a scratch `PYTHONPYCACHEPREFIX`. Commands: `python3 -m ccbot.realtest --data /home/claude/cover-calls/data/real --out /tmp/scratchpad/i2-149-r1-dbigry6k/before` (in the base worktree) and the same with `--out /tmp/scratchpad/i2-149-r1-dbigry6k/after` (in the build worktree); full runs, no `--tickers`. Then `python3 scripts/diff_reports.py /tmp/scratchpad/i2-149-r1-dbigry6k/before /tmp/scratchpad/i2-149-r1-dbigry6k/after`, exit 0, whole output:
```
CSV bot_rule_by_ticker.csv: match key, rows 54 -> 54, matched 54, added 0, removed 0, changed 0; by column: none
CSV grid_in_sample.csv: match key, rows 1020 -> 1020, matched 1020, added 0, removed 0, changed 0; by column: none
JSON summary.json: NaN tokens: before 0, after 0; changes 0
CSV trades_AAL.csv: match key, rows 4 -> 4, matched 4, added 0, removed 0, changed 0; by column: none
CSV trades_BAC.csv: match key, rows 22 -> 22, matched 22, added 0, removed 0, changed 0; by column: none
CSV trades_BMY.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_CMCSA.csv: match key, rows 12 -> 12, matched 12, added 0, removed 0, changed 0; by column: none
CSV trades_CSX.csv: match key, rows 38 -> 38, matched 38, added 0, removed 0, changed 0; by column: none
CSV trades_F.csv: match key, rows 11 -> 11, matched 11, added 0, removed 0, changed 0; by column: none
CSV trades_HBAN.csv: match key, rows 15 -> 15, matched 15, added 0, removed 0, changed 0; by column: none
CSV trades_KEY.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_KMI.csv: match key, rows 16 -> 16, matched 16, added 0, removed 0, changed 0; by column: none
CSV trades_MDLZ.csv: match key, rows 31 -> 31, matched 31, added 0, removed 0, changed 0; by column: none
CSV trades_MO.csv: match key, rows 21 -> 21, matched 21, added 0, removed 0, changed 0; by column: none
CSV trades_OXY.csv: match key, rows 7 -> 7, matched 7, added 0, removed 0, changed 0; by column: none
CSV trades_PFE.csv: match key, rows 12 -> 12, matched 12, added 0, removed 0, changed 0; by column: none
CSV trades_PYPL.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_T.csv: match key, rows 1 -> 1, matched 1, added 0, removed 0, changed 0; by column: none
CSV trades_USB.csv: match key, rows 10 -> 10, matched 10, added 0, removed 0, changed 0; by column: none
CSV trades_VZ.csv: match key, rows 3 -> 3, matched 3, added 0, removed 0, changed 0; by column: none
CSV walkforward_by_ticker.csv: match key, rows 17 -> 17, matched 17, added 0, removed 0, changed 0; by column: none
CSV walkforward_picks.csv: match key, rows 10 -> 10, matched 10, added 0, removed 0, changed 0; by column: none
TOTAL: files 22, only-before 0, only-after 0, not compared 0, json changes 0, csv rows changed 0 added 0 removed 0, columns changed 0
no change
```
TOTAL is all zero, as 04 Expected result says: no new key (REALTEST_MISSING is never written to reports, and `--put-feasibility` returns before `run()`), and the call_put filter dropped 0 rows on all 22 files. The two runs' stdout (the JSON of tickers, skipped, period, bxm_vs_spy) is identical (`diff` printed nothing).

### Round 2 (build 065bca3)
Base for round 2: 418e4f6 (the round 2 build commit's first parent). `git diff --stat afbdc41 418e4f6 -- ccbot/ config/` prints nothing, so round 1's full `after` run above (afbdc41, default inputs, /tmp/scratchpad/i2-149-r1-dbigry6k/after) is a full run with the same inputs as the round 2 base (items 068/073: no new base run needed). Round 2 changes ccbot/realtest.py only inside `put_feasibility` (`git diff -U0 418e4f6 065bca3 -- ccbot/realtest.py`: hunks at new lines 304-307, 309-310, 328), which `run()` never calls. Same data dir; its content hash this round is again `fa29a0e8ca1d448c424c6dc4041d98f7fae44e003b4e8517ee9c98ae337798ba`.

Not done: the full default run at 065bca3 (`python3 -m ccbot.realtest --data <repo>/data/real --out <scratch>/after`). It takes about 11.5 minutes (round 1: 11m40s real, 11m34s user, CPU-bound), longer than one 10-minute foreground call, and a detached run was refused in this session. A try with `--mc-paths 1000` at both commits was stopped by `timeout 580` (exit 124, 03:37:42-03:47:22 UTC; its partial outputs were deleted, not used). See Deviations, round 2.

In its place, three `--tickers` batches covering all 22 tickers (SPY is appended by `main` to each), each run at the base worktree (/tmp/scratchpad/i2-149-r2b-45m50u7o/base, 418e4f6) and the build worktree (.../head, 065bca3) with the same command and default inputs otherwise: `python3 -m ccbot.realtest --data /home/claude/cover-calls/data/real --tickers <batch> --out /tmp/scratchpad/i2-149-r2b-45m50u7o/<n>-<base|head>`, item-107 variables, all exit 0. Batches: sub = BAC,CSX,MDLZ (03:56:14-03:58:06 UTC); b2 = AAL,BMY,CMCSA,F,HBAN,ITUB,KEY,KGC,KMI; b3 = MO,OXY,PBR,PFE,PYPL,T,USB,VALE,VZ (both 03:58:17-04:03:14 UTC). Then `python3 scripts/diff_reports.py <n>-base <n>-head` per batch, whole outputs:
```
$ python3 scripts/diff_reports.py /tmp/scratchpad/i2-149-r2b-45m50u7o/sub-base /tmp/scratchpad/i2-149-r2b-45m50u7o/sub-head
CSV bot_rule_by_ticker.csv: match key, rows 12 -> 12, matched 12, added 0, removed 0, changed 0; by column: none
CSV grid_in_sample.csv: match key, rows 180 -> 180, matched 180, added 0, removed 0, changed 0; by column: none
JSON summary.json: NaN tokens: before 0, after 0; changes 0
CSV trades_BAC.csv: match key, rows 22 -> 22, matched 22, added 0, removed 0, changed 0; by column: none
CSV trades_CSX.csv: match key, rows 38 -> 38, matched 38, added 0, removed 0, changed 0; by column: none
CSV trades_MDLZ.csv: match key, rows 31 -> 31, matched 31, added 0, removed 0, changed 0; by column: none
CSV walkforward_by_ticker.csv: match key, rows 3 -> 3, matched 3, added 0, removed 0, changed 0; by column: none
CSV walkforward_picks.csv: match key, rows 10 -> 10, matched 10, added 0, removed 0, changed 0; by column: none
TOTAL: files 8, only-before 0, only-after 0, not compared 0, json changes 0, csv rows changed 0 added 0 removed 0, columns changed 0
no change
(exit 0)
```
```
$ python3 scripts/diff_reports.py /tmp/scratchpad/i2-149-r2b-45m50u7o/b2-base /tmp/scratchpad/i2-149-r2b-45m50u7o/b2-head
CSV bot_rule_by_ticker.csv: match key, rows 24 -> 24, matched 24, added 0, removed 0, changed 0; by column: none
CSV grid_in_sample.csv: match key, rows 420 -> 420, matched 420, added 0, removed 0, changed 0; by column: none
JSON summary.json: NaN tokens: before 0, after 0; changes 0
CSV trades_AAL.csv: match key, rows 4 -> 4, matched 4, added 0, removed 0, changed 0; by column: none
CSV trades_BMY.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_CMCSA.csv: match key, rows 12 -> 12, matched 12, added 0, removed 0, changed 0; by column: none
CSV trades_F.csv: match key, rows 11 -> 11, matched 11, added 0, removed 0, changed 0; by column: none
CSV trades_HBAN.csv: match key, rows 15 -> 15, matched 15, added 0, removed 0, changed 0; by column: none
CSV trades_KEY.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_KMI.csv: match key, rows 16 -> 16, matched 16, added 0, removed 0, changed 0; by column: none
CSV walkforward_by_ticker.csv: match key, rows 7 -> 7, matched 7, added 0, removed 0, changed 0; by column: none
CSV walkforward_picks.csv: match key, rows 10 -> 10, matched 10, added 0, removed 0, changed 0; by column: none
TOTAL: files 12, only-before 0, only-after 0, not compared 0, json changes 0, csv rows changed 0 added 0 removed 0, columns changed 0
no change
(exit 0)
```
```
$ python3 scripts/diff_reports.py /tmp/scratchpad/i2-149-r2b-45m50u7o/b3-base /tmp/scratchpad/i2-149-r2b-45m50u7o/b3-head
CSV bot_rule_by_ticker.csv: match key, rows 24 -> 24, matched 24, added 0, removed 0, changed 0; by column: none
CSV grid_in_sample.csv: match key, rows 420 -> 420, matched 420, added 0, removed 0, changed 0; by column: none
JSON summary.json: NaN tokens: before 0, after 0; changes 0
CSV trades_MO.csv: match key, rows 21 -> 21, matched 21, added 0, removed 0, changed 0; by column: none
CSV trades_OXY.csv: match key, rows 7 -> 7, matched 7, added 0, removed 0, changed 0; by column: none
CSV trades_PFE.csv: match key, rows 12 -> 12, matched 12, added 0, removed 0, changed 0; by column: none
CSV trades_PYPL.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_T.csv: match key, rows 1 -> 1, matched 1, added 0, removed 0, changed 0; by column: none
CSV trades_USB.csv: match key, rows 10 -> 10, matched 10, added 0, removed 0, changed 0; by column: none
CSV trades_VZ.csv: match key, rows 3 -> 3, matched 3, added 0, removed 0, changed 0; by column: none
CSV walkforward_by_ticker.csv: match key, rows 7 -> 7, matched 7, added 0, removed 0, changed 0; by column: none
CSV walkforward_picks.csv: match key, rows 10 -> 10, matched 10, added 0, removed 0, changed 0; by column: none
TOTAL: files 12, only-before 0, only-after 0, not compared 0, json changes 0, csv rows changed 0 added 0 removed 0, columns changed 0
no change
(exit 0)
```
All three TOTAL lines are zero, and each batch's stdout (the JSON of tickers, skipped, period, bxm_vs_spy) is the same at both commits (`diff` printed nothing, 3 of 3). The per-ticker trade row counts equal round 1's full run (e.g. BAC 22, CSX 38, MDLZ 31, MO 21, T 1). Limit: summary.json, grid_in_sample.csv and the walkforward files are computed per batch here, so the cross-ticker versions of those files were not compared at 065bca3; only the full run does that.

## VPS run list (for the person to approve; nothing here was run against DoltHub or FRED)
Round 2 update (I2, 2026-12-11): the list below is for the round 2 code (065bca3); steps and commands are unchanged from round 1, the expected texts in (i), (i-b) and (iii) are updated. From the repo root on the VPS, on this branch at the commit that holds this file (code 065bca3; no change to it since). No `--force` anywhere: only the missing puts and rates files are fetched; the calls files and every other file stay as they are. The data commit that adds data/real/puts/*.csv.gz, data/real/rates/DTB3.csv and the rewritten data/real/SOURCES.json belongs to item 147 (its I2 pastes the diff_reports run), not to 149.

(i) Verify the put rows first (strict queries, no file written; 16 pairs: BAC yearly = 8 dates 2019-05-10 to 2026-01-01, BAC 2024-10-01, and the last date 2026-11-12 for 7 names; KGC is left out: no calls dates):
```
python3 scripts/fetch_real_data.py --verify-puts BAC,yearly --verify-puts BAC,2024-10-01 --verify-puts BMY,last --verify-puts VZ,last --verify-puts CSX,last --verify-puts OXY,last --verify-puts USB,last --verify-puts MDLZ,last --verify-puts PFE,last
```
Go on only if the last line is `VERIFY PUTS: PASS (16 pairs)` and the exit code is 0. A mistyped SPEC shows as `<SPEC>: bad spec` inside the FAIL line (round 2, A-3), with no traceback; the other specs still run. Any `VERIFY PUTS: FAIL (...)` line: stop and paste it into work/147/03 "VPS results"; nothing has been fetched.

(i-b) One ticker alone first (04 research 1: the long 20-date IN-list query has never had its echo checked; PFE is one of the smaller files):
```
python3 scripts/fetch_real_data.py --tickers PFE
```
Expected: `PFE: puts <date> (+n, total m)` lines, `wrote data/real/puts/PFE.csv.gz (<m> rows)`, `rates: DTB3 1954-01-04..<last>, <n> rows, <m> blank skipped`, last line `ALL OK`. Stop (do not run (ii)) if it ends `FAILED: ...`. In particular: `PFE: FAILED unexpected response: echo ...` (DoltHub rewrote the long query text), `PFE: FAILED unexpected response: rows not a list of objects` (DoltHub returned a `rows` value that is neither a list of objects nor absent/null), `PFE: FAILED unexpected response: count rows <n>` (a COUNT(*) reply without exactly one row), `PFE: FAILED puts: <date> chunk has <got> rows, COUNT <n>`, or `DTB3: FAILED dtb3: ...`. Each of these fails closed (no puts or rates file is written) and needs a decision, not a retry.

(ii) The remaining plan names (PFE's file now exists and is skipped):
```
python3 scripts/fetch_real_data.py --tickers BMY,VZ,BAC,CSX,OXY,USB,MDLZ,PFE,KGC
```
Expected: last line `ALL OK`, or `FAILED: <tickers>` naming only tickers that failed. KGC must not be among them: it prints `KGC: puts: 0 rows (calls 0)` and writes no file. Re-running (ii) after a failure fetches only what is still missing. Note: SOURCES.json is rewritten by every run and its `failed` list holds only that run's failures.

(iii) Put-entry feasibility (prints only, writes nothing, runs no backtest):
```
python3 -m ccbot.realtest --put-feasibility --tickers BMY,VZ,BAC,CSX,OXY,USB,MDLZ,PFE,KGC
```
Expected: the header line `put feasibility from 2020-01-01 (monthly 30-45 DTE, slack 7, abs(delta) nearest 0.275 in [0.2, 0.35], bid > 0; earnings checks not applied: upper bound of put-entry days)`, then one line per ticker `<T> put_snap_days=<n> no_close=<n> no_expiry=<n> no_strike=<n> put_in_tolerance=<n> put_monthly_quoted=<n> put_days_after_last_close=<n> rows_dropped=<n> positive_delta=<n> first=<d> last=<d>` (put_snap_days = no_close + no_expiry + no_strike + put_in_tolerance; put_days_after_last_close is outside that sum), and `KGC n/a: puts: not supplied`. A non-zero `put_days_after_last_close=` means data/real/prices is older than the puts; re-fetch prices with `--force` for the plan tickers before reading the counts (04 R2 Tests 7). The person decides; 149 runs nothing on the VPS. On a run made in December 2026 it is expected to be > 0, since data/real/prices ends 2026-11-12.

Paste the whole output of (i) and (iii) into work/147/03-handoff.md "VPS results" (147's R3 uses them). Keep (i-b)'s and (ii)'s last lines with them.

## Deviations from plan
1. Plan gap, written back to I1 (not fixed here): 04 Compound checks names two targets called `main` (scripts/fetch_real_data.py and ccbot/realtest.py). conjuncts.py keys carry only the function name, so both listings use the prefix `main/` and each `--check` counts the other file's `main/` rows as UNKNOWN (exit 1; MISSING 0 for both, see the two `main` blocks above). This is the gap conjuncts.py's own docstring names ("two files with one function name share a key prefix"). Both `main` key sets have rows (fr076-fr085, rt145-rt150, all KILLED). Options for I1: (a) move the `--put-feasibility` branch body into a helper in ccbot/realtest.py and name that helper as the target (behaviour and output unchanged), or (b) check one of the two `main`s against a separate md, or (c) a conjuncts.py follow-up item that prefixes keys with the file. I did not pick one: each changes the plan's structure or its check rule.
2. Tests added beyond 04's named list (2d07b5b; no code change), to meet 04 Guardrail tests' "each printed key gets one mutant row naming the fixture it fails": the first fetcher run at afbdc41 left 19 survivors, 16 of them killable. Added: `test_deadline_retry_unchanged` (the unchanged L54 retry and `rows: null` on the calls path), `test_main_bxm_and_tickers` (unchanged BXM and `--tickers` lines of the fetcher's main), a `--force` leg in v13, a COUNT-below-rows leg in v18, dmax legs in v12, a one-field line in v8c, the `DATE,DTB3` header in v8b (02's DATE header, which 03 rejects), `FAILED: X`/`ALL OK` assertions, and a `verify_pair` return-value check in v9b. In tests/test_realtest.py: iv 0 and the bid/ask legs in f3 plus int type checks, three f5 rows on 2024-01-03 that would count under a wrong expiry or bid filter, an f5 last-close leg, an int check in `test_nan_iv_rows_dropped_and_counted`, `test_options_bid_ask_filter` and `test_main_spy_append` (unchanged lines inside the named windows). Each one asserts behaviour 03/04 already state; none changes a planned assertion.
3. f1 (`test_call_put_filter_collision`) builds its Call-only control by deleting the Put line from the same gzip text, not by loading the fixture before the rewrite: a pandas write-read round trip changes the last digit of some deltas (1.1670964400467557e-07 vs ...555e-07), so the first form failed on float text, not on the filter.
4. A malformed explicit `--verify-puts` date (`X,2024-13-01`) raises ValueError out of `main` (traceback, exit 1) before any query, instead of a `VERIFY PUTS: FAIL` reason; 03's reason list has no entry for a bad SPEC. Pinned by v16's `pytest.raises(ValueError)`. Named for I3; no reason text was invented.
5. Measured against 03 text: `T,yearly` on BAC gives 8 dates (03: ">= 7 ... 8 if the file holds DoltHub's one 2019 snapshot"): it does (2019-05-10), so step (i) has 16 pairs (03: ">= 15 (16 with a 2019 snapshot)"). Four yearly dates are New Year's Day; DoltHub has call rows on them. Consistent with 03, recorded as information.
6. `PutData.warnings` has no reader in 149 (it is for 147's wheel); f3 pins its text.

Round 2 (I2, 2026-12-11):
- R2-1. Round 1 Deviations 1 (two `main` targets share `main/`) is closed by 04 R2 F-1: the fetcher target is `run_fetch`, and all 9 `--check` runs exit 0 with 0 missing, 0 unknown (pasted above). Round 1 Deviations 4 (malformed SPEC traceback) is closed by A-3: `--verify-puts X` prints `VERIFY PUTS: FAIL (X: bad spec)`, exit 1 (test_verify_bad_spec; m-spec-catch-off KILLED). v16's `pytest.raises(ValueError)` on `_verify_dates` stays, as 04 R2 says.
- R2-2. Test added beyond 04 R2's list: leg (v) of test_puts_rows_absent, a COUNT reply with 2 rows gives `X: FAILED unexpected response: count rows 2`. Reason: legs (i)-(iv) send only 0 or 1 COUNT rows, where `len(cnt) < 1` and `len(cnt) != 1` agree, so without leg (v) the key `fetch_puts/cmp@+13.1:lt` could not be killed (the test's own comment, written by the earlier round 2 agent, gives this reason). It asserts the behaviour 04 R2 Files 1 states ("a COUNT(*) query always returns exactly one row"); no planned assertion changed. With it, fr2-055 is KILLED (run 1).
- R2-3. RI-013 step 9 (04 R2 Tests 6): the full default realtest run at 065bca3 was not made. It needs about 11.5 minutes, over the 10-minute foreground limit, and a detached run was refused in this session. Instead, three `--tickers` batches covering all 22 tickers were compared base (418e4f6) vs build (065bca3), all TOTAL lines zero (Real-data effect, Round 2). The cross-ticker summary.json, grid and walkforward files were compared only per batch. Round 1's full default run (afbdc41) is the base a full build run would be compared with; I3 or the orchestrator can make the one full run at 065bca3 where an 11.5-minute command is allowed.
- R2-4. Guardrail probes ran as three slices of `PROBES` through `main(..., probes=...)` (Guardrail probes, round 2) instead of one `probe_guardrails.py --ref 065bca3` command, for the same 10-minute reason. Each probe ran once; 10 of 10 hold.
- R2-5. This continuation pasted mutant runs 1-7 from the earlier round 2 agent's output files (completed runs with BASE and ROWS) and re-ran only the cut-off part 7 as run 8; the conjuncts listings were re-run here and match that agent's byte for byte.
- R2-6. Written back to the orchestrator: the scratch dir prefix it gave (`i2-149-r2b-`) fails check_pipeline's item-097 SCRATCH_NAME form (`r<digits>-` before the 8 random characters), so `INCOMPLETE: 149 (... 05 Scratch dir '/tmp/scratchpad/i2-149-r2b-45m50u7o' is not the mkdtemp form (item 097))` stays while this file names that dir (check_pipeline, working tree, above). The runs were not repeated in a second dir; that is the orchestrator's call.

Changed-file count at the end of the round (after the commits afbdc41 and 2d07b5b, before the log commit):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```
It prints 0 because the round's code and test files are already committed (items 053/124: code is committed with 05 before the mutants run). The round's count is the one printed before afbdc41 (`4`, pasted in Changes made: ccbot/realtest.py, scripts/fetch_real_data.py, tests/test_realtest.py, tests/test_fetch_real_data.py; 2d07b5b changed two of the same four); the log field uses it, as items 140-148 did.

Round 2 changed-file count (this continuation, run from work/ to show the `:/` top magic; before the round 2 completion commit):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```
It prints 0 and lists no path: round 2's 4 code and test files were committed in 065bca3 with this file's build part (items 053/124), before the mutants ran. Round 2's own count is the one the earlier round 2 agent printed before 065bca3 (`4`, pasted in Round 2 build: ccbot/realtest.py, scripts/fetch_real_data.py, tests/test_fetch_real_data.py, tests/test_realtest.py), so the round 2 log field is `4 files changed`, as in round 1. This continuation changed no file outside work/ and logs/.

`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113). Here `RULES BRANCH: none` (both runs above).

## Recurring issues checked
Checked against every OPEN or ESCALATED entry (RI-001 ESCALATED, RI-014 OPEN, RI-017 OPEN) and the GUARDED ones this item touches.
- RI-001 (ESCALATED): every window in this item has a measured count: calls-only filter 0 non-call rows on 22 files (C4 pin); `BAC,yearly` 8 dates, `last` 8 of 8 plan names, KGC a named FAIL (C4 pin); FRED skip rule 2 written / 2 skipped on v8; f5 partition 3 = 0 + 1 + 1 + 1. The real put-entry counts are the VPS output (iii); nothing claims a put entry exists. 147 stays BLOCKED until it exists.
- RI-002 (GUARDED): no new grep hit (38 = 38 at base); no numeric dataclass default; NULL/text/nan/inf deltas fail verify; "nan"/"inf" rates are errors; a missing call_put column is an error, never "all calls"; four REALTEST_MISSING rows each with a drop test, and the `else: pytest.fail` closes the silent-pass hole (m-drop-else KILLED).
- RI-003: no calendar change; feasibility uses `third_fridays` on the trading calendar, holiday snapshot days (no close) count as `no_close`.
- RI-004/RI-005: f5 re-derived and asserted whole (`+target` = `-target` strike); 03's numbers checked against measurements (Deviations 5).
- RI-006: every count above is copied from a command (runner ROWS/BASE, pytest line, `grep -c`).
- RI-007: Scope FULL; no data/ file committed; the data commit is 147's.
- RI-008: stdlib-only fetcher; builtin `compile()` on 3.11/3.12/3.13; fetcher helpers ran on 3.11.
- RI-009: probes and mutants only in worktrees under /tmp/scratchpad/i2-149-r1-dbigry6k; no `git stash`.
- RI-010: conjuncts listings and `--check` pasted for all 9 targets; the `main` prefix gap is named (Deviations 1).
- RI-012: verify compares key sets, value sets and the status field; the echo compare is equality after one fixed normalisation; the 0-row rule uses a row count.
- RI-013: whole-output diff_reports run, TOTAL all zero.
- RI-014 (OPEN): no clone-depth logic touched.
- RI-015/RI-016: every probe and mutant run carried both bytecode variables (check line above); mutants ran through scripts/mutants.py at committed shas only.
- RI-017 (OPEN): no edit to logs/recurring-issues.md or any shared log by hand; the I2 line is written by `--log`.
- RI-018: probe_guardrails at afbdc41: 10 probes, 10 hold; the tests/test_realtest.py baseline is clean (0 failed, 68 passed).

RI-001: unchanged (ESCALATED); this item adds measured pins (C4) and leaves the put-entry count to the VPS run.
RI-002: GUARDED, unchanged; new input paths (strict replies, puts file, FRED file, call_put column) fail closed with named reasons and drop tests.
RI-013: GUARDED, unchanged; diff_reports TOTAL all zero.

Round 2 (I2, 2026-12-11; logs/recurring-issues.md read first, every OPEN or ESCALATED entry checked: RI-001 ESCALATED, RI-014 OPEN, RI-017 OPEN; plus the GUARDED ones round 2 touches):
- RI-001 (ESCALATED): the new window (put days after the last close) has dated fixture counts 0 / 0 / 2 / 1 from the passing f5 legs, pinned by rt2-133 / rt2-129 / m-feas-after-zero (all KILLED); the real count is the VPS output (iii), expected > 0 since prices end 2026-11-12, and the VPS list says what a non-zero value means. No "always" asserted.
- RI-002 (GUARDED): one new grep hit, `if rows is not None and not (...)` in scripts/fetch_real_data.py (reason in Round 2 build, Connectivity): absent/null `rows` is an empty page only after status Success and an exact echo, and it is never trusted alone (COUNT(*) must be 0; verify gives `no rows`); falsy non-lists stay errors (m-rows-falsy-empty KILLED). No dataclass default, no `>`/`<` on a possibly-NaN value (`d > last` is dates, `len(cnt) != 1` ints).
- RI-003: no calendar change.
- RI-004/RI-005: f5's after-count legs and the 12-empty-chunk count are I1's hand traces, matched by the passing tests; no worked example changed.
- RI-006: every count is copied from a command: ROWS lines (sum 199 = 159 key + 40 hand rows), BASE lines, CHECK lines, probe TOTAL lines, the pytest line, `grep -c`.
- RI-007: Scope FULL; round 2 went back through I1 and I2; no data/ file written or committed.
- RI-008: builtin `compile()` on 3.11/3.12/3.13 (Round 2 build); the new syntax is a class and try/except.
- RI-009: worktrees only under /tmp/scratchpad/i2-149-r2b-45m50u7o (and the runners' own temp dirs inside it); no `git stash`; the earlier agent's dir was read, not written.
- RI-010: 9 listings and 9 `--check` runs pasted, all exit 0 with 0 missing and 0 unknown; NOT LISTED kinds each have a reason.
- RI-012: `verify_pair` now sorts by exception type (`except UnexpectedResponse`), with three in-text negatives (test_verify_request_failed (a)-(c)); m-unexp-substring, m-unexp-startswith, m-unexp-catch-runtime and m-unexp-raise-plain are KILLED.
- RI-013: see Real-data effect, Round 2: three ticker batches covering all 22 tickers, TOTAL zero on each; the full default run at 065bca3 is not done (Deviations R2-3).
- RI-014 (OPEN): no clone-depth logic touched; the parent check_pipeline run was in a full clone.
- RI-015/RI-016: every probe, mutant, realtest and check run made here carried both bytecode variables (check line above); mutants only through scripts/mutants.py at the committed sha 065bca3 (FILE lines hash-equal to the blobs).
- RI-017 (OPEN): no hand edit to logs/recurring-issues.md or any shared log; the I2 line is written by `--log`.
- RI-018: probe baseline on tests/test_realtest.py clean (0 failed, 70 passed); 10 of 10 probes hold.

Round 2 guardrail status (for A1 to copy on main, item 036):
RI-001: ESCALATED, unchanged; the new after-last-close count has fixture pins and a VPS-measured real count.
RI-002: GUARDED, unchanged; the one new grep hit is the planned empty-page rule, checked against COUNT(*).
RI-012: GUARDED, unchanged; the new classifier sorts by type with three in-text negatives (all four 04 mutants KILLED).
RI-013: GUARDED, unchanged; batch diffs zero, full default run at 065bca3 still to make (Deviations R2-3).

## Orchestrator addendum (2026-12-11, after the I2 round 2 log line)
Written by the orchestrator, not I2, to settle Deviations R2-3 and R2-6 before I3.
- R2-6 (scratch name): the orchestrator gave the continuation the wrong prefix `i2-149-r2b-` (its error). It made a new dir with `python3 -c 'import tempfile; print(tempfile.mkdtemp(prefix="i2-149-r2-", dir="/tmp/scratchpad"))'` -> `/tmp/scratchpad/i2-149-r2-f679wyhk` and copied the whole `i2-149-r2b-45m50u7o` dir into it with `cp -a` (contents unchanged; the old dir is kept). Line 4's Scratch dir now names the new dir; the runs in it were made in `i2-149-r2b-45m50u7o` as the sections above say.
- R2-3 (full realtest run at 065bca3): the orchestrator ran it in a detached worktree inside that dir, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i2-149-r2-f679wyhk/pyc python3 -m ccbot.realtest --out /tmp/scratchpad/i2-149-r2-f679wyhk/full-head`, 04:15:39-04:27:20 UTC, `real	11m41.020s`, `exit 0`. Base: round 1's full run at 75870bc (`/tmp/scratchpad/i2-149-r1-dbigry6k/before`, same committed data). `python3 scripts/diff_reports.py /tmp/scratchpad/i2-149-r1-dbigry6k/before /tmp/scratchpad/i2-149-r2-f679wyhk/full-head`:
```
CSV bot_rule_by_ticker.csv: match key, rows 54 -> 54, matched 54, added 0, removed 0, changed 0; by column: none
CSV grid_in_sample.csv: match key, rows 1020 -> 1020, matched 1020, added 0, removed 0, changed 0; by column: none
JSON summary.json: NaN tokens: before 0, after 0; changes 0
CSV trades_AAL.csv: match key, rows 4 -> 4, matched 4, added 0, removed 0, changed 0; by column: none
CSV trades_BAC.csv: match key, rows 22 -> 22, matched 22, added 0, removed 0, changed 0; by column: none
CSV trades_BMY.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_CMCSA.csv: match key, rows 12 -> 12, matched 12, added 0, removed 0, changed 0; by column: none
CSV trades_CSX.csv: match key, rows 38 -> 38, matched 38, added 0, removed 0, changed 0; by column: none
CSV trades_F.csv: match key, rows 11 -> 11, matched 11, added 0, removed 0, changed 0; by column: none
CSV trades_HBAN.csv: match key, rows 15 -> 15, matched 15, added 0, removed 0, changed 0; by column: none
CSV trades_KEY.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_KMI.csv: match key, rows 16 -> 16, matched 16, added 0, removed 0, changed 0; by column: none
CSV trades_MDLZ.csv: match key, rows 31 -> 31, matched 31, added 0, removed 0, changed 0; by column: none
CSV trades_MO.csv: match key, rows 21 -> 21, matched 21, added 0, removed 0, changed 0; by column: none
CSV trades_OXY.csv: match key, rows 7 -> 7, matched 7, added 0, removed 0, changed 0; by column: none
CSV trades_PFE.csv: match key, rows 12 -> 12, matched 12, added 0, removed 0, changed 0; by column: none
CSV trades_PYPL.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_T.csv: match key, rows 1 -> 1, matched 1, added 0, removed 0, changed 0; by column: none
CSV trades_USB.csv: match key, rows 10 -> 10, matched 10, added 0, removed 0, changed 0; by column: none
CSV trades_VZ.csv: match key, rows 3 -> 3, matched 3, added 0, removed 0, changed 0; by column: none
CSV walkforward_by_ticker.csv: match key, rows 17 -> 17, matched 17, added 0, removed 0, changed 0; by column: none
CSV walkforward_picks.csv: match key, rows 10 -> 10, matched 10, added 0, removed 0, changed 0; by column: none
TOTAL: files 22, only-before 0, only-after 0, not compared 0, json changes 0, csv rows changed 0 added 0 removed 0, columns changed 0
no change
exit 0
```

