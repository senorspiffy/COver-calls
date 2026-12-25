# 04 Build plan - 150
Fit verdict: FIT WITH CHANGES

Input: work/150/03-handoff.md (Status: READY), request.md, 01, 02, and the code on branch daily-fixes/2026-12-19 (read by I1, no shell, item 072). Every line reference below was read on this checkout.

Fit check:
- Account (~$3k, paper only): logging-only change. Cash, shares and the held option are already booked by `rules.settle_day`/`_assign` (03 row 01 Fit 1). No order, no fee, no config, no live path. The webull-paper ledger is a SimBroker, so it gets the same fix. The dry run returns `[]` (03 row 01 C4).
- Strategy rules (001): no rule the person follows changes. There is no slack, tolerance, cap, window or threshold, so no 001 text update and no request is needed (i1 step 1a).
- Existing code: the fix is in `ccbot/broker/sim.py::SimBroker.advance` L188 only. `rules.py`, `backtest.py`, `bot.py`, `config/` and `reports/` are not edited. No existing test asserts an exact settlement event dict (grep `EXPIRED|ASSIGNED` in tests/: only backtest-frame membership checks, test_backtest.py L31/40/48/56), so nothing already built conflicts. The daily paper report will show the symbol on settlement rows (report.py L169 `or "-"`). That is the intended change, and it is in paper state reports, not the backtest reports/.
- Changes to 03 (why FIT WITH CHANGES): C1 adds `reports_dir` to the run_daily tests. C2 treats NaN fields as missing and tests each missing field. C3 moves the backtest-column test to test_backtest.py and requires a non-zero settlement count. C4 reads the CSV with `keep_default_na=False`. C5 has I2 measure and report the 3f settlement count (S1). Details are in the Rule trace.

Recurring issues checked (item 013): open or ESCALATED: RI-001 (ESCALATED), RI-014 (OPEN), RI-017 (OPEN). GUARDED ones this plan touches: RI-002, RI-004/005, RI-006, RI-015, RI-016.
- RI-001: no universe, price, DTE, delta or weekday filter is added. The only selectors are SHARE_SETTLEMENTS and NON_OPTION_ACTIONS, which are closed lists (fail closed). Each fixture test asserts an exact count (== 1). For 3f, I1 derives a lower bound from the existing assertion (see Guardrail tests, Feasibility), and I2 measures the exact count and pastes it in 05 (S1). It is never assumed.
- RI-002: a missing or NaN kind/strike/expiry raises `SETTLEMENT_CONTRACT_UNKNOWN`. It is never blanked, defaulted or rebuilt from the chain or date (C2 extends 03 to NaN, which `is None` would miss: `round(nan*1000)` raises an unnamed ValueError).
- RI-004/005: 03's Self-check fixture arithmetic was re-read. X261120C00026000: 2026-11-20 is a Friday and day 25 of 40 from 2026-10-19. EARLY_ASSIGNED 2026-11-12 matches the existing test_backtest.py L52-57 on the same closes and dividend. Holds.
- RI-006: no total is typed. The mutant count comes from the runner's ROWS line, and the 3f count comes from I2's measured output.
- RI-014: the step 2 `git diff --stat` check needs a full clone (`git fetch --unshallow` first if shallow). No checker logic changes.
- RI-015/016: I3's mutants run through scripts/mutants.py (sha256 vs build, BASE row, PYTHONDONTWRITEBYTECODE + fresh PYTHONPYCACHEPREFIX).
- RI-017: this file has no `<!--`.

