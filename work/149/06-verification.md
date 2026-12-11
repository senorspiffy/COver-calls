# 06 Verification - 149
Verdict: FAIL (round 1)
Sent back to: I1 I2
Scratch dir: /tmp/scratchpad/i3-149-r1-kw8zksgf

Inputs: work/149/request.md, 01-05; base 75870bc (I1's commit), build afbdc41 (code + tests + 05 build part), 2d07b5b (tests only), head 1cd0e7a (05 rest + I2 log line, pushed). Code files are byte-equal at afbdc41 and 1cd0e7a. My worktrees, made with `git worktree add --detach` inside my scratch dir: `head` (1cd0e7a) and `base` (75870bc). No stash command was run (`git stash list` prints 0 lines). No command ran under `-I` or `-E`. Every python command I ran on a worktree or a mutant carried `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i3-149-r1-kw8zksgf/pyc-u9huw3f0`.

## I1 audit (plan vs research)
- 03 Status READY; check_handoff PASS (re-run below). 04 covers 03 map steps 1-11, B1-B6, the Missing inputs table and the Self-check rule-text rows; each has a Rule trace row. The one DROPPED row (02 Holes 5, no `dtb3` REALTEST_MISSING row) is 03's own decision.
- C1-C5 are sourced: C1 from the base `realtest.main` (`git show 75870bc:ccbot/realtest.py` L863-864, the SPY append before `run()`); C2 from work/147/03-handoff.md L187 (read: "put_snap_days, put_monthly_quoted, put_in_tolerance"); C3 from `OUT = Path("data/real")`; C4 measures two windows 03 had only by construction; C5 is no code. Research 1-4 cite the DoltHub docs, the option_chain PK and pricing.py/expiries.py lines. No unsourced addition.
- Defect F-1 (plan): 04 "Compound checks" names two targets with the same function name, `main` in scripts/fetch_real_data.py and `main` in ccbot/realtest.py. conjuncts.py keys carry only the function name; its docstring lists "two files with one function name share a key prefix" as a known gap. So the two `--check 05` runs cannot both exit 0 with one 05: each counts the other file's `main/` rows as UNKNOWN. The rule (I2 step, I3 step 2, item 125) is "the 05 run must exit 0". I2 found this and wrote it back (05 Deviations 1); my re-runs below confirm it (fetcher `main`: 6 unknown, exit 1; realtest `main`: 10 unknown, exit 1). This is a FAIL, not an accepted gap: the rule leaves no exception, and the plan could have avoided it (the same docstring says for `--lines` "name one window per function per 05").
- Defect F-2 (plan): 04 Files 1 `verify_pair` says "Any exception gives `request failed: <class>`, except a RuntimeError starting with `unexpected response`, which keeps its own text". That sorts an error by matching its text (a prefix), but 04 plans no negative test with the prefix inside other text (item 059, RI-012), and 04's RI-012 line says verify uses only "key-set, value-set and status-field equality". Details under I2 audit.
- Advisory for I1 (decide in round 2; not separate FAIL reasons):
  - A-1 (data-hole edge, end of window): `put_feasibility` keeps only put days `<= td.close.index[-1]` (03 step 10 as written). Put days after the last close fall in no counter and are not printed. On the VPS this happens: step (ii) runs without `--force`, so prices/BAC.csv stays at 2026-11-12 (`tail -1 data/real/prices/BAC.csv` -> `2026-11-12,...`) while puts are fetched to the run date, so about a month of put days drops out unseen. The start edge is counted (a put day at or after `start` with no close goes to `no_close`; mutants i3-feas-lower-drop and i3-feas-upper-drop are both KILLED by f5). Options: an `after_last_close=<n>` count, or the header saying so.
  - A-2: a strict reply must carry `rows` as a list. The puts job starts at `--start 2019-01-01`, and the chunks before DoltHub's first snapshot (2019-05-10) are empty. The old code reads `d.get("rows", []) or []`, which suggests an empty reply may have no `rows` or `rows: null`. If so, every puts fetch fails on its first chunk. That fails closed and I2's VPS step (i-b) on PFE would show it, but it would stop the run. I could not check: DoltHub is not reachable from this sandbox (`curl` -> proxy `CONNECT tunnel failed, response 403`). I1 may decide whether a Success reply with an exact echo and absent/null `rows` is an empty page.
  - A-3: a malformed explicit SPEC (`X` with no comma, `X,2024-13-01`) ends in a ValueError traceback (exit 1, nothing fetched); I2 named it (05 Connectivity). It fails closed. A named FAIL reason is optional.

## I2 audit (build vs plan)
- Files: `git diff --stat 75870bc 1cd0e7a` lists ccbot/realtest.py, scripts/fetch_real_data.py, tests/test_fetch_real_data.py (new), tests/test_realtest.py, plus work/149/05 and the log. `git diff --stat 75870bc 1cd0e7a -- ccbot/bot.py ccbot/rules.py ccbot/screen.py ccbot/costs.py ccbot/expiries.py ccbot/pricing.py ccbot/missing.py config/ data/ scripts/probe_guardrails.py` prints nothing. Matches 04 "Not changed".
- scripts/fetch_real_data.py against 04 Files 1, line by line: PUT_VALUE with source comment, DTB3_URL, DTB3_HEADER; `_norm_sql` (strip, `removesuffix(";")`, strip); `sql(..., strict=False)` with status/echo/rows checks raising `unexpected response: ...` and the old L58 check unchanged after it; `paged(..., strict)`; calls block now under `if not (opath.exists() and not force):` with the query literal unchanged (v5 passes); `fetch_puts` with its own exists-check, strict pages, strict COUNT per chunk, 0-row rule, no 0-row file; `parse_dtb3` / `fetch_rates` (`.part` + rename via `write`, print line); `_calls_dates`, `_verify_dates` (yearly = first date per year, last); `verify_pair` rules (i)-(v) in order; `verify_puts` lines and exit codes; `main` handles `--verify-puts` right after `parse_args`, rates after the ticker loop, `DTB3` in failed, SOURCES `dtb3`. Docstring covers puts, rates, verify forms, 0-row rule, repo root. All as planned.
- ccbot/realtest.py against 04 Files 2: PUT_VALUE, four REALTEST_MISSING rows with 03's texts, docstring lines; `load_ticker` options block: column check, whole-value `== "Call"` filter, warning, nothing else changed; `PutData` (no numeric default); `load_puts` with the literal `root / "puts" / f"{tk}.csv.gz"`; `put_feasibility` with C2's key and the partition `assert`; `main` branch after `tks` and before the SPY append (C1), returns before `run()`. As planned.
- Item 062: `put_feasibility` calls the bot's own `expiries.pick_expiry(d, monthly, tuple(cfg["monthly_dte"]), cfg["monthly_slack_days"])` and `pricing.pick_strike(..., -cfg["target_delta"], tuple(cfg["tolerance"]))` with `monthly` from `third_fridays` as realtest's own `_pick`. Holds.
- 001: no rule the person follows changes; no 001 text or request needed.
- F-2 (item 059, RI-012), FAIL: `verify_pair` sorts exceptions by text: `isinstance(e, RuntimeError) and str(e).startswith(UNEXPECTED)` keeps the message, anything else becomes `request failed: <class>`. No test has the prefix inside other text. test_verify_request_failed uses `RuntimeError("failed after 6 tries: x")` and `b"not json"`, neither of which contains `unexpected response: `. My mutant i3-unexp-substring (`str(e).startswith(UNEXPECTED)` -> `UNEXPECTED in str(e)`) SURVIVED (0 failed of 45 ids, run below). 05 marks the related survivor fr024 (drop `isinstance`) equivalent by reasoning. The rule is "without one the item FAILs". Needed: a test where a RuntimeError's text holds `unexpected response: ` after other text (e.g. `get` raising `RuntimeError("failed after 6 tries: ...unexpected response: x")`), which must give `request failed: RuntimeError`. A non-RuntimeError whose text starts with the prefix would also cover fr024. The other text checks are whole-value equality with in-text negatives: status `!= "Success"`; echo equality after one normalisation, with the `"<q>;;"` negative in v10b; `call_put == "Call"`, with `'call'` (f8) and `Call_Put` column (f8); `vals != [PUT_VALUE]`, with `'P'` and `['Call', 'Put']` (f2); verify value set, with `['Call', 'Put', 'put']` (v2). Those are fine.
- F-1 follow-on for I2: once I1 picks a fix, the two `main` `--check 05` runs must exit 0.
- Connectivity, re-done by grep at 1cd0e7a: `_norm_sql` <- sql (L97); `_calls_rows` <- fetch_puts (L215); `fetch_puts` <- fetch_ticker (L186); `parse_dtb3` <- fetch_rates (L260) <- main (L375); `_calls_dates` <- `_verify_dates` (L279) <- verify_puts (L330) <- main (L356-357); `verify_pair` <- verify_puts (L336); realtest `load_puts`/`put_feasibility` <- main (L960, L968); REALTEST_MISSING `options_call_put` L205, `puts_empty`/`puts_call_put` L262-272. No TODO/FIXME. `PutData.warnings` has no reader in this item (05 names it as 147's); f3 pins its text.
- Grep reasons in 05: I re-ran the missing-data grep on ccbot/ at 75870bc and 1cd0e7a with line numbers removed: 38 and 38 lines, `diff` exit 0. scripts/fetch_real_data.py: 2 hits, L26 (docstring "0 written rows") and L384 `return 1 if failed else 0` (unchanged exit code). Same as 05.
- RI-002 put-back (I3 step 3, in my mutant runs, never in the repo): putting back `d.get("rows") or []` on the strict path (i3-ri002-rows-default) fails test_strict_echo_show_tables; treating "." as a value (i3-ri002-dtb3-dot-zero) fails 2 tests; defaulting a missing puts call_put column to `[PUT_VALUE]` fails test_load_puts_bad_values; defaulting a missing calls call_put column to "Call" fails 2 tests. All KILLED.
- RI-001 feasibility re-run: test_real_bac_yearly_selector, test_real_options_calls_only, test_put_feasibility_worked_example, test_dtb3_skip_rule: `4 passed in 11.57s`. The selector run on the committed data gives BAC yearly 8 dates (2019-05-10, 2020-01-06, 2021-01-01, 2022-01-03, 2023-01-02, 2024-01-01, 2025-01-01, 2026-01-01), the 7 `last` names 2026-11-12, `KGC,last` -> `no calls dates for KGC`, total 16 pairs. That matches 05's VPS line "PASS (16 pairs)" and 03's "16 with a 2019 snapshot".
- `--put-feasibility` on the committed data (`--tickers BMY,VZ,BAC,CSX,OXY,USB,MDLZ,PFE,KGC --out <scratch>/feas-out`): header line plus 9 `<T> n/a: puts: not supplied` lines, exit 0, `ls <scratch>/feas-out` -> `No such file or directory`.

## Tests re-run (output)
Full suite at 1cd0e7a in my worktree `head` (`python3 -m pytest -q -p no:cacheprovider`, with the item-107 variables), last lines as printed:
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1984 passed, 1 skipped in 308.18s (0:05:08)
```
Same counts as 05's `Suite:` line (1 failed, 1984 passed, 1 skipped). The one failure is the known baseline. The check_pipeline lines it names are `I3 FAIL: 122` and `LOOP LIMIT: 122 (round 4: I2, I3; no ... line in request.md for round(s) 4; item 130)` (122, person-parked). Item lines from the same output: `149: in progress (FULL: next 06)`, `INCOMPLETE: none`, `UNTRACKED CHANGE: none`, `STASH: none`, `SKIPPED: none`. So 05's `INCOMPLETE: 149` is gone at 1cd0e7a.

Oldest Python (RI-008): python3.10 is not on PATH; python3.11 is (`/usr/bin/python3.11`). `tests/test_safety.py -k oldest` ran and passed under python3.11 (`1 passed, 8 deselected in 0.21s`); it did not skip.

check_handoff (re-run 2026-12-11):
```
$ python3 scripts/check_handoff.py 149
sources count (unique URLs in 01-research.md): 17
fact-check rows: 79
totals line: 79 rows -> 69 as-is, 9 fixed, 1 removed
PASS
exit 0
```

Mutants: my own `scripts/mutants.py` runs at 1cd0e7a (it holds build afbdc41, tests 2d07b5b and the whole 05). The rows are my own JSON in /tmp/scratchpad/i3-149-r1-kw8zksgf/rows/: a check of F-2 (the text classifier), the RI-002 put-back defaults, the feasibility window edges, and two 04 ids rebuilt on my own (m-norm-all-semicolons as i3-norm-rstrip, m-count-check-removed as i3-count-check-off). I2's 7 runs (109 + 6 x 12 + 13 rows) are not repeated here; their ROWS lines are quoted in 05, not in this file. Item-107 check:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i3-149-r1-kw8zksgf/pyc-u9huw3f0 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratchpad/i3-149-r1-kw8zksgf/pyc-u9huw3f0
```

Run 1 (01:49:02-01:49:25 UTC): `python3 scripts/mutants.py --ref 1cd0e7a --rows /tmp/scratchpad/i3-149-r1-kw8zksgf/rows/rows_fr.json --paths tests/test_fetch_real_data.py --scratch /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr --timeout 300`, whole output:
```
SCRATCH created /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr
REF 1cd0e7a = 1cd0e7aa11864976f87f4ec0305dedae9320a2d6
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 1cd0e7aa1186:pyproject.toml
FILE scripts/fetch_real_data.py sha256 85ef450e53e7c5ba608809148f8a2e4fdf1b91538750dde9c7c575b8166f5a3f == 1cd0e7aa1186:scripts/fetch_real_data.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 1cd0e7aa1186:tests/conftest.py
FILE tests/test_fetch_real_data.py sha256 e0b19a5164d674a736bb671a004891ff6ca11ede11961e3cf85a95637734c000 == 1cd0e7aa1186:tests/test_fetch_real_data.py
CLEAN 0 lines
SELECT tests/test_fetch_real_data.py
ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr/tmpo5b0jsma/pyc-base-a9svqa02
BASE exit 0 | 45 ids | 1cd0e7aa1186 | 45 passed, 0 skipped
i3-unexp-substring SURVIVED | 0 failed of 45 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr/tmpo5b0jsma/pyc-0-7m7br3vs
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
i3-ri002-rows-default KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr/tmpo5b0jsma/pyc-1-vpm0jifz
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
i3-norm-rstrip KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr/tmpo5b0jsma/pyc-2-mptbnesf
    FAILED tests.test_fetch_real_data::test_echo_normalisation
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
i3-ri002-dtb3-dot-zero KILLED | 2 failed of 45 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr/tmpo5b0jsma/pyc-3-abygteyt
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
i3-count-check-off KILLED | 4 failed of 45 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr/tmpo5b0jsma/pyc-4-nm4_rawc
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
ROWS 5
runner exit 0
```

Mutant base: 45 ids at 1cd0e7aa1186
Mutant rows: 5

| Id | Mutation | Result | Failed ids | Expected |
|---|---|---|---|---|
| i3-unexp-substring | scripts/fetch_real_data.py `str(e).startswith(UNEXPECTED)` -> `UNEXPECTED in str(e)` | SURVIVED | none | KILLED by a negative test with the prefix inside other text (item 059): missing, F-2 |
| i3-ri002-rows-default | scripts/fetch_real_data.py strict `d.get("rows")` -> `d.get("rows") or []` | KILLED | test_strict_echo_show_tables | KILLED (RI-002 put-back) |
| i3-norm-rstrip | scripts/fetch_real_data.py `removesuffix(";")` -> `rstrip(";")` (04 m-norm-all-semicolons) | KILLED | test_echo_normalisation | KILLED (v10b) |
| i3-ri002-dtb3-dot-zero | scripts/fetch_real_data.py `f[1] in ("", ".")` -> `f[1] == ""` | KILLED | test_dtb3_skip_rule, test_dtb3_zero_rows | KILLED (RI-002 put-back) |
| i3-count-check-off | scripts/fetch_real_data.py COUNT query -> `len(part)` (04 m-count-check-removed) | KILLED | test_calls_query_unchanged, test_chunk_count_mismatch[2], test_chunk_count_mismatch[4], test_puts_own_exists_check | KILLED (v18) |

Run 2 (01:49:28-01:52:17 UTC): `python3 scripts/mutants.py --ref 1cd0e7a --rows /tmp/scratchpad/i3-149-r1-kw8zksgf/rows/rows_rt.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt --timeout 400`, whole output:
```
SCRATCH created /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt
REF 1cd0e7a = 1cd0e7aa11864976f87f4ec0305dedae9320a2d6
FILE ccbot/realtest.py sha256 654dca61b5e362f6569dfa7cde8539323a7cc5bc6b26bae3c62fe283ca2b51fc == 1cd0e7aa1186:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 1cd0e7aa1186:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 1cd0e7aa1186:tests/conftest.py
FILE tests/test_realtest.py sha256 dce1ffaedf348f653020f5e8a91cdc2c285206b5fc0f3365987d81e73bdaf6f1 == 1cd0e7aa1186:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt/tmpfb6ys4pg/pyc-base-byz5orev
BASE exit 0 | 70 ids | 1cd0e7aa1186 | 70 passed, 0 skipped
i3-feas-upper-drop KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt/tmpfb6ys4pg/pyc-0-vzvyv5s7
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
i3-feas-lower-drop KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt/tmpfb6ys4pg/pyc-1-nfzq319e
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
i3-ri002-puts-nocol-default KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt/tmpfb6ys4pg/pyc-2-_263veic
    FAILED tests.test_realtest::test_load_puts_bad_values
RESTORED ccbot/realtest.py sha256 654dca61b5e3
i3-ri002-calls-nocol-default KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt/tmpfb6ys4pg/pyc-3-82e0qfen
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_options_without_call_put
RESTORED ccbot/realtest.py sha256 654dca61b5e3
ROWS 4
runner exit 0
```

Mutant base: 70 ids at 1cd0e7aa1186
Mutant rows: 4

| Id | Mutation | Result | Failed ids | Expected |
|---|---|---|---|---|
| i3-feas-upper-drop | ccbot/realtest.py `start <= d <= td.close.index[-1]` -> `start <= d` | KILLED | test_put_feasibility_worked_example | KILLED (last-close leg) |
| i3-feas-lower-drop | ccbot/realtest.py `start <= d <= td.close.index[-1]` -> `d <= td.close.index[-1]` | KILLED | test_put_feasibility_worked_example | KILLED (start edge) |
| i3-ri002-puts-nocol-default | ccbot/realtest.py `else []` -> `else [PUT_VALUE]` (missing puts call_put read as all puts) | KILLED | test_load_puts_bad_values | KILLED (f2b) |
| i3-ri002-calls-nocol-default | ccbot/realtest.py missing call_put column: `raise ValueError(...)` -> `oc = oc.assign(call_put="Call")` | KILLED | test_drop_input[options_call_put], test_options_without_call_put | KILLED (f8, RI-002 put-back) |

### Compound checks: --check on 05 (item 125)
Each of 04's 9 Compound checks targets, run in the main checkout at 1cd0e7a (clean tree), whole output. Seven exit 0. The two `main` targets exit 1 (F-1):
```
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

### Compound checks: --check on this 06 (item 125)
The same 9 commands with `--check work/149/06-verification.md`, run after this file was written, whole output. My tables carry runner ids, not conjunct keys. So every key is MISSING here and each run exits 1. Coverage is 05's (above); this run shows that nothing in this 06 is read as a key row or as UNKNOWN:
```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py sql --check work/149/06-verification.md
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
MISSING sql/or@+8.1:swap
MISSING sql/opnd@+8.1:drop
MISSING sql/cmp@+8.1:in
MISSING sql/call@+8.1:drop
MISSING sql/opnd@+8.2:drop
MISSING sql/cmp@+8.2:ne
MISSING sql/cmp@+8.2:le
MISSING sql/cmp@+8.2:ge
MISSING sql/test@+12.1:negate
MISSING sql/call@+13.1:drop
MISSING sql/cmp@+14.1:eq
MISSING sql/cmp@+16.1:eq
MISSING sql/cmp@+16.1:lt
MISSING sql/cmp@+16.1:gt
MISSING sql/not@+18.1:drop
MISSING sql/and@+18.1:swap
MISSING sql/opnd@+18.1:drop
MISSING sql/opnd@+18.2:drop
MISSING sql/cmp@+20.1:in
MISSING sql/or@+23.1:swap
MISSING sql/opnd@+23.1:drop
MISSING sql/opnd@+23.2:drop
CHECK 0 of 22 listed covered, 22 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py verify_pair --check work/149/06-verification.md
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
MISSING verify_pair/and@+7.1:swap
MISSING verify_pair/opnd@+7.1:drop
MISSING verify_pair/opnd@+7.2:drop
MISSING verify_pair/call@+7.1:lstrip
MISSING verify_pair/call@+7.2:drop
MISSING verify_pair/call@+8.1:drop
MISSING verify_pair/not@+11.1:drop
MISSING verify_pair/test@+13.1:negate
MISSING verify_pair/cmp@+13.1:eq
MISSING verify_pair/cmp@+13.1:lt
MISSING verify_pair/cmp@+13.1:gt
MISSING verify_pair/cmp@+16.1:eq
MISSING verify_pair/cmp@+16.1:lt
MISSING verify_pair/cmp@+16.1:gt
MISSING verify_pair/call@+21.1:drop
MISSING verify_pair/call@+21.2:drop
MISSING verify_pair/and@+22.1:swap
MISSING verify_pair/opnd@+22.1:drop
MISSING verify_pair/opnd@+22.2:drop
MISSING verify_pair/not@+25.1:drop
MISSING verify_pair/cmp@+29.1:le
MISSING verify_pair/cmp@+29.1:ge
MISSING verify_pair/cmp@+31.1:ge
MISSING verify_pair/cmp@+31.1:le
MISSING verify_pair/cmp@+33.1:ge
MISSING verify_pair/cmp@+33.1:le
MISSING verify_pair/cmp@+35.1:le
MISSING verify_pair/cmp@+35.1:ge
CHECK 0 of 28 listed covered, 28 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py fetch_puts --check work/149/06-verification.md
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
MISSING fetch_puts/and@+4.1:swap
MISSING fetch_puts/opnd@+4.1:drop
MISSING fetch_puts/opnd@+4.2:drop
MISSING fetch_puts/not@+4.1:drop
MISSING fetch_puts/call@+12.1:drop
MISSING fetch_puts/cmp@+13.1:eq
MISSING fetch_puts/cmp@+13.1:lt
MISSING fetch_puts/cmp@+13.1:gt
MISSING fetch_puts/test@+17.1:negate
MISSING fetch_puts/cmp@+21.1:ge
MISSING fetch_puts/cmp@+21.1:le
CHECK 0 of 11 listed covered, 11 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py parse_dtb3 --check work/149/06-verification.md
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
MISSING parse_dtb3/cmp@+4.1:eq
MISSING parse_dtb3/cmp@+4.1:lt
MISSING parse_dtb3/cmp@+4.1:gt
MISSING parse_dtb3/not@+8.1:drop
MISSING parse_dtb3/cmp@+11.1:eq
MISSING parse_dtb3/cmp@+11.1:lt
MISSING parse_dtb3/cmp@+11.1:gt
MISSING parse_dtb3/not@+17.1:drop
MISSING parse_dtb3/cmp@+17.1:ge
MISSING parse_dtb3/cmp@+17.1:le
MISSING parse_dtb3/cmp@+20.1:not-in
MISSING parse_dtb3/call@+24.1:drop
MISSING parse_dtb3/not@+27.1:drop
MISSING parse_dtb3/not@+30.1:drop
CHECK 0 of 14 listed covered, 14 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py main --check work/149/06-verification.md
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
MISSING main/test@+8.1:negate
MISSING main/not@+13.1:drop
MISSING main/or@+16.1:swap
MISSING main/opnd@+16.1:drop
MISSING main/not@+16.1:drop
MISSING main/opnd@+16.2:drop
MISSING main/call@+20.1:drop
MISSING main/call@+20.2:drop
MISSING main/test@+35.1:negate
MISSING main/test@+36.1:negate
CHECK 0 of 10 listed covered, 10 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py ccbot/realtest.py load_ticker --lines 199-229 --check work/149/06-verification.md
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
MISSING load_ticker/cmp@+52.1:is-not
MISSING load_ticker/not@+55.1:drop
MISSING load_ticker/cmp@+56.1:in
MISSING load_ticker/cmp@+58.1:ne
MISSING load_ticker/call@+59.1:drop
MISSING load_ticker/test@+60.1:negate
MISSING load_ticker/cmp@+72.1:ge
MISSING load_ticker/cmp@+72.1:le
MISSING load_ticker/call@+73.1:drop
MISSING load_ticker/test@+74.1:negate
MISSING load_ticker/cmp@+77.1:ge
MISSING load_ticker/cmp@+77.1:le
MISSING load_ticker/cmp@+77.2:gt
MISSING load_ticker/cmp@+77.2:lt
MISSING load_ticker/cmp@+77.3:gt
MISSING load_ticker/cmp@+77.3:lt
CHECK 0 of 16 listed covered, 16 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py ccbot/realtest.py load_puts --check work/149/06-verification.md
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
MISSING load_puts/cmp@+6.1:is-not
MISSING load_puts/test@+8.1:negate
MISSING load_puts/cmp@+10.1:not-in
MISSING load_puts/cmp@+11.1:eq
MISSING load_puts/cmp@+11.1:lt
MISSING load_puts/cmp@+11.1:gt
MISSING load_puts/cmp@+23.1:ge
MISSING load_puts/cmp@+23.1:le
MISSING load_puts/call@+24.1:drop
MISSING load_puts/test@+25.1:negate
MISSING load_puts/cmp@+28.1:ge
MISSING load_puts/cmp@+28.1:le
MISSING load_puts/cmp@+28.2:gt
MISSING load_puts/cmp@+28.2:lt
MISSING load_puts/cmp@+28.3:gt
MISSING load_puts/cmp@+28.3:lt
MISSING load_puts/cmp@+29.1:ge
MISSING load_puts/cmp@+29.1:le
MISSING load_puts/call@+30.1:drop
MISSING load_puts/test@+31.1:negate
CHECK 0 of 20 listed covered, 20 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py ccbot/realtest.py put_feasibility --check work/149/06-verification.md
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
MISSING put_feasibility/cmp@+7.1:lt
MISSING put_feasibility/cmp@+7.1:gt
MISSING put_feasibility/cmp@+7.2:lt
MISSING put_feasibility/cmp@+7.2:gt
MISSING put_feasibility/cmp@+12.1:in
MISSING put_feasibility/or@+18.1:swap
MISSING put_feasibility/opnd@+18.1:drop
MISSING put_feasibility/cmp@+18.1:is-not
MISSING put_feasibility/opnd@+18.2:drop
MISSING put_feasibility/cmp@+18.2:in
MISSING put_feasibility/cmp@+21.1:ne
MISSING put_feasibility/cmp@+21.1:le
MISSING put_feasibility/cmp@+21.1:ge
MISSING put_feasibility/cmp@+21.2:ge
MISSING put_feasibility/cmp@+21.2:le
MISSING put_feasibility/cmp@+23.1:is-not
MISSING put_feasibility/cmp@+25.1:ne
MISSING put_feasibility/cmp@+25.1:le
MISSING put_feasibility/cmp@+25.1:ge
MISSING put_feasibility/call@+27.1:drop
MISSING put_feasibility/test@+27.1:negate
MISSING put_feasibility/call@+27.2:drop
MISSING put_feasibility/test@+27.2:negate
CHECK 0 of 23 listed covered, 23 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py ccbot/realtest.py main --check work/149/06-verification.md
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
MISSING main/test@+10.1:negate
MISSING main/test@+11.1:negate
MISSING main/and@+24.1:swap
MISSING main/opnd@+24.1:drop
MISSING main/cmp@+24.1:in
MISSING main/opnd@+24.2:drop
CHECK 0 of 6 listed covered, 6 missing, 0 unknown
(exit 1)
```

## Real-data effect (diff_reports output, pasted)
Before: I2's base full run at 75870bc, `/tmp/scratchpad/i2-149-r1-dbigry6k/before` (05: 23:51:49-00:03:14 UTC), reused under items 068/073 as a base only. The same-inputs check holds: the base commit is 75870bc itself, so `git diff --stat 75870bc 75870bc -- ccbot/ config/` is trivially empty. The data dir is the same, `--data /home/claude/cover-calls/data/real`, with content hash `(cd data/real && find . -type f | sort | xargs sha256sum | sha256sum)` = `fa29a0e8ca1d448c424c6dc4041d98f7fae44e003b4e8517ee9c98ae337798ba` (my run, the same as 05's). `git diff --stat 75870bc 1cd0e7a -- data/ config/` prints nothing. Python 3.13.18, pandas 3.0.5 (`python3 -c 'import sys, pandas; ...'` in my head worktree: `True /tmp/scratchpad/i3-149-r1-kw8zksgf/pyc-u9huw3f0 3.13.18 3.0.5`), the same as 05.
After: my own full head run, made after 05 existed, in my own worktree `/tmp/scratchpad/i3-149-r1-kw8zksgf/head` (detached at 1cd0e7a): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i3-149-r1-kw8zksgf/pyc-u9huw3f0 python3 -m ccbot.realtest --data /home/claude/cover-calls/data/real --out /tmp/scratchpad/i3-149-r1-kw8zksgf/i3-after`. No `--tickers`. Log /tmp/scratchpad/i3-149-r1-kw8zksgf/headrun.log, exit 0. Wall time 01:47:41-01:59:14 UTC (11 min 33 s; the full suite and my mutant runs ran at the same time). Its stdout JSON (tickers, skipped, period, bxm_vs_spy) equals the base run's (`diff` exit 0).
Command: `python3 scripts/diff_reports.py /tmp/scratchpad/i2-149-r1-dbigry6k/before /tmp/scratchpad/i3-149-r1-kw8zksgf/i3-after` (no `--max-rows`, as 05), exit 0, whole output:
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
TOTAL is all zero, the same as 05's TOTAL line. `cmp` against 05's saved output /tmp/scratchpad/i2-149-r1-dbigry6k/diff.txt: differs only at its line 25. `diff` prints `24a25 > exit 0`: I2 appended the exit code to that file, and all 24 diff_reports lines are identical.

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-002, RI-003, RI-004, RI-005, RI-006, RI-007, RI-008, RI-009, RI-010, RI-011, RI-012, RI-013, RI-014, RI-015, RI-016, RI-017, RI-018
- RI-001 (ESCALATED): I re-ran each feasibility test (4 passed). The counts the text cites match my runs: BAC yearly 8, 16 verify pairs, f5 3/0/1/1/1/2, FRED 2 written / 2 skipped, 0 non-call rows on 22 files. Window edges of put_feasibility: start edge counted, end edge silently excluded (A-1, for I1).
- RI-002 (GUARDED): 4 put-back defaults KILLED (table above). Missing-data grep unchanged (38 = 38). Absent `rows` on a strict empty page is A-2 (fails closed).
- RI-003: no calendar change; feasibility uses realtest's third_fridays on the extended trading calendar.
- RI-004 / RI-005: f5 worked example re-run (passes); 16-pair count re-computed from the data.
- RI-006: every count here is copied from a command: suite line, runner BASE/ROWS lines, conjuncts CHECK lines, diff_reports TOTAL.
- RI-007: 4 build files + 05 committed together (afbdc41, 2d07b5b, 1cd0e7a); `UNTRACKED CHANGE: none`; no data/real commit in 149.
- RI-008: python3.11 compile test ran and passed; python3.10 is not on PATH (noted above).
- RI-009 / RI-011 / RI-014: my worktrees are only inside my scratch dir; no stash; no branch or clone-depth logic touched.
- RI-010: every step of my checklist is done and pasted here (handoff, suite, connectivity, grep, mutants, conjuncts 05 and 06, real-data run, pipeline line, log via `--log`).
- RI-012: F-2. A prefix text classifier in `verify_pair` with no in-text negative test; i3-unexp-substring SURVIVED. The other text checks are whole-value with negatives.
- RI-013: my own whole-output diff: TOTAL all zero.
- RI-015: item-107 check line pasted above the mutant results; every runner child prints `ENV True <pyc dir>`.
- RI-016: both runs FILE-hash the build files at 1cd0e7a (`== 1cd0e7aa1186:<file>`), `CLEAN 0 lines`.
- RI-017 (OPEN): this file has no HTML comment.
- RI-018: the probe baseline file tests/test_realtest.py gives BASE 70 passed at 1cd0e7a (run 2).

## Pipeline line (step 2)
check_pipeline line: `149: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))`

Run after this file and my `--log` line (`02:01 | I3 | 149 | FAIL | sent to audit: no`) were written, exit 1 (expected in a FAIL round). Its other non-none lines are I3 FAIL: 122, 149 and the 122 LOOP LIMIT (baseline). INCOMPLETE, UNTRACKED CHANGE, UNCOMMITTED STEP, STASH, REAL-DATA FIELD and SKIPPED are all none.

## Sent back / sent to Audit
Sent back (round 1 FAIL); no 07 written.
- To I1:
  - F-1: 04 Compound checks has two targets named `main` (scripts/fetch_real_data.py, ccbot/realtest.py). Their `--check 05` runs cannot both exit 0 (item 125; conjuncts.py known gap "two files with one function name share a key prefix"). Re-plan so that every target's `--check 05` exits 0. One way is I2's option (a): move the `--put-feasibility` branch body into a named helper in ccbot/realtest.py, make it the target in place of realtest `main`, and give realtest `main`'s rows non-key ids, so they are not read as `main/` keys. Another way is to keep realtest `main` and give the fetcher's `main` work to a named helper (e.g. a `_run(a)` function). State which rows move or are renamed.
  - F-2: plan the item-059 negative test(s) for `verify_pair`'s `str(e).startswith(UNEXPECTED)`: a RuntimeError whose text holds `unexpected response: ` after other text must give `request failed: RuntimeError`. Optionally also add a non-RuntimeError whose text starts with the prefix, which would turn 05's equivalent fr024 into a kill. Correct 04's RI-012 line.
  - Decide A-1 (put days after the last close: count or name them), A-2 (Success + exact echo + absent/null `rows` on an empty page: error or empty page) and A-3 (malformed SPEC: traceback or named FAIL).
- To I2, after I1's round-2 plan: build F-1 and F-2 (and any A-1..A-3 change I1 plans). The new negative test must kill a mutant like i3-unexp-substring. Re-run the affected mutant rows and every conjuncts `--check 05`; all 9 must exit 0. Commit code with its 05 change.
