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

Full suite (04 Expected result; run from the repo root on the build files, before the build commit e9395c3, which holds the same code and tests; tail of the output, the summary line as printed):
```
$ python3 -m pytest -q
...
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
FAILED tests/test_pipeline_check.py::test_added_flag_ext_diff[external] - Ass...
FAILED tests/test_pipeline_check.py::test_added_flag_ext_diff[attr] - Asserti...
FAILED tests/test_pipeline_check.py::test_added_flag_textconv - AssertionErro...
FAILED tests/test_pipeline_check.py::test_added_flag_U0_context_config - Asse...
5 failed, 1926 passed, 1 skipped in 562.15s (0:09:22)
```
Suite: 5 failed, 1926 passed, 1 skipped in 562.15s (0:09:22)

The 5 failures are not from this build (no file of theirs or of scripts/ changed, S2): `test_repo_pipeline_has_no_skipped_items` fails on the `I3 FAIL: 122` and `LOOP LIMIT: 122 ...` lines (item 071/143, identical at the parent commit, see "check_pipeline at the parent commit" below); the other 4 (`test_added_flag_U0_context_config`, `test_added_flag_ext_diff[attr]`, `test_added_flag_ext_diff[external]`, `test_added_flag_textconv`) are the environment baseline failures caused by the read-guard git wrapper first on PATH (`type -a git`: /root/.claude/rm-guard/.../git, then /usr/bin/git), also failing at S0 (orchestrator's environment note).

Compound checks (04 Guardrail tests: `ccbot/broker/sim.py::_settle_row`). `_absent` is a separate top-level function that 04 expects the keys to cover, so its keys are listed and covered too:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-266_3v62 python3 scripts/conjuncts.py ccbot/broker/sim.py _settle_row
_settle_row/cmp@+4.1:not-in e["action"] in SHARE_SETTLEMENTS
_settle_row/test@+6.1:negate _absent(e.get(k))
_settle_row/test@+7.1:negate missing
NOT LISTED other-call 5
NOT LISTED subscript 6
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 3
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-266_3v62 python3 scripts/conjuncts.py ccbot/broker/sim.py _absent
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
exit 0
```

NOT LISTED kinds with n > 0:
- `_settle_row` other-call 5 (`_absent(...)`, `e.get(k)`, `', '.join(missing)`, `DataError(...)`, `occ_symbol(...)`): `_absent` by rows a1-a7 and M4; `e.get(k)` by hand row h-get; `', '.join(missing)` by hand row h-join; the `DataError` raise by M2; `occ_symbol` by M1 and M5 (no contract built). All KILLED.
- `_settle_row` subscript 6 (`e["action"]` x2, `e["expiry"]`, `e["kind"]`, `e["strike"]`, `row["contract"]`): `row["contract"]` by hand row h-sub, KILLED. The other 5: none: they read keys every settle_day event has; a changed key name raises KeyError, and the argument order of `occ_symbol` is pinned by T3a's exact `X261120C00026000` equality.
- `_absent` other-call 2 (`isinstance`, `math.isnan`): rows a6 and a7 (each dropped), KILLED.

Mutants (04 Guardrail tests, Mutant ids M1-M7, plus one row per printed conjuncts key and hand rows for the NOT LISTED kinds). Run at the build commit e9395c3 (code + this 05's build part, items 053/124) with `scripts/mutants.py` from the checkout (unchanged since e9395c3: each run's CLEAN line says `0 lines`). Rows files /tmp/scratch150/i2-150-r1-4ghk5h8b/gen/rows/chunk-NN.json, written by `python3 -B /tmp/scratch150/i2-150-r1-4ghk5h8b/gen/gen_rows.py /home/claude/cover-calls e9395c39a18d0c15c12206572dd41894b565ef30 /tmp/scratch150/i2-150-r1-4ghk5h8b/gen/rows`, which exits 1 unless each anchor occurs exactly once in its file at e9395c3, differs from its replacement and the mutated file compiles with the builtin `compile()` (it printed `rows 20 chunks 5`, exit 0). Rows ran as 5 runner runs of 4 rows, one per command, each under `ulimit -v 3000000`, each with its own BASE, `Mutant base:` / `Mutant rows:` pair and table. Selection: `--paths tests/test_broker.py tests/test_backtest.py` (37 ids). Tables made from the runner output by /tmp/scratch150/i2-150-r1-4ghk5h8b/gen/mktable.py, which checks that each row's 04 killer(s) are all in its failed set (it printed `CHECK killer in failed set: 20 yes, 0 no`). Result: 20 KILLED, 0 SURVIVED, 0 ERROR, 0 equivalent.

Bytecode guard for the runner commands (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-266_3v62 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-266_3v62
```
Each run: `(ulimit -v 3000000; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-266_3v62 python3 scripts/mutants.py --ref e9395c39a18d0c15c12206572dd41894b565ef30 --rows /tmp/scratch150/i2-150-r1-4ghk5h8b/gen/rows/chunk-NN.json --paths tests/test_broker.py tests/test_backtest.py --scratch /tmp/scratch150/i2-150-r1-4ghk5h8b/runNN)`, exit 0 for all 5 (chunk 04's final run used --scratch .../run04b, see Deviations).

```
SCRATCH created /tmp/scratch150/i2-150-r1-4ghk5h8b/run01
REF e9395c39a18d0c15c12206572dd41894b565ef30 = e9395c39a18d0c15c12206572dd41894b565ef30
FILE ccbot/broker/sim.py sha256 55b9ca2a435f1985cc0c1a299a91826df08195cc110bec0a8db97cf8787e769c == e9395c39a18d:ccbot/broker/sim.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e9395c39a18d:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e9395c39a18d:tests/conftest.py
FILE tests/test_backtest.py sha256 1dcce4d63ff4490ffab7319e3b7f71eb9f12f289813eabb6b30e175d80534214 == e9395c39a18d:tests/test_backtest.py
FILE tests/test_broker.py sha256 67f898ff6c9f98801a0a552c42161123fb3bec8bb2765fe1853cf32af1c94d16 == e9395c39a18d:tests/test_broker.py
CLEAN 0 lines
SELECT tests/test_broker.py tests/test_backtest.py
ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run01/tmpew_y8e2i/pyc-base-kj15fjnf
BASE exit 0 | 37 ids | e9395c39a18d | 37 passed, 0 skipped
k1 KILLED | 11 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run01/tmpew_y8e2i/pyc-0-o68i9jq7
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
k2 KILLED | 10 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run01/tmpew_y8e2i/pyc-1-jyihvcnk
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
k3 KILLED | 10 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run01/tmpew_y8e2i/pyc-2-gq8cgvu1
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
a1 KILLED | 5 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run01/tmpew_y8e2i/pyc-3-96il8s7n
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
ROWS 4
```

Mutant base: 37 ids at e9395c39a18d
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _settle_row/cmp@+4.1:not-in | k1 | `in SHARE_SETTLEMENTS` -> `not in` | KILLED | 11 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_dividend_event_has_no_contract, test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_dividend_event_has_no_contract, test_settlement_row_names_sold_contract[expired] |
| _settle_row/test@+6.1:negate | k2 | `if _absent(e.get(k))` -> `if not _absent(...)` | KILLED | 10 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |
| _settle_row/test@+7.1:negate | k3 | `if missing:` -> `if not missing:` | KILLED | 10 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |
| _absent/or@+1.1:swap | a1 | `v is None or (...)` -> `v is None and (...)` | KILLED | 5 ids: test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan] | yes: test_settlement_event_without_fields_raises[kind] |

```
SCRATCH created /tmp/scratch150/i2-150-r1-4ghk5h8b/run02
REF e9395c39a18d0c15c12206572dd41894b565ef30 = e9395c39a18d0c15c12206572dd41894b565ef30
FILE ccbot/broker/sim.py sha256 55b9ca2a435f1985cc0c1a299a91826df08195cc110bec0a8db97cf8787e769c == e9395c39a18d:ccbot/broker/sim.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e9395c39a18d:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e9395c39a18d:tests/conftest.py
FILE tests/test_backtest.py sha256 1dcce4d63ff4490ffab7319e3b7f71eb9f12f289813eabb6b30e175d80534214 == e9395c39a18d:tests/test_backtest.py
FILE tests/test_broker.py sha256 67f898ff6c9f98801a0a552c42161123fb3bec8bb2765fe1853cf32af1c94d16 == e9395c39a18d:tests/test_broker.py
CLEAN 0 lines
SELECT tests/test_broker.py tests/test_backtest.py
ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run02/tmpdn4pkeax/pyc-base-l5fm1yrr
BASE exit 0 | 37 ids | e9395c39a18d | 37 passed, 0 skipped
a2 KILLED | 4 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run02/tmpdn4pkeax/pyc-0-4t7mz0t0
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
a3 KILLED | 9 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run02/tmpdn4pkeax/pyc-1-71v837gm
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
a4 KILLED | 1 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run02/tmpdn4pkeax/pyc-2-y4inr6r7
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
a5 KILLED | 9 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run02/tmpdn4pkeax/pyc-3-xq_p2yl9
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
ROWS 4
```

Mutant base: 37 ids at e9395c39a18d
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _absent/opnd@+1.1:drop | a2 | drop `v is None` | KILLED | 4 ids: test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike] | yes: test_settlement_event_without_fields_raises[kind] |
| _absent/cmp@+1.1:is-not | a3 | `v is None` -> `v is not None` | KILLED | 9 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |
| _absent/opnd@+1.2:drop | a4 | drop `isinstance(v, float) and math.isnan(v)` | KILLED | test_settlement_event_without_fields_raises[strike_nan] | yes: test_settlement_event_without_fields_raises[strike_nan] |
| _absent/and@+1.1:swap | a5 | `isinstance(v, float) and math.isnan(v)` -> `or` | KILLED | 9 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |

```
SCRATCH created /tmp/scratch150/i2-150-r1-4ghk5h8b/run03
REF e9395c39a18d0c15c12206572dd41894b565ef30 = e9395c39a18d0c15c12206572dd41894b565ef30
FILE ccbot/broker/sim.py sha256 55b9ca2a435f1985cc0c1a299a91826df08195cc110bec0a8db97cf8787e769c == e9395c39a18d:ccbot/broker/sim.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e9395c39a18d:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e9395c39a18d:tests/conftest.py
FILE tests/test_backtest.py sha256 1dcce4d63ff4490ffab7319e3b7f71eb9f12f289813eabb6b30e175d80534214 == e9395c39a18d:tests/test_backtest.py
FILE tests/test_broker.py sha256 67f898ff6c9f98801a0a552c42161123fb3bec8bb2765fe1853cf32af1c94d16 == e9395c39a18d:tests/test_broker.py
CLEAN 0 lines
SELECT tests/test_broker.py tests/test_backtest.py
ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run03/tmpvhow10sj/pyc-base-0mha8bq2
BASE exit 0 | 37 ids | e9395c39a18d | 37 passed, 0 skipped
a6 KILLED | 9 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run03/tmpvhow10sj/pyc-0-y1a7ng6o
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
a7 KILLED | 5 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run03/tmpvhow10sj/pyc-1-sba8yu1e
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_check_na_event_names_contract
    FAILED tests.test_broker::test_settlement_row_early_assigned
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[assigned]
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[expired]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
M1 KILLED | 10 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run03/tmpvhow10sj/pyc-2-u8q7g82q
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
M2 KILLED | 5 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run03/tmpvhow10sj/pyc-3-pa6bfsfl
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
ROWS 4
```