## Extra research (with sources)
1. pandas `read_csv` reads an empty field as NaN by default ("By default the following values are interpreted as NaN: empty string, ..."; `keep_default_na`), https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html (opened 2026-12-19). 03's 3f(ii) reads `state/paper_trades.csv`, so a blank `contract` arrives as float NaN. `parse_occ(nan)` would fail with a TypeError from `re.match`, not a clear assertion. The plan therefore reads the CSV with `dtype=str, keep_default_na=False` and asserts `contract != ""` before `parse_occ` (C4).
2. Edge case R3 missed (repo, bot.py L195): `run_daily(..., reports_dir="reports")` defaults to the repo's `reports/` directory relative to cwd. 03's 3a/3b call `run_daily(..., state_dir=tmp)` with no reports_dir, so the test would write daily/weekly files into the repo `reports/`. 2026-11-20 is a Friday, so a weekly file is written too (bot.py L289). That breaks the request's "reports/ unchanged". Every new run_daily call passes `reports_dir=tmp_path / "r"`, as test_broker.py L114 already does (C1).
3. Edge case (repo, rules.py L181 and L207, base.py L89): `occ_symbol` does `round(strike * 1000)`. A NaN strike raises `ValueError: cannot convert float NaN to integer`, and an `is None` check would not catch it. The stored strike comes from a fill (rules.py L235), so NaN is not expected. RI-002 still asks that it fail with the named code (C2).
4. Known limit, not changed: if `_settle_row` raises, `SimBroker.advance` has already set `self.date` and the sleeve in memory (sim.py L176, L187), but `_save` (L196) has not run. The on-disk ledger keeps the old date and state, and the DataError ends the run. Test 3d pins that the ledger file is unchanged, so a restart re-settles from disk. Reusing the same in-memory broker after the raise is outside this item.
5. Format choice: the unpadded `occ_symbol` is kept (03 rows S1-S6). Settlement rows equal SELL rows byte for byte. No new source is needed.

## Files to create/change
3 files.

1. `ccbot/broker/sim.py` (change, `advance` path only)
   - Module constant `SHARE_SETTLEMENTS = ("DIVIDEND", "DIVIDEND_UNKNOWN")`.
   - New module function `_settle_row(e, ticker)`:
     - `row = {**e, "ticker": ticker}`; if `e["action"] in SHARE_SETTLEMENTS`: return row unchanged (no `contract` key).
     - `missing = [k for k in ("kind", "strike", "expiry") if _absent(e.get(k))]`, where `_absent(v)` is `v is None or (isinstance(v, float) and math.isnan(v))`.
     - If `missing`: `raise DataError(f"SETTLEMENT_CONTRACT_UNKNOWN: {e['action']} for {ticker} has no {', '.join(missing)}")`.
     - Else `row["contract"] = occ_symbol(ticker, e["expiry"], e["kind"], e["strike"])`; return row.
   - L188 becomes `events += [_settle_row(e, ticker) for e in settle_day(sleeve, day, self.cfg)]`.
   - Add `import math`. `DataError` and `occ_symbol` are already imported (L11, L15).
   - No other line in sim.py changes.
2. `tests/test_broker.py` (change): tests 3a, 3b, 3c, 3d, 3e, plus the 3f extension. Detail is in the next section. New imports: `from ccbot.data import DataError`, `import pandas as pd`, `import ccbot.broker.sim as sim`.
3. `tests/test_backtest.py` (change): step 2 test `test_backtest_trades_have_no_contract_column` (C3: it goes here, where `EARN`, `V0` and `write_path` already exist, L5-14).

Not changed (step 2): ccbot/rules.py, ccbot/backtest.py, ccbot/bot.py, config/, reports/, scripts/.

## Tests and checks
Shared helper in tests/test_broker.py: `_sold(tmp_path, cfg, closes, dividends=None)`. It returns `(b, series, q)`. It builds `series = write_path(tmp_path / "X.csv", closes, dividends=dividends)` and `b = SimBroker(cfg, series=series, ledger_path=tmp_path / "state" / "sim_ledger.json")`, runs `_buy_and_sell(b, series, cfg)`, then asserts `b.submit(_order(limit=q.bid)).status == "FILLED"` (2026-10-19) and `q.symbol == "X261120C00026000"`.
`_advance_through(b, series, last)`: `b.advance(d.date())` for each index date after 2026-10-19 and up to `last` inclusive.
Every `run_daily` call uses `state_dir=tmp_path / "state"` and `reports_dir=tmp_path / "r"` (C1). It leaves `cfg["universe"]` as shipped. Its tickers get NoQuote from a series broker and are skipped (bot.py L217-220), so the settlement row comes from `advance` before any screen.

