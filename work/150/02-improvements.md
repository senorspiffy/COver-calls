# 02 Improvements - 150
## What past logs say
- `logs/recurring-issues.md` (RI-001 to RI-018) and a grep of `logs/` for contract / paper_trades / settle / EXPIRED show no earlier attempt, bug or audit note on paper-log settlement fields. The hits are unrelated (e.g. logs/audit/2026-11-14-061.md L32 counts backtest outcomes "expired 203, assigned 44, early 3", which come from the same `settle_day` helper, so the backtest path is busy and should stay untouched, as 01 C5 says).
- RI-002 ("missing data turned into a value") applies by analogy: the symbol must come from the stored kind/strike/expiry of the held option (01 C6), never from a guess (e.g. today's chain or the event date) when a field is missing.
- RI-003 follow-up (holiday-moved weekly OCC date UNVERIFIED) does not apply, because the fix reuses the expiry stored at sale (01 C6).

## 3 ways FOR
1. Put the symbol in `SimBroker.advance` L188 (01 open question 1), not in `bot.run_daily`. Reasoning: the other two broker-side event sources in the same function already set `"contract": order.symbol` (01 C2), webull-paper and the dry run route through it (01 C4), and the backtest never calls it (01 C5), so one edit covers every paper path and keeps reports/ unchanged.
2. Use the repo's own `occ_symbol(ticker, e["expiry"], e["kind"], e["strike"])` rather than a padded 21-character OSI string. Reasoning: SELL_CALL rows are built with the same function from the same stored fields (01 C6), so EXPIRED/ASSIGNED rows compare equal byte for byte (01 Numbers: `F261218C00013500` already pinned in tests/test_paper.py L129). A padded form would break string joins between sell and settle rows (01 S6).
3. Pin bot and backtest agreement for settlements by extending `tests/test_broker.py::test_bot_on_simbroker_matches_backtest_v0` to EXPIRED/ASSIGNED rows, comparing `parse_occ(r["contract"])` with the backtest's strike/expiry (01 C9). Reasoning: this tests the root cause in request.md (two paths keyed differently) directly, not just "field non-empty". Add the guardrail test with an explicit option-action set (01 C11, open question 4) so BUY_SHARES rows (contract = ticker) cannot make it pass by accident.

## 3 ways AGAINST
1. Guarding with `"kind" in e` is implicit. If a later event (e.g. a share-side event) ever carries `kind`, or an option event is added without it, the guard silently does the wrong thing. Mitigation: guard on an explicit action set (the same set the test names) or on all of kind/strike/expiry present; if an option action lacks them, fail loudly in tests rather than write a blank (RI-002 spirit). Reasoning chain from 01 C1, C7, C11.
2. Rows already written for 2026-12-18 (F, VALE EXPIRED) stay blank (01 Fit; `state/` not in this checkout). The fix makes the log look complete going forward while one real expiry remains unattributed. Cost: an auditor could read "no blanks after the fix" as "no blanks ever". The recap / A1 should note the gap; backfill is the person's decision (01 open question 2), not code.
3. Scope creep risk: the closely related C10 issue (settlement rows marked FILLED and counted as fills in weekly "Fills: N", including EARLY_ASSIGN_CHECK_NA where nothing happened) will be visible to I1 in the same lines (bot.py L210). Fixing it here would change weekly report numbers and break "Done looks like" (reports/ unchanged). Keep it out; open a separate item. Reasoning from 01 C10 and request.md "Done looks like".

## Findings by language
Languages: N/A (no new external claims). The fix only routes fields already stored in the repo (kind, strike, expiry) through the repo's existing `occ_symbol`; it adds or changes no fee, rule or market fact, and the external symbol-format notes in 01 (S1-S6) are background that the fix does not rely on.

## Holes to watch out for (summary)
- Do not add `contract` inside `rules.settle_day` / `_assign`: it would add a column to every backtest trades frame (01 C5).
- Guard on an explicit option-action set, not just `"kind" in e`; never derive missing kind/strike/expiry from other data (RI-002).
- The 2026-12-18 blank rows stay blank; say so in the recap/A1 rather than implying full coverage.
- C10 (settlements counted as fills) is a separate item; do not touch `status` here.
- Webull's own settlement-record symbol format is UNVERIFIED (01 S6); matters only for a future reconciliation item.

Log fields: 3 for / 3 against | languages: N/A
