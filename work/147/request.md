# Work item 147
Type: IDEA
Scope: FULL
Opened by: person
Date: 2026-12-07
## What we want
Real-quote test of the wheel (V5: covered calls, and after shares are called away a 30-45 DTE cash-secured put instead of re-buying shares at the close) on the $30k real-money plan names, before any real money uses puts. Person asked "is it possible to add in some puts action carefully?" and picked "Both" (wheel on the plan30k paper account now + this real-quote test) on 2026-12-07 in thread "Plan real-money $30k covered calls".
- Tickers: BMY, VZ, BAC, CSX, OXY (plan core) and USB, MDLZ, PFE, KGC (bench) where DoltHub has quotes (no KGC rows; see shared-facts 2026-11-13).
- Arms: hold; covered calls as today (ccbot.realtest rule, cost-basis floor, earnings screen, bid fills); wheel (same call rule; after assignment sell a put at the config target delta (-0.275, same tolerance, same 30-45 DTE window, earnings screen, bid fill, fully cash-secured, no margin); put assigned -> shares at strike, basis = strike - put premium, back to calls; put expires OTM -> sell the next put).
- Needs put quotes: data/real/options has calls only (scripts/fetch_real_data.py `call_put = 'Call'`). Put fetch runs on the VPS (sandbox blocks DoltHub).
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
n/a (IDEA). Context: item 061 real-quote test (PR #26) found calls vs hold ~+0.3 pt/yr median, A1 fails; V5 so far only run on SYNTH data (reports/backtest_SYNTH_A_2026-10-30.md).
## Root cause and prevention guardrail (BUG only)
n/a
## Recurring issue link (RI-#, if any)
none
## Done looks like
Per ticker and pooled, 2020-2026, walk-forward like 061: CAGR, max drawdown, worst year, number of puts sold/assigned, wheel vs calls-only vs hold, with the same A1-A5 style pass/fail as 061. Plain verdict for the person: does the wheel add return or cut drawdown on these names after real bid/ask, yes/no. No live or paper behaviour changes in this item.

## Added by person (2026-12-10)
Person's words in thread "Plan real-money $30k covered calls": "don't just buy puts straight away. use a bit of discern ment to see if this is a pure bull run or if price is breaking down". So the test adds a put-entry trend filter arm: after a call-away, sell the put only when the trend is not breaking down (exact rule, e.g. close vs 50/200-day average or recent drawdown, chosen and dated in 04 before any result), else wait in cash and re-check each quote day. Compare filtered wheel vs unfiltered wheel vs calls-only vs hold. Paper/live unchanged in this item.
