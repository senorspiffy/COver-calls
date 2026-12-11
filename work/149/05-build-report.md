# 05 Build report - 149
Scratch dir: /tmp/scratchpad/i2-149-r1-dbigry6k

Build status: code and tests built as 04 Files 1-4 say. Commits this round: afbdc41 (code, tests, this file's build part), then a tests-only commit adding the cases that kill the first runs' non-equivalent survivors (Deviations 2), then the mutant runs at that commit, then the I2 log line. The code files are unchanged since afbdc41.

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
See the round 1 run section below.

## Real-data effect (diff_reports output, pasted)
See the round 1 run section below.

## Deviations from plan
See the end of this file.