- T3a `test_settlement_row_names_sold_contract[expired, assigned]`: closes `[24]*40` (expired) or `[24]*10 + [30]*30` (assigned). `_sold`, `_advance_through(.., 2026-11-19)`, then `run_daily(dt.date(2026,11,20), b, cfg, "V0", state_dir=..., reports_dir=...)`. Read `state/paper_trades.csv` with `dtype=str, keep_default_na=False`. Exactly 1 row has action EXPIRED (resp. ASSIGNED), and that row has `contract == "X261120C00026000" == q.symbol` and `ticker == "X"`. The same contract also appears in the returned `scan["decisions"]`.
- T3b `test_settlement_row_early_assigned`: closes `[24]*10 + [30]*30`, `dividends={dt.date(2026,11,13): 0.50}`. `_sold`, `_advance_through(.., 2026-11-11)`, `run_daily(dt.date(2026,11,12), ...)`. Exactly 1 EARLY_ASSIGNED row with contract `"X261120C00026000"`.
- T3c `test_check_na_event_names_contract`: `_sold` on `[24]*40`, then monkeypatch `sim.settle_day` to `lambda st, day, cfg: [{"action": "EARLY_ASSIGN_CHECK_NA", "kind": "C", "strike": 26.0, "expiry": EXP, "qty": 1, "price": None, "fees": 0.0, "detail": "x"}]`. `b.advance(2026-10-20)`. The single event has `contract == "X261120C00026000"` and `ticker == "X"`.
- T3d `test_settlement_event_without_fields_raises[all, kind, strike, expiry, strike_nan]` (C2: 03 had only the `all` case). Base event `{"action": "EXPIRED", "kind": "C", "strike": 26.0, "expiry": EXP, "qty": 1, "price": 0.0, "fees": 0.0}`. The `all` case removes kind/strike/expiry. The kind/strike/expiry cases set that one key to None. The strike_nan case sets `strike=float("nan")`. Monkeypatch `sim.settle_day` to return it, then `run_daily(2026-10-20, ...)` inside `pytest.raises(DataError, match=r"SETTLEMENT_CONTRACT_UNKNOWN: EXPIRED for X has no .*<field>")`, where <field> is the missing key (`kind` for `all`, `strike` for strike_nan). After it: `paper_trades.csv` does not exist, and `SimBroker(cfg, series=series, ledger_path=same).date == dt.date(2026,10,19)` (ledger not saved, research 4). Note: `_sold` writes no trades CSV (it does not call run_daily).
- T3e `test_dividend_event_has_no_contract`: closes `[24]*40`, `dividends={dt.date(2026,10,26): 0.10}`. `b.advance(2026-10-19)`, `buy_shares("X", 100, 24)` FILLED, no call sold. Collect events from `_advance_through(.., 2026-10-26)`. Exactly 1 DIVIDEND event, `"contract" not in` it, `ticker == "X"`, no exception.
- T3f (extend `test_bot_on_simbroker_matches_backtest_v0`, L105-121). Keep the existing asserts.
  - (i) `SETTLE = ("EXPIRED", "ASSIGNED", "EARLY_ASSIGNED")`. `want_s` = backtest rows with action in SETTLE as `(date, action, strike, expiry)`. `got_s` = scan decisions with action in SETTLE as `(d.date(), action, strike, expiry)`, with strike/expiry from `parse_occ(r["contract"])`, also asserting `parse_occ(...)[0] == "SYNTH_A"`. Assert `got_s == want_s and len(want_s) >= 1`.
  - (ii) Read `tmp_path/"state"/"paper_trades.csv"` with `dtype=str, keep_default_na=False` (C4). `NON_OPTION_ACTIONS = {"BUY_SHARES", "NONE", "DIVIDEND", "DIVIDEND_UNKNOWN"}`. For every row whose action is not in that set: `contract != ""` and `parse_occ(contract)[0] == row["ticker"]`. Collect the failures in a list and assert it is empty, so one run names every bad row.
- Step 2 `tests/test_backtest.py::test_backtest_trades_have_no_contract_column`: `res = run_backtest(write_path(tmp_path/"b.csv", [24]*26, earnings=EARN), V0, cfg)`. Assert `"EXPIRED" in set(res.trades["action"])` (non-zero settlement, C3) and `"contract" not in res.trades.columns`.