Mutant base: 37 ids at e9395c39a18d
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _absent/opnd@+1.3:drop | a6 | drop `isinstance(v, float)` | KILLED | 9 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |
| _absent/opnd@+1.4:drop | a7 | drop `math.isnan(v)` | KILLED | 5 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |
| M1 | M1 | L189 reverted to `{**e, "ticker": ticker}` | KILLED | 10 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired], test_settlement_row_early_assigned, test_check_na_event_names_contract, test_bot_on_simbroker_matches_backtest_v0 |
| M2 | M2 | raise replaced by `return row` (skip silently) | KILLED | 5 ids: test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan] | yes: test_settlement_event_without_fields_raises[all] |

```
SCRATCH created /tmp/scratch150/i2-150-r1-4ghk5h8b/run04b
REF e9395c39a18d0c15c12206572dd41894b565ef30 = e9395c39a18d0c15c12206572dd41894b565ef30
FILE ccbot/broker/sim.py sha256 55b9ca2a435f1985cc0c1a299a91826df08195cc110bec0a8db97cf8787e769c == e9395c39a18d:ccbot/broker/sim.py
FILE ccbot/rules.py sha256 c7ad134ad5d8b1ca3ad490f92feca517e490ae220b184d6a4e43a6effe51b3d9 == e9395c39a18d:ccbot/rules.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e9395c39a18d:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e9395c39a18d:tests/conftest.py
FILE tests/test_backtest.py sha256 1dcce4d63ff4490ffab7319e3b7f71eb9f12f289813eabb6b30e175d80534214 == e9395c39a18d:tests/test_backtest.py
FILE tests/test_broker.py sha256 67f898ff6c9f98801a0a552c42161123fb3bec8bb2765fe1853cf32af1c94d16 == e9395c39a18d:tests/test_broker.py
CLEAN 0 lines
SELECT tests/test_broker.py tests/test_backtest.py
ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run04b/tmpi_nbsvcu/pyc-base-9b9s5psi
BASE exit 0 | 37 ids | e9395c39a18d | 37 passed, 0 skipped
M3 KILLED | 1 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run04b/tmpi_nbsvcu/pyc-0-zfoom6fg
    FAILED tests.test_backtest::test_backtest_trades_have_no_contract_column
RESTORED ccbot/rules.py sha256 c7ad134ad5d8
M4 KILLED | 1 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run04b/tmpi_nbsvcu/pyc-1-kjab2cgh
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
M5 KILLED | 7 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run04b/tmpi_nbsvcu/pyc-2-7jk2jszw
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[kind]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike]
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[strike_nan]
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[expired]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
M6 KILLED | 1 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run04b/tmpi_nbsvcu/pyc-3-ojr9hv2y
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[expiry]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
ROWS 4
```

