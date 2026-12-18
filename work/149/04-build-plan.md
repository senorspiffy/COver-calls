# 04 Build plan - 149
Fit verdict: FIT WITH CHANGES

Round 2 (2026-12-11, after I3 FAIL round 1, work/149/06-verification.md): see "## Round 2" at the end. The verdict is unchanged. Round 1 text below is kept as written. The one exception is the RI-012 line, which I3 asked to correct; it now points to round 2.

I1 has no shell. Repo facts below come from reading files in this checkout (branch claude/wheel-realtest-147) with Read/Grep, cited as path:line. Environment fact given by the orchestrator (item 138): sandbox `3.13.18 3.0.5 /usr/local/lib/python3.13/site-packages/pandas/__init__.py`, run 2026-12-10 23:47 UTC. The VPS Python and pandas versions are not known (unverified). The fetcher stays stdlib-only and uses nothing newer than Python 3.10 (pyproject declares >= 3.10, RI-008).

## Fit check
- ~$3k account: this item is research tooling only (a fetcher, a loader filter, and a printed count). It adds no order path, no config, and no screen change. 03 (Fit rows) keeps 147's finding: none of the 8 plan names fits $3k, the put screen stops at OI_UNKNOWN, and a feasibility count is not a screen pass. Nothing here claims a pass. FIT.
- Strategy rules: no rule the person follows (001: slack, tolerance, caps) changes. `put_feasibility` reads config/default.json (monthly_dte, monthly_slack_days, target_delta, tolerance) and writes nothing. So no 001 text update and no request is needed.
- Existing code: the calls query text stays byte-identical (v5). `sql()`/`paged()` keep their old behaviour unless `strict=True`. The `_earnings_state` / `_is_gap` probe anchors (scripts/probe_guardrails.py L34-45) are not touched. Every existing synthetic fixture already writes `call_put: "Call"` (tests/test_realtest.py L61), so the new loader filter changes no existing test. The 22 committed calls files carry the column by construction (03 row 01 D14), and `test_real_min_years_filter` (tests/test_realtest.py L569-577) would fail if one lacked it.
- Data commit: per the orchestrator, the VPS commit adding data/real/puts, data/real/rates and SOURCES.json belongs to item 147 (its I2 pastes the diff_reports run). 149 ships code, tests and the run list only, and commits nothing under data/real/.
- Changes I1 makes to 03 (each one is listed in the Rule trace):
  - C1: `--put-feasibility` branches in `realtest.main` after `tks` is built and **before** the SPY auto-append (ccbot/realtest.py L863-865). Otherwise every run prints an extra `SPY n/a: puts: not supplied` line that nobody asked for.
  - C2: the printed key `in_tolerance=` becomes `put_in_tolerance=`, so it matches the field name 147's VPS results line asks for (work/147/03-handoff.md L187: put_snap_days, put_monthly_quoted, put_in_tolerance). The partition and every count are unchanged.
  - C3: tests/test_fetch_real_data.py gets an autouse fixture that sets `fr.OUT` to tmp_path, replaces `fr.get` with a stub that raises unless a test installs a reply, and replaces `fr.time.sleep` with a no-op. Reason: `OUT = Path("data/real")` is relative (scripts/fetch_real_data.py L33), so a test that forgot to patch it would write into the repo's data/real.
  - C4: real-data pins for two windows 03 measured only by construction or reasoning (see Guardrail tests): the call_put filter drops 0 rows on all 22 committed files, and the BAC `yearly` selector date count.
  - C5: the puts job prints the calls-file row count it compared against in its 0-row line (already in 03) and also prints the total of put rows written. This is information only and is printed by `write()` as `wrote ... (<n> rows)`, which already exists. No code change, noted so I2 does not add a new line.

