# 06 Verification - 150
Verdict: PASS (round 1)
Sent back to: none

Scratch dir: /tmp/scratch150/i3-150-r1-9nfzllmf

Round 1, I3, branch daily-fixes/2026-12-19, head 65d472f (build e9395c3 + I2 step commit 65d472f). Every run below is mine, in a detached worktree of 65d472f (`/tmp/scratch150/i3-150-r1-9nfzllmf/wt`, `git status --porcelain` 0 lines) or through `scripts/mutants.py --ref 65d472f...` (its own worktree under my scratch dir). The main checkout was not edited except for this file, 07 and the `--log` line. No `git stash` was run.

## I1 audit (plan vs research)
04 follows 03 (READY, check_handoff PASS, re-run below) step by step; its Rule trace has one row per 03 map step, Missing-inputs row and Self-check rule-text row, each mapped to a plan line or DROPPED with a reason (ticker loop key, held expiry reload, screen inputs: all three DROPPED reasons are true on the code; `state.held()` is the sim.py L182 loop key).
- Step 1 (SHARE_SETTLEMENTS, `_settle_row`, DataError SETTLEMENT_CONTRACT_UNKNOWN, `occ_symbol(ticker, expiry, kind, strike)`, no chain/date lookup): 04 Files 1, same text.
- Step 2 (no edit to rules/backtest/bot/config/reports + no-contract-column test): 04 "Not changed" + S2 + step 2 test, moved to tests/test_backtest.py (C3, sourced: EARN/V0/write_path live there).
- Steps 3a-3f, 4, 5: T3a-T3f, mutant ids M1-M3, S3 note. Same fixtures and dates as 03.
- Additions (C1-C5) are each sourced: C1 reports_dir (bot.py `run_daily(..., reports_dir="reports")` default, checked: it would write into the repo reports/); C2 NaN as missing (base.py L89 `round(strike * 1000)` raises an unnamed ValueError on NaN: RI-002); C3 non-zero EXPIRED assert (RI-001); C4 `keep_default_na=False` (pandas read_csv docs link given); C5 S1 measured count. M4-M7 are extra mutant ids, each tied to a plan line. No unsourced addition.
- I1's 3f lower bound (settlements >= 2 from `len(want) > 5`) holds against the measured 8 (below).
- Rule the person follows (001): none changed (no slack, cap, window or threshold), so no 001 text update or request is needed. Agreed.