Mutant base: 37 ids at e9395c39a18d
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| M3 | M3 | `"contract": "x"` added to the EXPIRED dict in rules.settle_day | KILLED | test_backtest_trades_have_no_contract_column | yes: test_backtest_trades_have_no_contract_column |
| M4 | M4 | `math.isnan` part of `_absent` removed (`_absent` returns `v is None`) | KILLED | test_settlement_event_without_fields_raises[strike_nan] | yes: test_settlement_event_without_fields_raises[strike_nan] |
| M5 | M5 | `"EXPIRED"` added to SHARE_SETTLEMENTS | KILLED | 7 ids: test_bot_on_simbroker_matches_backtest_v0, test_settlement_event_without_fields_raises[all], test_settlement_event_without_fields_raises[expiry], test_settlement_event_without_fields_raises[kind], test_settlement_event_without_fields_raises[strike], test_settlement_event_without_fields_raises[strike_nan], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired], test_settlement_event_without_fields_raises[all], test_bot_on_simbroker_matches_backtest_v0 |
| M6 | M6 | `"expiry"` dropped from the missing-field tuple | KILLED | test_settlement_event_without_fields_raises[expiry] | yes: test_settlement_event_without_fields_raises[expiry] |

```
SCRATCH created /tmp/scratch150/i2-150-r1-4ghk5h8b/run05
REF e9395c39a18d0c15c12206572dd41894b565ef30 = e9395c39a18d0c15c12206572dd41894b565ef30
FILE ccbot/broker/sim.py sha256 55b9ca2a435f1985cc0c1a299a91826df08195cc110bec0a8db97cf8787e769c == e9395c39a18d:ccbot/broker/sim.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e9395c39a18d:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e9395c39a18d:tests/conftest.py
FILE tests/test_backtest.py sha256 1dcce4d63ff4490ffab7319e3b7f71eb9f12f289813eabb6b30e175d80534214 == e9395c39a18d:tests/test_backtest.py
FILE tests/test_broker.py sha256 67f898ff6c9f98801a0a552c42161123fb3bec8bb2765fe1853cf32af1c94d16 == e9395c39a18d:tests/test_broker.py
CLEAN 0 lines
SELECT tests/test_broker.py tests/test_backtest.py
ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run05/tmpc3l9vm1p/pyc-base-eq4xta9y
BASE exit 0 | 37 ids | e9395c39a18d | 37 passed, 0 skipped
M7 KILLED | 2 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run05/tmpc3l9vm1p/pyc-0-ht4_i2p2
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_dividend_event_has_no_contract
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
h-get KILLED | 1 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run05/tmpc3l9vm1p/pyc-1-37qfq9zf
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
h-join KILLED | 1 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run05/tmpc3l9vm1p/pyc-2-gb_5h2ek
    FAILED tests.test_broker::test_settlement_event_without_fields_raises[all]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
h-sub KILLED | 5 failed of 37 ids | ENV True /tmp/scratch150/i2-150-r1-4ghk5h8b/run05/tmpc3l9vm1p/pyc-3-iitxofvn
    FAILED tests.test_broker::test_bot_on_simbroker_matches_backtest_v0
    FAILED tests.test_broker::test_check_na_event_names_contract
    FAILED tests.test_broker::test_settlement_row_early_assigned
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[assigned]
    FAILED tests.test_broker::test_settlement_row_names_sold_contract[expired]
RESTORED ccbot/broker/sim.py sha256 55b9ca2a435f
ROWS 4
```

