# Trade lessons (knowledge base)

Lessons from the paper bot's real trades, newest first. Each line: date, lesson, evidence. UNCONFIRMED = seen once; CONFIRMED = seen 3+ times.
Paper only, research, not financial advice. Lessons are notes only: no setting is tuned from paper results; any change waits for the Sunday review.

## 2026-12-28
- **NO_EXPIRY repeated on a normal day, so it isn't an early-close glitch.** Jan 15 is 18 days out (too short) and Feb 19 is 53 days (just past the 30-45 window plus 7 days slack). With monthly-only expiries there are gap days each cycle when no expiry fits. Seen twice. Even when Feb 19 fits, it spans the Jan 6-7 earnings, so nothing can be sold until after earnings. Adds to the 12-16 lesson: allowing weeklies would close both gaps. UNCONFIRMED.

## 2026-12-24
- **New reject reason: NO_EXPIRY for all three tickers on the early-close day.** Likely no expiry fell inside the 30-45 day window that day (Jan 15 is 22 days out, Feb 19 is 57), or the run after the 1:00 PM close got no chain. Cause not confirmed; check whether it repeats on normal days. UNCONFIRMED.

## 2026-12-21
- **F is up with no call sold against it.** F is at $12.50 (+$22) with no call, so any upside is uncapped but earns no premium. That's the earnings-gap cost from 12-16 in practice.
- **OI_UNKNOWN again (VALE).** Second time a missing open-interest field rejected a ticker (first was F on 11-23). Seen twice. UNCONFIRMED.

## 2026-12-18 (first cycle closed)
- **Cycle result: premium +$54.70, shares -$504, net -9.0%.** The calls did their job (both expired worthless, 100% kept), but picking two stocks that fell decided the result. Stock choice and spreading across names matter far more than strike or delta tuning. CONFIRMED.
- **The expired calls are logged with a blank contract field.** Minor, but it makes the trade log harder to audit. Worth a small fix. UNCONFIRMED.

## 2026-12-16
- **Monthly-only expiries plus the earnings screen leave about 3 weeks uncovered.** After the 12-18 expiry, the next monthly (Jan 15) spans earnings, so no call can be sold until ~01-07. Of the 37-day cycle, the shares earn nothing for ~20 days. Confirms the 12-01 lesson (seen 3 times: CONFIRMED). For the Sunday review: allow a weekly or an earlier expiry that ends before earnings.

## 2026-12-02
- **One day's move wiped out a month of premium.** F fell 12.32 to 11.47 (-6.9%) in a day: -$85 on the shares vs $23 of total premium. Repeats the CONFIRMED lesson.
- **F's call swung back to cheap.** 0.095 to 0.035 in a day. Seen 3 times now (11-23, 11-25, 12-02): the price of a far-OTM call follows the stock day to day. A fixed low-price buy-back trigger would have fired more than once. Seen 3 times: CONFIRMED.

## 2026-12-01
- **The earnings block runs until early January.** Next earnings (estimated) are F 2027-01-06 and VALE 2027-01-07, so any new January call would span them. After the Dec 18 calls expire, expect about 3 weeks with shares held and no call sold. Confirms the 11-25 lesson (seen 4 scans). For the Sunday review: a shorter call that ends before earnings (if the rules allow) could cover the gap. UNCONFIRMED.

## 2026-11-30
- **Three weeks with no new trades.** Since 11-10 the bot hasn't opened anything: both slots are full and the screen passed nothing for days (EARNINGS, SPREAD, NO_STRIKE_IN_TOLERANCE). $1,433 cash (29%) sits idle, and the only income is the $55 sold on 11-09/10. Sunday review: is the screen too strict for a $5k account, or is waiting the right call? UNCONFIRMED.

## 2026-11-27
- **On early-close days the bot runs 3.5 hours after the close.** The 4:30 PM ET run used quotes from after the 1:00 PM close. No harm this time (no trades), but any order on such a day would price off stale or widened quotes. Sunday review: run earlier on early-close days. UNCONFIRMED.
- **F is above its basis for the first time since 11-11.** Shares +$5, call +$11.50. Both legs are positive, which is the normal covered-call win case. VALE still -14%.

## 2026-11-25
- **Earnings season shuts the screen for the next cycle.** All 3 names failed EARNINGS at once (on 11-11 the next earnings were an estimated ~56 days out). Likely the next call's window would now span earnings, so the bot won't sell into it. This means fewer setups from late Dec to Jan; check the exact rule and dates in the Sunday review. UNCONFIRMED.
- **F's call price rose again as the stock recovered.** 13C at 0.12 vs 0.035 on 11-23, so call P&L fell from +$19.50 to +$11; F is net $0 overall. Strengthens the 11-24 buy-back lesson (seen 2 days).

## 2026-11-24
- **A cheap call can come back to life.** F rose 11.65 to 11.95 and its 13C went 0.035 to 0.08 (+129%), giving back $4.50 of earned premium. A buy-back at ~$0.04 on 11-23 would have locked that in. More support for testing a low-price buy-back (V1-style) in the Sunday review. UNCONFIRMED.
- **VALE hit a new low: -21.7% from its basis.** Shares -$553, calls +$46. Repeats the CONFIRMED lesson.

