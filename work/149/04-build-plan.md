# 04 Build plan - 149
Fit verdict: FIT WITH CHANGES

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
- Compound checks: I2 pastes, whole and fenced, the output of `python3 scripts/conjuncts.py <file> <function>` and the same command with `--check 05`, for: scripts/fetch_real_data.py `sql`, `verify_pair`, `fetch_puts`, `parse_dtb3`, `main`; ccbot/realtest.py `load_ticker` with `--lines` set to the options block, `load_puts`, `put_feasibility`, `main`. Line ranges are set by I2 from the built file. Each printed key gets one mutant row naming the fixture it fails, or a column-0 equivalent `<key> <reason>`. Each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125).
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
- RI-012: verify uses key-set, value-set and status-field equality. The echo compare is exact after one fixed normalisation. The existing "deadline exceeded" substring retry (L54) is unchanged.
- RI-013: step 9 whole-output diff. f9 pins that `--put-feasibility` never regenerates the output.
- RI-015: mutant runs paste the env-check line.
- RI-017 (OPEN): this file has no HTML comment.
- RI-018: the new tests need no network and pass on an unmutated tree, so the probe baseline on tests/test_realtest.py stays clean. The probe anchors (`_earnings_state`, `_is_gap`) are untouched.

Log fields: FIT WITH CHANGES | 4 files planned