Mutant base: 37 ids at e9395c39a18d
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| M7 | M7 | `"DIVIDEND"` removed from SHARE_SETTLEMENTS | KILLED | test_bot_on_simbroker_matches_backtest_v0, test_dividend_event_has_no_contract | yes: test_dividend_event_has_no_contract |
| h-get | h-get | other-call `e.get(k)` -> `e[k]` | KILLED | test_settlement_event_without_fields_raises[all] | yes: test_settlement_event_without_fields_raises[all] |
| h-join | h-join | other-call `', '.join(missing)` -> `missing[-1]` | KILLED | test_settlement_event_without_fields_raises[all] | yes: test_settlement_event_without_fields_raises[all] |
| h-sub | h-sub | subscript `row["contract"]` -> `row["contract_"]` | KILLED | 5 ids: test_bot_on_simbroker_matches_backtest_v0, test_check_na_event_names_contract, test_settlement_row_early_assigned, test_settlement_row_names_sold_contract[assigned], test_settlement_row_names_sold_contract[expired] | yes: test_settlement_row_names_sold_contract[expired] |


Compound checks coverage, run after the tables above were written (item 125):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-266_3v62 python3 scripts/conjuncts.py ccbot/broker/sim.py _settle_row --check work/150/05-build-report.md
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-266_3v62 python3 scripts/conjuncts.py ccbot/broker/sim.py _absent --check work/150/05-build-report.md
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

