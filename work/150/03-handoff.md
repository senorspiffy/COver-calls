# 03 Research hand-off - 150
Status: READY

Scope: FULL, Type: BUG. R3 has no shell (item 072): every code claim was checked by reading the files on this checkout (branch daily-fixes/2026-12-19); every web source was opened 2026-12-19. No fixture count below was run; each is hand-derived (Self-check) and the test that uses it asserts the exact count, so a 0 fails the test instead of passing it.

Recurring issues checked (item 013), open or ESCALATED: RI-001 (ESCALATED), RI-014 (OPEN), RI-017 (OPEN). GUARDED ones that touch this map: RI-002, RI-003, RI-004/005, RI-006.
- RI-001: this item adds no filter or window rule (universe, price, liquidity, DTE, delta, weekday). The only selector is the action set in step 1/3f. It is written as a closed list of share-side actions, so every other action must carry a contract (fail closed; no candidate count is needed). Each fixture's expected row count is derived in the Self-check, and the tests assert it exactly (== 1, or >= 1 for 3f).
- RI-002: a settlement event without kind/strike/expiry raises `DataError("SETTLEMENT_CONTRACT_UNKNOWN: ...")`. It is never left blank and never rebuilt from the chain or the event date (step 1, test 3d).
- RI-003: does not apply. The symbol reuses the expiry stored at the sale (rules.py L235 `Short(kind, strike, expiry, ...)`, and from_dict L64 parses it back to a date), not a calendar computation.
- RI-004/005: each fixture was checked against the trigger of the rule it shows (Self-check).
- RI-006: no count is typed into a log. Totals below are copied from this table, and the orchestrator runs check_handoff.
- RI-014: no checker or git-walk logic changes. The step 2 `git diff --stat` check needs a full clone (stated there).
- RI-017: every `<!--` in this file is closed by `-->` on the same line.