## 2026-11-23
- **Another missing-data reject: F failed OI_UNKNOWN.** No harm this time (F is held), but it's the same kind of problem as the 11-19 quote gap: one missing field from the broker knocks a ticker out of the screen. Watch for repeats. UNCONFIRMED.
- **The rebound shows how much equity depends on the stock.** F +$48 on the day moved equity +$111 with the calls almost flat. Repeats the CONFIRMED lesson.
- **The recap depends on the VPS app being online at 5:30 AM ET.** On 11-24 it was offline, so this recap was late.

## 2026-11-20
- **The bug loop worked in one day.** The 11-19 freeze was found by the recap, fixed (PR #34, item 083) and pulled before the next run. Keep the morning recap watching for odd banners and NaN equity.
- **Week 2 result: -11.2% on two falling stocks, with $50 of premium earned.** VALE is -21% from its basis. Repeats the CONFIRMED lesson; strongest input for the Sunday review (stock choice and how many names to hold matter more than the call rules).

## 2026-11-19
- **BUG: one missing option quote froze the whole bot.** The VALE 13C dropped out of the quote chain once it was far out of the money (stock $9.83). The open call couldn't be priced, equity became NaN, and every ticker failed CAPITAL_UNKNOWN. A far-OTM call that is near zero should fall back to its last mark (or $0.01), not block trading. Sent to the bug pipeline.
- **The drawdown keeps growing.** Shares -$532, calls ~+$50. VALE is -18% from its basis. Repeats the CONFIRMED lesson.

## 2026-11-18
- **The run took 19 minutes instead of ~20 seconds.** Exit 0 and the results look normal, so the cause is unknown (slow broker API? VPS load?). If a run ever runs past the close, the quotes are stale. Watch run times. UNCONFIRMED.
- **The drawdown keeps growing; premium can't keep up.** Shares -$486, calls +$49.50 (10%). VALE is -16% from its basis. Repeats the CONFIRMED lesson.

## 2026-11-17
- **A near-worthless call still blocks the shares for a month.** VALE 13C is at $0.005 (97% of premium earned) with 31 days left. Closing it for about $1 per contract would let the bot sell a fresh call at a strike at or above the $11.97 basis. For the Sunday review: compare with variant V1 (50% buy-back). UNCONFIRMED.
- **The loss is still growing while the premium is almost all earned.** Shares -$404, calls +$48 (12%). Repeats the CONFIRMED 11-16 lesson; no new cause.

## 2026-11-16
- **The call cushion is now small next to the drop.** Shares -$373, calls +$40.50 (11% offset). VALE alone: -$302 vs +$25 (8%). Seen 3 days: CONFIRMED. On a falling stock, the premium does not protect the account.
- **Two names = concentrated risk.** Both holdings fell together (F -5.8%, VALE -12.6% from basis), so equity is -6.7% in a week. Notes only for the Sunday review: compare with a wider or ETF-based setup before adding capital. UNCONFIRMED.
- **Full slots lock out new setups.** AAL passed the screen but could not be bought because both position slots hold losing stocks. UNCONFIRMED.
- **Once the stock falls, the short call has almost nothing left to give.** VALE 13C is now 24% out of the money at $0.035. The remaining premium ($7) is too small to matter, and the cost-basis floor (kept by the user 2026-11-14) blocks rolling the strike down below basis. UNCONFIRMED.

## 2026-11-13
- **The call cushion keeps shrinking as the stock falls.** VALE: shares -$150, calls +$24 (16% offset, down from 22% on 11-11). F: shares -$37, call +$11. Repeat of the 11-11 lesson: the risk is the stock. Seen 2 days.
- **Most of the premium is already earned on the falling names.** VALE 13C 0.16 to 0.04 (75% kept), F 0.23 to 0.12 (48%). A 50% buy-back (V1) would close VALE now and free it to sell again. Notes only; any rule change waits for the Sunday review. UNCONFIRMED.
- **A ticker's screen result flips day to day.** VALE passed on 11-12 and failed SPREAD on 11-13. One day's pass or fail is noise; pass history over 10+ scans matters more. UNCONFIRMED.

## 2026-11-11
- **Premium only cushions a small part of a share drop.** VALE (main): shares -$78, short calls +$17. The call offsets about 22% of the drop. Strategy risk sits in the stock, not the call. UNCONFIRMED.
- **Small, cheap calls decay fast on a falling stock.** VALE 13C went 0.16 to 0.075 (-53%) in a few days as the stock fell 3.3%. A 50% buy-back rule (variant V1) would already trigger here. Watch whether early buy-backs add value. UNCONFIRMED.
- **The bot sold a call outside its own delta band.** HBAN 17C sold at delta 0.23 with in_band False, for $0.15 ($45 on $4,764, about 0.9% for 37 days). Low premium on a low-delta call: check whether in_band False should block the sale. UNCONFIRMED.
- **Wide spreads are the main gate.** Practice: 6 of 13 tickers rejected for SPREAD (AAL, VZ, KMI, CMCSA, ITUB, KGC), 3 for no strike in tolerance. Supports moving the run before the 4:00 PM close (pending "move it to 3:45"). UNCONFIRMED.
- **Rising stocks lift the short call against you.** T (practice): shares +$92, calls -$26. Normal for covered calls; the cap only matters if T passes $23 by Dec 18. UNCONFIRMED.