Files changed this round, counted by command (items 012, 123, 128). In this checkout, after the build commit e9395c3 (the build files are committed, so they no longer show):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```
The same commands on the round's uncommitted state, rebuilt in the scratch worktree of the parent 66361c1 (/tmp/scratch150/i2-150-r1-4ghk5h8b/wt-parent, clean before: `git status --porcelain | wc -l` printed 0) after `git checkout e9395c3 -- ccbot/broker/sim.py tests/test_broker.py tests/test_backtest.py` there:
```
$ cd /tmp/scratch150/i2-150-r1-4ghk5h8b/wt-parent && git rev-parse --short HEAD
66361c1
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
M  ccbot/broker/sim.py
M  tests/test_backtest.py
M  tests/test_broker.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
3
```
All 3 paths are from this round (the 3 files 04 planned). Log field: `3 files changed`.

check_pipeline at the parent commit (item 143): build commit e9395c3, first parent `e9395c3^` = 66361c115d362a34186a61b2b08103b47b92097f, run in the detached worktree /tmp/scratch150/i2-150-r1-4ghk5h8b/wt-parent (before the checkout above; full clone):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-266_3v62 python3 scripts/check_pipeline.py; echo "exit $?"
001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
002: complete (FULL)
003: complete (FULL)
004: LEGACY (07 is combined in work/003/07-audit-task.md)
005: LEGACY (07 is combined in work/003/07-audit-task.md)
006: LEGACY (07 is combined in work/003/07-audit-task.md)
007: LEGACY (07 is combined in work/003/07-audit-task.md)
008: LEGACY (07 is combined in work/003/07-audit-task.md)
009: complete (FULL)
010: complete (FULL)
011: complete (FULL)
012: complete (FULL)
013: complete (FULL)
014: complete (FULL)
015: complete (FULL)
016: complete (FULL)
017: complete (FULL)
018: complete (FULL)
019: complete (FULL)
020: complete (FULL)
021: complete (FULL)
022: complete (FULL)
023: complete (RESEARCH ONLY; Waived: 02 (A1, 2026-10-31, item 026: the screen was already delivered; R3's fact check was run afterwards in 026; the person can ask for the R2 language search))
024: complete (FULL; Waived: 01 02 03 04 (person, 2026-10-31: approved by merging PR #6, which asked for this waiver by name. Written by A1 in item 026: built and merged before the step check existed; the rule is the person's own decision in 001; I3 ran afterwards in 026. Who-field updated in item 031.))
025: complete (FULL)
026: complete (FULL)
027: complete (FULL)
028: complete (FULL)
029: complete (FULL)
030: complete (FULL)
031: complete (FULL)
032: complete (FULL)
033: complete (FULL)
034: complete (FULL)
035: complete (FULL)
036: complete (FULL)
037: complete (FULL)
038: complete (FULL)
039: complete (FULL)
040: complete (FAST)
041: complete (FULL)
042: complete (FULL)
043: complete (FULL)
044: complete (FULL)
045: complete (FULL)
046: complete (FULL)
047: complete (FULL)
048: complete (FULL)
049: complete (FULL)
050: complete (FULL)
051: complete (FULL)
052: complete (FULL)
053: complete (FULL)
054: complete (FULL)
055: complete (FULL)
056: complete (FULL)
057: complete (RESEARCH ONLY)
058: complete (FULL)
059: complete (FULL)
060: complete (FULL)
061: complete (FULL)
062: complete (FULL)
063: complete (FULL)
064: complete (FULL)
065: complete (FULL)
066: complete (FULL)
067: complete (FULL)
068: complete (FULL)
069: complete (FULL)
070: complete (FULL)
071: complete (FULL)
072: complete (FULL)
073: complete (FULL)
074: complete (FULL)
075: complete (FULL)
076: complete (FULL)
077: complete (FULL)
078: complete (FULL)
079: complete (FULL)
080: complete (FULL)
081: complete (FULL)
082: complete (FULL)
083: complete (FULL)
084: complete (FULL)
085: complete (FULL)
086: complete (FULL)
087: complete (FULL)
088: complete (FULL)
089: complete (FULL)
090: complete (FULL)
091: complete (FULL)
092: complete (FULL)
093: complete (FULL)
094: complete (FULL)
095: complete (FULL)
096: complete (FULL)
097: complete (FULL)
098: complete (FULL)
099: complete (FULL)
100: complete (FULL)
101: complete (FULL)
102: complete (FULL)
103: complete (FULL)
104: complete (FULL)
105: complete (FULL)
106: complete (FULL)
107: complete (FULL)
108: complete (FULL)
109: complete (FULL)
110: complete (FULL)
111: complete (FULL)
112: complete (FULL)
113: complete (FULL)
114: complete (FULL)
115: complete (FULL)
116: complete (FULL)
117: complete (FULL)
118: complete (FULL)
119: complete (FULL)
120: complete (FULL)
121: complete (FULL)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
123: complete (FULL)
124: complete (FULL)
125: complete (FULL)
126: complete (FULL)
127: complete (FULL)
128: complete (FULL)
129: complete (FULL)
130: complete (FULL)
131: complete (FULL)
132: complete (FULL)
133: complete (FULL)
134: complete (FULL)
135: complete (FULL)
136: complete (FULL)
137: complete (FULL)
138: complete (FULL)
139: complete (FULL)
140: complete (FULL)
141: complete (FULL)
142: complete (FULL)
143: complete (FULL)
144: complete (FULL)
145: complete (FULL)
146: complete (FULL)
148: complete (FULL)
150: in progress (FULL: next 05)
STUCK: none
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-19 (0 days)
  origin/claude/wheel-realtest-147: items 147, 149; merges cleanly; last commit 2026-12-11 (8 days)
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
exit 1
```
At the parent the failing lines are `I3 FAIL: 122` and `LOOP LIMIT: 122 (round 4: I2, I3; ...)`, both naming item 122 (sent back, item 071); `INCOMPLETE: none`. The check_pipeline run on this branch after the 05 and the I2 log line is pasted under "check_pipeline after this step" below.