## Fact check
| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 01 C1: `_assign` L165-182 returns action/kind/strike/expiry/qty/price/fees, no contract; EXPIRED L207-208, EARLY_ASSIGN_CHECK_NA L217-219 same; DIVIDEND L194 / DIVIDEND_UNKNOWN L197 concern shares | ccbot/rules.py L165-221 | VERIFIED | - |
| 01 C2: sim.advance L188 adds only `ticker`; CANCELLED L180 and resting BUY_TO_CLOSE L193 set `contract: order.symbol` | ccbot/broker/sim.py L176-195 | VERIFIED | - |
| 01 C3: run_daily L209-213 writes `contract=e.get("contract")`; TRADE_COLUMNS L19-20 has no strike/expiry/kind | ccbot/bot.py L19-20, L209-213 | VERIFIED | - |
| 01 C4: webull advance L154-159 returns `self.ledger.advance(date)` when paper, else `[]`; ledger is a SimBroker (L145) | ccbot/broker/webull_sandbox.py L145, L154-159 | VERIFIED | - |
| 01 C5: backtest L99-100 `trades.append({"date": day.date, **ev})`, so a key added in settle_day reaches every backtest trades frame | ccbot/backtest.py L98-100 | VERIFIED | - |
| 01 C6: `occ_symbol` L87-89 unpadded root; `OptionOrder.symbol` L39-41 uses it; `_try_fill` books order.kind/strike/expiry (sim L139-140), so the held option keeps them | ccbot/broker/base.py L39-41, L87-89; sim.py L139-140; rules.py L235 | VERIFIED | Added: expiry survives a ledger reload as a date (rules.py L53 isoformat, L64 `_d(...)`), so occ_symbol's `%y%m%d` works after restart |
| 01 C7: at sim L188 the ticker is the loop variable and option events carry kind/strike/expiry; `"kind" in e` excludes DIVIDEND/DIVIDEND_UNKNOWN | ccbot/broker/sim.py L182-188; rules.py L194-219 | VERIFIED | Map uses a stricter guard (closed share-side list + raise), per 02 AGAINST 1 |
| 01 C8: readers of contract: report.py L169 `or "-"`, weekly L249-251 breaches only (orders filter L239), __main__ L96 `or ''`; scripts/ has no reader | ccbot/report.py L169, L236-251; ccbot/__main__.py L96; grep scripts/ (no match) | VERIFIED | - |
| 01 C9: test_bot_on_simbroker_matches_backtest_v0 L105-121 compares SELL_CALL/BUY_SHARES only, reads strike/expiry with parse_occ; test_paper L128-129 asserts one day's exact list with no settlement | tests/test_broker.py L105-121; tests/test_paper.py L121-129 | VERIFIED | - |
| 01 C10: settlement rows get status FILLED by default (bot L210) and weekly "Fills: N" counts every FILLED row (report L236, L246) | ccbot/bot.py L210; ccbot/report.py L236, L246 | VERIFIED | Out of scope (separate item, see map note) |
| 01 C11: BUY_SHARES row's contract holds the ticker (bot L132) | ccbot/bot.py L130-132 | VERIFIED | - |
| 01 S1: OSI identifier 21 characters; root under 6 chars padded with spaces; example MSFT  100116C00047500 | https://ibkb.interactivebrokers.com/article/972 | VERIFIED | - |
| 01 S2: root padded to 6, yymmdd, P/C, strike x1000 padded to 8; example AAPL  171103C00155000 | https://docs.lime.co/trader/appendix/OCC-symbols | VERIFIED | - |
| 01 S3: Webull option contract list `symbol` "OCC contract symbol", example AAPL250620C00150000 (unpadded), separate `root_symbol` | https://developer.webull.com/apis/docs/reference/option-contract-list.md | VERIFIED | - |
| 01 S4: Webull option snapshot up to 20 symbols per query; example AAPL260522C00300000 | https://developer.webull.com/apis/docs/reference/option-snapshot.md | VERIFIED | - |
| 01 S5: Webull order legs use separate fields (symbol = underlying, strike_price, expiry field, option_type), not a packed OCC string | https://developer.webull.com/apis/docs/trade-api/trade | VERIFIED | Expiry field is `init_exp_date` in REST examples, `option_expire_date` in the SDK sample (page is inconsistent); not used by this item |
| 01 S6: repo occ_symbol is the OSI layout without root padding, the form Webull market data shows; a padded string would not equal SELL rows; Webull settlement-record format unknown | S1-S4 above; ccbot/broker/base.py L87-89 | VERIFIED | The unknown Webull settlement format is not used by any step |
| 01 E1: OCC auto-exercises equity options $0.01 or more ITM per contract unless instructed otherwise | https://www.optionseducation.org/referencelibrary/faq/options-exercise | WRONG | Fixed: the $0.01 threshold applies to equity options in customer accounts (index options in all accounts); OCC exercises "by specified threshold amounts". Background only, not used by the map |
| 01 E2: OCC assigns exercise notices at random to clearing members; standardized equity options are American-style, so early assignment is possible | https://www.optionseducation.org/referencelibrary/faq/options-exercise | VERIFIED | - |
| 01 E3: each settlement concerns one series (labelled inference); settle_day uses `day.close > o.strike` (L201), unchanged here | ccbot/rules.py L201; E1-E2 | VERIFIED | - |
| 01 Numbers 1: 13.0 x 1000 = 13000 → `00013000`; F 13C would be `F261218C00013000` if its expiry was 2026-12-18 | ccbot/broker/base.py L89; recap/journal on origin/claude/project-thread-f64g3k (not in this checkout) | UNSUPPORTED | Fixed: the arithmetic holds, but the 2026-12-18 expiry of F 13C is unseen (no journal/ or state/ in this checkout), so the F example is dropped from the map. The map uses fixture X 26C exp 2026-11-20 = `X261120C00026000` (Self-check) |
| 01 Numbers 2: tests/test_paper.py L129 expects `F261218C00013500`; 13.5 x 1000 = 13500 | tests/test_paper.py L129 | VERIFIED | - |
| 01 Numbers 3: padded OSI 6+6+1+8 = 21; unpadded "F" form 1+6+1+8 = 16 | S1; base.py L89 | VERIFIED | - |
| 01 Fit 1: logging only, since _assign/settle_day already book cash and shares; webull dry run returns [] | ccbot/rules.py L165-182; webull_sandbox.py L159 | VERIFIED | - |
| 01 Fit 2: assignment fee is still listed unverified in config | config/default.json L25-26 (`"assignment_fee": 0`, `_unverified` lists it); ccbot/costs.py L38-39 | VERIFIED | - |
| 01 Fit 3: state/ is not in this checkout | Glob state/**/*.csv: no files | VERIFIED | - |
| 01 Open question 4: rejected or resting SELL rows still get the symbol | ccbot/bot.py L75-78 (`_send` returns `order.symbol` before any result status), L116-117, L137-138 | VERIFIED | Settled for every `_send` status, not left for I1 |
| 02 Past logs: no earlier item on paper-log settlement fields; logs/audit/2026-11-14-061.md L32 "expired 203, assigned 44, early 3" | grep logs/ for EXPIRED/settle/paper_trades (9 files, none about paper-log fields); 061 audit L32 | VERIFIED | - |
| 02 RI-002 applies by analogy: symbol only from the held option's stored fields, never guessed | logs/recurring-issues.md RI-002; 01 C6 | VERIFIED | Built into step 1 as a named raise (test 3d) |
| 02 RI-003 follow-up does not apply (expiry stored at sale) | logs/recurring-issues.md RI-003; rules.py L235 | VERIFIED | - |
| 02 FOR 1: put the symbol in SimBroker.advance; covers sim, webull-paper and dry run; backtest never calls it | 01 C2, C4, C5 (verified above) | VERIFIED | - |
| 02 FOR 2: use repo occ_symbol, so settlement rows equal SELL rows byte for byte | 01 C6, Numbers 2 | VERIFIED | - |
| 02 FOR 3: extend test_bot_on_simbroker_matches_backtest_v0 to settlements and add an explicit option-action guardrail test | tests/test_broker.py L105-121 | VERIFIED | Not measured by R3 whether SYNTH_A head 300 has settlements; test 3f asserts >= 1, and fixed-fixture tests 3a-3e pin each action on its own |
| 02 AGAINST 1: `"kind" in e` is implicit; guard explicitly and fail loudly | 01 C1, C7, C11 | VERIFIED | Map: closed share-side list {DIVIDEND, DIVIDEND_UNKNOWN}; any other settlement action without kind/strike/expiry raises |
| 02 AGAINST 2: rows already written 2026-12-18 stay blank; backfill is the person's decision | 01 Fit 3; request.md Evidence | VERIFIED | Map step 5 (note in 05, no code) |
| 02 AGAINST 3: C10 (settlements counted as fills) would change weekly numbers; keep out | 01 C10; request.md "Done looks like" | VERIFIED | - |