I2 steps:
- S1 (RI-001, 3f count): after the build, measure and paste in 05 the counts on `head(synth_a, 300)` V0 backtest trades: EXPIRED, ASSIGNED and EARLY_ASSIGNED, each separately and in total. Add the number of non-NON_OPTION_ACTIONS rows checked by 3f(ii). If the total is 0, lengthen the head (e.g. 400, then the full series), report the head used and the count, and record it as a Deviation.
- S2: the full suite. Then `git diff --stat main -- ccbot/rules.py ccbot/backtest.py ccbot/bot.py config reports scripts` must print nothing (full clone, RI-014). `git diff --stat main` must list only the 3 planned files plus work/150/.
- S3: the 05 note (03 step 5): the 2026-12-18 F/VALE EXPIRED rows in the paper run stay blank ("pre-150 settlement rows: contract not recorded"; no backfill, the person decides). C10 (settlement rows counted as weekly "Fills") is left for a separate item for the orchestrator/A1 to open.
- S4: 05 lists any run_daily failure unrelated to settlement (e.g. in the screen on an empty snapshot frame) as a Deviation, with its traceback. Do not work around it silently.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Step 1: SHARE_SETTLEMENTS + `_settle_row` at L188; every event gets ticker | Files 1 (sim.py) |
| Step 1: non-share action missing kind/strike/expiry → DataError SETTLEMENT_CONTRACT_UNKNOWN | Files 1; T3d[all, kind, strike, expiry]; C2 adds NaN as missing (T3d[strike_nan]) |
| Step 1: contract = occ_symbol(ticker, expiry, kind, strike); no chain/date lookup | Files 1; T3a, T3b, T3c |
| Step 2: no edit to rules/backtest/bot/config/reports | Files "Not changed"; S2 diff check |
| Step 2: test backtest trades have no contract column | Step 2 test, moved to tests/test_backtest.py; non-zero EXPIRED assert added (C3) |
| Step 3a: EXPIRED / ASSIGNED row names X261120C00026000, == 1 | T3a; reports_dir added (C1) |
| Step 3b: EARLY_ASSIGNED 2026-11-12, == 1 | T3b; reports_dir added (C1) |
| Step 3c: EARLY_ASSIGN_CHECK_NA event names contract | T3c |
| Step 3d: missing fields raise, no row written | T3d (parametrized, plus ledger-unchanged check) |
| Step 3e: DIVIDEND has no contract, == 1 | T3e |
| Step 3f(i): bot settlements == backtest settlements, len >= 1 | T3f(i); S1 measures the count |
| Step 3f(ii): every option-action row has a parseable contract with underlying == ticker | T3f(ii); CSV read with keep_default_na=False (C4) |
| Step 3f: if len(want) is 0, lengthen the head and report | S1 |
| Step 4: mutations M1 (revert L188), M2 (skip instead of raise), M3 (contract in settle_day) | Guardrail tests, Mutant ids M1-M3; M4-M7 added |
| Step 5: 05 note on 2026-12-18 blank rows and C10 | S3 |
| Missing inputs: kind/strike/expiry absent → raise, nothing written | T3d (ledger file unchanged, no CSV) |
| Missing inputs: ticker cannot be absent (loop key) | DROPPED: no absent case exists. `ticker` is the `state.held()` loop key (sim.py L182), so no test is possible |
| Missing inputs: held expiry after reload (from_dict) | DROPPED: existing behaviour, unchanged (rules.py L64), and no code here touches it |
| Missing inputs: pre-150 rows stay blank | S3 |
| Missing inputs: screen inputs not read | DROPPED: no screen step in this item |
| Self-check: symbol, Friday/day 25, trigger formulas | Asserted exactly by T3a/T3b/T3e (== 1); RI-004/005 note above |
| Self-check rule text: "Share-side events carry no contract" | T3e |
| Self-check rule text: "Backtest numbers unchanged; no config change" | Step 2 test + S2 |
| Request guardrail: paper run across expiry (OTM EXPIRED, ITM ASSIGNED) asserts contract == sold symbol | T3a |
| Request guardrail: any option-action row has a non-empty contract | T3f(ii) |
| Person-followed rule text (001) changed? | None changed, so no text update or request (Fit check) |