check_pipeline after this step (this checkout, after the 05 text above and the I2 log line, before the step commit):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch150/i2-150-r1-4ghk5h8b/pyc-266_3v62 python3 scripts/check_pipeline.py; echo "exit $?"
001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
002: complete (FULL)
003: complete (FULL)
004: LEGACY (07 is combined in work/003/07-audit-task.md)
005: LEGACY (07 is combined in work/003/07-audit-task.md)
006: LEGACY (07 is combined in work/003/07-audit-task.md)
007: LEGACY (07 is combined in work/003/07-audit-task.md)
008: LEGACY (07 is combined in work/003/07-audit-task.md)
009: complete (FULL)
010: complete (FULL)
011: complete (FULL)
012: complete (FULL)
013: complete (FULL)
014: complete (FULL)
015: complete (FULL)
016: complete (FULL)
017: complete (FULL)
018: complete (FULL)
019: complete (FULL)
020: complete (FULL)
021: complete (FULL)
022: complete (FULL)
023: complete (RESEARCH ONLY; Waived: 02 (A1, 2026-10-31, item 026: the screen was already delivered; R3's fact check was run afterwards in 026; the person can ask for the R2 language search))
024: complete (FULL; Waived: 01 02 03 04 (person, 2026-10-31: approved by merging PR #6, which asked for this waiver by name. Written by A1 in item 026: built and merged before the step check existed; the rule is the person's own decision in 001; I3 ran afterwards in 026. Who-field updated in item 031.))
025: complete (FULL)
026: complete (FULL)
027: complete (FULL)
028: complete (FULL)
029: complete (FULL)
030: complete (FULL)
031: complete (FULL)
032: complete (FULL)
033: complete (FULL)
034: complete (FULL)
035: complete (FULL)
036: complete (FULL)
037: complete (FULL)
038: complete (FULL)
039: complete (FULL)
040: complete (FAST)
041: complete (FULL)
042: complete (FULL)
043: complete (FULL)
044: complete (FULL)
045: complete (FULL)
046: complete (FULL)
047: complete (FULL)
048: complete (FULL)
049: complete (FULL)
050: complete (FULL)
051: complete (FULL)
052: complete (FULL)
053: complete (FULL)
054: complete (FULL)
055: complete (FULL)
056: complete (FULL)
057: complete (RESEARCH ONLY)
058: complete (FULL)
059: complete (FULL)
060: complete (FULL)
061: complete (FULL)
062: complete (FULL)
063: complete (FULL)
064: complete (FULL)
065: complete (FULL)
066: complete (FULL)
067: complete (FULL)
068: complete (FULL)
069: complete (FULL)
070: complete (FULL)
071: complete (FULL)
072: complete (FULL)
073: complete (FULL)
074: complete (FULL)
075: complete (FULL)
076: complete (FULL)
077: complete (FULL)
078: complete (FULL)
079: complete (FULL)
080: complete (FULL)
081: complete (FULL)
082: complete (FULL)
083: complete (FULL)
084: complete (FULL)
085: complete (FULL)
086: complete (FULL)
087: complete (FULL)
088: complete (FULL)
089: complete (FULL)
090: complete (FULL)
091: complete (FULL)
092: complete (FULL)
093: complete (FULL)
094: complete (FULL)
095: complete (FULL)
096: complete (FULL)
097: complete (FULL)
098: complete (FULL)
099: complete (FULL)
100: complete (FULL)
101: complete (FULL)
102: complete (FULL)
103: complete (FULL)
104: complete (FULL)
105: complete (FULL)
106: complete (FULL)
107: complete (FULL)
108: complete (FULL)
109: complete (FULL)
110: complete (FULL)
111: complete (FULL)
112: complete (FULL)
113: complete (FULL)
114: complete (FULL)
115: complete (FULL)
116: complete (FULL)
117: complete (FULL)
118: complete (FULL)
119: complete (FULL)
120: complete (FULL)
121: complete (FULL)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
123: complete (FULL)
124: complete (FULL)
125: complete (FULL)
126: complete (FULL)
127: complete (FULL)
128: complete (FULL)
129: complete (FULL)
130: complete (FULL)
131: complete (FULL)
132: complete (FULL)
133: complete (FULL)
134: complete (FULL)
135: complete (FULL)
136: complete (FULL)
137: complete (FULL)
138: complete (FULL)
139: complete (FULL)
140: complete (FULL)
141: complete (FULL)
142: complete (FULL)
143: complete (FULL)
144: complete (FULL)
145: complete (FULL)
146: complete (FULL)
148: complete (FULL)
150: in progress (FULL: next 06)
STUCK: none
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-19 (0 days)
  origin/claude/wheel-realtest-147: items 147, 149; merges cleanly; last commit 2026-12-11 (8 days)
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
exit 1
```
`diff` of this output against the parent-commit output above prints one changed line only: `150: in progress (FULL: next 05)` -> `150: in progress (FULL: next 06)`. The failing lines (`I3 FAIL: 122`, `LOOP LIMIT: 122 (round 4: I2, I3; ...)`) are identical, character for character, to the parent commit's, so they are covered by item 143 and are not a defect of this build; no failing line names 150 (`INCOMPLETE: none`).

## Notes (04 S3, S4)
- S3: the 2026-12-18 F and VALE EXPIRED rows already in the paper run's `state/paper_trades.csv` stay blank: pre-150 settlement rows: contract not recorded. No backfill; the person decides. C10 (settlement rows counted as weekly "Fills") is left for a separate item for the orchestrator/A1 to open.
- S4: no run_daily failure unrelated to settlement was seen: T3a, T3b, T3d and the 300-day S1 run all ran run_daily with no other exception.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat origin/main -- ccbot/ config/ data/`: ccbot/broker/sim.py only; ccbot/realtest.py and the modules/files it reads (TRIGGER, TRIGGER_DIRS) are not changed)

## Recurring issues checked (item 013)
Open or ESCALATED entries checked against this build: RI-001, RI-014, RI-017, RI-019; GUARDED ones the plan touches: RI-002, RI-004/005, RI-006, RI-008, RI-015, RI-016.
RI-001: ESCALATED, unchanged; held here: the 3f settlement count is measured (S1: 8 on head 300; 7 EXPIRED, 0 ASSIGNED, 1 EARLY_ASSIGNED; 17 rows checked by 3f(ii)), each fixture asserts == 1, SHARE_SETTLEMENTS is a closed list (unknown actions need the 3 fields or raise).
RI-002: GUARDED, held: missing or NaN kind/strike/expiry raises SETTLEMENT_CONTRACT_UNKNOWN (T3d, 5 cases; a1-a7, M2, M4, M6 KILLED); no value defaulted; grep: no new hit.
RI-004/005: GUARDED, held: T3a/T3b/T3e pass on 03's hand-derived dates (2026-11-20 Friday, EARLY_ASSIGNED 2026-11-12).
RI-006: GUARDED, held: mutant counts copied from the runner's ROWS/BASE lines; file count from the git status command; S1 counts from the script output.
RI-008: GUARDED, held: the 3 changed files compile on python3.11 with the builtin compile().
RI-014: OPEN, unchanged: full clone (`git rev-parse --is-shallow-repository` false) for the S2 diff and the check_pipeline runs.
RI-015: GUARDED, held: every mutant and probe command carries PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX (`True <pyc dir>` line pasted); each runner row's ENV line prints True.
RI-016: GUARDED, held: scripts/mutants.py at e9395c3, FILE sha256 lines equal, BASE exit 0 with 37 ids in each of the 5 runs.
RI-017: OPEN, unchanged: this 05 has no `<!--`.
RI-019: OPEN; guardrail built (150): settlement rows on SimBroker carry `contract` = the sold OCC symbol, missing fields stop with SETTLEMENT_CONTRACT_UNKNOWN, T3f(ii) checks every option row of the paper log; GUARDED when 150 is merged to main.

## Deviations from plan
- None in code. `_absent` is written as a module function (04 says "where `_absent(v)` is ..."), the minimal form of the plan's definition.
- Mutant chunk 04 ran twice. In the first run (/tmp/scratch150/i2-150-r1-4ghk5h8b/out-04-first.txt, --scratch /tmp/scratch150/i2-150-r1-4ghk5h8b/run04, BASE exit 0, 37 ids, e9395c39a18d) my M4 row dropped only ` and math.isnan(v)`, leaving `v is None or (isinstance(v, float))`: that treats every float as absent, so it is the a7 mutation, not 04's M4 ("math.isnan part removed -> T3d[strike_nan], ValueError not DataError"). It was KILLED by 5 ids but not by T3d[strike_nan] (my table check printed `19 yes, 1 no`). I rewrote the M4 row as `_absent` returning `v is None` (no NaN test), regenerated the rows at e9395c3 and re-ran chunk 04 (--scratch /tmp/scratch150/i2-150-r1-4ghk5h8b/run04b); the tables above are from that run only (M3, M5, M6 identical outcomes in both runs). M4 is now the same mutation as a4, kept as its own row because 04 names it.
- The 04 plan id list (M1-M7) was extended with one row per printed conjuncts key (k1-k3, a1-a7) and 3 hand rows for NOT LISTED kinds (h-get, h-join, h-sub), as 04's Compound checks paragraph asks ("I2 maps the printed keys onto them or adds rows").