**Totals:** 36 rows checked → **34 VERIFIED as-is**, **2 fixed**, **0 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

## Removed claims
None. Two claims were fixed (01 E1 qualifier; 01 Numbers 1 F example replaced by the fixture symbol).

## Implementation map
| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | Script: `ccbot/broker/sim.py`. Add `SHARE_SETTLEMENTS = ("DIVIDEND", "DIVIDEND_UNKNOWN")` and a helper `_settle_row(e, ticker)`, called at L188 instead of `{**e, "ticker": ticker}`. Every event gets `ticker`. Any event whose action is not in SHARE_SETTLEMENTS needs kind, strike and expiry. If any is missing or None, raise `DataError(f"SETTLEMENT_CONTRACT_UNKNOWN: {action} for {ticker} has no {missing}")`. Otherwise set `contract = occ_symbol(ticker, e["expiry"], e["kind"], e["strike"])`. No default and no lookup from the chain or the date. | settle_day events (rules.py L181-182, L194-219); loop ticker | Events with `contract` for EXPIRED, ASSIGNED, EARLY_ASSIGNED, EARLY_ASSIGN_CHECK_NA (and any future option settlement); DIVIDEND/DIVIDEND_UNKNOWN unchanged | Tests 3a-3e | – |
| 2 | No edit to ccbot/rules.py, ccbot/backtest.py, ccbot/bot.py, config/, reports/ (01 C5; request "Done looks like"). | – | Backtest frames and numbers unchanged | New test `test_backtest_trades_have_no_contract_column`: `run_backtest(write_path(.., [24]*26, earnings=EARN), V0, cfg).trades` has no `contract` column. I2: `git diff --stat main -- ccbot/rules.py ccbot/backtest.py ccbot/bot.py config reports` prints nothing (full clone, RI-014). | – |
| 3a | Tests (tests/test_broker.py) `test_settlement_row_names_sold_contract[expired, assigned]`: SimBroker on `write_path` X, closes `[24]*40` (expired) or `[24]*10 + [30]*30` (assigned). `_buy_and_sell`, then `submit(_order(limit=q.bid))` asserts FILLED on 2026-10-19. `b.advance(d)` for each day through 2026-11-19, then `run_daily(2026-11-20, b, cfg, state_dir=tmp)`. Set the cfg universe to ["X"] if needed. | fixtures above | Rows in `state/paper_trades.csv` | Exactly 1 row with action EXPIRED (resp. ASSIGNED); its `contract` == `q.symbol` == `"X261120C00026000"`, `ticker` == "X" | Hand-derived: 1 EXPIRED / 1 ASSIGNED on 2026-11-20 (day 25 of 40); not run by R3. The test asserts == 1 |
| 3b | Test `test_settlement_row_early_assigned`: closes `[24]*10 + [30]*30`, `dividends={2026-11-13: 0.50}`, same sale. Advance through 2026-11-11, then `run_daily(2026-11-12, ...)`. | fixture | Row | Exactly 1 EARLY_ASSIGNED row, contract `"X261120C00026000"` | Hand-derived: 1 on 2026-11-12 (the same closes and dividend give EARLY_ASSIGNED on 11-12 in tests/test_backtest.py L52-57); not run by R3. The test asserts == 1 |
| 3c | Test `test_check_na_event_names_contract`: monkeypatch `ccbot.broker.sim.settle_day` to return the rules.py L217-219 shape (kind "C", strike 26.0, expiry 2026-11-20) for a held X. `b.advance(next day)`. | monkeypatched event | Event list | The event's `contract` == `"X261120C00026000"` | – |
| 3d | Test `test_settlement_event_without_fields_raises`: monkeypatch returns `{"action": "EXPIRED", "qty": 1, "price": 0.0, "fees": 0.0}` | monkeypatched event | DataError | `pytest.raises(DataError, match="SETTLEMENT_CONTRACT_UNKNOWN")`; no row written | – |
| 3e | Test `test_dividend_event_has_no_contract`: `[24]*40`, `dividends={2026-10-26: 0.10}`, 100 shares bought 2026-10-19. Advance to 2026-10-26. | fixture | Event | Exactly 1 DIVIDEND event; `"contract" not in event`; no exception | Hand-derived: 1 on 2026-10-26 (shares 100 > 0, dividend 0.10 > 0, rules.py L191); not run by R3 |
| 3f | Extend `test_bot_on_simbroker_matches_backtest_v0`. (i) want = backtest rows with action in {EXPIRED, ASSIGNED, EARLY_ASSIGNED} as (date, action, strike, expiry); got = scan decisions of those actions as (date, action, strike, expiry) from `parse_occ(contract)`. (ii) Guardrail: read tmp `state/paper_trades.csv`. Every row whose action is not in `NON_OPTION_ACTIONS = {"BUY_SHARES", "NONE", "DIVIDEND", "DIVIDEND_UNKNOWN"}` has a contract that `parse_occ` accepts, with underlying == ticker. | SYNTH_A head 300 | – | (i) `got == want and len(want) >= 1`; (ii) no row fails. An unknown new action label fails (closed list) | Not computed by R3 (no shell). If len(want) is 0, the test fails (it does not pass). I1/I2 then lengthen the head and report the count in 05 |
| 4 | Guardrail mutations (I3, BUG): M1 revert L188 to `{**e, "ticker": ticker}`; M2 replace the raise with `if "kind" in e` (skip silently); M3 add `"contract"` inside rules.settle_day. | build | Mutant results | M1 kills 3a, 3b, 3c, 3f; M2 kills 3d; M3 kills step 2's test | – |
| 5 | No code. 05 states that the 2026-12-18 F/VALE EXPIRED rows in the paper run stay blank (no backfill; the person decides) and that C10 (settlement rows counted as "Fills") is left for a separate item (orchestrator/A1 to open). | – | Note in 05 | A1 checks that the note is present | – |

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| Event `kind` / `strike` / `expiry` (sim.advance, step 1) | Raise; nothing written for that date (ledger not saved, CSV not appended) | `DataError: SETTLEMENT_CONTRACT_UNKNOWN: <action> for <ticker> has no <fields>` |
| Ticker (sim.advance loop variable) | Cannot be absent (it is the loop key of `state.held()`) | n/a |
| Held option expiry after a ledger reload (rules.State.from_dict L64) | A bad string raises at load (`fromisoformat`), before advance | n/a (existing behaviour, unchanged) |
| `contract` on paper rows written before this fix (2026-12-18 F, VALE) | Stays blank; never backfilled by code | Note in 05: "pre-150 settlement rows: contract not recorded" |
| Screen inputs (`screen.TESTS`, `missing.MISSING_POLICY`) | Not read or changed by this item; no ticker screened | n/a (no screen step) |