## I2 audit (build vs plan)
`git diff --stat 66361c1 65d472f`: ccbot/broker/sim.py (+21/-1), tests/test_backtest.py (+7), tests/test_broker.py (+113/-1), work/150/05-build-report.md, logs/implementation/2026-12-19.md (I2 line). The 3 planned files only.
- sim.py, line by line against 04 Files 1: `import math` added; `SHARE_SETTLEMENTS = ("DIVIDEND", "DIVIDEND_UNKNOWN")`; `_absent(v)` = `v is None or (isinstance(v, float) and math.isnan(v))` (04's definition; written as a module function, 05 Deviation 1, harmless); `_settle_row` returns the ticker row unchanged for share settlements, else raises `DataError(f"SETTLEMENT_CONTRACT_UNKNOWN: {action} for {ticker} has no {', '.join(missing)}")` or sets `row["contract"] = occ_symbol(ticker, e["expiry"], e["kind"], e["strike"])`; L189 is `events += [_settle_row(e, ticker) for e in settle_day(sleeve, day, self.cfg)]`. No other sim.py line changed (diff hunks: import, L189, new block after `advance`).
- tests: imports, `SETTLE`, `NON_OPTION_ACTIONS`, `SOLD`, `_sold`, `_advance_through`, `_daily` (state_dir + reports_dir under tmp_path, C1), `_trades` (`dtype=str, keep_default_na=False`, C4); T3a[expired, assigned] (== 1 row, contract == SOLD == q.symbol, ticker X, same contract in scan decisions); T3b (== 1 EARLY_ASSIGNED, contract SOLD); T3c (monkeypatched CHECK_NA shape, contract + ticker); T3d[all, kind, strike, expiry, strike_nan] (match `SETTLEMENT_CONTRACT_UNKNOWN: EXPIRED for X has no .*<field>`, no paper_trades.csv, reloaded ledger date 2026-10-19); T3e (== 1 DIVIDEND, no contract key, ticker X); T3f(i) `got_s == want_s and len(want_s) >= 1` with `parse_occ(...)[0] == "SYNTH_A"`; T3f(ii) collects bad rows over every action not in NON_OPTION_ACTIONS; step 2 test in test_backtest.py. All match 04.
- Connectivity re-done: `_settle_row` called at sim.py L189 (only call site; `grep -n "_settle_row\|_absent\|SHARE_SETTLEMENTS" ccbot/` in the worktree: L189 call, L201/L204/L208 definitions, L212/L214 uses); `contract` consumed by bot.py `_row(..., contract=e.get("contract"))` (unchanged) -> paper_trades.csv and scan decisions, both asserted by T3a. Webull-paper ledger is a SimBroker (webull_sandbox.py L145), so it gets the same path. Backtest never calls `SimBroker.advance` (step 2 test: no `contract` column). No TODO/FIXME in the 3 files.
- Grep reasons in 05: the missing-data grep's 3 sim.py hits (L82, L83 dividend/div_next of 014; L173 `self.date is not None and` advance guard) are pre-existing and unchanged text (diff shows no hunk there). Agreed.
- S2: `git diff --stat origin/main -- ccbot/rules.py ccbot/backtest.py ccbot/bot.py config reports scripts` at 65d472f prints nothing (re-run by me; full clone, `git rev-parse --is-shallow-repository` false, RI-014).
- S1 re-measured by me (script /tmp/scratch150/i3-150-r1-9nfzllmf/s1.py on the worktree; same numbers as 05):
```
REPO /tmp/scratch150/i3-150-r1-9nfzllmf/wt
backtest head 300 V0 {'EXPIRED': 7, 'ASSIGNED': 0, 'EARLY_ASSIGNED': 1} total 8
paper rows 313 checked 17
action
SELL_CALL         9
EXPIRED           7
EARLY_ASSIGNED    1
blank contract among checked 0
      date         action  ticker               contract
2016-02-19        EXPIRED SYNTH_A SYNTH_A160219C00026000
2016-04-15        EXPIRED SYNTH_A SYNTH_A160415C00024000
2016-06-17        EXPIRED SYNTH_A SYNTH_A160617C00024000
2016-09-15 EARLY_ASSIGNED SYNTH_A SYNTH_A160916C00024000
2016-10-21        EXPIRED SYNTH_A SYNTH_A161021C00027000
2016-11-18        EXPIRED SYNTH_A SYNTH_A161118C00024500
2017-01-20        EXPIRED SYNTH_A SYNTH_A170120C00026000
2017-02-17        EXPIRED SYNTH_A SYNTH_A170217C00024500
```
  The early-assigned row names the 2016-09-16 contract on 2016-09-15 (the day before expiry), i.e. the held contract, not one rebuilt from the event date.
- 05 S3/S4 notes present (pre-150 rows stay blank, C10 left for a separate item).
- RI-012 / item 059: the build classifies nothing by matching text. `e["action"] in SHARE_SETTLEMENTS` is tuple membership (exact equality), not a substring test; the only text matches are `pytest.raises(match=...)` in tests. Not applicable.
- Item 062: no simulator or replay claims to test the bot's rule here; T3f runs the bot itself (`run_daily`) on SimBroker against the backtest. Not applicable.
- Data-hole edges: the only "missing" inputs are the event fields; each is tested absent (deleted), None and (strike) NaN. No data window is involved.
- Python >= 3.10: `tests/test_safety.py::test_every_py_compiles_on_oldest_python` ran (python3.11 is on PATH, python3.10 is not) and passed, below.

## Tests re-run (output)
check_handoff (03-handoff.md exists):
```
$ python3 scripts/check_handoff.py 150; echo "exit $?"
sources count (unique URLs in 01-research.md): 6
fact-check rows: 36
totals line: 36 rows -> 34 as-is, 2 fixed, 0 removed
PASS
exit 0
```

Targeted tests and the oldest-Python compile test, in the worktree at 65d472f:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i3-150-r1-9nfzllmf/pyc-gol2aez7 python3 -m pytest -q -p no:cacheprovider -rs tests/test_safety.py::test_every_py_compiles_on_oldest_python tests/test_broker.py tests/test_backtest.py
......................................                                   [100%]
38 passed in 15.74s
```

Full suite, in the worktree at 65d472f (`ulimit -v 3000000`; output tail as printed):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i3-150-r1-9nfzllmf/pyc-gol2aez7 python3 -m pytest -q -p no:cacheprovider
...
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
FAILED tests/test_pipeline_check.py::test_added_flag_ext_diff[external] - Ass...
FAILED tests/test_pipeline_check.py::test_added_flag_ext_diff[attr] - Asserti...
FAILED tests/test_pipeline_check.py::test_added_flag_textconv - AssertionErro...
FAILED tests/test_pipeline_check.py::test_added_flag_U0_context_config - Asse...
5 failed, 1926 passed, 1 skipped in 653.82s (0:10:53)
```
Same counts and the same 5 failures as 05 (`5 failed, 1926 passed, 1 skipped`). All 5 are known and not from this build: test_repo_pipeline_has_no_skipped_items fails on item 122's `I3 FAIL` / `LOOP LIMIT` lines (identical at the parent 66361c1, 05's parent-commit check_pipeline output); the 4 `test_added_flag_*` fail because of the read-guard git wrapper first on PATH (environment fact given by the orchestrator; same at the parent per 05). The skip is `tests/test_calendar.py:110: could not import 'exchange_calendars'` (offline, existing).