## Guardrail tests
- Feasibility: T3a/T3b/T3e fixed fixtures → each asserts == 1 on a hand-derived date (03 Self-check, re-read by I1). T3f settlements on SYNTH_A head 300 → `len(want_s) >= 1`. I1 derives a lower bound but does not measure it. The existing assert `len(want) > 5` counts SELL_CALL + BUY_SHARES. V0 holds one call at a time and never buys back (no profit_take), so each SELL_CALL after the first follows a settlement, and each BUY_SHARES after the first follows an assignment. So with s sells and b buys: b ≤ 1 + settlements and settlements ≥ s − 1. Then s + b > 5 gives settlements ≥ 2. I2 measures the exact counts (S1) and pastes them in 05. Step 2 test → `"EXPIRED" in actions` (non-zero).
- Missing inputs: event kind / strike / expiry absent or NaN → T3d[all, kind, strike, expiry, strike_nan]. Missing contract in a CSV row → T3f(ii).
- Compound checks: ccbot/broker/sim.py::_settle_row → I2 pastes, whole and fenced, the output of python3 scripts/conjuncts.py ccbot/broker/sim.py _settle_row and of the same command with --check 05. 05 has one mutant row per printed key (first cell = the key), each with the fixture it fails (assert or crash), or a column-0 equivalent: <key> <reason>. Each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125). Expected keys cover the `in SHARE_SETTLEMENTS` test, the `_absent` `is None` / `isinstance` / `math.isnan` parts, and `if missing`. M4-M7 below are the planned hand rows. I2 maps the printed keys onto them or adds rows.
- Info rows: none (no probe info row in 03).
- Guard flags: none (no guard-flag tuple added or read).
- Mutant ids (I3, through scripts/mutants.py; ids only, never a typed total; the count comes from the runner's ROWS line, item 122):
  - M1: L188 reverted to `{**e, "ticker": ticker}` → T3a, T3b, T3c, T3f
  - M2: the raise replaced by `return row` (skip silently) → T3d
  - M3: `"contract": "x"` added to the EXPIRED dict in rules.settle_day → step 2 test
  - M4: `math.isnan` part of `_absent` removed → T3d[strike_nan] (ValueError, not DataError)
  - M5: `"EXPIRED"` added to SHARE_SETTLEMENTS → T3a[expired], T3d, T3f(ii)
  - M6: `"expiry"` dropped from the missing-field tuple → T3d[expiry]
  - M7: `"DIVIDEND"` removed from SHARE_SETTLEMENTS → T3e (DataError raised)

## Expected result
- `ccbot/broker/sim.py`: every EXPIRED, ASSIGNED, EARLY_ASSIGNED and EARLY_ASSIGN_CHECK_NA event from `SimBroker.advance` carries `contract` = `occ_symbol(ticker, expiry, kind, strike)`, byte-equal to the SELL_CALL row's symbol (e.g. `X261120C00026000`). bot.py L209 writes it to `state/paper_trades.csv` unchanged. DIVIDEND and DIVIDEND_UNKNOWN carry no contract. A non-share settlement with a missing or NaN field raises `DataError: SETTLEMENT_CONTRACT_UNKNOWN: ...`, and the ledger file is not saved.
- Tests: the new T3a[2], T3b, T3c, T3d[5], T3e and the step 2 test pass. The extended `test_bot_on_simbroker_matches_backtest_v0` passes, and S1's measured settlement count (expected ≥ 2) is in 05. The full suite has no new failure. I2 pastes the pytest line as printed.
- Backtest trades frames, backtest numbers, config/ and reports/ are unchanged (step 2 test, S2 diff empty). The webull-paper ledger gets the same contract field through SimBroker. The dry run is unchanged (`[]`).
- 05 has the S3 note (blank 2026-12-18 rows stay blank; C10 is a separate item).

Log fields: FIT WITH CHANGES | 3 files planned