## Self-check
Fixture symbol (3a-3c): `round(26.0 * 1000)` = 26000 → `f"{26000:08d}"` = `00026000`. `2026-11-20` → `%y%m%d` = `261120`. So "X" + "261120" + "C" + "00026000" = `X261120C00026000`, 1 + 6 + 1 + 8 = 16 characters, the same form as test_occ_round_trip's `SOFI261106C00017500`.

Expiry date: 2026-01-01 is a Thursday. 31+28+31+30+31+30+31+31+30+31 = 304 days to 11-01, and 304 mod 7 = 3, so 11-01 is a Sunday and 11-20 is a Friday. This matches test_broker EXP. Series index from 2026-10-19: October has 10 business days (19-23, 26-30), November 2-20 has 15, so 11-20 is day 25. 25 ≤ 40, so it is inside both 40-day fixtures. Close on day 25 is 24 (flat) or 30 (index 24 ≥ 10).

Rule triggers (rules.py L199-219):
| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| EXPIRED (3a) | `date >= expiry and not (close > strike)` | 2026-11-20 ≥ 2026-11-20; 24 > 26 is False | EXPIRED, 1 row |
| ASSIGNED (3a) | `date >= expiry and close > strike` | 30 > 26 True. Before expiry, the early branch needs div_next > 0 (0, no dividends) and CHECK_NA needs NaN (0.0 is not NaN), so neither fires | ASSIGNED on 11-20, 1 row |
| No 50% buy-back before expiry (3a/3b) | decide_exit runs only inside run_daily | Days before the target date use `b.advance` only; on the target date `advance` settles before `_manage` | Settlement row is reached |
| EARLY_ASSIGNED (3b) | `close > strike and div_next > 0 and time_value < div_next` | 2026-11-12 (Thu) is the day before ex-date 11-13 (Fri); close 30 > 26. T = 8/365 = 0.0219; σ√T = 0.25 × 0.148 = 0.037; d1 ≈ ln(30/26)/0.037 = 0.1431/0.037 ≈ 3.9, so N(d1) ≈ 1 and the BS call ≈ 30 − 26·e^(−rT). With r ≤ 0.05, time value ≤ 26 × 0.05 × 0.0219 = 0.028 < 0.50 | EARLY_ASSIGNED on 11-12, 1 row (tests/test_backtest.py L52-57 shows the same date on the backtest path) |
| DIVIDEND (3e) | `dividend > 0 and shares > 0` (L191) | 0.10 > 0; 100 > 0 | 1 DIVIDEND event, no contract |
| Strike encoding | `round(strike*1000):08d` | 26.0 → 00026000; 13.5 → 00013500 (test_paper L129) | holds |
| Padded vs unpadded length | 6+6+1+8 vs len(root)+6+1+8 | 21 vs 16 for a 1-letter root | holds; the unpadded form is kept |

Rule text vs fixtures (item 121):
| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| "Every settlement row names the option it settles" (request) | contract == sold symbol | 3a EXPIRED, 3a ASSIGNED, 3b EARLY_ASSIGNED, 3c EARLY_ASSIGN_CHECK_NA | holds (all four actions have a fixture) |
| "Same format as SELL_CALL/BUY_TO_CLOSE rows" | contract == `q.symbol` of the sale | 3a, 3b; 3f(i) via parse_occ vs backtest strike/expiry | holds |
| "Share-side events carry no contract" (step 1) | `"contract" not in event` | 3e | holds |
| "Missing kind/strike/expiry is never blank or guessed" (step 1, RI-002) | DataError SETTLEMENT_CONTRACT_UNKNOWN | 3d | holds |
| "Any paper_trades row with an option action has a contract" (request guardrail) | closed NON_OPTION_ACTIONS list; others parse_occ | 3f(ii) | holds |
| "Backtest numbers unchanged; no config change" (request Done) | no contract column; empty git diff --stat | step 2 test + I2 diff | holds |

`check_handoff output (run by the orchestrator 2026-12-19 23:24 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 6
fact-check rows: 36
totals line: 36 rows -> 34 as-is, 2 fixed, 0 removed
PASS
```
