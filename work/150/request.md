# Work item 150
Type: BUG
Scope: FULL
Opened by: A1
Date: 2026-12-19
## What we want
Every settlement row the paper bot writes to state/paper_trades.csv (EXPIRED, ASSIGNED, EARLY_ASSIGNED, EARLY_ASSIGN_CHECK_NA) names the option it settles in the `contract` column (OCC symbol, same format as SELL/BUY_TO_CLOSE rows), so the trade log can be audited and the recaps can say which call expired or was assigned.
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
- Recap branch origin/claude/project-thread-f64g3k @8f78403, journal/recaps/2026-12-18.md: "Expiry: F 13C x1 and VALE 13C x2 booked EXPIRED ... Note: the contract field is blank on the EXPIRED rows (minor logging gap)." journal/trade-lessons.md 2026-12-18: "The expired calls are logged with a blank contract field ... UNCONFIRMED."
- Confirmed in code on main f7d384e: ccbot/rules.py `settle_day` (L207) and `_assign` (L183) return events with kind/strike/expiry/qty but no `contract` key; ccbot/broker/sim.py L188 passes them on with only `ticker` added; ccbot/bot.py L209 writes `contract=e.get("contract")`, so the column is empty and kind/strike/expiry are dropped (TRADE_COLUMNS has no strike/expiry columns).
- First real expiry in the paper run (2026-12-18) is the first time it showed; no assignment row yet, but `_assign` has the same gap.
## Root cause and prevention guardrail (BUG only)
Root cause: settlement events come from the shared rules helper (also used by the backtest, which keys by kind/strike/expiry), while the paper trade row reads only `contract`, a field set by broker-side events (CANCELLED, BUY_TO_CLOSE). No test checks that every action row in paper_trades.csv has a contract when it concerns an option.
Guardrail (for R1/I1 to weigh): build the OCC symbol (ccbot/broker/base.occ_symbol) for settlement events at the point they enter the paper ledger (sim.advance or bot._row), not in the backtest path; a test that runs a paper day across an expiry (OTM: EXPIRED; ITM: ASSIGNED) and asserts the row's contract equals the sold contract's symbol; plus a test that any paper_trades row whose action is an option action has a non-empty contract.
## Recurring issue link (RI-#, if any)
None (first occurrence; new kind: paper log field not filled for settlement events).
## Done looks like
Paper run across an expiry writes `contract` = the sold call's OCC symbol on EXPIRED and ASSIGNED rows; tests pin both; backtest numbers unchanged (reports/ unchanged); no config/ change; paper only.