Guardrail check (BUG, i3 step 3). The fix and the guardrail are both in place: `_settle_row` (fix) and T3a/T3b/T3c/T3f(ii) plus T3d (guardrail). Row M1 below puts the original line back (`[{**e, "ticker": ticker} for e in settle_day(...)]`, the pre-150 code at 66361c1 sim.py L188): 10 ids fail, including T3a[expired], T3a[assigned], T3b, T3c and the T3f paper-log check, so the guardrail would have caught the 2026-12-18 blank-contract EXPIRED rows. RI-002 default probe: row r2-default drops `kind` from the required fields and defaults it to `"C"` (a guessed value): T3d[all] and T3d[kind] fail. Row x-kindP guesses the kind (`"P"`) in the symbol: 4 ids fail. RI-001: no feasibility rule; the 3f count (8 settlements, 17 checked rows) is re-measured above and matches the `len(want_s) >= 1` assertion and I1's >= 2 bound.

My own mutant rows: 04's M1-M7, one row per conjuncts key of `_settle_row` and `_absent` (k1-k3, a1-a7), plus I3 probes r2-default, x-kind, x-kindP. M4 here is a different NaN break from 05's (05's M4 equals a4); mine replaces `math.isnan(v)` with `v is float("nan")`. Rows made by /tmp/scratch150/i3-150-r1-9nfzllmf/gen/mkrows.py, which asserts each anchor occurs exactly once at 65d472f, differs from its replacement, and the mutated file compiles with the builtin `compile()` (printed `rows 20 chunks 5`, exit 0). Tables made from the runner output by gen/mksec.py (printed `CHECK killer in failed set: 20 yes, 0 no`). Five runner runs of 4 rows each (chunks 02 and 03 ran one after the other in one shell call, each its own runner command), each under `ulimit -v 3000000`, `--paths tests/test_broker.py tests/test_backtest.py`, at 65d472f (holds the build and 05, items 053/124):
`(ulimit -v 3000000; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i3-150-r1-9nfzllmf/pyc-gol2aez7 python3 scripts/mutants.py --ref 65d472f501ac6e23da01175116fb0e36bcb2f244 --rows /tmp/scratch150/i3-150-r1-9nfzllmf/gen/rows/chunk-NN.json --paths tests/test_broker.py tests/test_backtest.py --scratch /tmp/scratch150/i3-150-r1-9nfzllmf/runNN)`

Bytecode guard (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i3-150-r1-9nfzllmf/pyc-gol2aez7 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch150/i3-150-r1-9nfzllmf/pyc-gol2aez7
```

```
SCRATCH created /tmp/scratch150/i3-150-r1-9nfzllmf/run01
REF 65d472f501ac6e23da01175116fb0e36bcb2f244 = 65d472f501ac6e23da01175116fb0e36bcb2f244
FILE ccbot/broker/sim.py sha256 55b9ca2a435f1985cc0c1a299a91826df08195cc110bec0a8db97cf8787e769c == 65d472f501ac:ccbot/broker/sim.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 65d472f501ac:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 65d472f501ac:tests/conftest.py
FILE tests/test_backtest.py sha256 1dcce4d63ff4490ffab7319e3b7f71eb9f12f289813eabb6b30e175d80534214 == 65d472f501ac:tests/test_backtest.py
FILE tests/test_broker.py sha256 67f898ff6c9f98801a0a552c42161123fb3bec8bb2765fe1853cf32af1c94d16 == 65d472f501ac:tests/test_broker.py
CLEAN 0 lines
SELECT tests/test_broker.py tests/test_backtest.py
ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run01/tmp4faymqco/pyc-base-ccl7v6z3
BASE exit 0 | 37 ids | 65d472f501ac | 37 passed, 0 skipped
k1 KILLED | 11 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run01/tmp4faymqco/pyc-0-9k9m6dik
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_check_na_event_names_contract
    FAILED tests.test_broker::test_dividend_event_has_no_contract
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
    FAILED tests.test_broker::test_settlement_row_early_assigned
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[assigned]
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[expired]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
k2 KILLED | 10 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run01/tmp4faymqco/pyc-1-pfi_8q9o
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_check_na_event_names_contract
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
    FAILED tests.test_broker::test_settlement_row_early_assigned
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[assigned]
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[expired]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
k3 KILLED | 10 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run01/tmp4faymqco/pyc-2-wffaohaf
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_check_na_event_names_contract
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
    FAILED tests.test_broker::test_settlement_row_early_assigned
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[assigned]
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[expired]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
M1 KILLED | 10 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run01/tmp4faymqco/pyc-3-7j4woizl
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_check_na_event_names_contract
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
    FAILED tests.test_broker::test_settlement_row_early_assigned
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[assigned]
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[expired]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
ROWS 4
```
Runner exit 0 (`--scratch /tmp/scratch150/i3-150-r1-9nfzllmf/run01`).

Mutant base: 37 ids at 65d472f501ac
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04/I3 killer in failed set |
|---|---|---|---|---|---|
| _settle_row/cmp@+4.1:not-in | k1 | `in SHARE_SETTLEMENTS` -> `not in` | KILLED | 11 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_dividend_event_has_no_contract, test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_dividend_event_has_no_contract, test_settlement_row_names_sold_contract[expired] |
| _settle_row/test@+6.1:negate | k2 | `if _absent(e.get(k))` -> `if not _absent(...)` | KILLED | 10 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |
| _settle_row/test@+7.1:negate | k3 | `if missing:` -> `if not missing:` | KILLED | 10 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |
| M1 | M1 | original bug put back: L189 `[{**e, "ticker": ticker} for e ...]` | KILLED | 10 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired], test_settlement_row_names_sold_contract[assigned], test_settlement_row_early_assigned, test_check_na_event_names_contract, test_bot_on_simbroker_matches_backtest_v0 |

```
SCRATCH created /tmp/scratch150/i3-150-r1-9nfzllmf/run02
REF 65d472f501ac6e23da01175116fb0e36bcb2f244 = 65d472f501ac6e23da01175116fb0e36bcb2f244
FILE ccbot/broker/sim.py sha256 55b9ca2a435f1985cc0c1a299a91826df08195cc110bec0a8db97cf8787e769c == 65d472f501ac:ccbot/broker/sim.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 65d472f501ac:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 65d472f501ac:tests/conftest.py
FILE tests/test_backtest.py sha256 1dcce4d63ff4490ffab7319e3b7f71eb9f12f289813eabb6b30e175d80534214 == 65d472f501ac:tests/test_backtest.py
FILE tests/test_broker.py sha256 67f898ff6c9f98801a0a552c42161123fb3bec8bb2765fe1853cf32af1c94d16 == 65d472f501ac:tests/test_broker.py
CLEAN 0 lines
SELECT tests/test_broker.py tests/test_backtest.py
ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run02/tmp7e4axaly/pyc-base-1k5rof2v
BASE exit 0 | 37 ids | 65d472f501ac | 37 passed, 0 skipped
a1 KILLED | 5 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run02/tmp7e4axaly/pyc-0-5t_otjjw
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
a2 KILLED | 4 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run02/tmp7e4axaly/pyc-1-sf3sgo7r
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
a3 KILLED | 9 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run02/tmp7e4axaly/pyc-2-ckdvyolb
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_check_na_event_names_contract
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
    FAILED tests.test_broker::test_settlement_row_early_assigned
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[assigned]
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[expired]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
a4 KILLED | 1 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run02/tmp7e4axaly/pyc-3-ty_aiiuq
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
ROWS 4
```
Runner exit 0 (`--scratch /tmp/scratch150/i3-150-r1-9nfzllmf/run02`).

Mutant base: 37 ids at 65d472f501ac
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04/I3 killer in failed set |
|---|---|---|---|---|---|
| _absent/or@+1.1:swap | a1 | `or` -> `and` in `_absent` | KILLED | 5 ids: test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan] | yes: test_settlement_event_without_fields_raises[kind] |
| _absent/opnd@+1.1:drop | a2 | drop `v is None` | KILLED | 4 ids: test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike] | yes: test_settlement_event_without_fields_raises[kind] |
| _absent/cmp@+1.1:is-not | a3 | `v is None` -> `v is not None` | KILLED | 9 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |
| _absent/opnd@+1.2:drop | a4 | drop `isinstance(v, float) and math.isnan(v)` (`_absent` = `v is None`) | KILLED | 1 ids: test_settlement_event_without_fields_raises[strike_nan] | yes: test_settlement_event_without_fields_raises[strike_nan] |

```
SCRATCH created /tmp/scratch150/i3-150-r1-9nfzllmf/run03
REF 65d472f501ac6e23da01175116fb0e36bcb2f244 = 65d472f501ac6e23da01175116fb0e36bcb2f244
FILE ccbot/broker/sim.py sha256 55b9ca2a435f1985cc0c1a299a91826df08195cc110bec0a8db97cf8787e769c == 65d472f501ac:ccbot/broker/sim.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 65d472f501ac:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 65d472f501ac:tests/conftest.py
FILE tests/test_backtest.py sha256 1dcce4d63ff4490ffab7319e3b7f71eb9f12f289813eabb6b30e175d80534214 == 65d472f501ac:tests/test_backtest.py
FILE tests/test_broker.py sha256 67f898ff6c9f98801a0a552c42161123fb3bec8bb2765fe1853cf32af1c94d16 == 65d472f501ac:tests/test_broker.py
CLEAN 0 lines
SELECT tests/test_broker.py tests/test_backtest.py
ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run03/tmpk8_n2q75/pyc-base-gmnvs4px
BASE exit 0 | 37 ids | 65d472f501ac | 37 passed, 0 skipped
a5 KILLED | 9 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run03/tmpk8_n2q75/pyc-0-wo6po9pz
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_check_na_event_names_contract
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
    FAILED tests.test_broker::test_settlement_row_early_assigned
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[assigned]
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[expired]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
a6 KILLED | 9 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run03/tmpk8_n2q75/pyc-1-815b50vv
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_check_na_event_names_contract
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
    FAILED tests.test_broker::test_settlement_row_early_assigned
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[assigned]
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[expired]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
a7 KILLED | 5 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run03/tmpk8_n2q75/pyc-2-82u5l37j
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_check_na_event_names_contract
    FAILED tests.test_broker::test_settlement_row_early_assigned
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[assigned]
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[expired]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
M2 KILLED | 5 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run03/tmpk8_n2q75/pyc-3-_1yg7j38
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
ROWS 4
```
Runner exit 0 (`--scratch /tmp/scratch150/i3-150-r1-9nfzllmf/run03`).

Mutant base: 37 ids at 65d472f501ac
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04/I3 killer in failed set |
|---|---|---|---|---|---|
| _absent/and@+1.1:swap | a5 | inner `and` -> `or` | KILLED | 9 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |
| _absent/opnd@+1.3:drop | a6 | drop `isinstance(v, float)` | KILLED | 9 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |
| _absent/opnd@+1.4:drop | a7 | drop `math.isnan(v)` | KILLED | 5 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |
| M2 | M2 | `return row` before the raise (skip silently) | KILLED | 5 ids: test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan] | yes: test_settlement_event_without_fields_raises[all] |

```
SCRATCH created /tmp/scratch150/i3-150-r1-9nfzllmf/run04
REF 65d472f501ac6e23da01175116fb0e36bcb2f244 = 65d472f501ac6e23da01175116fb0e36bcb2f244
FILE ccbot/broker/sim.py sha256 55b9ca2a435f1985cc0c1a299a91826df08195cc110bec0a8db97cf8787e769c == 65d472f501ac:ccbot/broker/sim.py
FILE ccbot/rules.py sha256 c7ad134ad5d8b1ca3ad490f92feca517e490ae220b184d6a4e43a6effe51b3d9 == 65d472f501ac:ccbot/rules.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 65d472f501ac:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 65d472f501ac:tests/conftest.py
FILE tests/test_backtest.py sha256 1dcce4d63ff4490ffab7319e3b7f71eb9f12f289813eabb6b30e175d80534214 == 65d472f501ac:tests/test_backtest.py
FILE tests/test_broker.py sha256 67f898ff6c9f98801a0a552c42161123fb3bec8bb2765fe1853cf32af1c94d16 == 65d472f501ac:tests/test_broker.py
CLEAN 0 lines
SELECT tests/test_broker.py tests/test_backtest.py
ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run04/tmpd3tbapb5/pyc-base-d464vooh
BASE exit 0 | 37 ids | 65d472f501ac | 37 passed, 0 skipped
M3 KILLED | 1 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run04/tmpd3tbapb5/pyc-0-4j9qq526
    FAILED tests.test_backtest::test_backtest_trades_have_no_contract_column
RESTORED ccbot/rules.py sha256 c7ad134ad5d8
M5 KILLED | 7 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run04/tmpd3tbapb5/pyc-1-zn8_7x9w
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[expired]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
M6 KILLED | 1 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run04/tmpd3tbapb5/pyc-2-5_dzj0ww
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
M7 KILLED | 2 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run04/tmpd3tbapb5/pyc-3-lv67p9q3
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_dividend_event_has_no_contract
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
ROWS 4
```
Runner exit 0 (`--scratch /tmp/scratch150/i3-150-r1-9nfzllmf/run04`).

Mutant base: 37 ids at 65d472f501ac
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04/I3 killer in failed set |
|---|---|---|---|---|---|
| M3 | M3 | `"contract": "x"` added to the EXPIRED dict in rules.settle_day | KILLED | 1 ids: test_backtest_trades_have_no_contract_column | yes: test_backtest_trades_have_no_contract_column |
| M5 | M5 | `"EXPIRED"` added to SHARE_SETTLEMENTS | KILLED | 7 ids: test_bot_on_simbroker_matches_backtest_v0, test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired], test_settlement_event_without_fields_raises[all], test_bot_on_simbroker_matches_backtest_v0 |
| M6 | M6 | `"expiry"` dropped from the missing-field tuple | KILLED | 1 ids: test_settlement_event_without_fields_raises[expiry] | yes: test_settlement_event_without_fields_raises[expiry] |
| M7 | M7 | `"DIVIDEND"` removed from SHARE_SETTLEMENTS | KILLED | 2 ids: test_bot_on_simbroker_matches_backtest_v0, test_dividend_event_has_no_contract | yes: test_dividend_event_has_no_contract |

```
SCRATCH created /tmp/scratch150/i3-150-r1-9nfzllmf/run05
REF 65d472f501ac6e23da01175116fb0e36bcb2f244 = 65d472f501ac6e23da01175116fb0e36bcb2f244
FILE ccbot/broker/sim.py sha256 55b9ca2a435f1985cc0c1a299a91826df08195cc110bec0a8db97cf8787e769c == 65d472f501ac:ccbot/broker/sim.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 65d472f501ac:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 65d472f501ac:tests/conftest.py
FILE tests/test_backtest.py sha256 1dcce4d63ff4490ffab7319e3b7f71eb9f12f289813eabb6b30e175d80534214 == 65d472f501ac:tests/test_backtest.py
FILE tests/test_broker.py sha256 67f898ff6c9f98801a0a552c42161123fb3bec8bb2765fe1853cf32af1c94d16 == 65d472f501ac:tests/test_broker.py
CLEAN 0 lines
SELECT tests/test_broker.py tests/test_backtest.py
ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run05/tmpfcnx8o4u/pyc-base-riclba82
BASE exit 0 | 37 ids | 65d472f501ac | 37 passed, 0 skipped
M4 KILLED | 1 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run05/tmpfcnx8o4u/pyc-0-493vurpw
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
r2-default KILLED | 2 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run05/tmpfcnx8o4u/pyc-1-p70ve68s
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
x-kind KILLED | 2 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run05/tmpfcnx8o4u/pyc-2-mbior22f
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
x-kindP KILLED | 4 failed of 37 ids | ENV True /tmp/scratch150/i3-150-r1-9nfzllmf/run05/tmpfcnx8o4u/pyc-3-so2k7hby
    FAILED tests.test_broker::test_check_na_event_names_contract
    FAILED tests.test_broker::test_settlement_row_early_assigned
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[assigned]
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[expired]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
ROWS 4
```
Runner exit 0 (`--scratch /tmp/scratch150/i3-150-r1-9nfzllmf/run05`).

Mutant base: 37 ids at 65d472f501ac
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04/I3 killer in failed set |
|---|---|---|---|---|---|
| M4 | M4 | NaN test broken: `math.isnan(v)` -> `v is float("nan")` | KILLED | 1 ids: test_settlement_event_without_fields_raises[strike_nan] | yes: test_settlement_event_without_fields_raises[strike_nan] |
| r2-default | r2-default | RI-002 default put back: `"kind"` dropped from the tuple and `kind` defaulted to `"C"` | KILLED | 2 ids: test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[kind] | yes: test_settlement_event_without_fields_raises[kind] |
| x-kind | x-kind | `"kind"` dropped from the missing-field tuple (no default) | KILLED | 2 ids: test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[kind] | yes: test_settlement_event_without_fields_raises[kind] |
| x-kindP | x-kindP | kind guessed: `occ_symbol(..., "P", ...)` instead of `e["kind"]` | KILLED | 4 ids: test_check_na_event_names_contract, test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |

Compound checks (04 target `ccbot/broker/sim.py::_settle_row`; `_absent` as in 05), `--check` on 05 (run in the worktree at 65d472f; both exit 0):
```
$ python3 scripts/conjuncts.py ccbot/broker/sim.py _settle_row --check work/150/05-build-report.md
_settle_row/cmp@+4.1:not-in e["action"] in SHARE_SETTLEMENTS
_settle_row/test@+6.1:negate _absent(e.get(k))
_settle_row/test@+7.1:negate missing
NOT LISTED other-call 5
NOT LISTED subscript 6
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 3
CHECK 3 of 3 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py ccbot/broker/sim.py _absent --check work/150/05-build-report.md
_absent/or@+1.1:swap v is None or (isinstance(v, float) and math.isnan(v))
_absent/opnd@+1.1:drop v is None
_absent/cmp@+1.1:is-not v is None
_absent/opnd@+1.2:drop isinstance(v, float) and math.isnan(v)
_absent/and@+1.1:swap isinstance(v, float) and math.isnan(v)
_absent/opnd@+1.3:drop isinstance(v, float)
_absent/opnd@+1.4:drop math.isnan(v)
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 7
CHECK 7 of 7 listed covered, 0 missing, 0 unknown
exit 0
```

`--check` on this 06, run after the tables above were written (main checkout, same sim.py blob as 65d472f):
```
$ python3 scripts/conjuncts.py ccbot/broker/sim.py _settle_row --check work/150/06-verification.md
_settle_row/cmp@+4.1:not-in e["action"] in SHARE_SETTLEMENTS
_settle_row/test@+6.1:negate _absent(e.get(k))
_settle_row/test@+7.1:negate missing
NOT LISTED other-call 5
NOT LISTED subscript 6
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 3
CHECK 3 of 3 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py ccbot/broker/sim.py _absent --check work/150/06-verification.md
_absent/or@+1.1:swap v is None or (isinstance(v, float) and math.isnan(v))
_absent/opnd@+1.1:drop v is None
_absent/cmp@+1.1:is-not v is None
_absent/opnd@+1.2:drop isinstance(v, float) and math.isnan(v)
_absent/and@+1.1:swap isinstance(v, float) and math.isnan(v)
_absent/opnd@+1.3:drop isinstance(v, float)
_absent/opnd@+1.4:drop math.isnan(v)
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 7
CHECK 7 of 7 listed covered, 0 missing, 0 unknown
exit 0
```

05's own runner lines (`ROWS 4` in each of its 5 runs, `BASE exit 0 | 37 ids | e9395c39a18d`) are quoted here in prose only; the markers above count my runner only. My 20 rows: 20 KILLED, 0 SURVIVED, 0 ERROR, no equivalent. Note: x-kindP does not fail T3f (T3f(i) compares strike/expiry and T3f(ii) the underlying, not the kind); the kind is pinned by T3a/T3b/T3c's exact symbol equality.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 66361c1 65d472f -- ccbot config data`: ccbot/broker/sim.py only; it is not in TRIGGER (ccbot/realtest.py, costs.py, expiries.py, config.py, pricing.py, config/default.json, tickers.json, holidays.json) or TRIGGER_DIRS (data/real/) of scripts/check_pipeline.py, so no realtest head run is needed)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-017, RI-019 (open or ESCALATED), and GUARDED ones this item touches: RI-002, RI-004, RI-005, RI-006, RI-008, RI-012, RI-015, RI-016
- RI-001 (ESCALATED): no filter or window rule is added; the closed action lists fail closed; the 3f count is measured by me (8 settlements on head(SYNTH_A, 300), 17 option rows checked, 0 blank) and the tests assert exact counts (== 1) or a non-zero bound. No new occurrence.
- RI-014 (OPEN): full clone (`git rev-parse --is-shallow-repository` false) for the S2 diff and check_pipeline; no checker logic changed.
- RI-017 (OPEN): this 06 has no `<!--`.
- RI-019 (OPEN): the guardrail is built and holds: M1 (original line) fails T3a/T3b/T3c/T3f; T3d pins the named stop. GUARDED when 150 is merged to main (A1).
- RI-002: missing/None/NaN fields raise SETTLEMENT_CONTRACT_UNKNOWN; my r2-default (kind defaulted to "C") and x-kindP (kind guessed) rows are KILLED; no new grep hit (05 grep re-read, hunks checked).
- RI-004/005: T3a/T3b/T3e pass on 03's hand-derived dates; arithmetic re-read (X261120C00026000, 16 chars).
- RI-006: mutant markers copied from my runner's fenced BASE/ROWS lines by script; suite line pasted as printed.
- RI-008: compile test ran on python3.11 and passed (python3.10 not on PATH).
- RI-012: no text-matching classification in the build (see I2 audit).
- RI-015/016: every mutant run had PYTHONDONTWRITEBYTECODE=1 + PYTHONPYCACHEPREFIX (check line pasted, each row's ENV True); runner FILE sha256 lines equal 65d472f blobs, BASE exit 0, 37 ids in each run.

## Pipeline line (step 2)
check_pipeline line: `150: awaiting A1 (FULL)`

Run after this file, 07 and the `--log` line were written (`00:05 | I3 | 150 | PASS | sent to audit: yes`, in logs/implementation/2026-12-20.md, UTC day rolled over): exit 1, from the known item 122 lines only (`I3 FAIL: 122`, `LOOP LIMIT: 122 ...`); `AWAITING A1: 150`, `INCOMPLETE: none`, `SKIPPED: none`, `UNTRACKED CHANGE: none`.

## Sent back / sent to Audit
Sent to Audit: work/150/07-audit-task.md. Nothing sent back.
