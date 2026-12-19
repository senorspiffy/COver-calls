# 05 Build report - 150
Scratch dir: /tmp/scratch150/i2-150-r1-4ghk5h8b

Round 1, I2, branch daily-fixes/2026-12-19, build started from 66361c1 (merge of origin/main 7f57b15 into the branch; main gained only logs/ files). Built from work/150/04-build-plan.md (FIT WITH CHANGES, 3 files planned).

## Changes made (file: what changed)
- `ccbot/broker/sim.py` (04 Files 1):
  - `import math` added.
  - New module constant `SHARE_SETTLEMENTS = ("DIVIDEND", "DIVIDEND_UNKNOWN")`.
  - New module helper `_absent(v)`: `v is None or (isinstance(v, float) and math.isnan(v))` (04's definition, written as its own function so both `_settle_row` and the mutant rows can name it).
  - New module function `_settle_row(e, ticker)`: `row = {**e, "ticker": ticker}`; a SHARE_SETTLEMENTS action returns the row with no `contract` key; else `missing` = the absent ones of kind/strike/expiry; any missing raises `DataError("SETTLEMENT_CONTRACT_UNKNOWN: <action> for <ticker> has no <fields>")`; else `row["contract"] = occ_symbol(ticker, e["expiry"], e["kind"], e["strike"])`.
  - `SimBroker.advance` L188 (now L189) is `events += [_settle_row(e, ticker) for e in settle_day(sleeve, day, self.cfg)]`. No other line in sim.py changed.
- `tests/test_broker.py` (04 Files 2): imports `pandas as pd`, `ccbot.broker.sim as sim`, `DataError`; constants `SETTLE`, `NON_OPTION_ACTIONS`, `SOLD = "X261120C00026000"`; helpers `_sold`, `_advance_through`, `_daily` (run_daily with `state_dir=tmp_path/"state"`, `reports_dir=tmp_path/"r"`, C1), `_trades` (CSV read with `dtype=str, keep_default_na=False`, C4); tests T3a `test_settlement_row_names_sold_contract[expired, assigned]`, T3b `test_settlement_row_early_assigned`, T3c `test_check_na_event_names_contract`, T3d `test_settlement_event_without_fields_raises[all, kind, strike, expiry, strike_nan]`, T3e `test_dividend_event_has_no_contract`; T3f (i) and (ii) added to `test_bot_on_simbroker_matches_backtest_v0` (existing asserts kept).
- `tests/test_backtest.py` (04 Files 3, C3): `test_backtest_trades_have_no_contract_column` (asserts `"EXPIRED" in` the actions, non-zero, and no `contract` column).
- Not changed (04 step 2): ccbot/rules.py, ccbot/backtest.py, ccbot/bot.py, config/, reports/, scripts/ (S2 below).

## Connectivity check
- [x] every new function/rule is used: `_settle_row` is called by `SimBroker.advance` (L189); `_absent` is called by `_settle_row`; `SHARE_SETTLEMENTS` is read by `_settle_row`. Test helpers `_sold` (T3a-T3d), `_advance_through` (T3a, T3b, T3e), `_daily` (T3a, T3b, T3d), `_trades` (T3a, T3b) are each called; `SETTLE` and `NON_OPTION_ACTIONS` are read by T3f.
- [x] every input has a source, every output has a consumer: input = the event dicts of `rules.settle_day` (kind/strike/expiry from the held `Short`, set by `apply_fill` at the fill). Output = the `contract` field, written by `bot.run_daily` (bot.py `_row(..., contract=e.get("contract"))`) to `state/paper_trades.csv` and the scan JSON `decisions`, which the daily report reads (report.py `or "-"`). The DataError ends the run with its named reason on stderr (bot CLI) and nothing is written (T3d).
- [x] every branch ends in a defined result: share settlement -> row without contract (T3e); option settlement with all three fields -> row with contract (T3a/T3b/T3c); any field None or NaN -> DataError SETTLEMENT_CONTRACT_UNKNOWN, no trades CSV, ledger file not saved (T3d, all 5 cases). An unknown new action from settle_day is not in SHARE_SETTLEMENTS, so it needs the 3 fields or raises (fail closed, RI-001 note in 04).
- [x] no leftover TODOs or unused files: `grep -n "TODO\|FIXME" ccbot/broker/sim.py tests/test_broker.py tests/test_backtest.py` prints nothing (exit 1). No new file outside work/150 (scratch scripts live in the scratch dir).
- Missing-data policy:
  - `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/` prints 38 lines. The 3 in ccbot/broker/sim.py are L82, L83 (`float("nan") if ex is None ... else 0.0`, the pre-existing dividend/div_next lines of 014) and L173 (`self.date is not None and date < self.date`, pre-existing advance guard); their text is unchanged (they moved by 1 line for `import math`). The same grep over `git diff -U0 ccbot/` (added lines plus `: float = ` and `[<>]`) prints nothing (exit 1): no new or changed hit.
  - Numeric dataclass defaults (014): no dataclass added or changed. `>`/`<` with NaN (014): no comparison added; the NaN test is the explicit `math.isnan` in `_absent`.
  - No value is defaulted: a missing or NaN kind/strike/expiry is never blanked, never rebuilt from the chain or date; it raises SETTLEMENT_CONTRACT_UNKNOWN (RI-002). Known limit, not in 04: an expiry that is a non-date, non-None, non-NaN value (e.g. pandas NaT) is not `_absent` and would fail inside `occ_symbol` with an unnamed error; the stored expiry is a `datetime.date` from the fill (rules.py `apply_fill` L235), so no such value is expected.
- Feasibility (04 Guardrail tests, S1, measured on the build): see "S1 measurement" below: 8 settlements on head(SYNTH_A, 300) V0 (7 EXPIRED, 0 ASSIGNED, 1 EARLY_ASSIGNED), >= 2 as I1 derived; 17 rows checked by 3f(ii). T3a/T3b/T3e each assert `== 1` on the hand-derived date and pass.

## Test output (pasted, not summarized)
Targeted run after the edit:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-i1sfvrup python3 -m pytest -q -p no:cacheprovider tests/test_broker.py tests/test_backtest.py
.....................................                                    [100%]
37 passed in 11.59s
```

RI-008, builtin `compile()` on Python 3.11 (`py_compile` writes a `.pyc`, so not used):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-2qy6zs_r python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-2qy6zs_r
$ for f in ccbot/broker/sim.py tests/test_broker.py tests/test_backtest.py; do PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-2qy6zs_r python3.11 -c "import sys; compile(open(sys.argv[1],'rb').read(), sys.argv[1], 'exec', dont_inherit=True); print('compiled', sys.argv[1])" $f; done
compiled ccbot/broker/sim.py
compiled tests/test_broker.py
compiled tests/test_backtest.py
```

S1 measurement (04 I2 step S1; script /tmp/scratch150/i2-150-r1-4ghk5h8b/s1.py: the V0 backtest on `head(synth_a, 300)` with the shipped config, then the same 300 days through `run_daily` on a SimBroker in a scratch state dir, CSV read with `dtype=str, keep_default_na=False`):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-i1sfvrup python3 /tmp/scratch150/i2-150-r1-4ghk5h8b/s1.py /tmp/scratch150/i2-150-r1-4ghk5h8b
head 300 V0 backtest: {'EXPIRED': 7, 'ASSIGNED': 0, 'EARLY_ASSIGNED': 1} total 8
paper_trades.csv rows: 313 rows checked by 3f(ii): 17
action
SELL_CALL         9
EXPIRED           7
EARLY_ASSIGNED    1
blank contract among checked: 0
```
Total 8 > 0, so head 300 is kept (no lengthening, no deviation). ASSIGNED is 0 on this head; ASSIGNED is pinned by T3a[assigned].

S2 diff checks (full clone: `git rev-parse --is-shallow-repository` prints `false`, RI-014):
```
$ git diff --stat main -- ccbot/rules.py ccbot/backtest.py ccbot/bot.py config reports scripts; echo "exit $?"
exit 0
$ git diff --stat origin/main -- ccbot/rules.py ccbot/backtest.py ccbot/bot.py config reports scripts; echo "exit $?"
exit 0
$ git diff --stat origin/main
 ccbot/broker/sim.py               |  23 +++++++-
 logs/implementation/2026-12-19.md |   3 +
 logs/research/2026-12-19.md       |   5 ++
 tests/test_backtest.py            |   7 +++
 tests/test_broker.py              | 113 +++++++++++++++++++++++++++++++++++-
 work/150/01-research.md           |  51 ++++++++++++++++
 work/150/02-improvements.md       |  27 +++++++++
 work/150/03-handoff.md            | 116 +++++++++++++++++++++++++++++++++++++
 work/150/04-build-plan.md         | 118 ++++++++++++++++++++++++++++++++++++++
 9 files changed, 461 insertions(+), 2 deletions(-)
```
Besides the 3 planned files and work/150/, the diff lists only the two daily log files, and their added lines are this item's own R1, R2, R3 and I1 log lines (`git diff origin/main -- logs/ | grep '^+'`: `23:18 | R1 | 150 ...`, `23:19 | R2 | 150 ...`, `23:24 | R3 | 150 ...`, `23:27 | I1 | 150 ...` plus the two file headers). Local `main` is at 048f5d3, behind origin/main 7f57b15; `git diff --stat main` also lists the 7f57b15 daily-audit logs files (logs/audit, logs/efficiency, logs/recurring-issues.md), which came from the merge of origin/main, not from this item.

## Notes (04 S3, S4)
- S3: the 2026-12-18 F and VALE EXPIRED rows already in the paper run's `state/paper_trades.csv` stay blank: pre-150 settlement rows: contract not recorded. No backfill; the person decides. C10 (settlement rows counted as weekly "Fills") is left for a separate item for the orchestrator/A1 to open.
- S4: no run_daily failure unrelated to settlement was seen: T3a, T3b, T3d and the 300-day S1 run all ran run_daily with no other exception.

## Deviations from plan
- None in code. `_absent` is written as a module function (04 says "where `_absent(v)` is ..."), the minimal form of the plan's definition.