## Extra research (with sources)
1. DoltHub SQL API docs, re-read 2026-12-10 (https://www.dolthub.com/docs/products/dolthub/api/v1alpha1/sql). They state no row cap, no RowLimit meaning and no length limit for the read `q`. They describe `sql_query` only as "SQL query that was executed", and the example echo carries a trailing `;`. This supports 03 B2 as written: equality after stripping whitespace and one trailing `;`, with RowLimit treated as an error on strict paths, and a per-chunk COUNT(*) cross-check in place of trusting the unverified 1,000-row page size. One risk 03 does not name: the 5 echoes seen so far are short queries, and the long 20-date IN-list query has never been echoed in front of us. If DoltHub normalises long query text, every puts chunk fails closed (ticker in `failed`, no file). That is safe but would stop the run. The VPS list in step 11(i) runs strict verify first, but verify uses the short GROUP BY query, so it does not cover this. Plan: I2 adds to the 05 VPS list a step 11(i-b), `--tickers PFE` alone first (one ticker, the smallest file), before the full (ii). A normalisation problem then shows on one ticker after a few minutes, not after hours.
2. Paging determinism. option_chain's PK is (date, act_symbol, expiration, strike, call_put) (data/real/SCHEMAS.json, 03 row 01 A5). With act_symbol fixed and call_put fixed to one value, `ORDER BY date, expiration, strike` is a total order, so LIMIT/OFFSET pages cannot overlap or skip. The COUNT(*) cross-check therefore covers the remaining failure (a short page). No duplicate-key check is needed. No change.
3. `pricing.pick_strike` (ccbot/pricing.py L53-65) compares `abs(delta)` with `abs(target)` and tests `lo <= abs(delta) <= hi`, so the sign of the target does not matter. 03 step 10's `-cfg["target_delta"]` gives the same result as `+`. Plan: pass `-cfg["target_delta"]` as 03 says, for readability, and add one f5 assertion that `+target` gives the same strike, so a later "fix" to pick_strike's abs() shows up in this test.
4. `expiries.pick_expiry` (ccbot/expiries.py L72-88). With f5's closes 2024-01-02..01-05 and the calendar extended 90 days, the third Fridays are 2024-01-19, 2024-02-16 and 2024-03-15. 2024-02-16 is 45/44/43 DTE on 01-02/03/04, the first in [30, 45], so `in_window=True`. Presidents' Day is 2024-02-19, not a Friday, so nothing moves. This confirms 03's f5 worked example (Self-check row).

## Files to create/change
1. scripts/fetch_real_data.py (change)
   - `PUT_VALUE = "Put"` with a comment (source: DoltHub reads 2026-12-10, work/149 B1; checked per run by `--verify-puts`). `DTB3_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTB3"`. `DTB3_HEADER = "observation_date,DTB3"`.
   - `_norm_sql(q) -> str`: strip, remove one trailing ";", strip.
   - `sql(db, q, tries=4, strict=False)`: the retry loop is unchanged. When strict: `status == "Success"` else `RuntimeError("unexpected response: status <s>")`; `_norm_sql(d.get("sql_query") or "") == _norm_sql(q)` else `... echo <first 80 chars>`; `rows` is a list and every item is a dict, else `... rows not a list of objects`. When not strict: the existing L58 check, byte-identical.
   - `paged(db, q_base, order, strict=False)`: passes `strict` to `sql`.
   - `_calls_dates(tk) -> list[str]` (sorted unique `date` values from `OUT/options/<tk>.csv.gz`, [] when absent or 0 data rows) and `_calls_rows(path) -> int` (gzip + csv.reader, header excluded; a gzip of nothing gives 0).
   - `_verify_dates(spec) -> (tk, [dates]) | (tk, reason)`: `T,YYYY-MM-DD[,...]`, `T,yearly`, `T,last`.
   - `verify_pair(tk, d) -> (ok: bool, lines: list[str], reason: str|None)`: one strict GROUP BY query as in 03 step 2, then rules (i)-(v) in that order. Any exception gives `request failed: <class>`, except a RuntimeError starting with `unexpected response`, which keeps its own text.
   - `verify_puts(specs) -> int`: prints the group lines, then the final `VERIFY PUTS: PASS (<k> pairs)` / `VERIFY PUTS: FAIL (<T> <date>: <reason>; ...)`. Returns 0 or 1.
   - `fetch_puts(tk, s, start, force)`: 03 step 3 (own exists-check, strict paged + COUNT per chunk, 0-row rule, no 0-row file). Called from `fetch_ticker` after the calls block, whose `return` becomes `if not (opath.exists() and not force):`. The calls query literal is unchanged.
   - `parse_dtb3(text) -> (rows, blank)`: 03 step 4 rules, raises `ValueError("dtb3: ...")`. `fetch_rates(force)` writes `OUT/rates/DTB3.csv` via a `.part` file and rename, and prints `rates: DTB3 <first>..<last>, <n> rows, <m> blank skipped`.
   - `main()`: `--verify-puts` (`action="append"`) handled right after `parse_args` (returns `verify_puts(a.verify_puts)`). Rates run after the ticker loop, and any exception appends `DTB3` to `failed`. SOURCES.json gains `"dtb3": DTB3_URL`.
   - Module docstring: puts file, rates file, `--verify-puts` forms, "no 0-row puts file", "run from the repo root".
2. ccbot/realtest.py (change)
   - `PUT_VALUE = "Put"`. Four REALTEST_MISSING rows: `options_call_put`, `puts`, `puts_empty`, `puts_call_put` (texts as in 03 steps 6-7). Module docstring L9: the options file has a call_put column, and non-call rows are dropped with a warning. New input lines for data/real/puts/T.csv.gz (read only by `load_puts` / `--put-feasibility`).
   - `load_ticker` options block (L195 onwards, only when `oc` is not empty): call_put column check, whole-value `== "Call"` filter before the frame rebuild at L196, and the warning `options: <n> non-call rows dropped` when n > 0. Nothing else in the function changes.
   - `@dataclass PutData(chain, quotes, rows_dropped, positive_delta_dropped, warnings)`. `load_puts(root, tk)` reads `root / "puts" / f"{tk}.csv.gz"` in that literal form, so the enumeration regex at tests/test_realtest.py L444 finds it.
   - `put_feasibility(td, pd_, cfg, start) -> dict` with keys put_snap_days, no_close, no_expiry, no_strike, put_in_tolerance (C2), put_monthly_quoted, rows_dropped, positive_delta, first, last. `assert` the partition before returning.
   - `main()`: `--put-feasibility` (store_true). The branch sits after `tks` and before the SPY append (C1). It prints the header line and one line per ticker, catches (FileNotFoundError, ValueError, KeyError) as `<T> n/a: <message>`, and returns before `run()`, creating nothing under `--out`.
3. tests/test_fetch_real_data.py (new). Loads the script with `importlib.util.spec_from_file_location` (as tests/test_commit_step.py L13-15). Autouse fixture C3. Tests v1-v20 as listed in 03 steps 1-4, each a named function (names in "Tests and checks").
4. tests/test_realtest.py (change). DROP_CASES +4. `test_drop_input` gets four new branches and the final `else: pytest.fail(f"no drop test for {kind}")`. `test_realtest_missing_lists_every_input` reads `load_puts` too and uses the new file/key sets. New tests f1-f9 and the C4 real-data pins.

Not changed: ccbot/{bot,rules,screen,costs,expiries,pricing,missing}.py, config/, data/, any paper or live path, `simulate`/`run`/`summarize`, scripts/probe_guardrails.py.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

tests/test_fetch_real_data.py (no network; every `get` reply is a fixture):
- test_strict_echo_show_tables (v9), test_strict_status_rowlimit (v10), test_echo_normalisation (v10b), test_put_value_matches_realtest (v19)
- test_verify_pass (v1), test_verify_values (v2, plus the one-group `values ['Call']` case), test_verify_put_dmax (v3), test_verify_no_rows (v4), test_verify_call_dmin (v7), test_verify_bounds_and_edges (v11), test_verify_delta_not_number (v12: None and "abc"), test_verify_show_tables_fails (v9b), test_verify_alias_keys (v9c), test_verify_runs_first (v15), test_verify_selectors (v16, including absent and 0-row calls files), test_verify_two_pairs_one_fails (v17), test_verify_request_failed (a `get` that raises RuntimeError gives `request failed: RuntimeError`, exit 1)
- test_calls_query_unchanged (v5: literal copied from scripts/fetch_real_data.py L137-139 for ticker X and one chunk; the puts string equals it with `'Put'`), test_zero_puts_with_calls_fails (v6), test_zero_puts_calls_zero (v14, header-only and gzip-of-nothing), test_puts_own_exists_check (v13a, v13b), test_chunk_count_mismatch (v18), test_puts_rowlimit_fails (v18b), test_rerun_after_zero_retries (v20)
- test_dtb3_skip_rule (v8), test_dtb3_header (v8b), test_dtb3_abc (v8c), test_dtb3_nan_inf (v8d, both "nan" and "inf"), test_dtb3_zero_rows (v8e), test_dtb3_order (v8f, out of order and a repeated date), test_sources_has_dtb3 (v8g)

tests/test_realtest.py:
- test_call_put_filter_collision (f1), test_options_without_call_put (f8, including `run()` skipped text), test_empty_options_file_no_check (f8b)
- test_load_puts_bad_values (f2, f2b), test_load_puts_positive_delta (f3), test_load_puts_absent (f4), test_load_puts_empty (f7a, f7b)
- test_put_feasibility_worked_example (f5: counts 3/0/1/1/1/2, partition, plus the `+target` same-strike assertion from research 3)
- test_put_feasibility_cli_writes_nothing (f9: `rt.run` patched to raise, `out` not created, header line plus `AAA n/a: puts: not supplied`, and no `SPY` line although prices/SPY.csv exists in the fixture, C1), test_put_feasibility_cli_counts (f9b)
- test_drop_input[options_call_put|puts|puts_empty|puts_call_put] and the `else` (f6); test_realtest_missing_lists_every_input (extended)
- C4 real data: test_real_options_calls_only: for each of the 22 files in data/real/options, `load_ticker` succeeds or is in the known skipped set, and no warning contains "non-call" (pins drop count 0). test_real_bac_yearly_selector: `fr._calls_dates("BAC")` with `fr.OUT = DATA` (the script loaded as in tests/test_fetch_real_data.py). The first date per calendar year gives N dates, first 2020-01-06 or DoltHub's 2019 snapshot. I2 measures N and pins the exact value and the first date (03 expects 7, or 8 with a 2019 row). The test lives in tests/test_fetch_real_data.py.

Checks I2 runs and pastes in 05:
- Full suite before/after, as printed (RI-006).
- Step 9 (RI-013): `python3 -m ccbot.realtest --out <scratch>/before` on the base commit and `--out <scratch>/after` on the build, then `python3 scripts/diff_reports.py <before> <after>`, pasted whole under "Real-data effect (diff_reports output, pasted)". Expected TOTAL: all zero. The scratch dir is the orchestrator's mkdtemp.
- `python3.11 -m py_compile` (or the repo's 3.10 parse test) on both changed modules (RI-008).
- conjuncts output per "Compound checks" below.
- VPS run list for the person (05, no execution here): 03 step 11 (i), then (i-b) `python3 scripts/fetch_real_data.py --tickers PFE` (research 1), then (ii), then (iii). Outputs (i) and (iii) are pasted into work/147/03-handoff.md "VPS results". The data commit belongs to 147.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| B1 PUT_VALUE "Put" in both modules, equal | Files 1, 2; test_put_value_matches_realtest (v19) |
| B2 strict sql/paged: status, echo, rows objects; calls keep strict=False | Files 1 `sql`/`paged`; v9, v10, v10b |
| B3 puts own exists-check, never behind calls return, no 0-row file | Files 1 `fetch_puts`; v13a, v13b, v6, v14, v20 |
| B4 verify repeatable, first, exits | Files 1 `main`/`verify_puts`; v15, v17 |
| B5 FRED exact header; "" / "." skipped; other non-numeric / non-finite error | Files 1 `parse_dtb3`; v8-v8f |
| B6 --put-feasibility before run(), writes nothing | Files 2 `main`; f9 (changed by C1: also before the SPY append) |
| Step 1 strict helpers, error texts, PUT_VALUE comment | Files 1; v9, v10, v10b, v19 |
| Step 2 verify spec forms, query, rules (i)-(v), line formats, reasons, exit codes | Files 1 `_verify_dates`, `verify_pair`, `verify_puts`; v1-v4, v7, v9b, v9c, v11, v12, v15-v17, test_verify_request_failed |
| Step 3 puts job, chunk COUNT, 0-row rule, calls literal unchanged | Files 1 `fetch_puts`; v5, v6, v13a, v13b, v14, v18, v18b, v20 |
| Step 4 rates job, parse rules, print line, failed, SOURCES key | Files 1 `parse_dtb3`, `fetch_rates`, `main`; v8-v8g |
| Step 5 docstring | Files 1 docstring; I3 reads it against steps 2-4 |
| Step 6 calls loader call_put check and filter, warning, REALTEST_MISSING row, docstring L9 | Files 2; f1, f8, f8b, C4 test_real_options_calls_only |
| Step 7 load_puts, PutData, three reasons, delta > 0 drop | Files 2; f2, f2b, f3, f4, f7a, f7b |
| Step 8 enumeration and DROP_CASES extension, `else: pytest.fail` | Files 4; f6 and the mutant m-drop-else |
| Step 9 RI-013 diff, empty TOTAL | Checks I2 runs (step 9 line) |
| Step 10 put_feasibility counts, partition, line format, n/a line, header | Files 2; f5, f9, f9b. Changed by C2: key `put_in_tolerance=` in place of `in_tolerance=` (matches 147/03 L187) |
| Step 11 VPS run list; data commit item | 05 list (I2), plus (i-b) from research 1. Data commit: item 147 (orchestrator's decision) |
| Missing inputs table (all rows) | "Guardrail tests: Missing inputs" below, one test per row |
| Self-check rule-text rows (request.md L8 verify clauses, calls byte-identical, 0-row, "." rows, verify first, own exists-check, RowLimit, load_puts texts, calls loader, feasibility writes nothing, drop test per row) | Each one maps to the same v/f tests named in 03's Self-check; all are kept |
| request.md: no change to ccbot/{bot,rules,screen,costs,expiries,pricing,missing}.py, config/, paper/live | Files "Not changed" list; I3 checks `git diff --stat` |
| request.md: calls-only realtest output unchanged | Step 9 |
| 001 rules the person follows (slack, tolerance, cap) | Not changed by this item; no 001 update needed |
| 02 Holes 5: no `dtb3` REALTEST_MISSING row now | DROPPED: realtest reads no DTB3 in this item; the row comes with 147 steps 7-8 |

## Guardrail tests
- Feasibility: puts fetch window 5-80 DTE (same as calls; calls 1,264-1,274 snap days per plan ticker, reports/real/summary.json) → test_calls_query_unchanged (v5) pins the window text. The put count is measured by the VPS run; a ticker with calls rows and 0 puts fails (v6).
- Feasibility: calls-loader `call_put == "Call"` filter (all rows pass by construction) → test_real_options_calls_only (C4, 22 files, 0 non-call warnings), the real-data tests at tests/test_realtest.py L549-577, and the step 9 empty diff.
- Feasibility: put `delta > 0` drop (0 of 53 on BAC 2024-10-01, 01 B4) → f3. The real count is printed per ticker in `positive_delta=`.
- Feasibility: verify bounds (BAC 2024-10-01 put side [-1.0000, -0.0197]) → v1, v3, v7, v11 edges.
- Feasibility: `T,yearly` selector (BAC >= 7, dated span 2020-01-06..2026-11-12) → v16 and test_real_bac_yearly_selector (C4, exact N pinned by I2). `T,last`: 8 of 8 plan names, KGC named FAIL → v16 absent/0-row legs.
- Feasibility: FRED skip rule (9 of 11 on 2025-12-22..2026-01-05; 10 of 11 on 2026-11-20..12-04) → v8 (2 written, 2 skipped, never 0).
- Feasibility: put-feasibility monthly window [30, 45] slack 7 and tolerance [0.20, 0.35], bid > 0 → f5 (worked example: 1 no_expiry, 1 no_strike, 1 put_in_tolerance). The real counts are the VPS output; an empty result prints as counts.
- Missing inputs: strict reply wrong echo / status / rows → v9, v9b, v10, v18b, and a rows-not-list leg in test_strict_echo_show_tables. Verify keys → v9c. dmin/dmax NULL or text → v12. No rows / one group / other value → v4, v2. Calls dates absent or 0 → v16. Chunk COUNT mismatch → v18. 0 puts with calls rows → v6. 0 puts and 0 calls → v14. FRED header → v8b. FRED "" / "." → v8. FRED other / nan / inf / bad date / order / 0 rows → v8c, v8d, v8f, v8e (bad date: a leg in v8f). call_put column missing → f8. Non-call rows → f1. Puts file absent → f4 and f9. Puts empty → f7a, f7b. Puts call_put bad or missing → f2, f2b. Put delta > 0 → f3. No close on a snap day → f5 variant leg (one put day with no close gives no_close 1). Expiry not quoted → f5. No strike → f5. Earnings not applied → f9 header-text assertion. Open interest: not an input here (named in 03, no code).
- Compound checks: I2 pastes, whole and fenced, the output of `python3 scripts/conjuncts.py <file> <function>` and the same command with `--check 05`, for: scripts/fetch_real_data.py `sql`, `verify_pair`, `fetch_puts`, `parse_dtb3`, `main`; ccbot/realtest.py `load_ticker` with `--lines` set to the options block, `load_puts`, `put_feasibility`, `main`. Line ranges are set by I2 from the built file. Each printed key gets one mutant row naming the fixture it fails, or a column-0 equivalent `<key> <reason>`. Each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125). (Round 2: the fetcher's `main` target is replaced by `run_fetch`; see R2 F-1.)
- Info rows: positive_delta, rows_dropped, first/last in the feasibility line are information, supporting 03 step 10. A measured result that contradicts 03 text word for word is a Deviation (item 119).
- Guard flags: none as a tuple. The `strict` keyword is the one switch: both legs are pinned by v9 and v10 (strict=True raises, strict=False returns the old result). Mutants m-strict-default-true and m-strict-ignored cover it.
- Mutant ids (I3 runs them through scripts/mutants.py, with the env-check line, RI-015): m-strict-echo, m-strict-status, m-strict-rows, m-norm-all-semicolons, m-strict-default-true, m-strict-ignored, m-verify-keys-subset, m-verify-values-subset, m-call-dmin, m-call-dmax, m-put-dmax-lt, m-put-dmin, m-verify-nan-ok, m-verify-after-schemas, m-yearly-last-date, m-puts-behind-return, m-zero-row-writes-file, m-zero-row-calls0-failed, m-count-check-removed, m-calls-query-put, m-dtb3-header-loose, m-dtb3-dot-zero, m-dtb3-finite, m-dtb3-order, m-dtb3-zero-ok, m-loader-filter-removed, m-loader-nocol-default-call, m-loader-empty-check, m-puts-values-any, m-puts-posdelta-ge, m-puts-empty-none, m-feas-quoted-check, m-feas-bid-ge0, m-feas-no-early-return, m-feas-spy-append, m-drop-else

## Expected result
- 4 files: scripts/fetch_real_data.py, ccbot/realtest.py, tests/test_realtest.py (changed); tests/test_fetch_real_data.py (new). Nothing under data/, config/ or the bot/paper paths.
- Full suite green, with the new tests added to the previous count (I2 pastes the pytest line as printed). No test makes a network call.
- Step 9 diff_reports TOTAL: json changes 0, csv rows changed/added/removed 0, columns changed 0, only-before 0, only-after 0.
- `python3 -m ccbot.realtest --put-feasibility --tickers AAA` on fixtures prints the header and per-ticker lines only and creates no `--out` dir.
- Every mutant id above KILLED, or listed EQUIVALENT with a measured reason.
- 05 holds the VPS run list (i), (i-b), (ii), (iii) for the person to approve. Its outputs go into work/147/03-handoff.md "VPS results". 147's I2 owns the data commit and its diff_reports paste.

## Recurring issues checked
- RI-001 (ESCALATED): every filter or window rule in 03 has a dated non-zero count or a named empty outcome, and a pinning test (Guardrail tests, Feasibility). The two windows 03 measured only by construction (calls-only filter, yearly selector) get real-data pins (C4). No "always" is asserted. The put-entry count is the VPS output, and 147 stays BLOCKED until it exists.
- RI-002 (GUARDED): every Missing inputs row has an absent-case test. The `else: pytest.fail` closes the silent-pass hole in `test_drop_input`. "nan"/"inf" are errors, NULL deltas fail, and no default is filled.
- RI-003: no calendar change. Feasibility uses realtest's `third_fridays` on the trading calendar.
- RI-004 / RI-005: f5 was re-derived against pick_expiry/pick_strike (research 3, 4). C2 renames a key only.
- RI-006: no typed totals; mutant ids only; I2 copies counts from the runner's ROWS line.
- RI-007: Scope FULL. The data commit is assigned to 147 by the orchestrator. 149 commits no data/real file.
- RI-008: stdlib-only fetcher, 3.10-safe syntax; I3 compiles with 3.11.
- RI-009, RI-011, RI-014, RI-016: no branch, clone-depth or runner logic touched. Mutants go through scripts/mutants.py.
- RI-010: this file ends with the Log fields line for `--log`. I1 typed no log line.
- RI-012 (corrected in round 2, I3 F-2): round 1 said verify uses only key-set, value-set and status-field equality. That was wrong. `verify_pair` also sorted exceptions by a text prefix (`str(e).startswith(UNEXPECTED)`), and no in-text negative test covered it. Round 2 sorts by exception type (`UnexpectedResponse`) and adds three negatives; see R2 F-2. The echo compare is exact after one fixed normalisation. The existing "deadline exceeded" substring retry (L54) is unchanged.
- RI-013: step 9 whole-output diff. f9 pins that `--put-feasibility` never regenerates the output.
- RI-015: mutant runs paste the env-check line.
- RI-017 (OPEN): this file has no HTML comment.
- RI-018: the new tests need no network and pass on an unmutated tree, so the probe baseline on tests/test_realtest.py stays clean. The probe anchors (`_earnings_state`, `_is_gap`) are untouched.

Log fields: FIT WITH CHANGES | 4 files planned

## Round 2 (2026-12-11, I1, after 06 FAIL round 1)
Input: work/149/06-verification.md (Verdict: FAIL (round 1), Sent back to: I1 I2; build afbdc41, head 1cd0e7a). I1 re-read logs/recurring-issues.md, scripts/conjuncts.py (docstring rules b, f, h and Known gaps), scripts/fetch_real_data.py as built (L1-389), ccbot/realtest.py `load_puts`/`put_feasibility` (L260-327) and `main` (L949-980), and tests/test_fetch_real_data.py / tests/test_realtest.py (f5 L737-778, f9/f9b L785-817). No shell, so every trace below is by hand; I2 runs them. Scratch dir (orchestrator mkdtemp): /tmp/scratchpad/i1-149-r2-6k8dugzb. I wrote no files there.

Fit verdict (round 2): FIT WITH CHANGES, unchanged. The 4 files are the same and the scope is the same: research tooling with no order path, config or screen change, and no 001 rule change. Round 2 fixes F-1 and F-2 and decides A-1, A-2 and A-3. Each decision is a small code change with its own test.

### R2 extra research (with sources)
1. **F-1: I3's option (a) alone would exit 2, not 0.** conjuncts.py rule b: "No key line at all (body plus regex; NOT LISTED nodes do not count) is `ERROR empty window`" (scripts/conjuncts.py L15-17), exit 2. The `--put-feasibility` branch body (ccbot/realtest.py L961-972) has no BoolOp, Compare, `not`, listed Call or If/While test. Its only key-bearing lines are outside it: `test@+10.1` (`a.tickers` IfExp, L959), `test@+11.1` (`if a.put_feasibility`, L960), and the SPY `and` (L973). The 06 output for realtest `main` lists exactly those 6 keys (06 L368-373). So a helper holding only that branch body has no key, and `conjuncts.py ccbot/realtest.py <helper>` prints `ERROR empty window`. The other way works. Fetcher `main` after `parse_args` (scripts/fetch_real_data.py L356-384) holds all 10 of its keys (06 L257-266). Before `parse_args` there are only `add_argument` calls, which are NOT LISTED other-call. So that body moves into a named helper, and fetcher `main` keeps no key and is no longer a target. realtest `main` is not touched and stays the target for `main/`.
2. **F-2: sort by type, not by text.** RI-012's root cause reads "classification by short-pattern search instead of the reported status" (logs/recurring-issues.md L152). Python's `except` clause matches by class, including subclasses (https://docs.python.org/3/reference/compound_stmts.html#except-clause). A subclass `UnexpectedResponse(RuntimeError)` raised only by strict `sql` lets `verify_pair` choose a reason with `except UnexpectedResponse` and no text test at all. Existing tests catch `RuntimeError` (test_fetch_real_data.py L78, L84, L90, L95, L105, L108), so they still pass, and `str(e)` is unchanged. I3's in-text negative is still added, plus two more (R2 tests).
3. **A-2: an empty page with `rows` absent or null.** DoltHub's v1alpha1 doc, re-read 2026-12-11 (https://www.dolthub.com/docs/products/dolthub/api/v1alpha1/sql.md), shows only one-row Success examples and gives no zero-row example. Its 400 error examples leave out `schema` and `rows` entirely. So whether a zero-row Success reply carries `rows: []`, `rows: null` or no key is not documented, and DoltHub cannot be reached from the sandbox (06 A-2: proxy 403). The old code's `d.get("rows", []) or []` (L104) is the only hint. How often it matters, by calendar arithmetic (I1, 2026-12-11): the puts job starts 2019-01-01 with 20-weekday chunks. 2019 has 261 weekdays (Jan 23, Feb 20, Mar 21, Apr 22, ...), and 2019-05-10 is weekday 94 (93 weekdays from 01-01 to 05-09: 23 + 20 + 21 + 22 + 7), so it falls in chunk 5. 2020-01-06 is weekday 265 (261 + Jan 1-3 2020), so it falls in chunk 14. DoltHub has one 2019 snapshot (ccbot/realtest.py L955 help text), so chunks 1-4 and 6-13, 12 per ticker, return zero puts. Round 1's strict rule would fail every ticker on chunk 1 if DoltHub leaves out `rows` there. Decision: a strict reply whose status is `Success` and whose echo matches the query, but whose `rows` is absent or `null`, is an empty page. Any other non-list value (`""`, `0`, `{}`, `"abc"`) is still an error. This is safe because the empty page is never trusted alone. In fetch_puts the chunk's COUNT(*) must then be 0, or the chunk fails as a mismatch (v18). A COUNT(*) query always returns exactly one row, so a COUNT reply with no rows is a new named error (`count rows <n>`). In verify_pair an empty reply is already the FAIL `no rows` (v4). This is the orchestrator's condition: an empty page only when the echo matches and COUNT(*) is 0.
4. **A-1: put days after the last close.** I3 measured the VPS shape: prices/BAC.csv ends 2026-11-12 (06 L14), and step (ii) runs without `--force`, so puts are fetched up to the run date while prices are not. Every put day after the last close then falls outside the partition and is never printed. Decision: add a count `put_days_after_last_close`, the put snapshot days d with `start <= d` and `d > last close`. It stays outside the partition, so `put_snap_days` and its 4 parts keep 03's meaning, and 147/03 L187's three fields are unchanged. It is printed right after `put_monthly_quoted`. On the VPS run made in December 2026 it is expected to be > 0 (prices end 2026-11-12), and that is the point: the person sees it. 05's VPS list says that a non-zero value means the prices are stale. The real count is the VPS output, as for the other feasibility counts.
5. **A-3: malformed SPEC.** `_verify_dates` raises ValueError on `X` (no comma: `date.fromisoformat("")`) and on `X,2024-13-01` (test_verify_selectors L245-246 pins the raise). Decision: `verify_puts` catches ValueError per spec and adds `<spec>: bad spec` to the FAIL list. The other specs still run, the exit is 1 and nothing is fetched for the bad spec. `_verify_dates` keeps raising, so L245-246 stays.

### R2 files to change
Still 4 files: scripts/fetch_real_data.py, ccbot/realtest.py, tests/test_fetch_real_data.py, tests/test_realtest.py. Nothing else.

1. scripts/fetch_real_data.py
   - F-1: new `def run_fetch(a):` placed just above `main`. Its body is fetcher `main`'s body from `if a.verify_puts:` through `return 1 if failed else 0`, moved without change (L356-384). Its docstring: "Everything after argument parsing (item 149 round 2: own name, so conjuncts keys do not share realtest main's `main/` prefix)." `main(argv=None)` keeps the parser lines unchanged and ends `return run_fetch(ap.parse_args(argv))`. Tests keep calling `fr.main([...])`.
   - F-2: `class UnexpectedResponse(RuntimeError):` with the docstring "A strict reply that does not answer the query (item 149); its text starts with UNEXPECTED. Sorted by type, never by text (RI-012)." The three strict raises in `sql` and the new count raise in `fetch_puts` raise `UnexpectedResponse(...)` with the same texts. In `verify_pair` the handler becomes:
     ```
     except UnexpectedResponse as e:
         return False, [], str(e)
     except Exception as e:  # every other failure is a FAIL with a reason, never a pass
         return False, [], f"request failed: {type(e).__name__}"
     ```
     `verify_pair`'s own `f"{UNEXPECTED}keys"` return is unchanged (a return value, not a raise).
   - A-2, `sql` strict block: the rows check becomes `if rows is not None and not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows)):`, with the comment "absent or null rows on a Success reply that echoes this query: an empty page; fetch_puts checks it against COUNT(*) (item 149 round 2, A-2)". The final `return d.get("rows", []) or []` is unchanged, so None gives []. The docstring adds that sentence. The strict=False path is unchanged.
   - A-2, `fetch_puts`: `cnt = sql("options", f"SELECT COUNT(*) AS n FROM option_chain {where}", strict=True)`; `if len(cnt) != 1: raise UnexpectedResponse(f"{UNEXPECTED}count rows {len(cnt)}")`; `n = int(cnt[0]["n"])`. The rest is unchanged.
   - A-3, `verify_puts`: `try: tk, ds = _verify_dates(spec)` / `except ValueError: fails.append(f"{spec}: bad spec"); continue`. Nothing else changes.
   - Module docstring: add one sentence each for "a malformed SPEC is a FAIL `<SPEC>: bad spec`" and "a strict Success reply that echoes the query with no `rows` is an empty page, which must match COUNT(*) (0)".
2. ccbot/realtest.py
   - A-1, `put_feasibility`: `last = td.close.index[-1]`. `days` uses `start <= d <= last`. New `after = sum(1 for d in pd_.chain if start <= d and d > last)`. `put_days_after_last_close=after` is inserted after `put_monthly_quoted`, so the order is put_snap_days, no_close, no_expiry, no_strike, put_in_tolerance, put_monthly_quoted, put_days_after_last_close, rows_dropped, positive_delta, first, last. The partition `assert` is unchanged. Docstring: "Put days after the last close (prices older than puts) are counted in put_days_after_last_close and are not in the partition."
   - `main`: no change. The `--put-feasibility` branch stays where it is. realtest `main` stays a conjuncts target.
3. tests/test_fetch_real_data.py
   - F-2: test_verify_request_failed gets three more legs, each through `fr.main(["--verify-puts", "X,2024-10-01"])` with `get` raising. Each expects exit 1 and the single line shown:
     - (a) `RuntimeError("failed after 6 tries: https://x/?q=unexpected response: x")` (the prefix inside other text, item 059) → `VERIFY PUTS: FAIL (X 2024-10-01: request failed: RuntimeError)`
     - (b) `RuntimeError("unexpected response: status Success")` (a plain RuntimeError that starts with the prefix) → `... request failed: RuntimeError`
     - (c) `ValueError("unexpected response: x")` → `... request failed: ValueError`
   - F-2: in test_strict_echo_show_tables, test_strict_status_rowlimit and test_echo_normalisation, every `pytest.raises(RuntimeError...)` also asserts `type(e.value) is fr.UnexpectedResponse`. Where `match=` is used with no `as e`, add `as e`.
   - A-2: in test_strict_echo_show_tables, the bad-rows list becomes `("abc", [["a"]], [1, 2], "", 0, {})`, so `None` moves out and the three falsy non-lists come in. New test_strict_rows_absent_is_empty: `sql(..., strict=True)` returns `[]` for a Success reply with the echo and no `rows` key, and for `reply(q, None)`. The same reply with a wrong echo still raises `... echo ...`, and with status RowLimit still raises `... status RowLimit`.
   - A-2: new test_puts_rows_absent with the `one_chunk` and `_seed` fixtures, each leg via `run_main`. (i) The page has no `rows` and COUNT is 0, with the calls file holding rows: exit 1, `failed == ["X"]`, and the output has `X: FAILED puts: 0 rows while calls file has 1 rows (check PUT_VALUE)` (the 0-row rule, so no file). (ii) The same with a calls file of 0 rows: exit 0, output has `X: puts: 0 rows (calls 0)`, and there is no puts file. (iii) The page has no `rows` and COUNT is 5: `X: FAILED puts: 2024-01-02 chunk has 0 rows, COUNT 5`. (iv) The COUNT reply has no `rows`: `X: FAILED unexpected response: count rows 0`. I2 takes the exact calls-row count in (i) from the `_calls_file` seed used.
   - A-2: test_verify_no_rows gets a leg where the reply has no `rows` key → `VERIFY PUTS: FAIL (X 2024-10-01: no rows)`.
   - A-3: new test_verify_bad_spec: a `groups()` server and `fr.main(["--verify-puts", "X", "--verify-puts", "Y,2024-13-01", "--verify-puts", "Z,2024-10-01"])`. Expect exit 1, Z's two group lines, and a last line `VERIFY PUTS: FAIL (X: bad spec; Y,2024-13-01: bad spec)`. Exactly one query is sent (Z's).
   - F-1: no test change is needed, because `fr.main` still runs everything. test_verify_runs_first (v15) now pins that the verify branch comes first inside `run_fetch`.
4. tests/test_realtest.py
   - A-1, f5 (test_put_feasibility_worked_example): the first `assert c == dict(...)` gains `put_days_after_last_close=0`, and the key-order assert becomes `list(c)[:7]` ending in `"put_days_after_last_close"`. The `closes[:3]` leg (last close 2024-01-04, put days 01-02..01-04) asserts `c["put_days_after_last_close"] == 0`. The td2 leg (closes 2023-12-29 and 2024-01-02, start 2024-01-03; put days 01-03 and 01-04 are after the last close) asserts `c["put_days_after_last_close"] == 2`. A new td2 leg with start 2024-01-04 asserts 1 (only 01-04 is both on or after start and after the last close) and `put_snap_days == 0`.
   - f9b (test_put_feasibility_cli_counts): no edit. It compares the whole printed line with `want.items()`, so the new key is covered. I2 confirms that it passes unchanged.

### R2 tests and checks
1. Full suite as printed (RI-006). Expected: round 1's `1 failed, 1984 passed, 1 skipped`, plus 3 new test functions passing (test_strict_rows_absent_is_empty, test_puts_rows_absent, test_verify_bad_spec). The only failure is still the known 122 baseline. I2 pastes the line; I1 types no expected total for it.
2. Conjuncts (item 125), 9 targets, each pasted whole and fenced, and each `--check work/149/05-build-report.md` must exit 0:
   - scripts/fetch_real_data.py: `sql`, `verify_pair`, `fetch_puts`, `parse_dtb3`, `run_fetch` (**new target; replaces the fetcher's `main`**)
   - ccbot/realtest.py: `load_ticker --lines <options block>` (the round 1 window 199-229; round 2 changes no line above L300, so I2 checks it is unchanged), `load_puts`, `put_feasibility`, `main` (realtest's, unchanged)
   - Rows that move or get new ids:
     - The fetcher's 10 round 1 `main/...` rows get the `run_fetch/...` keys the lister prints. The locs change because they count from the new def line. Each row keeps its mutation and fixture. After this, the only `main/` rows in 05 are realtest's 6.
     - `verify_pair`: the round 1 keys from the old except line (`and@+7.1:swap`, `opnd@+7.1:drop`, `opnd@+7.2:drop`, `call@+7.1:lstrip`, `call@+7.2:drop`) and the round 1 equivalent fr024 are deleted, since that code is gone. The rest are re-keyed to the printed locs.
     - `sql`: new keys from `rows is not None` (a `cmp` and the new `and` / `opnd` keys) get rows. The rest are re-keyed.
     - `fetch_puts`: new `len(cnt) != 1` `cmp` keys and the `int(cnt[0]["n"])` call key get rows. The rest are re-keyed.
     - `put_feasibility`: new keys from `start <= d and d > last` get rows. The rest are re-keyed.
     - `parse_dtb3`, `load_ticker`, `load_puts`, realtest `main`: unchanged keys, and the rows are copied as they are.
   - Conjuncts rule h: only rows after the last `## Test output` / `## Tests re-run` opener in 05 are read. So the round 2 run section of 05 repeats the full table for all 9 targets and every `equivalent:` line, not just the changed rows.
3. New hand mutants, each run through scripts/mutants.py with the env-check line (RI-015, RI-016). The failing ids must contain the named test, or 05 states a Deviation with the run output. Where a mutation is the same as a printed conjunct key's mutation, the row's first cell is the key and the hand id goes in the Mutation cell:
   - m-unexp-substring (I3's i3-unexp-substring as the round 2 shape): the two except clauses → `except Exception as e:` / `if UNEXPECTED in str(e): return False, [], str(e)` / else `request failed` → test_verify_request_failed (a), (b), (c)
   - m-unexp-startswith (round 1 code): `except Exception as e:` / `if isinstance(e, RuntimeError) and str(e).startswith(UNEXPECTED): ...` → test_verify_request_failed (b)
   - m-unexp-catch-runtime: `except UnexpectedResponse` → `except RuntimeError` → test_verify_request_failed (a), (b)
   - m-unexp-raise-plain: the strict `sql` raises are `RuntimeError(...)`, not `UnexpectedResponse` → test_verify_show_tables_fails (v9b), plus the type asserts in test_strict_*
   - m-rows-none-error (round 1 behaviour): `rows is not None and` removed → test_strict_rows_absent_is_empty, test_puts_rows_absent
   - m-rows-falsy-empty (I3's i3-ri002-rows-default): strict `rows = d.get("rows")` → `d.get("rows") or []` → test_strict_echo_show_tables (`""`, `0`, `{}` legs)
   - m-count-rows-check-off: the `len(cnt) != 1` raise removed → test_puts_rows_absent (iv) (an IndexError text in its place)
   - m-feas-after-ge: `d > last` → `d >= last` in the after count → f5 `closes[:3]` leg
   - m-feas-after-nostart: `start <= d and` removed from the after count → f5 td2 start-2024-01-04 leg
   - m-feas-after-zero: `after = 0` → f5 td2 leg
   - m-spec-catch-off: the ValueError catch in `verify_puts` removed → test_verify_bad_spec
   - m-verify-after-schemas (round 1 id, now inside `run_fetch`): the `if a.verify_puts:` branch moved below the SCHEMAS write → test_verify_runs_first (v15)
4. Round 1 mutant ids: all are re-run on the round 2 build, because sql, verify_pair, fetch_puts and put_feasibility changed. Ids whose code is gone are listed as removed with the reason: none of the round 1 ids (Guardrail tests list above) names the except line, so none is removed. fr024 was an equivalent row, and it goes (see 2).
5. `python3.11 -m py_compile` on both changed modules (RI-008). The new syntax is a class statement and try/except only.
6. Step 9 diff_reports (RI-013), re-run on the round 2 build: expected TOTAL all zero again. The calls-only `run()` path is untouched: `put_feasibility` is reached only through `--put-feasibility`, and the loader is unchanged in round 2.
7. 05's VPS run list (I2): after (iii) `--put-feasibility`, one added sentence: "a non-zero `put_days_after_last_close=` means data/real/prices is older than the puts; re-fetch prices with `--force` for the plan tickers before reading the counts". The person decides; 149 runs nothing on the VPS.

### R2 rule trace
| Rule (source) | Plan line, or DROPPED: <reason> |
|---|---|
| 06 F-1: all 9 conjuncts `--check 05` runs exit 0; two targets may not share `main/` | R2 Files 1 `run_fetch`; R2 Tests 2 (9 targets, re-keyed rows listed). I3's option (a) rejected: the helper would exit 2 (R2 research 1) |
| 06 F-2: in-text negative for the exception classifier (item 059, RI-012); fix 04's RI-012 line | Classifier now by type (R2 research 2); test_verify_request_failed (a), (b), (c); m-unexp-substring, m-unexp-startswith, m-unexp-catch-runtime, m-unexp-raise-plain; RI-012 line corrected in place (round 1 Recurring issues) |
| 06 A-1: put days after the last close dropped unseen | Counted: `put_days_after_last_close` (R2 research 4); f5 legs 0 / 0 / 2 / 1; m-feas-after-ge, -nostart, -zero; VPS-list sentence (R2 Tests 7) |
| 06 A-2: absent/null `rows` on a strict empty page | Empty page only with Success + exact echo; COUNT(*) must be 0; COUNT reply needs exactly 1 row (R2 research 3); test_strict_rows_absent_is_empty, test_puts_rows_absent (i)-(iv), test_verify_no_rows leg; m-rows-none-error, m-rows-falsy-empty, m-count-rows-check-off |
| 06 A-3: malformed SPEC traceback | Named FAIL `<spec>: bad spec` (R2 research 5); test_verify_bad_spec; m-spec-catch-off |
| 06 I2 send-back: re-run affected mutant rows and every `--check 05` | R2 Tests 2-4 |
| Window count, A-1 (non-zero, dated) | Fixture: td2 leg 2 and start leg 1 (by hand trace 2026-12-11 on the f5 rows, L739-746). Real: the VPS run, expected > 0 since prices end 2026-11-12 (06 L14, I3 `tail -1`, 2026-12-11) |
| Missing-data case, A-2 (non-zero, dated) | 12 empty chunks per ticker (chunks 1-4 and 6-13) from 2019-01-01, by calendar arithmetic 2026-12-11 (R2 research 3); absent-case tests as above |
| Optional input: `rows` key in a strict reply | Absent → test_strict_rows_absent_is_empty; null → same; falsy non-list → test_strict_echo_show_tables |
| 03 step 10 line format (adds a key) | Changed by I1 (C6, this round): `put_days_after_last_close=` after `put_monthly_quoted=`. 147/03 L187's three fields are unchanged; 147's VPS paste is the whole line |
| Rule text the person follows (001 slack, tolerance, caps) | None changed; no 001 edit and no request |

### R2 guardrail tests
- Feasibility: put days after the last close → f5 legs (0, 0, 2, 1), pinned by m-feas-after-ge / -nostart / -zero. The real count is the VPS output.
- Missing inputs: strict `rows` absent or null → empty page (test_strict_rows_absent_is_empty), checked against COUNT(*) (test_puts_rows_absent (i)-(iii)). COUNT reply with no rows → named error (iv). Verify with no rows → `no rows` (test_verify_no_rows leg). Falsy non-list rows → still an error (`""`, `0`, `{}` legs). Malformed SPEC → `bad spec` (test_verify_bad_spec).
- In-text negatives (RI-012, item 059): the prefix inside other text (a), a plain RuntimeError that starts with the prefix (b), and another class that starts with the prefix (c). Each one is killed by a named mutant above. The other text checks keep their round 1 negatives (06 L24).
- Compound checks: 9 targets as in R2 Tests 2. Each printed key gets one mutant row naming the fixture it fails, or a column-0 `equivalent: <key> <reason>`, and each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125).
- Guard flags: none new. `strict` is unchanged.
- Mutant ids (round 2, added to the round 1 list): m-unexp-substring, m-unexp-startswith, m-unexp-catch-runtime, m-unexp-raise-plain, m-rows-none-error, m-rows-falsy-empty, m-count-rows-check-off, m-feas-after-ge, m-feas-after-nostart, m-feas-after-zero, m-spec-catch-off. m-verify-after-schemas is re-run inside `run_fetch`.

### R2 expected result
- The same 4 files. Nothing under data/, config/ or the bot/paper paths. realtest `main` is byte-unchanged from round 1.
- All 9 `conjuncts.py ... --check work/149/05-build-report.md` runs exit 0, and `CHECK ... 0 missing, 0 unknown` on each.
- Every round 1 and round 2 mutant is KILLED, or EQUIVALENT with a measured reason. m-unexp-substring is KILLED (it was SURVIVED as i3-unexp-substring in 06).
- Step 9 TOTAL is all zero. The full suite has only the known 122 failure.
- `--verify-puts X` prints `VERIFY PUTS: FAIL (X: bad spec)` with exit 1 and no traceback.

Self-check (round 2): weekdays 2019-01-01..05-09 = 23 + 20 + 21 + 22 + 7 = 93, so 2019-05-10 is #94, in chunk ceil(94/20) = 5. 2020-01-06 is #261 + 3 + 1 = 265, in chunk ceil(265/20) = 14. Empty chunks = 13 − 1 = 12. f5 td2: last close 2024-01-02, and the put days are 01-02, 01-03, 01-04 (L739-746). With start 01-03, after = {01-03, 01-04} = 2 and days in [01-03, 01-02] = 0. With start 01-04, after = {01-04} = 1. closes[:3]: last close 01-04, after = 0. Under m-feas-after-ge it is {01-04} = 1 ≠ 0, so the mutant is killed. Main f5: last close 01-05, no put on or after 01-05, so 0.

Recurring issues checked (round 2, logs/recurring-issues.md read first): RI-001 (ESCALATED): the new window (after the last close) has a dated fixture count and a VPS-measured real count; the A-2 empty-chunk count (12 per ticker) is computed, not assumed. RI-002 (GUARDED): absent or null `rows` becomes an empty page only under echo + COUNT(*) 0. It is never trusted alone, and falsy non-lists stay errors (m-rows-falsy-empty). RI-003: no calendar change. RI-004 / RI-005: the Self-check above re-derives the chunk and f5 numbers. RI-006: no typed totals; counts come from ROWS / pytest lines. RI-007: FULL, round 2 goes back through I2/I3, and 149 commits no data. RI-008: class plus try/except only, 3.10-safe. RI-009 / RI-011 / RI-014 / RI-016: mutants go through scripts/mutants.py in scratch, with no branch logic. RI-010 (GUARDED): I typed no log line, and this file ends with the Log fields line. RI-012: F-2 fixed by type-based sorting plus three in-text negatives; 04's RI-012 line corrected. RI-013: step 9 re-run. RI-015: env-check line per run. RI-017 (OPEN): no HTML comment in this file. RI-018: tests/test_realtest.py baseline stays green; the probe anchors are untouched.

Sources (round 2): https://www.dolthub.com/docs/products/dolthub/api/v1alpha1/sql.md ; https://docs.python.org/3/reference/compound_stmts.html#except-clause ; work/149/06-verification.md ; scripts/conjuncts.py L14-17, L60-67

Log fields: FIT WITH CHANGES | 4 files planned
