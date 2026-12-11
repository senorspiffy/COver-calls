# Work item 149
Type: IDEA
Scope: FULL
Opened by: person
Date: 2026-12-10
## What we want
Phase A of item 147 (real-quote wheel test): build the put-quote and T-bill fetcher so put quotes can be fetched on the VPS. Person picked "Yes, fetcher first" on 2026-12-10 ("Build the put-quote fetcher first, then fetch puts on the VPS?") in thread "Plan real-money $30k covered calls". Item 147 is BLOCKED at R3 (RI-001: put-side feasibility not computable without put rows); this item delivers map steps 1 and the feasibility count of step 3(d) in work/147/03-handoff.md, so step 2 can run on the VPS and 147's R3 can re-check.
- scripts/fetch_real_data.py: `PUT_VALUE` constant; separate puts job writing data/real/puts/<T>.csv.gz (same 5-80 DTE window and paging as calls; calls query text byte-identical); 0 put rows while calls exist -> ticker in `failed`; `--verify-puts T,YYYY-MM-DD` (PASS only if call_put values == {'Call', PUT_VALUE}, Call min delta >= 0, put max delta <= 0); FRED DTB3 rates job to data/real/rates/DTB3.csv (missing "." rows not written). Tests with network monkeypatched (147 map step 1 v1-v8).
- ccbot/realtest.py: `load_puts` and `--put-feasibility` CLI only (147 map step 3(b)-(d), fixtures f2, f3, f5, f7), plus the `call_put` filter on the calls loader (step 3(a), fixture f1). No wheel simulation in this item (that stays in 147).
- No change to ccbot/{bot,rules,screen,costs,expiries,pricing,missing}.py, config/, any paper or live path. Calls-only realtest output must be unchanged (RI-013 diff).
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
n/a (IDEA). See work/147/03-handoff.md Status line and Implementation map steps 1-3.
## Root cause and prevention guardrail (BUG only)
n/a
## Recurring issue link (RI-#, if any)
RI-001 (feasibility before READY), RI-002, RI-012, RI-013.
## Done looks like
Tests pass; calls-only realtest diff empty except new keys; a VPS run command list (verify line, fetch, `--put-feasibility`) ready for the person to approve, whose outputs get pasted into work/147/03-handoff.md "VPS results".
