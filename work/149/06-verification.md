# 06 Verification - 149
Verdict: PASS (round 2; earlier rounds: FAIL r1)
Sent back to: none
Scratch dir: /tmp/scratchpad/i3-149-r1-kw8zksgf
Scratch dir: /tmp/scratchpad/i3-149-r2-q8lmepz8

## Round 2 result (PASS)
Inputs: 04 `## Round 2` (I1, 418e4f6), round 2 build 065bca3 (code + tests + 05 build part), checks c5dcdc0, I2 log 24d7082, orchestrator 05 addendum 4e1c199 (head, pushed). Code is byte-equal at 065bca3 and 4e1c199 (`git diff --stat 065bca3 4e1c199 -- ccbot/ scripts/ tests/` prints nothing). My worktrees, made with `git worktree add --detach` inside my round 2 scratch dir: `head` (4e1c199, realtest run only) and `suite` (4e1c199, suite and probes). No stash command was run (`git stash list` prints 0 lines). Under `-I` I ran only my own rows writer /tmp/scratchpad/i3-149-r2-q8lmepz8/rows/mk.py (stdlib json only, in my scratch dir). Its first run used `-I -B` without `-X pycache_prefix` (item 141 not fully met). I re-ran it with `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -I -B -X pycache_prefix=/tmp/scratchpad/i3-149-r2-q8lmepz8/pyc-u5hpwgwx mk.py`, and both JSON files are byte-equal to the first run's (`sha256sum -c`: `rows_fr.json: OK`, `rows_rt.json: OK`). The item-141 check line under the same flags:
```
$ python3 -I -B -X pycache_prefix=/tmp/scratchpad/i3-149-r2-q8lmepz8/pyc-u5hpwgwx -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratchpad/i3-149-r2-q8lmepz8/pyc-u5hpwgwx
```
 Every python command I ran on a worktree, a mutant or the checkout carried `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i3-149-r2-q8lmepz8/pyc-u5hpwgwx`, except the read-only `check_handoff.py`, `check_pipeline.py --log` and `commit_step.py` calls in the main checkout.

Round 1's F-1 and F-2 are closed; A-1, A-2 and A-3 are decided and built.
- F-1 closed: the fetcher's body after `parse_args` is `run_fetch`, so the only `main/` keys are realtest's 6. All 9 `conjuncts.py ... --check work/149/05-build-report.md` runs exit 0 with `0 missing, 0 unknown` (pasted below).
- F-2 closed: `verify_pair` sorts by type (`except UnexpectedResponse` / `except Exception`), with no text test left. Three in-text negatives added to test_verify_request_failed. My round 1 survivor shape (i3-unexp-substring) and the fr024 shape (i3-unexp-startswith) are now KILLED.
- A-1: `put_days_after_last_close` counted outside the partition; 4 window-edge mutants KILLED.
- A-2: absent/null `rows` is an empty page only after Success + exact echo, and is checked against COUNT(*), which must have exactly 1 row. Put-back mutants KILLED.
- A-3: malformed SPEC -> `<spec>: bad spec`, exit 1, no request sent (CLI run below).

### I1 audit, round 2 (04 `## Round 2` vs 06 round 1 and 03)
- Each round 1 06 finding has an R2 rule-trace row: F-1, F-2, A-1, A-2, A-3 and the I2 send-back. No round 1 finding was dropped.
- R2 research 1 (my option (a) would give `ERROR empty window`) is reasoned from conjuncts.py rule b and round 1's realtest `main` listing (6 keys, all outside the branch body). I1's alternative (move the fetcher's post-parse body) is sound. My round 2 listing of `run_fetch` has 10 keys, and realtest `main` still has 6.
- R2 research 2 cites the Python `except`-clause docs. R2 research 3's calendar numbers, recomputed by me with a weekday count from 2019-01-01: 2019-05-10 is weekday 94 (chunk 5), 2020-01-06 is weekday 265 (chunk 14), so 12 empty chunks. These match 04's Self-check.
- R2 research 4 uses my round 1 measurement (prices/BAC.csv ends 2026-11-12). The new key is C6, labelled as I1's own change to 03 step 10's line format. Its one consumer, work/147/03-handoff.md L187, reads only put_snap_days, put_monthly_quoted and put_in_tolerance, which are unchanged. `grep -rn put_feasibility` outside ccbot/realtest.py and tests finds no other reader.
- No unsourced addition. I1's 04 edits to round 1 text are limited to the RI-012 line I asked for, and that line says it was corrected.

### I2 audit, round 2 (065bca3 vs 04 `## Round 2`)
- Files: `git diff --stat 418e4f6 4e1c199` lists the 4 planned files plus 05 and the log; nothing under data/, config/ or the bot paths. realtest `main` is unchanged (the diff has hunks only in `put_feasibility`).
- scripts/fetch_real_data.py, line by line against R2 Files 1:
  - The `UnexpectedResponse(RuntimeError)` class carries the planned docstring.
  - The 3 strict `sql` raises and the new count raise use it.
  - The rows guard is `rows is not None and not (...)`, with the planned comment, and the final `return d.get("rows", []) or []` is unchanged.
  - fetch_puts has `cnt`, `len(cnt) != 1`, `count rows {len(cnt)}` and `int(cnt[0]["n"])`.
  - `verify_pair` has the two except clauses exactly as planned.
  - verify_puts catches ValueError and appends `{spec}: bad spec`, then `continue`.
  - `run_fetch(a)` holds the moved body unchanged, with the planned docstring, and `main` ends `return run_fetch(ap.parse_args(argv))`.
  - The module docstring has the two sentences.
- ccbot/realtest.py, against R2 Files 2: `last`, `days` with `start <= d <= last`, `after` with `start <= d and d > last`, the key inserted after `put_monthly_quoted`, the docstring sentence, and the assert unchanged.
- Tests, against R2 Files 3-4:
  - test_verify_request_failed legs (a), (b) and (c) have the planned texts.
  - The `type(e.value) is fr.UnexpectedResponse` asserts are in the three strict tests.
  - The bad-rows tuple is `("abc", [["a"]], [1, 2], "", 0, {})`.
  - test_strict_rows_absent_is_empty, test_puts_rows_absent (i)-(iv), the test_verify_no_rows no-key leg, test_verify_bad_spec, and the f5 legs 0/0/2/1 are all present.
  - f9b is not edited.
  - One addition: leg (v) of test_puts_rows_absent (05 R2-2). It asserts 04's own "exactly one row" rule and was needed to kill `len(cnt) < 1`. It is sourced and changes no planned assertion.
- Item 059 / RI-012: the classifier is now by type. The in-text negative (a) has the prefix inside a URL, and (b) and (c) have it at the start with the wrong class. Each one kills a text-shaped mutant (my run 1). The other text checks are unchanged from round 1 and keep their negatives.
- Item 062: put_feasibility still calls `expiries.pick_expiry` and `pricing.pick_strike` with the config values (lines unchanged from round 1).
- 001: no rule the person follows changes.
- Connectivity (grep at 4e1c199): `UnexpectedResponse` is raised at L104/106/110/219 and caught at L305. `run_fetch` is defined at L365 and called from `main` at L406. `bad spec` is at L346. `put_days_after_last_close` is set at L328 and printed by realtest `main`'s whole-dict line (f9b passes unchanged). No TODO/FIXME.
- Data-hole edges for put_feasibility:
  - A put day before `start` is out of scope by design, with no count.
  - A put day at or after `start` with no close (before the first close or in a gap) is counted in `no_close` (round 1, killed).
  - A put day after the last close is now counted in `put_days_after_last_close` (round 2, killed by i3-after-ge / -nostart / -zero).
  - For the fetcher's empty early chunks (before the first 2019 snapshot), an absent `rows` key now needs COUNT 0 (leg (iii) fails a COUNT 5 mismatch).
- 05 Deviations:
  - R2-3 (the full run) is settled by the orchestrator's run and independently by mine (below).
  - R2-4 (probes run in 3 slices) is a process note; each probe ran once and all 10 hold.
  - R2-5 (runs pasted from the earlier agent's files) is a process note.
  - R2-6: the orchestrator copied a wrongly-prefixed dir into an mkdtemp-form dir (see Sent to Audit).
- Grep reasons: 05 names one new missing-data hit, the strict `rows is not None` empty page, which is the planned A-2 rule, guarded by COUNT(*). I re-read it at L109; this matches 05.

CLI checks at 4e1c199 (in `suite`, with the item-107 variables; DoltHub and FRED are not reached):
```
$ python3 scripts/fetch_real_data.py --verify-puts X --verify-puts Y,2024-13-01
VERIFY PUTS: FAIL (X: bad spec; Y,2024-13-01: bad spec)
exit 1
$ python3 -m ccbot.realtest --put-feasibility --tickers BAC,KGC --out /tmp/scratchpad/i3-149-r2-q8lmepz8/feas-out
put feasibility from 2020-01-01 (monthly 30-45 DTE, slack 7, abs(delta) nearest 0.275 in [0.2, 0.35], bid > 0; earnings checks not applied: upper bound of put-entry days)
BAC n/a: puts: not supplied
KGC n/a: puts: not supplied
exit 0
```
`ls /tmp/scratchpad/i3-149-r2-q8lmepz8/feas-out` -> `No such file or directory` (writes nothing).

## Round 1 record

Inputs: work/149/request.md, 01-05; base 75870bc (I1's commit), build afbdc41 (code + tests + 05 build part), 2d07b5b (tests only), head 1cd0e7a (05 rest + I2 log line, pushed). Code files are byte-equal at afbdc41 and 1cd0e7a. My worktrees, made with `git worktree add --detach` inside my scratch dir: `head` (1cd0e7a) and `base` (75870bc). No stash command was run (`git stash list` prints 0 lines). No command ran under `-I` or `-E`. Every python command I ran on a worktree or a mutant carried `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i3-149-r1-kw8zksgf/pyc-u9huw3f0`.

## I1 audit (plan vs research)
- 03 Status READY; check_handoff PASS (re-run below). 04 covers 03 map steps 1-11, B1-B6, the Missing inputs table and the Self-check rule-text rows; each has a Rule trace row. The one DROPPED row (02 Holes 5, no `dtb3` REALTEST_MISSING row) is 03's own decision.
- C1-C5 are sourced: C1 from the base `realtest.main` (`git show 75870bc:ccbot/realtest.py` L863-864, the SPY append before `run()`); C2 from work/147/03-handoff.md L187 (read: "put_snap_days, put_monthly_quoted, put_in_tolerance"); C3 from `OUT = Path("data/real")`; C4 measures two windows 03 had only by construction; C5 is no code. Research 1-4 cite the DoltHub docs, the option_chain PK and pricing.py/expiries.py lines. No unsourced addition.
- Defect F-1 (plan): 04 "Compound checks" names two targets with the same function name, `main` in scripts/fetch_real_data.py and `main` in ccbot/realtest.py. conjuncts.py keys carry only the function name; its docstring lists "two files with one function name share a key prefix" as a known gap. So the two `--check 05` runs cannot both exit 0 with one 05: each counts the other file's `main/` rows as UNKNOWN. The rule (I2 step, I3 step 2, item 125) is "the 05 run must exit 0". I2 found this and wrote it back (05 Deviations 1); my re-runs below confirm it (fetcher `main`: 6 unknown, exit 1; realtest `main`: 10 unknown, exit 1). This is a FAIL, not an accepted gap: the rule leaves no exception, and the plan could have avoided it (the same docstring says for `--lines` "name one window per function per 05").
- Defect F-2 (plan): 04 Files 1 `verify_pair` says "Any exception gives `request failed: <class>`, except a RuntimeError starting with `unexpected response`, which keeps its own text". That sorts an error by matching its text (a prefix), but 04 plans no negative test with the prefix inside other text (item 059, RI-012), and 04's RI-012 line says verify uses only "key-set, value-set and status-field equality". Details under I2 audit.
- Advisory for I1 (decide in round 2; not separate FAIL reasons):
  - A-1 (data-hole edge, end of window): `put_feasibility` keeps only put days `<= td.close.index[-1]` (03 step 10 as written). Put days after the last close fall in no counter and are not printed. On the VPS this happens: step (ii) runs without `--force`, so prices/BAC.csv stays at 2026-11-12 (`tail -1 data/real/prices/BAC.csv` -> `2026-11-12,...`) while puts are fetched to the run date, so about a month of put days drops out unseen. The start edge is counted (a put day at or after `start` with no close goes to `no_close`; mutants i3-feas-lower-drop and i3-feas-upper-drop are both KILLED by f5). Options: an `after_last_close=<n>` count, or the header saying so.
  - A-2: a strict reply must carry `rows` as a list. The puts job starts at `--start 2019-01-01`, and the chunks before DoltHub's first snapshot (2019-05-10) are empty. The old code reads `d.get("rows", []) or []`, which suggests an empty reply may have no `rows` or `rows: null`. If so, every puts fetch fails on its first chunk. That fails closed and I2's VPS step (i-b) on PFE would show it, but it would stop the run. I could not check: DoltHub is not reachable from this sandbox (`curl` -> proxy `CONNECT tunnel failed, response 403`). I1 may decide whether a Success reply with an exact echo and absent/null `rows` is an empty page.
  - A-3: a malformed explicit SPEC (`X` with no comma, `X,2024-13-01`) ends in a ValueError traceback (exit 1, nothing fetched); I2 named it (05 Connectivity). It fails closed. A named FAIL reason is optional.

## I2 audit (build vs plan)
- Files: `git diff --stat 75870bc 1cd0e7a` lists ccbot/realtest.py, scripts/fetch_real_data.py, tests/test_fetch_real_data.py (new), tests/test_realtest.py, plus work/149/05 and the log. `git diff --stat 75870bc 1cd0e7a -- ccbot/bot.py ccbot/rules.py ccbot/screen.py ccbot/costs.py ccbot/expiries.py ccbot/pricing.py ccbot/missing.py config/ data/ scripts/probe_guardrails.py` prints nothing. Matches 04 "Not changed".
- scripts/fetch_real_data.py against 04 Files 1, line by line: PUT_VALUE with source comment, DTB3_URL, DTB3_HEADER; `_norm_sql` (strip, `removesuffix(";")`, strip); `sql(..., strict=False)` with status/echo/rows checks raising `unexpected response: ...` and the old L58 check unchanged after it; `paged(..., strict)`; calls block now under `if not (opath.exists() and not force):` with the query literal unchanged (v5 passes); `fetch_puts` with its own exists-check, strict pages, strict COUNT per chunk, 0-row rule, no 0-row file; `parse_dtb3` / `fetch_rates` (`.part` + rename via `write`, print line); `_calls_dates`, `_verify_dates` (yearly = first date per year, last); `verify_pair` rules (i)-(v) in order; `verify_puts` lines and exit codes; `main` handles `--verify-puts` right after `parse_args`, rates after the ticker loop, `DTB3` in failed, SOURCES `dtb3`. Docstring covers puts, rates, verify forms, 0-row rule, repo root. All as planned.
- ccbot/realtest.py against 04 Files 2: PUT_VALUE, four REALTEST_MISSING rows with 03's texts, docstring lines; `load_ticker` options block: column check, whole-value `== "Call"` filter, warning, nothing else changed; `PutData` (no numeric default); `load_puts` with the literal `root / "puts" / f"{tk}.csv.gz"`; `put_feasibility` with C2's key and the partition `assert`; `main` branch after `tks` and before the SPY append (C1), returns before `run()`. As planned.
- Item 062: `put_feasibility` calls the bot's own `expiries.pick_expiry(d, monthly, tuple(cfg["monthly_dte"]), cfg["monthly_slack_days"])` and `pricing.pick_strike(..., -cfg["target_delta"], tuple(cfg["tolerance"]))` with `monthly` from `third_fridays` as realtest's own `_pick`. Holds.
- 001: no rule the person follows changes; no 001 text or request needed.
- F-2 (item 059, RI-012), FAIL: `verify_pair` sorts exceptions by text: `isinstance(e, RuntimeError) and str(e).startswith(UNEXPECTED)` keeps the message, anything else becomes `request failed: <class>`. No test has the prefix inside other text. test_verify_request_failed uses `RuntimeError("failed after 6 tries: x")` and `b"not json"`, neither of which contains `unexpected response: `. My mutant i3-unexp-substring (`str(e).startswith(UNEXPECTED)` -> `UNEXPECTED in str(e)`) SURVIVED (0 failed of 45 ids, run below). 05 marks the related survivor fr024 (drop `isinstance`) equivalent by reasoning. The rule is "without one the item FAILs". Needed: a test where a RuntimeError's text holds `unexpected response: ` after other text (e.g. `get` raising `RuntimeError("failed after 6 tries: ...unexpected response: x")`), which must give `request failed: RuntimeError`. A non-RuntimeError whose text starts with the prefix would also cover fr024. The other text checks are whole-value equality with in-text negatives: status `!= "Success"`; echo equality after one normalisation, with the `"<q>;;"` negative in v10b; `call_put == "Call"`, with `'call'` (f8) and `Call_Put` column (f8); `vals != [PUT_VALUE]`, with `'P'` and `['Call', 'Put']` (f2); verify value set, with `['Call', 'Put', 'put']` (v2). Those are fine.
- F-1 follow-on for I2: once I1 picks a fix, the two `main` `--check 05` runs must exit 0.
- Connectivity, re-done by grep at 1cd0e7a: `_norm_sql` <- sql (L97); `_calls_rows` <- fetch_puts (L215); `fetch_puts` <- fetch_ticker (L186); `parse_dtb3` <- fetch_rates (L260) <- main (L375); `_calls_dates` <- `_verify_dates` (L279) <- verify_puts (L330) <- main (L356-357); `verify_pair` <- verify_puts (L336); realtest `load_puts`/`put_feasibility` <- main (L960, L968); REALTEST_MISSING `options_call_put` L205, `puts_empty`/`puts_call_put` L262-272. No TODO/FIXME. `PutData.warnings` has no reader in this item (05 names it as 147's); f3 pins its text.
- Grep reasons in 05: I re-ran the missing-data grep on ccbot/ at 75870bc and 1cd0e7a with line numbers removed: 38 and 38 lines, `diff` exit 0. scripts/fetch_real_data.py: 2 hits, L26 (docstring "0 written rows") and L384 `return 1 if failed else 0` (unchanged exit code). Same as 05.
- RI-002 put-back (I3 step 3, in my mutant runs, never in the repo): putting back `d.get("rows") or []` on the strict path (i3-ri002-rows-default) fails test_strict_echo_show_tables; treating "." as a value (i3-ri002-dtb3-dot-zero) fails 2 tests; defaulting a missing puts call_put column to `[PUT_VALUE]` fails test_load_puts_bad_values; defaulting a missing calls call_put column to "Call" fails 2 tests. All KILLED.
- RI-001 feasibility re-run: test_real_bac_yearly_selector, test_real_options_calls_only, test_put_feasibility_worked_example, test_dtb3_skip_rule: `4 passed in 11.57s`. The selector run on the committed data gives BAC yearly 8 dates (2019-05-10, 2020-01-06, 2021-01-01, 2022-01-03, 2023-01-02, 2024-01-01, 2025-01-01, 2026-01-01), the 7 `last` names 2026-11-12, `KGC,last` -> `no calls dates for KGC`, total 16 pairs. That matches 05's VPS line "PASS (16 pairs)" and 03's "16 with a 2019 snapshot".
- `--put-feasibility` on the committed data (`--tickers BMY,VZ,BAC,CSX,OXY,USB,MDLZ,PFE,KGC --out <scratch>/feas-out`): header line plus 9 `<T> n/a: puts: not supplied` lines, exit 0, `ls <scratch>/feas-out` -> `No such file or directory`.

## Tests re-run (output)
Full suite at 1cd0e7a in my worktree `head` (`python3 -m pytest -q -p no:cacheprovider`, with the item-107 variables), last lines as printed:
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1984 passed, 1 skipped in 308.18s (0:05:08)
```
Same counts as 05's `Suite:` line (1 failed, 1984 passed, 1 skipped). The one failure is the known baseline. The check_pipeline lines it names are `I3 FAIL: 122` and `LOOP LIMIT: 122 (round 4: I2, I3; no ... line in request.md for round(s) 4; item 130)` (122, person-parked). Item lines from the same output: `149: in progress (FULL: next 06)`, `INCOMPLETE: none`, `UNTRACKED CHANGE: none`, `STASH: none`, `SKIPPED: none`. So 05's `INCOMPLETE: 149` is gone at 1cd0e7a.

Oldest Python (RI-008): python3.10 is not on PATH; python3.11 is (`/usr/bin/python3.11`). `tests/test_safety.py -k oldest` ran and passed under python3.11 (`1 passed, 8 deselected in 0.21s`); it did not skip.

check_handoff (re-run 2026-12-11):
```
$ python3 scripts/check_handoff.py 149
sources count (unique URLs in 01-research.md): 17
fact-check rows: 79
totals line: 79 rows -> 69 as-is, 9 fixed, 1 removed
PASS
exit 0
```

Mutants: my own `scripts/mutants.py` runs at 1cd0e7a (it holds build afbdc41, tests 2d07b5b and the whole 05). The rows are my own JSON in /tmp/scratchpad/i3-149-r1-kw8zksgf/rows/: a check of F-2 (the text classifier), the RI-002 put-back defaults, the feasibility window edges, and two 04 ids rebuilt on my own (m-norm-all-semicolons as i3-norm-rstrip, m-count-check-removed as i3-count-check-off). I2's 7 runs (109 + 6 x 12 + 13 rows) are not repeated here; their ROWS lines are quoted in 05, not in this file. Item-107 check:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i3-149-r1-kw8zksgf/pyc-u9huw3f0 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratchpad/i3-149-r1-kw8zksgf/pyc-u9huw3f0
```

Run 1 (01:49:02-01:49:25 UTC): `python3 scripts/mutants.py --ref 1cd0e7a --rows /tmp/scratchpad/i3-149-r1-kw8zksgf/rows/rows_fr.json --paths tests/test_fetch_real_data.py --scratch /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr --timeout 300`, whole output:
```
SCRATCH created /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr
REF 1cd0e7a = 1cd0e7aa11864976f87f4ec0305dedae9320a2d6
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 1cd0e7aa1186:pyproject.toml
FILE scripts/fetch_real_data.py sha256 85ef450e53e7c5ba608809148f8a2e4fdf1b91538750dde9c7c575b8166f5a3f == 1cd0e7aa1186:scripts/fetch_real_data.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 1cd0e7aa1186:tests/conftest.py
FILE tests/test_fetch_real_data.py sha256 e0b19a5164d674a736bb671a004891ff6ca11ede11961e3cf85a95637734c000 == 1cd0e7aa1186:tests/test_fetch_real_data.py
CLEAN 0 lines
SELECT tests/test_fetch_real_data.py
ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr/tmpo5b0jsma/pyc-base-a9svqa02
BASE exit 0 | 45 ids | 1cd0e7aa1186 | 45 passed, 0 skipped
i3-unexp-substring SURVIVED | 0 failed of 45 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr/tmpo5b0jsma/pyc-0-7m7br3vs
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
i3-ri002-rows-default KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr/tmpo5b0jsma/pyc-1-vpm0jifz
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
i3-norm-rstrip KILLED | 1 failed of 45 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr/tmpo5b0jsma/pyc-2-mptbnesf
    FAILED tests.test_fetch_real_data::test_echo_normalisation
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
i3-ri002-dtb3-dot-zero KILLED | 2 failed of 45 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr/tmpo5b0jsma/pyc-3-abygteyt
    FAILED tests.test_fetch_real_data::test_dtb3_skip_rule
    FAILED tests.test_fetch_real_data::test_dtb3_zero_rows
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
i3-count-check-off KILLED | 4 failed of 45 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-fr/tmpo5b0jsma/pyc-4-nm4_rawc
    FAILED tests.test_fetch_real_data::test_calls_query_unchanged
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[2]
    FAILED tests.test_fetch_real_data::test_chunk_count_mismatch[4]
    FAILED tests.test_fetch_real_data::test_puts_own_exists_check
RESTORED scripts/fetch_real_data.py sha256 85ef450e53e7
ROWS 5
runner exit 0
```

Mutant base: 45 ids at 1cd0e7aa1186
Mutant rows: 5

| Id | Mutation | Result | Failed ids | Expected |
|---|---|---|---|---|
| i3-unexp-substring | scripts/fetch_real_data.py `str(e).startswith(UNEXPECTED)` -> `UNEXPECTED in str(e)` | SURVIVED | none | KILLED by a negative test with the prefix inside other text (item 059): missing, F-2 |
| i3-ri002-rows-default | scripts/fetch_real_data.py strict `d.get("rows")` -> `d.get("rows") or []` | KILLED | test_strict_echo_show_tables | KILLED (RI-002 put-back) |
| i3-norm-rstrip | scripts/fetch_real_data.py `removesuffix(";")` -> `rstrip(";")` (04 m-norm-all-semicolons) | KILLED | test_echo_normalisation | KILLED (v10b) |
| i3-ri002-dtb3-dot-zero | scripts/fetch_real_data.py `f[1] in ("", ".")` -> `f[1] == ""` | KILLED | test_dtb3_skip_rule, test_dtb3_zero_rows | KILLED (RI-002 put-back) |
| i3-count-check-off | scripts/fetch_real_data.py COUNT query -> `len(part)` (04 m-count-check-removed) | KILLED | test_calls_query_unchanged, test_chunk_count_mismatch[2], test_chunk_count_mismatch[4], test_puts_own_exists_check | KILLED (v18) |

Run 2 (01:49:28-01:52:17 UTC): `python3 scripts/mutants.py --ref 1cd0e7a --rows /tmp/scratchpad/i3-149-r1-kw8zksgf/rows/rows_rt.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt --timeout 400`, whole output:
```
SCRATCH created /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt
REF 1cd0e7a = 1cd0e7aa11864976f87f4ec0305dedae9320a2d6
FILE ccbot/realtest.py sha256 654dca61b5e362f6569dfa7cde8539323a7cc5bc6b26bae3c62fe283ca2b51fc == 1cd0e7aa1186:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 1cd0e7aa1186:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 1cd0e7aa1186:tests/conftest.py
FILE tests/test_realtest.py sha256 dce1ffaedf348f653020f5e8a91cdc2c285206b5fc0f3365987d81e73bdaf6f1 == 1cd0e7aa1186:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt/tmpfb6ys4pg/pyc-base-byz5orev
BASE exit 0 | 70 ids | 1cd0e7aa1186 | 70 passed, 0 skipped
i3-feas-upper-drop KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt/tmpfb6ys4pg/pyc-0-vzvyv5s7
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
i3-feas-lower-drop KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt/tmpfb6ys4pg/pyc-1-nfzq319e
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 654dca61b5e3
i3-ri002-puts-nocol-default KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt/tmpfb6ys4pg/pyc-2-_263veic
    FAILED tests.test_realtest::test_load_puts_bad_values
RESTORED ccbot/realtest.py sha256 654dca61b5e3
i3-ri002-calls-nocol-default KILLED | 2 failed of 70 ids | ENV True /tmp/scratchpad/i3-149-r1-kw8zksgf/mut-rt/tmpfb6ys4pg/pyc-3-82e0qfen
    FAILED tests.test_realtest::test_drop_input[options_call_put]
    FAILED tests.test_realtest::test_options_without_call_put
RESTORED ccbot/realtest.py sha256 654dca61b5e3
ROWS 4
runner exit 0
```

Mutant base: 70 ids at 1cd0e7aa1186
Mutant rows: 4

| Id | Mutation | Result | Failed ids | Expected |
|---|---|---|---|---|
| i3-feas-upper-drop | ccbot/realtest.py `start <= d <= td.close.index[-1]` -> `start <= d` | KILLED | test_put_feasibility_worked_example | KILLED (last-close leg) |
| i3-feas-lower-drop | ccbot/realtest.py `start <= d <= td.close.index[-1]` -> `d <= td.close.index[-1]` | KILLED | test_put_feasibility_worked_example | KILLED (start edge) |
| i3-ri002-puts-nocol-default | ccbot/realtest.py `else []` -> `else [PUT_VALUE]` (missing puts call_put read as all puts) | KILLED | test_load_puts_bad_values | KILLED (f2b) |
| i3-ri002-calls-nocol-default | ccbot/realtest.py missing call_put column: `raise ValueError(...)` -> `oc = oc.assign(call_put="Call")` | KILLED | test_drop_input[options_call_put], test_options_without_call_put | KILLED (f8, RI-002 put-back) |

### Compound checks: --check on 05 (item 125)
Each of 04's 9 Compound checks targets, run in the main checkout at 1cd0e7a (clean tree), whole output. Seven exit 0. The two `main` targets exit 1 (F-1):
```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py sql --check work/149/05-build-report.md
sql/or@+8.1:swap "deadline exceeded" not in str(d.get("query_execution_message")) or i == tries - 1
sql/opnd@+8.1:drop "deadline exceeded" not in str(d.get("query_execution_message"))
sql/cmp@+8.1:in "deadline exceeded" not in str(d.get("query_execution_message"))
sql/call@+8.1:drop str(d.get("query_execution_message"))
sql/opnd@+8.2:drop i == tries - 1
sql/cmp@+8.2:ne i == tries - 1
sql/cmp@+8.2:le i == tries - 1
sql/cmp@+8.2:ge i == tries - 1
sql/test@+12.1:negate strict
sql/call@+13.1:drop str(d.get("sql_query"))
sql/cmp@+14.1:eq st != "Success"
sql/cmp@+16.1:eq _norm_sql(echo) != _norm_sql(q)
sql/cmp@+16.1:lt _norm_sql(echo) != _norm_sql(q)
sql/cmp@+16.1:gt _norm_sql(echo) != _norm_sql(q)
sql/not@+18.1:drop not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/and@+18.1:swap isinstance(rows, list) and all(isinstance(r, dict) for r in rows)
sql/opnd@+18.1:drop isinstance(rows, list)
sql/opnd@+18.2:drop all(isinstance(r, dict) for r in rows)
sql/cmp@+20.1:in d.get("query_execution_status") not in ("Success", "RowLimit")
sql/or@+23.1:swap d.get("rows", []) or []
sql/opnd@+23.1:drop d.get("rows", [])
sql/opnd@+23.2:drop []
NOT LISTED other-call 25
NOT LISTED subscript 1
NOT LISTED binop 7
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 22
CHECK 22 of 22 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py verify_pair --check work/149/05-build-report.md
verify_pair/and@+7.1:swap isinstance(e, RuntimeError) and str(e).startswith(UNEXPECTED)
verify_pair/opnd@+7.1:drop isinstance(e, RuntimeError)
verify_pair/opnd@+7.2:drop str(e).startswith(UNEXPECTED)
verify_pair/call@+7.1:lstrip str(e).startswith(UNEXPECTED)
verify_pair/call@+7.2:drop str(e)
verify_pair/call@+8.1:drop str(e)
verify_pair/not@+11.1:drop not rows
verify_pair/test@+13.1:negate any(set(r) != VERIFY_KEYS for r in rows)
verify_pair/cmp@+13.1:eq set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:lt set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:gt set(r) != VERIFY_KEYS
verify_pair/cmp@+16.1:eq set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:lt set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:gt set(g) != {"Call", PUT_VALUE}
verify_pair/call@+21.1:drop float(g[cp]["dmin"])
verify_pair/call@+21.2:drop float(g[cp]["dmax"])
verify_pair/and@+22.1:swap math.isfinite(lo) and math.isfinite(hi)
verify_pair/opnd@+22.1:drop math.isfinite(lo)
verify_pair/opnd@+22.2:drop math.isfinite(hi)
verify_pair/not@+25.1:drop not ok
verify_pair/cmp@+29.1:le clo < 0
verify_pair/cmp@+29.1:ge clo < 0
verify_pair/cmp@+31.1:ge chi > 1
verify_pair/cmp@+31.1:le chi > 1
verify_pair/cmp@+33.1:ge phi > 0
verify_pair/cmp@+33.1:le phi > 0
verify_pair/cmp@+35.1:le plo < -1
verify_pair/cmp@+35.1:ge plo < -1
NOT LISTED other-call 15
NOT LISTED subscript 16
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 28
CHECK 28 of 28 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py fetch_puts --check work/149/05-build-report.md
fetch_puts/and@+4.1:swap ppath.exists() and not force
fetch_puts/opnd@+4.1:drop ppath.exists()
fetch_puts/opnd@+4.2:drop not force
fetch_puts/not@+4.1:drop not force
fetch_puts/call@+12.1:drop int(sql("options", f"SELECT COUNT(*) AS n FROM option_chain {where}", strict=True)[0]["n"])
fetch_puts/cmp@+13.1:eq n != len(part)
fetch_puts/cmp@+13.1:lt n != len(part)
fetch_puts/cmp@+13.1:gt n != len(part)
fetch_puts/test@+17.1:negate rows
fetch_puts/cmp@+21.1:ge calls > 0
fetch_puts/cmp@+21.1:le calls > 0
NOT LISTED other-call 15
NOT LISTED subscript 2
NOT LISTED binop 4
NOT LISTED augassign 1
NOT LISTED int-constant 3
CONJUNCTS 11
CHECK 11 of 11 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py parse_dtb3 --check work/149/05-build-report.md
parse_dtb3/cmp@+4.1:eq lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:lt lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:gt lines[0] != DTB3_HEADER
parse_dtb3/not@+8.1:drop not ln
parse_dtb3/cmp@+11.1:eq len(f) != 2
parse_dtb3/cmp@+11.1:lt len(f) != 2
parse_dtb3/cmp@+11.1:gt len(f) != 2
parse_dtb3/not@+17.1:drop not d > prev
parse_dtb3/cmp@+17.1:ge d > prev
parse_dtb3/cmp@+17.1:le d > prev
parse_dtb3/cmp@+20.1:not-in f[1] in ("", ".")
parse_dtb3/call@+24.1:drop float(f[1])
parse_dtb3/not@+27.1:drop not ok
parse_dtb3/not@+30.1:drop not rows
NOT LISTED other-call 14
NOT LISTED subscript 13
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 16
CONJUNCTS 14
CHECK 14 of 14 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py main --check work/149/05-build-report.md
main/test@+8.1:negate a.verify_puts
main/not@+13.1:drop not sch.exists()
main/or@+16.1:swap not bxm.exists() or a.force
main/opnd@+16.1:drop not bxm.exists()
main/not@+16.1:drop not bxm.exists()
main/opnd@+16.2:drop a.force
main/call@+20.1:drop t.strip()
main/call@+20.2:drop t.strip()
main/test@+35.1:negate failed
main/test@+36.1:negate failed
NOT LISTED other-call 32
NOT LISTED subscript 0
NOT LISTED binop 4
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 10
UNKNOWN main/test@+10.1:negate
UNKNOWN main/test@+11.1:negate
UNKNOWN main/and@+24.1:swap
UNKNOWN main/opnd@+24.1:drop
UNKNOWN main/cmp@+24.1:in
UNKNOWN main/opnd@+24.2:drop
CHECK 10 of 10 listed covered, 0 missing, 6 unknown
(exit 1)
$ python3 scripts/conjuncts.py ccbot/realtest.py load_ticker --lines 199-229 --check work/149/05-build-report.md
load_ticker/cmp@+52.1:is-not oc is None
load_ticker/not@+55.1:drop not oc.empty
load_ticker/cmp@+56.1:in "call_put" not in oc.columns
load_ticker/cmp@+58.1:ne oc["call_put"] == "Call"
load_ticker/call@+59.1:drop int((~calls).sum())
load_ticker/test@+60.1:negate n_other
load_ticker/cmp@+72.1:ge oc.iv > 0
load_ticker/cmp@+72.1:le oc.iv > 0
load_ticker/call@+73.1:drop int((~good).sum())
load_ticker/test@+74.1:negate dropped
load_ticker/cmp@+77.1:ge oc.ask > 0
load_ticker/cmp@+77.1:le oc.ask > 0
load_ticker/cmp@+77.2:gt oc.bid >= 0
load_ticker/cmp@+77.2:lt oc.bid >= 0
load_ticker/cmp@+77.3:gt oc.ask >= oc.bid
load_ticker/cmp@+77.3:lt oc.ask >= oc.bid
NOT LISTED other-call 30
NOT LISTED subscript 13
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 16
CHECK 16 of 16 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py ccbot/realtest.py load_puts --check work/149/05-build-report.md
load_puts/cmp@+6.1:is-not pt is None
load_puts/test@+8.1:negate pt.empty
load_puts/cmp@+10.1:not-in "call_put" in pt.columns
load_puts/cmp@+11.1:eq vals != [PUT_VALUE]
load_puts/cmp@+11.1:lt vals != [PUT_VALUE]
load_puts/cmp@+11.1:gt vals != [PUT_VALUE]
load_puts/cmp@+23.1:ge pt.iv > 0
load_puts/cmp@+23.1:le pt.iv > 0
load_puts/call@+24.1:drop int((~good).sum())
load_puts/test@+25.1:negate dropped
load_puts/cmp@+28.1:ge pt.ask > 0
load_puts/cmp@+28.1:le pt.ask > 0
load_puts/cmp@+28.2:gt pt.bid >= 0
load_puts/cmp@+28.2:lt pt.bid >= 0
load_puts/cmp@+28.3:gt pt.ask >= pt.bid
load_puts/cmp@+28.3:lt pt.ask >= pt.bid
load_puts/cmp@+29.1:ge pt.delta > 0
load_puts/cmp@+29.1:le pt.delta > 0
load_puts/call@+30.1:drop int(pos.sum())
load_puts/test@+31.1:negate n_pos
NOT LISTED other-call 37
NOT LISTED subscript 14
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 20
CHECK 20 of 20 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py ccbot/realtest.py put_feasibility --check work/149/05-build-report.md
put_feasibility/cmp@+7.1:lt start <= d <= td.close.index[-1]
put_feasibility/cmp@+7.1:gt start <= d <= td.close.index[-1]
put_feasibility/cmp@+7.2:lt start <= d <= td.close.index[-1]
put_feasibility/cmp@+7.2:gt start <= d <= td.close.index[-1]
put_feasibility/cmp@+12.1:in d not in closes
put_feasibility/or@+18.1:swap picked is None or picked[0] not in set(g.expiration)
put_feasibility/opnd@+18.1:drop picked is None
put_feasibility/cmp@+18.1:is-not picked is None
put_feasibility/opnd@+18.2:drop picked[0] not in set(g.expiration)
put_feasibility/cmp@+18.2:in picked[0] not in set(g.expiration)
put_feasibility/cmp@+21.1:ne g.expiration == picked[0]
put_feasibility/cmp@+21.1:le g.expiration == picked[0]
put_feasibility/cmp@+21.1:ge g.expiration == picked[0]
put_feasibility/cmp@+21.2:ge g.bid > 0.0
put_feasibility/cmp@+21.2:le g.bid > 0.0
put_feasibility/cmp@+23.1:is-not s is None
put_feasibility/cmp@+25.1:ne c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+25.1:le c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+25.1:ge c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/call@+27.1:drop str(tried[0])
put_feasibility/test@+27.1:negate tried
put_feasibility/call@+27.2:drop str(tried[-1])
put_feasibility/test@+27.2:negate tried
NOT LISTED other-call 16
NOT LISTED subscript 23
NOT LISTED binop 7
NOT LISTED augassign 3
NOT LISTED int-constant 15
CONJUNCTS 23
CHECK 23 of 23 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py ccbot/realtest.py main --check work/149/05-build-report.md
main/test@+10.1:negate a.tickers
main/test@+11.1:negate a.put_feasibility
main/and@+24.1:swap "SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()
main/opnd@+24.1:drop "SPY" not in tks
main/cmp@+24.1:in "SPY" not in tks
main/opnd@+24.2:drop (Path(a.data) / "prices" / "SPY.csv").exists()
NOT LISTED other-call 32
NOT LISTED subscript 13
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 8
CONJUNCTS 6
UNKNOWN main/test@+8.1:negate
UNKNOWN main/not@+13.1:drop
UNKNOWN main/or@+16.1:swap
UNKNOWN main/opnd@+16.1:drop
UNKNOWN main/not@+16.1:drop
UNKNOWN main/opnd@+16.2:drop
UNKNOWN main/call@+20.1:drop
UNKNOWN main/call@+20.2:drop
UNKNOWN main/test@+35.1:negate
UNKNOWN main/test@+36.1:negate
CHECK 6 of 6 listed covered, 0 missing, 10 unknown
(exit 1)
```

### Compound checks: --check on this 06 (item 125)
The same 9 commands with `--check work/149/06-verification.md`, run after this file was written, whole output. My tables carry runner ids, not conjunct keys. So every key is MISSING here and each run exits 1. Coverage is 05's (above); this run shows that nothing in this 06 is read as a key row or as UNKNOWN:
```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py sql --check work/149/06-verification.md
sql/or@+8.1:swap "deadline exceeded" not in str(d.get("query_execution_message")) or i == tries - 1
sql/opnd@+8.1:drop "deadline exceeded" not in str(d.get("query_execution_message"))
sql/cmp@+8.1:in "deadline exceeded" not in str(d.get("query_execution_message"))
sql/call@+8.1:drop str(d.get("query_execution_message"))
sql/opnd@+8.2:drop i == tries - 1
sql/cmp@+8.2:ne i == tries - 1
sql/cmp@+8.2:le i == tries - 1
sql/cmp@+8.2:ge i == tries - 1
sql/test@+12.1:negate strict
sql/call@+13.1:drop str(d.get("sql_query"))
sql/cmp@+14.1:eq st != "Success"
sql/cmp@+16.1:eq _norm_sql(echo) != _norm_sql(q)
sql/cmp@+16.1:lt _norm_sql(echo) != _norm_sql(q)
sql/cmp@+16.1:gt _norm_sql(echo) != _norm_sql(q)
sql/not@+18.1:drop not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/and@+18.1:swap isinstance(rows, list) and all(isinstance(r, dict) for r in rows)
sql/opnd@+18.1:drop isinstance(rows, list)
sql/opnd@+18.2:drop all(isinstance(r, dict) for r in rows)
sql/cmp@+20.1:in d.get("query_execution_status") not in ("Success", "RowLimit")
sql/or@+23.1:swap d.get("rows", []) or []
sql/opnd@+23.1:drop d.get("rows", [])
sql/opnd@+23.2:drop []
NOT LISTED other-call 25
NOT LISTED subscript 1
NOT LISTED binop 7
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 22
MISSING sql/or@+8.1:swap
MISSING sql/opnd@+8.1:drop
MISSING sql/cmp@+8.1:in
MISSING sql/call@+8.1:drop
MISSING sql/opnd@+8.2:drop
MISSING sql/cmp@+8.2:ne
MISSING sql/cmp@+8.2:le
MISSING sql/cmp@+8.2:ge
MISSING sql/test@+12.1:negate
MISSING sql/call@+13.1:drop
MISSING sql/cmp@+14.1:eq
MISSING sql/cmp@+16.1:eq
MISSING sql/cmp@+16.1:lt
MISSING sql/cmp@+16.1:gt
MISSING sql/not@+18.1:drop
MISSING sql/and@+18.1:swap
MISSING sql/opnd@+18.1:drop
MISSING sql/opnd@+18.2:drop
MISSING sql/cmp@+20.1:in
MISSING sql/or@+23.1:swap
MISSING sql/opnd@+23.1:drop
MISSING sql/opnd@+23.2:drop
CHECK 0 of 22 listed covered, 22 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py verify_pair --check work/149/06-verification.md
verify_pair/and@+7.1:swap isinstance(e, RuntimeError) and str(e).startswith(UNEXPECTED)
verify_pair/opnd@+7.1:drop isinstance(e, RuntimeError)
verify_pair/opnd@+7.2:drop str(e).startswith(UNEXPECTED)
verify_pair/call@+7.1:lstrip str(e).startswith(UNEXPECTED)
verify_pair/call@+7.2:drop str(e)
verify_pair/call@+8.1:drop str(e)
verify_pair/not@+11.1:drop not rows
verify_pair/test@+13.1:negate any(set(r) != VERIFY_KEYS for r in rows)
verify_pair/cmp@+13.1:eq set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:lt set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:gt set(r) != VERIFY_KEYS
verify_pair/cmp@+16.1:eq set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:lt set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:gt set(g) != {"Call", PUT_VALUE}
verify_pair/call@+21.1:drop float(g[cp]["dmin"])
verify_pair/call@+21.2:drop float(g[cp]["dmax"])
verify_pair/and@+22.1:swap math.isfinite(lo) and math.isfinite(hi)
verify_pair/opnd@+22.1:drop math.isfinite(lo)
verify_pair/opnd@+22.2:drop math.isfinite(hi)
verify_pair/not@+25.1:drop not ok
verify_pair/cmp@+29.1:le clo < 0
verify_pair/cmp@+29.1:ge clo < 0
verify_pair/cmp@+31.1:ge chi > 1
verify_pair/cmp@+31.1:le chi > 1
verify_pair/cmp@+33.1:ge phi > 0
verify_pair/cmp@+33.1:le phi > 0
verify_pair/cmp@+35.1:le plo < -1
verify_pair/cmp@+35.1:ge plo < -1
NOT LISTED other-call 15
NOT LISTED subscript 16
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 28
MISSING verify_pair/and@+7.1:swap
MISSING verify_pair/opnd@+7.1:drop
MISSING verify_pair/opnd@+7.2:drop
MISSING verify_pair/call@+7.1:lstrip
MISSING verify_pair/call@+7.2:drop
MISSING verify_pair/call@+8.1:drop
MISSING verify_pair/not@+11.1:drop
MISSING verify_pair/test@+13.1:negate
MISSING verify_pair/cmp@+13.1:eq
MISSING verify_pair/cmp@+13.1:lt
MISSING verify_pair/cmp@+13.1:gt
MISSING verify_pair/cmp@+16.1:eq
MISSING verify_pair/cmp@+16.1:lt
MISSING verify_pair/cmp@+16.1:gt
MISSING verify_pair/call@+21.1:drop
MISSING verify_pair/call@+21.2:drop
MISSING verify_pair/and@+22.1:swap
MISSING verify_pair/opnd@+22.1:drop
MISSING verify_pair/opnd@+22.2:drop
MISSING verify_pair/not@+25.1:drop
MISSING verify_pair/cmp@+29.1:le
MISSING verify_pair/cmp@+29.1:ge
MISSING verify_pair/cmp@+31.1:ge
MISSING verify_pair/cmp@+31.1:le
MISSING verify_pair/cmp@+33.1:ge
MISSING verify_pair/cmp@+33.1:le
MISSING verify_pair/cmp@+35.1:le
MISSING verify_pair/cmp@+35.1:ge
CHECK 0 of 28 listed covered, 28 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py fetch_puts --check work/149/06-verification.md
fetch_puts/and@+4.1:swap ppath.exists() and not force
fetch_puts/opnd@+4.1:drop ppath.exists()
fetch_puts/opnd@+4.2:drop not force
fetch_puts/not@+4.1:drop not force
fetch_puts/call@+12.1:drop int(sql("options", f"SELECT COUNT(*) AS n FROM option_chain {where}", strict=True)[0]["n"])
fetch_puts/cmp@+13.1:eq n != len(part)
fetch_puts/cmp@+13.1:lt n != len(part)
fetch_puts/cmp@+13.1:gt n != len(part)
fetch_puts/test@+17.1:negate rows
fetch_puts/cmp@+21.1:ge calls > 0
fetch_puts/cmp@+21.1:le calls > 0
NOT LISTED other-call 15
NOT LISTED subscript 2
NOT LISTED binop 4
NOT LISTED augassign 1
NOT LISTED int-constant 3
CONJUNCTS 11
MISSING fetch_puts/and@+4.1:swap
MISSING fetch_puts/opnd@+4.1:drop
MISSING fetch_puts/opnd@+4.2:drop
MISSING fetch_puts/not@+4.1:drop
MISSING fetch_puts/call@+12.1:drop
MISSING fetch_puts/cmp@+13.1:eq
MISSING fetch_puts/cmp@+13.1:lt
MISSING fetch_puts/cmp@+13.1:gt
MISSING fetch_puts/test@+17.1:negate
MISSING fetch_puts/cmp@+21.1:ge
MISSING fetch_puts/cmp@+21.1:le
CHECK 0 of 11 listed covered, 11 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py parse_dtb3 --check work/149/06-verification.md
parse_dtb3/cmp@+4.1:eq lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:lt lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:gt lines[0] != DTB3_HEADER
parse_dtb3/not@+8.1:drop not ln
parse_dtb3/cmp@+11.1:eq len(f) != 2
parse_dtb3/cmp@+11.1:lt len(f) != 2
parse_dtb3/cmp@+11.1:gt len(f) != 2
parse_dtb3/not@+17.1:drop not d > prev
parse_dtb3/cmp@+17.1:ge d > prev
parse_dtb3/cmp@+17.1:le d > prev
parse_dtb3/cmp@+20.1:not-in f[1] in ("", ".")
parse_dtb3/call@+24.1:drop float(f[1])
parse_dtb3/not@+27.1:drop not ok
parse_dtb3/not@+30.1:drop not rows
NOT LISTED other-call 14
NOT LISTED subscript 13
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 16
CONJUNCTS 14
MISSING parse_dtb3/cmp@+4.1:eq
MISSING parse_dtb3/cmp@+4.1:lt
MISSING parse_dtb3/cmp@+4.1:gt
MISSING parse_dtb3/not@+8.1:drop
MISSING parse_dtb3/cmp@+11.1:eq
MISSING parse_dtb3/cmp@+11.1:lt
MISSING parse_dtb3/cmp@+11.1:gt
MISSING parse_dtb3/not@+17.1:drop
MISSING parse_dtb3/cmp@+17.1:ge
MISSING parse_dtb3/cmp@+17.1:le
MISSING parse_dtb3/cmp@+20.1:not-in
MISSING parse_dtb3/call@+24.1:drop
MISSING parse_dtb3/not@+27.1:drop
MISSING parse_dtb3/not@+30.1:drop
CHECK 0 of 14 listed covered, 14 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py main --check work/149/06-verification.md
main/test@+8.1:negate a.verify_puts
main/not@+13.1:drop not sch.exists()
main/or@+16.1:swap not bxm.exists() or a.force
main/opnd@+16.1:drop not bxm.exists()
main/not@+16.1:drop not bxm.exists()
main/opnd@+16.2:drop a.force
main/call@+20.1:drop t.strip()
main/call@+20.2:drop t.strip()
main/test@+35.1:negate failed
main/test@+36.1:negate failed
NOT LISTED other-call 32
NOT LISTED subscript 0
NOT LISTED binop 4
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 10
MISSING main/test@+8.1:negate
MISSING main/not@+13.1:drop
MISSING main/or@+16.1:swap
MISSING main/opnd@+16.1:drop
MISSING main/not@+16.1:drop
MISSING main/opnd@+16.2:drop
MISSING main/call@+20.1:drop
MISSING main/call@+20.2:drop
MISSING main/test@+35.1:negate
MISSING main/test@+36.1:negate
CHECK 0 of 10 listed covered, 10 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py ccbot/realtest.py load_ticker --lines 199-229 --check work/149/06-verification.md
load_ticker/cmp@+52.1:is-not oc is None
load_ticker/not@+55.1:drop not oc.empty
load_ticker/cmp@+56.1:in "call_put" not in oc.columns
load_ticker/cmp@+58.1:ne oc["call_put"] == "Call"
load_ticker/call@+59.1:drop int((~calls).sum())
load_ticker/test@+60.1:negate n_other
load_ticker/cmp@+72.1:ge oc.iv > 0
load_ticker/cmp@+72.1:le oc.iv > 0
load_ticker/call@+73.1:drop int((~good).sum())
load_ticker/test@+74.1:negate dropped
load_ticker/cmp@+77.1:ge oc.ask > 0
load_ticker/cmp@+77.1:le oc.ask > 0
load_ticker/cmp@+77.2:gt oc.bid >= 0
load_ticker/cmp@+77.2:lt oc.bid >= 0
load_ticker/cmp@+77.3:gt oc.ask >= oc.bid
load_ticker/cmp@+77.3:lt oc.ask >= oc.bid
NOT LISTED other-call 30
NOT LISTED subscript 13
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 16
MISSING load_ticker/cmp@+52.1:is-not
MISSING load_ticker/not@+55.1:drop
MISSING load_ticker/cmp@+56.1:in
MISSING load_ticker/cmp@+58.1:ne
MISSING load_ticker/call@+59.1:drop
MISSING load_ticker/test@+60.1:negate
MISSING load_ticker/cmp@+72.1:ge
MISSING load_ticker/cmp@+72.1:le
MISSING load_ticker/call@+73.1:drop
MISSING load_ticker/test@+74.1:negate
MISSING load_ticker/cmp@+77.1:ge
MISSING load_ticker/cmp@+77.1:le
MISSING load_ticker/cmp@+77.2:gt
MISSING load_ticker/cmp@+77.2:lt
MISSING load_ticker/cmp@+77.3:gt
MISSING load_ticker/cmp@+77.3:lt
CHECK 0 of 16 listed covered, 16 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py ccbot/realtest.py load_puts --check work/149/06-verification.md
load_puts/cmp@+6.1:is-not pt is None
load_puts/test@+8.1:negate pt.empty
load_puts/cmp@+10.1:not-in "call_put" in pt.columns
load_puts/cmp@+11.1:eq vals != [PUT_VALUE]
load_puts/cmp@+11.1:lt vals != [PUT_VALUE]
load_puts/cmp@+11.1:gt vals != [PUT_VALUE]
load_puts/cmp@+23.1:ge pt.iv > 0
load_puts/cmp@+23.1:le pt.iv > 0
load_puts/call@+24.1:drop int((~good).sum())
load_puts/test@+25.1:negate dropped
load_puts/cmp@+28.1:ge pt.ask > 0
load_puts/cmp@+28.1:le pt.ask > 0
load_puts/cmp@+28.2:gt pt.bid >= 0
load_puts/cmp@+28.2:lt pt.bid >= 0
load_puts/cmp@+28.3:gt pt.ask >= pt.bid
load_puts/cmp@+28.3:lt pt.ask >= pt.bid
load_puts/cmp@+29.1:ge pt.delta > 0
load_puts/cmp@+29.1:le pt.delta > 0
load_puts/call@+30.1:drop int(pos.sum())
load_puts/test@+31.1:negate n_pos
NOT LISTED other-call 37
NOT LISTED subscript 14
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 20
MISSING load_puts/cmp@+6.1:is-not
MISSING load_puts/test@+8.1:negate
MISSING load_puts/cmp@+10.1:not-in
MISSING load_puts/cmp@+11.1:eq
MISSING load_puts/cmp@+11.1:lt
MISSING load_puts/cmp@+11.1:gt
MISSING load_puts/cmp@+23.1:ge
MISSING load_puts/cmp@+23.1:le
MISSING load_puts/call@+24.1:drop
MISSING load_puts/test@+25.1:negate
MISSING load_puts/cmp@+28.1:ge
MISSING load_puts/cmp@+28.1:le
MISSING load_puts/cmp@+28.2:gt
MISSING load_puts/cmp@+28.2:lt
MISSING load_puts/cmp@+28.3:gt
MISSING load_puts/cmp@+28.3:lt
MISSING load_puts/cmp@+29.1:ge
MISSING load_puts/cmp@+29.1:le
MISSING load_puts/call@+30.1:drop
MISSING load_puts/test@+31.1:negate
CHECK 0 of 20 listed covered, 20 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py ccbot/realtest.py put_feasibility --check work/149/06-verification.md
put_feasibility/cmp@+7.1:lt start <= d <= td.close.index[-1]
put_feasibility/cmp@+7.1:gt start <= d <= td.close.index[-1]
put_feasibility/cmp@+7.2:lt start <= d <= td.close.index[-1]
put_feasibility/cmp@+7.2:gt start <= d <= td.close.index[-1]
put_feasibility/cmp@+12.1:in d not in closes
put_feasibility/or@+18.1:swap picked is None or picked[0] not in set(g.expiration)
put_feasibility/opnd@+18.1:drop picked is None
put_feasibility/cmp@+18.1:is-not picked is None
put_feasibility/opnd@+18.2:drop picked[0] not in set(g.expiration)
put_feasibility/cmp@+18.2:in picked[0] not in set(g.expiration)
put_feasibility/cmp@+21.1:ne g.expiration == picked[0]
put_feasibility/cmp@+21.1:le g.expiration == picked[0]
put_feasibility/cmp@+21.1:ge g.expiration == picked[0]
put_feasibility/cmp@+21.2:ge g.bid > 0.0
put_feasibility/cmp@+21.2:le g.bid > 0.0
put_feasibility/cmp@+23.1:is-not s is None
put_feasibility/cmp@+25.1:ne c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+25.1:le c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+25.1:ge c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/call@+27.1:drop str(tried[0])
put_feasibility/test@+27.1:negate tried
put_feasibility/call@+27.2:drop str(tried[-1])
put_feasibility/test@+27.2:negate tried
NOT LISTED other-call 16
NOT LISTED subscript 23
NOT LISTED binop 7
NOT LISTED augassign 3
NOT LISTED int-constant 15
CONJUNCTS 23
MISSING put_feasibility/cmp@+7.1:lt
MISSING put_feasibility/cmp@+7.1:gt
MISSING put_feasibility/cmp@+7.2:lt
MISSING put_feasibility/cmp@+7.2:gt
MISSING put_feasibility/cmp@+12.1:in
MISSING put_feasibility/or@+18.1:swap
MISSING put_feasibility/opnd@+18.1:drop
MISSING put_feasibility/cmp@+18.1:is-not
MISSING put_feasibility/opnd@+18.2:drop
MISSING put_feasibility/cmp@+18.2:in
MISSING put_feasibility/cmp@+21.1:ne
MISSING put_feasibility/cmp@+21.1:le
MISSING put_feasibility/cmp@+21.1:ge
MISSING put_feasibility/cmp@+21.2:ge
MISSING put_feasibility/cmp@+21.2:le
MISSING put_feasibility/cmp@+23.1:is-not
MISSING put_feasibility/cmp@+25.1:ne
MISSING put_feasibility/cmp@+25.1:le
MISSING put_feasibility/cmp@+25.1:ge
MISSING put_feasibility/call@+27.1:drop
MISSING put_feasibility/test@+27.1:negate
MISSING put_feasibility/call@+27.2:drop
MISSING put_feasibility/test@+27.2:negate
CHECK 0 of 23 listed covered, 23 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py ccbot/realtest.py main --check work/149/06-verification.md
main/test@+10.1:negate a.tickers
main/test@+11.1:negate a.put_feasibility
main/and@+24.1:swap "SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()
main/opnd@+24.1:drop "SPY" not in tks
main/cmp@+24.1:in "SPY" not in tks
main/opnd@+24.2:drop (Path(a.data) / "prices" / "SPY.csv").exists()
NOT LISTED other-call 32
NOT LISTED subscript 13
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 8
CONJUNCTS 6
MISSING main/test@+10.1:negate
MISSING main/test@+11.1:negate
MISSING main/and@+24.1:swap
MISSING main/opnd@+24.1:drop
MISSING main/cmp@+24.1:in
MISSING main/opnd@+24.2:drop
CHECK 0 of 6 listed covered, 6 missing, 0 unknown
(exit 1)
```

## Tests re-run (round 2)
Full suite at 4e1c199 in my worktree `suite` (`python3 -m pytest -q -p no:cacheprovider`, with the item-107 variables, 04:35:57-04:41:25 UTC), last lines as printed:
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1987 passed, 1 skipped in 326.81s (0:05:26)
```
These are the same counts as 05's round 2 suite line (1 failed, 1987 passed, 1 skipped). The one failure is the expected baseline (items 071, 143). `check_pipeline.py` at 4e1c199 prints `I3 FAIL: 122, 149` (122 person-parked; 149 is my own round 1 FAIL, which this PASS round clears) and `LOOP LIMIT: 122 (round 4: I2, I3; ...)`. INCOMPLETE, UNTRACKED CHANGE, STASH and SKIPPED are none.

Oldest Python (RI-008): python3.10 is not on PATH; python3.11 is (`/usr/bin/python3.11`). `tests/test_safety.py -k oldest` ran under python3.11 and passed (`1 passed, 8 deselected in 0.28s`); it did not skip.

check_handoff (re-run 2026-12-11):
```
$ python3 scripts/check_handoff.py 149
sources count (unique URLs in 01-research.md): 17
fact-check rows: 79
totals line: 79 rows -> 69 as-is, 9 fixed, 1 removed
PASS
exit 0
```

RI-001 feasibility and round 2 behaviour tests, at 4e1c199 (test_put_feasibility_worked_example, test_put_feasibility_cli_counts, test_real_bac_yearly_selector, test_real_options_calls_only, test_dtb3_skip_rule, test_puts_rows_absent, test_verify_bad_spec): `7 passed in 10.25s`. The counts the rule text cites match: f5 after-last-close 0 / 0 / 2 / 1 (04 R2 Self-check, by hand trace) are the values the passing asserts hold. The 12 empty chunks per ticker (04 R2 research 3) match my weekday count. The real after-last-close count is a VPS output, not claimed here.

Mutants: my own `scripts/mutants.py` runs at 4e1c199 (it holds the round 2 build 065bca3, the whole 05 including its round 2 checks and the orchestrator addendum; `git diff --stat 065bca3 4e1c199 -- ccbot/ scripts/ tests/` lists nothing). The rows are my own JSON, written by /tmp/scratchpad/i3-149-r2-q8lmepz8/rows/mk.py: the F-2 classifier in its round 1 shape and two more text shapes, the except order, the RI-002 put-back defaults on the new A-2 paths (falsy `rows`, missing COUNT row read as 0), the A-3 catch made silent, a plain-RuntimeError raise, and the A-1 window edges.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i3-149-r2-q8lmepz8/pyc-u5hpwgwx python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratchpad/i3-149-r2-q8lmepz8/pyc-u5hpwgwx
```

Run 1 (04:32:04-04:32:35 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i3-149-r2-q8lmepz8/pyc-u5hpwgwx python3 scripts/mutants.py --ref 4e1c199 --rows /tmp/scratchpad/i3-149-r2-q8lmepz8/rows/rows_fr.json --paths tests/test_fetch_real_data.py --scratch /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-fr --timeout 300`, whole output (the last line is my `echo` of its exit code):
```
SCRATCH created /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-fr
REF 4e1c199 = 4e1c199e3c6ff57ab132c28ee887fc8157b580ca
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 4e1c199e3c6f:pyproject.toml
FILE scripts/fetch_real_data.py sha256 18199320e46cfa867e9d84c8e8c49ca0d0fd3b89c2b7ec383b90c034432cd27c == 4e1c199e3c6f:scripts/fetch_real_data.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 4e1c199e3c6f:tests/conftest.py
FILE tests/test_fetch_real_data.py sha256 b8be2fbfb91f77fa41e195e0f05ad568341680b56d7920a6880da0f6cd858a40 == 4e1c199e3c6f:tests/test_fetch_real_data.py
CLEAN 0 lines
SELECT tests/test_fetch_real_data.py
ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-fr/tmp6uvt0xok/pyc-base-q1yzsi0z
BASE exit 0 | 48 ids | 4e1c199e3c6f | 48 passed, 0 skipped
i3-unexp-substring KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-fr/tmp6uvt0xok/pyc-0-jz5ot6us
    FAILED tests.test_fetch_real_data::test_verify_request_failed
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
i3-unexp-startswith KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-fr/tmp6uvt0xok/pyc-1-t3at2e40
    FAILED tests.test_fetch_real_data::test_verify_request_failed
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
i3-except-order KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-fr/tmp6uvt0xok/pyc-2-fa02pjh2
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
i3-ri002-rows-falsy-default KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-fr/tmp6uvt0xok/pyc-3-w90ym2yc
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
i3-rows-truthy-guard KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-fr/tmp6uvt0xok/pyc-4-5zu5tls8
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
i3-ri002-count-default KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-fr/tmp6uvt0xok/pyc-5-sp9fev_s
    FAILED tests.test_fetch_real_data::test_puts_rows_absent
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
i3-spec-silent-skip KILLED | 1 failed of 48 ids | ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-fr/tmp6uvt0xok/pyc-6-l56hg7nn
    FAILED tests.test_fetch_real_data::test_verify_bad_spec
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
i3-raise-plain-echo KILLED | 4 failed of 48 ids | ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-fr/tmp6uvt0xok/pyc-7-bd84r2qt
    FAILED tests.test_fetch_real_data::test_echo_normalisation
    FAILED tests.test_fetch_real_data::test_strict_echo_show_tables
    FAILED tests.test_fetch_real_data::test_strict_rows_absent_is_empty
    FAILED tests.test_fetch_real_data::test_verify_show_tables_fails
RESTORED scripts/fetch_real_data.py sha256 18199320e46c
ROWS 8
runner exit 0
```

Mutant base: 48 ids at 4e1c199e3c6f
Mutant rows: 8

| Id | Mutation | Result | Failed ids | Expected |
|---|---|---|---|---|
| i3-unexp-substring | scripts/fetch_real_data.py `verify_pair`: both except clauses -> `except Exception as e:` / `if UNEXPECTED in str(e): return False, [], str(e)` (round 1 06's survivor, round 2 shape) | KILLED | test_verify_request_failed | KILLED (leg (a), item 059 in-text negative) |
| i3-unexp-startswith | same, with `if str(e).startswith(UNEXPECTED):` (round 1 fr024 shape: no type test) | KILLED | test_verify_request_failed | KILLED (legs (b), (c)) |
| i3-except-order | `except Exception` placed before `except UnexpectedResponse` | KILLED | test_verify_show_tables_fails | KILLED (v9b) |
| i3-ri002-rows-falsy-default | strict `d.get("rows")` -> `d.get("rows") or []` (RI-002 put-back) | KILLED | test_strict_echo_show_tables | KILLED (`""`, `0`, `{}` legs) |
| i3-rows-truthy-guard | `if rows is not None and not (...)` -> `if rows and not (...)` | KILLED | test_strict_echo_show_tables | KILLED (falsy non-lists) |
| i3-ri002-count-default | `len(cnt) != 1` raise and `int(cnt[0]["n"])` -> `int(cnt[0]["n"]) if cnt else 0` (missing COUNT row read as 0) | KILLED | test_puts_rows_absent | KILLED (leg (iv)) |
| i3-spec-silent-skip | `fails.append(f"{spec}: bad spec")` -> `pass` (bad spec skipped silently) | KILLED | test_verify_bad_spec | KILLED |
| i3-raise-plain-echo | echo raise `UnexpectedResponse(...)` -> `RuntimeError(...)` | KILLED | test_echo_normalisation, test_strict_echo_show_tables, test_strict_rows_absent_is_empty, test_verify_show_tables_fails | KILLED (type asserts, v9b) |

Run 2 (04:32:39-04:35:39 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i3-149-r2-q8lmepz8/pyc-u5hpwgwx python3 scripts/mutants.py --ref 4e1c199 --rows /tmp/scratchpad/i3-149-r2-q8lmepz8/rows/rows_rt.json --paths tests/test_realtest.py --scratch /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-rt --timeout 400`, whole output:
```
SCRATCH created /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-rt
REF 4e1c199 = 4e1c199e3c6ff57ab132c28ee887fc8157b580ca
FILE ccbot/realtest.py sha256 8399ccf4f5ab906c4dc66866a77ee6a956d41bc66090c7598e1ebe5e54ca7eda == 4e1c199e3c6f:ccbot/realtest.py
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 4e1c199e3c6f:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 4e1c199e3c6f:tests/conftest.py
FILE tests/test_realtest.py sha256 7a650fa5306b575e506f81df050ccab9f07bea44de0e667eb28ed8a270487085 == 4e1c199e3c6f:tests/test_realtest.py
CLEAN 0 lines
SELECT tests/test_realtest.py
ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-rt/tmp5iqb9pbs/pyc-base-m6lsz10x
BASE exit 0 | 70 ids | 4e1c199e3c6f | 70 passed, 0 skipped
i3-after-ge KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-rt/tmp5iqb9pbs/pyc-0-jb15gu6o
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
i3-after-nostart KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-rt/tmp5iqb9pbs/pyc-1-rnbkv74z
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
i3-days-noupper KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-rt/tmp5iqb9pbs/pyc-2-o69ocmwb
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
i3-after-zero KILLED | 1 failed of 70 ids | ENV True /tmp/scratchpad/i3-149-r2-q8lmepz8/mut-rt/tmp5iqb9pbs/pyc-3-v_18rxwu
    FAILED tests.test_realtest::test_put_feasibility_worked_example
RESTORED ccbot/realtest.py sha256 8399ccf4f5ab
ROWS 4
runner exit 0
```

Mutant base: 70 ids at 4e1c199e3c6f
Mutant rows: 4

| Id | Mutation | Result | Failed ids | Expected |
|---|---|---|---|---|
| i3-after-ge | ccbot/realtest.py after count `d > last` -> `d >= last` | KILLED | test_put_feasibility_worked_example | KILLED (`closes[:3]` leg: 0) |
| i3-after-nostart | after count `start <= d and d > last` -> `d > last` | KILLED | test_put_feasibility_worked_example | KILLED (start 2024-01-04 leg: 1) |
| i3-days-noupper | partition window `start <= d <= last` -> `start <= d` (after-days folded into put_snap_days) | KILLED | test_put_feasibility_worked_example | KILLED (td2 legs: put_snap_days 0) |
| i3-after-zero | `put_days_after_last_close = after` -> `= 0` | KILLED | test_put_feasibility_worked_example | KILLED (td2 leg: 2) |

05's round 2 runner lines are quoted here in prose only: its fetcher run says `ROWS 118` with `BASE exit 0 | 48 ids | 065bca3ed7d9`, and its realtest parts say `ROWS 12` or `ROWS 11` with 70 ids each. My BASE id counts (48, 70) equal 05's at 065bca3. 05's 4 survivors carry column-0 `equivalent:` lines with reasons I re-read and accept (the same 4 mutations as round 1: `i >= tries - 1` on `range(tries)`, `int()` of a numpy count, `<=`/`>=` on the partition assert, which is always equal). Its 2 ERROR rows (rt2-088 `oc is None` -> `is not None`, 26 failed of 70; rt2-090 `not in` -> `in` on the call_put column check, 24 failed) are detected mutants on round-1 lines that round 2 did not touch.

### Compound checks: --check on 05 (item 125), round 2
Each of 04 R2's 9 Compound checks targets, run in the main checkout at 4e1c199 (clean tree) with the item-107 variables, whole output. All 9 exit 0 with 0 missing and 0 unknown:
```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py sql --check work/149/05-build-report.md
sql/or@+9.1:swap "deadline exceeded" not in str(d.get("query_execution_message")) or i == tries - 1
sql/opnd@+9.1:drop "deadline exceeded" not in str(d.get("query_execution_message"))
sql/cmp@+9.1:in "deadline exceeded" not in str(d.get("query_execution_message"))
sql/call@+9.1:drop str(d.get("query_execution_message"))
sql/opnd@+9.2:drop i == tries - 1
sql/cmp@+9.2:ne i == tries - 1
sql/cmp@+9.2:le i == tries - 1
sql/cmp@+9.2:ge i == tries - 1
sql/test@+13.1:negate strict
sql/call@+14.1:drop str(d.get("sql_query"))
sql/cmp@+15.1:eq st != "Success"
sql/cmp@+17.1:eq _norm_sql(echo) != _norm_sql(q)
sql/cmp@+17.1:lt _norm_sql(echo) != _norm_sql(q)
sql/cmp@+17.1:gt _norm_sql(echo) != _norm_sql(q)
sql/and@+21.1:swap rows is not None and not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/opnd@+21.1:drop rows is not None
sql/cmp@+21.1:is rows is not None
sql/opnd@+21.2:drop not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/not@+21.1:drop not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/and@+21.2:swap isinstance(rows, list) and all(isinstance(r, dict) for r in rows)
sql/opnd@+21.3:drop isinstance(rows, list)
sql/opnd@+21.4:drop all(isinstance(r, dict) for r in rows)
sql/cmp@+23.1:in d.get("query_execution_status") not in ("Success", "RowLimit")
sql/or@+26.1:swap d.get("rows", []) or []
sql/opnd@+26.1:drop d.get("rows", [])
sql/opnd@+26.2:drop []
NOT LISTED other-call 25
NOT LISTED subscript 1
NOT LISTED binop 7
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 26
CHECK 26 of 26 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py verify_pair --check work/149/05-build-report.md
verify_pair/call@+7.1:drop str(e)
verify_pair/not@+11.1:drop not rows
verify_pair/test@+13.1:negate any(set(r) != VERIFY_KEYS for r in rows)
verify_pair/cmp@+13.1:eq set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:lt set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:gt set(r) != VERIFY_KEYS
verify_pair/cmp@+16.1:eq set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:lt set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:gt set(g) != {"Call", PUT_VALUE}
verify_pair/call@+21.1:drop float(g[cp]["dmin"])
verify_pair/call@+21.2:drop float(g[cp]["dmax"])
verify_pair/and@+22.1:swap math.isfinite(lo) and math.isfinite(hi)
verify_pair/opnd@+22.1:drop math.isfinite(lo)
verify_pair/opnd@+22.2:drop math.isfinite(hi)
verify_pair/not@+25.1:drop not ok
verify_pair/cmp@+29.1:le clo < 0
verify_pair/cmp@+29.1:ge clo < 0
verify_pair/cmp@+31.1:ge chi > 1
verify_pair/cmp@+31.1:le chi > 1
verify_pair/cmp@+33.1:ge phi > 0
verify_pair/cmp@+33.1:le phi > 0
verify_pair/cmp@+35.1:le plo < -1
verify_pair/cmp@+35.1:ge plo < -1
NOT LISTED other-call 14
NOT LISTED subscript 16
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 23
CHECK 23 of 23 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py fetch_puts --check work/149/05-build-report.md
fetch_puts/and@+4.1:swap ppath.exists() and not force
fetch_puts/opnd@+4.1:drop ppath.exists()
fetch_puts/opnd@+4.2:drop not force
fetch_puts/not@+4.1:drop not force
fetch_puts/cmp@+13.1:eq len(cnt) != 1
fetch_puts/cmp@+13.1:lt len(cnt) != 1
fetch_puts/cmp@+13.1:gt len(cnt) != 1
fetch_puts/call@+15.1:drop int(cnt[0]["n"])
fetch_puts/cmp@+16.1:eq n != len(part)
fetch_puts/cmp@+16.1:lt n != len(part)
fetch_puts/cmp@+16.1:gt n != len(part)
fetch_puts/test@+20.1:negate rows
fetch_puts/cmp@+24.1:ge calls > 0
fetch_puts/cmp@+24.1:le calls > 0
NOT LISTED other-call 18
NOT LISTED subscript 2
NOT LISTED binop 4
NOT LISTED augassign 1
NOT LISTED int-constant 4
CONJUNCTS 14
CHECK 14 of 14 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py parse_dtb3 --check work/149/05-build-report.md
parse_dtb3/cmp@+4.1:eq lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:lt lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:gt lines[0] != DTB3_HEADER
parse_dtb3/not@+8.1:drop not ln
parse_dtb3/cmp@+11.1:eq len(f) != 2
parse_dtb3/cmp@+11.1:lt len(f) != 2
parse_dtb3/cmp@+11.1:gt len(f) != 2
parse_dtb3/not@+17.1:drop not d > prev
parse_dtb3/cmp@+17.1:ge d > prev
parse_dtb3/cmp@+17.1:le d > prev
parse_dtb3/cmp@+20.1:not-in f[1] in ("", ".")
parse_dtb3/call@+24.1:drop float(f[1])
parse_dtb3/not@+27.1:drop not ok
parse_dtb3/not@+30.1:drop not rows
NOT LISTED other-call 14
NOT LISTED subscript 13
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 16
CONJUNCTS 14
CHECK 14 of 14 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py run_fetch --check work/149/05-build-report.md
run_fetch/test@+3.1:negate a.verify_puts
run_fetch/not@+8.1:drop not sch.exists()
run_fetch/or@+11.1:swap not bxm.exists() or a.force
run_fetch/opnd@+11.1:drop not bxm.exists()
run_fetch/not@+11.1:drop not bxm.exists()
run_fetch/opnd@+11.2:drop a.force
run_fetch/call@+15.1:drop t.strip()
run_fetch/call@+15.2:drop t.strip()
run_fetch/test@+30.1:negate failed
run_fetch/test@+31.1:negate failed
NOT LISTED other-call 25
NOT LISTED subscript 0
NOT LISTED binop 4
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 10
CHECK 10 of 10 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py ccbot/realtest.py load_ticker --lines 199-229 --check work/149/05-build-report.md
load_ticker/cmp@+52.1:is-not oc is None
load_ticker/not@+55.1:drop not oc.empty
load_ticker/cmp@+56.1:in "call_put" not in oc.columns
load_ticker/cmp@+58.1:ne oc["call_put"] == "Call"
load_ticker/call@+59.1:drop int((~calls).sum())
load_ticker/test@+60.1:negate n_other
load_ticker/cmp@+72.1:ge oc.iv > 0
load_ticker/cmp@+72.1:le oc.iv > 0
load_ticker/call@+73.1:drop int((~good).sum())
load_ticker/test@+74.1:negate dropped
load_ticker/cmp@+77.1:ge oc.ask > 0
load_ticker/cmp@+77.1:le oc.ask > 0
load_ticker/cmp@+77.2:gt oc.bid >= 0
load_ticker/cmp@+77.2:lt oc.bid >= 0
load_ticker/cmp@+77.3:gt oc.ask >= oc.bid
load_ticker/cmp@+77.3:lt oc.ask >= oc.bid
NOT LISTED other-call 30
NOT LISTED subscript 13
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 16
CHECK 16 of 16 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py ccbot/realtest.py load_puts --check work/149/05-build-report.md
load_puts/cmp@+6.1:is-not pt is None
load_puts/test@+8.1:negate pt.empty
load_puts/cmp@+10.1:not-in "call_put" in pt.columns
load_puts/cmp@+11.1:eq vals != [PUT_VALUE]
load_puts/cmp@+11.1:lt vals != [PUT_VALUE]
load_puts/cmp@+11.1:gt vals != [PUT_VALUE]
load_puts/cmp@+23.1:ge pt.iv > 0
load_puts/cmp@+23.1:le pt.iv > 0
load_puts/call@+24.1:drop int((~good).sum())
load_puts/test@+25.1:negate dropped
load_puts/cmp@+28.1:ge pt.ask > 0
load_puts/cmp@+28.1:le pt.ask > 0
load_puts/cmp@+28.2:gt pt.bid >= 0
load_puts/cmp@+28.2:lt pt.bid >= 0
load_puts/cmp@+28.3:gt pt.ask >= pt.bid
load_puts/cmp@+28.3:lt pt.ask >= pt.bid
load_puts/cmp@+29.1:ge pt.delta > 0
load_puts/cmp@+29.1:le pt.delta > 0
load_puts/call@+30.1:drop int(pos.sum())
load_puts/test@+31.1:negate n_pos
NOT LISTED other-call 37
NOT LISTED subscript 14
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 20
CHECK 20 of 20 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py ccbot/realtest.py put_feasibility --check work/149/05-build-report.md
put_feasibility/cmp@+9.1:lt start <= d <= last
put_feasibility/cmp@+9.1:gt start <= d <= last
put_feasibility/cmp@+9.2:lt start <= d <= last
put_feasibility/cmp@+9.2:gt start <= d <= last
put_feasibility/and@+10.1:swap start <= d and d > last
put_feasibility/opnd@+10.1:drop start <= d
put_feasibility/cmp@+10.1:lt start <= d
put_feasibility/cmp@+10.1:gt start <= d
put_feasibility/opnd@+10.2:drop d > last
put_feasibility/cmp@+10.2:ge d > last
put_feasibility/cmp@+10.2:le d > last
put_feasibility/cmp@+15.1:in d not in closes
put_feasibility/or@+21.1:swap picked is None or picked[0] not in set(g.expiration)
put_feasibility/opnd@+21.1:drop picked is None
put_feasibility/cmp@+21.1:is-not picked is None
put_feasibility/opnd@+21.2:drop picked[0] not in set(g.expiration)
put_feasibility/cmp@+21.2:in picked[0] not in set(g.expiration)
put_feasibility/cmp@+24.1:ne g.expiration == picked[0]
put_feasibility/cmp@+24.1:le g.expiration == picked[0]
put_feasibility/cmp@+24.1:ge g.expiration == picked[0]
put_feasibility/cmp@+24.2:ge g.bid > 0.0
put_feasibility/cmp@+24.2:le g.bid > 0.0
put_feasibility/cmp@+26.1:is-not s is None
put_feasibility/cmp@+29.1:ne c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+29.1:le c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+29.1:ge c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/call@+31.1:drop str(tried[0])
put_feasibility/test@+31.1:negate tried
put_feasibility/call@+31.2:drop str(tried[-1])
put_feasibility/test@+31.2:negate tried
NOT LISTED other-call 17
NOT LISTED subscript 23
NOT LISTED binop 7
NOT LISTED augassign 3
NOT LISTED int-constant 15
CONJUNCTS 30
CHECK 30 of 30 listed covered, 0 missing, 0 unknown
(exit 0)
$ python3 scripts/conjuncts.py ccbot/realtest.py main --check work/149/05-build-report.md
main/test@+10.1:negate a.tickers
main/test@+11.1:negate a.put_feasibility
main/and@+24.1:swap "SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()
main/opnd@+24.1:drop "SPY" not in tks
main/cmp@+24.1:in "SPY" not in tks
main/opnd@+24.2:drop (Path(a.data) / "prices" / "SPY.csv").exists()
NOT LISTED other-call 32
NOT LISTED subscript 13
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 8
CONJUNCTS 6
CHECK 6 of 6 listed covered, 0 missing, 0 unknown
(exit 0)
```

### Compound checks: --check on this 06, round 2
The same 9 commands with `--check work/149/06-verification.md`, run after this round's sections were written (checker reads only the latest run section, `## Tests re-run (round 2)`), whole output. My tables carry runner ids, not conjunct keys, so every key is MISSING, each run exits 1, and 0 are UNKNOWN: nothing in this 06 is read as a key row. Coverage is 05's (all 9 exit 0, above), as in round 1. I re-ran all 9 after pasting this block, and the output is byte-equal (`cmp` exit 0), so the paste does not change what the checker reads.
```
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py sql --check work/149/06-verification.md
sql/or@+9.1:swap "deadline exceeded" not in str(d.get("query_execution_message")) or i == tries - 1
sql/opnd@+9.1:drop "deadline exceeded" not in str(d.get("query_execution_message"))
sql/cmp@+9.1:in "deadline exceeded" not in str(d.get("query_execution_message"))
sql/call@+9.1:drop str(d.get("query_execution_message"))
sql/opnd@+9.2:drop i == tries - 1
sql/cmp@+9.2:ne i == tries - 1
sql/cmp@+9.2:le i == tries - 1
sql/cmp@+9.2:ge i == tries - 1
sql/test@+13.1:negate strict
sql/call@+14.1:drop str(d.get("sql_query"))
sql/cmp@+15.1:eq st != "Success"
sql/cmp@+17.1:eq _norm_sql(echo) != _norm_sql(q)
sql/cmp@+17.1:lt _norm_sql(echo) != _norm_sql(q)
sql/cmp@+17.1:gt _norm_sql(echo) != _norm_sql(q)
sql/and@+21.1:swap rows is not None and not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/opnd@+21.1:drop rows is not None
sql/cmp@+21.1:is rows is not None
sql/opnd@+21.2:drop not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/not@+21.1:drop not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows))
sql/and@+21.2:swap isinstance(rows, list) and all(isinstance(r, dict) for r in rows)
sql/opnd@+21.3:drop isinstance(rows, list)
sql/opnd@+21.4:drop all(isinstance(r, dict) for r in rows)
sql/cmp@+23.1:in d.get("query_execution_status") not in ("Success", "RowLimit")
sql/or@+26.1:swap d.get("rows", []) or []
sql/opnd@+26.1:drop d.get("rows", [])
sql/opnd@+26.2:drop []
NOT LISTED other-call 25
NOT LISTED subscript 1
NOT LISTED binop 7
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 26
MISSING sql/or@+9.1:swap
MISSING sql/opnd@+9.1:drop
MISSING sql/cmp@+9.1:in
MISSING sql/call@+9.1:drop
MISSING sql/opnd@+9.2:drop
MISSING sql/cmp@+9.2:ne
MISSING sql/cmp@+9.2:le
MISSING sql/cmp@+9.2:ge
MISSING sql/test@+13.1:negate
MISSING sql/call@+14.1:drop
MISSING sql/cmp@+15.1:eq
MISSING sql/cmp@+17.1:eq
MISSING sql/cmp@+17.1:lt
MISSING sql/cmp@+17.1:gt
MISSING sql/and@+21.1:swap
MISSING sql/opnd@+21.1:drop
MISSING sql/cmp@+21.1:is
MISSING sql/opnd@+21.2:drop
MISSING sql/not@+21.1:drop
MISSING sql/and@+21.2:swap
MISSING sql/opnd@+21.3:drop
MISSING sql/opnd@+21.4:drop
MISSING sql/cmp@+23.1:in
MISSING sql/or@+26.1:swap
MISSING sql/opnd@+26.1:drop
MISSING sql/opnd@+26.2:drop
CHECK 0 of 26 listed covered, 26 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py verify_pair --check work/149/06-verification.md
verify_pair/call@+7.1:drop str(e)
verify_pair/not@+11.1:drop not rows
verify_pair/test@+13.1:negate any(set(r) != VERIFY_KEYS for r in rows)
verify_pair/cmp@+13.1:eq set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:lt set(r) != VERIFY_KEYS
verify_pair/cmp@+13.1:gt set(r) != VERIFY_KEYS
verify_pair/cmp@+16.1:eq set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:lt set(g) != {"Call", PUT_VALUE}
verify_pair/cmp@+16.1:gt set(g) != {"Call", PUT_VALUE}
verify_pair/call@+21.1:drop float(g[cp]["dmin"])
verify_pair/call@+21.2:drop float(g[cp]["dmax"])
verify_pair/and@+22.1:swap math.isfinite(lo) and math.isfinite(hi)
verify_pair/opnd@+22.1:drop math.isfinite(lo)
verify_pair/opnd@+22.2:drop math.isfinite(hi)
verify_pair/not@+25.1:drop not ok
verify_pair/cmp@+29.1:le clo < 0
verify_pair/cmp@+29.1:ge clo < 0
verify_pair/cmp@+31.1:ge chi > 1
verify_pair/cmp@+31.1:le chi > 1
verify_pair/cmp@+33.1:ge phi > 0
verify_pair/cmp@+33.1:le phi > 0
verify_pair/cmp@+35.1:le plo < -1
verify_pair/cmp@+35.1:ge plo < -1
NOT LISTED other-call 14
NOT LISTED subscript 16
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 23
MISSING verify_pair/call@+7.1:drop
MISSING verify_pair/not@+11.1:drop
MISSING verify_pair/test@+13.1:negate
MISSING verify_pair/cmp@+13.1:eq
MISSING verify_pair/cmp@+13.1:lt
MISSING verify_pair/cmp@+13.1:gt
MISSING verify_pair/cmp@+16.1:eq
MISSING verify_pair/cmp@+16.1:lt
MISSING verify_pair/cmp@+16.1:gt
MISSING verify_pair/call@+21.1:drop
MISSING verify_pair/call@+21.2:drop
MISSING verify_pair/and@+22.1:swap
MISSING verify_pair/opnd@+22.1:drop
MISSING verify_pair/opnd@+22.2:drop
MISSING verify_pair/not@+25.1:drop
MISSING verify_pair/cmp@+29.1:le
MISSING verify_pair/cmp@+29.1:ge
MISSING verify_pair/cmp@+31.1:ge
MISSING verify_pair/cmp@+31.1:le
MISSING verify_pair/cmp@+33.1:ge
MISSING verify_pair/cmp@+33.1:le
MISSING verify_pair/cmp@+35.1:le
MISSING verify_pair/cmp@+35.1:ge
CHECK 0 of 23 listed covered, 23 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py fetch_puts --check work/149/06-verification.md
fetch_puts/and@+4.1:swap ppath.exists() and not force
fetch_puts/opnd@+4.1:drop ppath.exists()
fetch_puts/opnd@+4.2:drop not force
fetch_puts/not@+4.1:drop not force
fetch_puts/cmp@+13.1:eq len(cnt) != 1
fetch_puts/cmp@+13.1:lt len(cnt) != 1
fetch_puts/cmp@+13.1:gt len(cnt) != 1
fetch_puts/call@+15.1:drop int(cnt[0]["n"])
fetch_puts/cmp@+16.1:eq n != len(part)
fetch_puts/cmp@+16.1:lt n != len(part)
fetch_puts/cmp@+16.1:gt n != len(part)
fetch_puts/test@+20.1:negate rows
fetch_puts/cmp@+24.1:ge calls > 0
fetch_puts/cmp@+24.1:le calls > 0
NOT LISTED other-call 18
NOT LISTED subscript 2
NOT LISTED binop 4
NOT LISTED augassign 1
NOT LISTED int-constant 4
CONJUNCTS 14
MISSING fetch_puts/and@+4.1:swap
MISSING fetch_puts/opnd@+4.1:drop
MISSING fetch_puts/opnd@+4.2:drop
MISSING fetch_puts/not@+4.1:drop
MISSING fetch_puts/cmp@+13.1:eq
MISSING fetch_puts/cmp@+13.1:lt
MISSING fetch_puts/cmp@+13.1:gt
MISSING fetch_puts/call@+15.1:drop
MISSING fetch_puts/cmp@+16.1:eq
MISSING fetch_puts/cmp@+16.1:lt
MISSING fetch_puts/cmp@+16.1:gt
MISSING fetch_puts/test@+20.1:negate
MISSING fetch_puts/cmp@+24.1:ge
MISSING fetch_puts/cmp@+24.1:le
CHECK 0 of 14 listed covered, 14 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py parse_dtb3 --check work/149/06-verification.md
parse_dtb3/cmp@+4.1:eq lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:lt lines[0] != DTB3_HEADER
parse_dtb3/cmp@+4.1:gt lines[0] != DTB3_HEADER
parse_dtb3/not@+8.1:drop not ln
parse_dtb3/cmp@+11.1:eq len(f) != 2
parse_dtb3/cmp@+11.1:lt len(f) != 2
parse_dtb3/cmp@+11.1:gt len(f) != 2
parse_dtb3/not@+17.1:drop not d > prev
parse_dtb3/cmp@+17.1:ge d > prev
parse_dtb3/cmp@+17.1:le d > prev
parse_dtb3/cmp@+20.1:not-in f[1] in ("", ".")
parse_dtb3/call@+24.1:drop float(f[1])
parse_dtb3/not@+27.1:drop not ok
parse_dtb3/not@+30.1:drop not rows
NOT LISTED other-call 14
NOT LISTED subscript 13
NOT LISTED binop 0
NOT LISTED augassign 1
NOT LISTED int-constant 16
CONJUNCTS 14
MISSING parse_dtb3/cmp@+4.1:eq
MISSING parse_dtb3/cmp@+4.1:lt
MISSING parse_dtb3/cmp@+4.1:gt
MISSING parse_dtb3/not@+8.1:drop
MISSING parse_dtb3/cmp@+11.1:eq
MISSING parse_dtb3/cmp@+11.1:lt
MISSING parse_dtb3/cmp@+11.1:gt
MISSING parse_dtb3/not@+17.1:drop
MISSING parse_dtb3/cmp@+17.1:ge
MISSING parse_dtb3/cmp@+17.1:le
MISSING parse_dtb3/cmp@+20.1:not-in
MISSING parse_dtb3/call@+24.1:drop
MISSING parse_dtb3/not@+27.1:drop
MISSING parse_dtb3/not@+30.1:drop
CHECK 0 of 14 listed covered, 14 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py scripts/fetch_real_data.py run_fetch --check work/149/06-verification.md
run_fetch/test@+3.1:negate a.verify_puts
run_fetch/not@+8.1:drop not sch.exists()
run_fetch/or@+11.1:swap not bxm.exists() or a.force
run_fetch/opnd@+11.1:drop not bxm.exists()
run_fetch/not@+11.1:drop not bxm.exists()
run_fetch/opnd@+11.2:drop a.force
run_fetch/call@+15.1:drop t.strip()
run_fetch/call@+15.2:drop t.strip()
run_fetch/test@+30.1:negate failed
run_fetch/test@+31.1:negate failed
NOT LISTED other-call 25
NOT LISTED subscript 0
NOT LISTED binop 4
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 10
MISSING run_fetch/test@+3.1:negate
MISSING run_fetch/not@+8.1:drop
MISSING run_fetch/or@+11.1:swap
MISSING run_fetch/opnd@+11.1:drop
MISSING run_fetch/not@+11.1:drop
MISSING run_fetch/opnd@+11.2:drop
MISSING run_fetch/call@+15.1:drop
MISSING run_fetch/call@+15.2:drop
MISSING run_fetch/test@+30.1:negate
MISSING run_fetch/test@+31.1:negate
CHECK 0 of 10 listed covered, 10 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py ccbot/realtest.py load_ticker --lines 199-229 --check work/149/06-verification.md
load_ticker/cmp@+52.1:is-not oc is None
load_ticker/not@+55.1:drop not oc.empty
load_ticker/cmp@+56.1:in "call_put" not in oc.columns
load_ticker/cmp@+58.1:ne oc["call_put"] == "Call"
load_ticker/call@+59.1:drop int((~calls).sum())
load_ticker/test@+60.1:negate n_other
load_ticker/cmp@+72.1:ge oc.iv > 0
load_ticker/cmp@+72.1:le oc.iv > 0
load_ticker/call@+73.1:drop int((~good).sum())
load_ticker/test@+74.1:negate dropped
load_ticker/cmp@+77.1:ge oc.ask > 0
load_ticker/cmp@+77.1:le oc.ask > 0
load_ticker/cmp@+77.2:gt oc.bid >= 0
load_ticker/cmp@+77.2:lt oc.bid >= 0
load_ticker/cmp@+77.3:gt oc.ask >= oc.bid
load_ticker/cmp@+77.3:lt oc.ask >= oc.bid
NOT LISTED other-call 30
NOT LISTED subscript 13
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 16
MISSING load_ticker/cmp@+52.1:is-not
MISSING load_ticker/not@+55.1:drop
MISSING load_ticker/cmp@+56.1:in
MISSING load_ticker/cmp@+58.1:ne
MISSING load_ticker/call@+59.1:drop
MISSING load_ticker/test@+60.1:negate
MISSING load_ticker/cmp@+72.1:ge
MISSING load_ticker/cmp@+72.1:le
MISSING load_ticker/call@+73.1:drop
MISSING load_ticker/test@+74.1:negate
MISSING load_ticker/cmp@+77.1:ge
MISSING load_ticker/cmp@+77.1:le
MISSING load_ticker/cmp@+77.2:gt
MISSING load_ticker/cmp@+77.2:lt
MISSING load_ticker/cmp@+77.3:gt
MISSING load_ticker/cmp@+77.3:lt
CHECK 0 of 16 listed covered, 16 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py ccbot/realtest.py load_puts --check work/149/06-verification.md
load_puts/cmp@+6.1:is-not pt is None
load_puts/test@+8.1:negate pt.empty
load_puts/cmp@+10.1:not-in "call_put" in pt.columns
load_puts/cmp@+11.1:eq vals != [PUT_VALUE]
load_puts/cmp@+11.1:lt vals != [PUT_VALUE]
load_puts/cmp@+11.1:gt vals != [PUT_VALUE]
load_puts/cmp@+23.1:ge pt.iv > 0
load_puts/cmp@+23.1:le pt.iv > 0
load_puts/call@+24.1:drop int((~good).sum())
load_puts/test@+25.1:negate dropped
load_puts/cmp@+28.1:ge pt.ask > 0
load_puts/cmp@+28.1:le pt.ask > 0
load_puts/cmp@+28.2:gt pt.bid >= 0
load_puts/cmp@+28.2:lt pt.bid >= 0
load_puts/cmp@+28.3:gt pt.ask >= pt.bid
load_puts/cmp@+28.3:lt pt.ask >= pt.bid
load_puts/cmp@+29.1:ge pt.delta > 0
load_puts/cmp@+29.1:le pt.delta > 0
load_puts/call@+30.1:drop int(pos.sum())
load_puts/test@+31.1:negate n_pos
NOT LISTED other-call 37
NOT LISTED subscript 14
NOT LISTED binop 6
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 20
MISSING load_puts/cmp@+6.1:is-not
MISSING load_puts/test@+8.1:negate
MISSING load_puts/cmp@+10.1:not-in
MISSING load_puts/cmp@+11.1:eq
MISSING load_puts/cmp@+11.1:lt
MISSING load_puts/cmp@+11.1:gt
MISSING load_puts/cmp@+23.1:ge
MISSING load_puts/cmp@+23.1:le
MISSING load_puts/call@+24.1:drop
MISSING load_puts/test@+25.1:negate
MISSING load_puts/cmp@+28.1:ge
MISSING load_puts/cmp@+28.1:le
MISSING load_puts/cmp@+28.2:gt
MISSING load_puts/cmp@+28.2:lt
MISSING load_puts/cmp@+28.3:gt
MISSING load_puts/cmp@+28.3:lt
MISSING load_puts/cmp@+29.1:ge
MISSING load_puts/cmp@+29.1:le
MISSING load_puts/call@+30.1:drop
MISSING load_puts/test@+31.1:negate
CHECK 0 of 20 listed covered, 20 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py ccbot/realtest.py put_feasibility --check work/149/06-verification.md
put_feasibility/cmp@+9.1:lt start <= d <= last
put_feasibility/cmp@+9.1:gt start <= d <= last
put_feasibility/cmp@+9.2:lt start <= d <= last
put_feasibility/cmp@+9.2:gt start <= d <= last
put_feasibility/and@+10.1:swap start <= d and d > last
put_feasibility/opnd@+10.1:drop start <= d
put_feasibility/cmp@+10.1:lt start <= d
put_feasibility/cmp@+10.1:gt start <= d
put_feasibility/opnd@+10.2:drop d > last
put_feasibility/cmp@+10.2:ge d > last
put_feasibility/cmp@+10.2:le d > last
put_feasibility/cmp@+15.1:in d not in closes
put_feasibility/or@+21.1:swap picked is None or picked[0] not in set(g.expiration)
put_feasibility/opnd@+21.1:drop picked is None
put_feasibility/cmp@+21.1:is-not picked is None
put_feasibility/opnd@+21.2:drop picked[0] not in set(g.expiration)
put_feasibility/cmp@+21.2:in picked[0] not in set(g.expiration)
put_feasibility/cmp@+24.1:ne g.expiration == picked[0]
put_feasibility/cmp@+24.1:le g.expiration == picked[0]
put_feasibility/cmp@+24.1:ge g.expiration == picked[0]
put_feasibility/cmp@+24.2:ge g.bid > 0.0
put_feasibility/cmp@+24.2:le g.bid > 0.0
put_feasibility/cmp@+26.1:is-not s is None
put_feasibility/cmp@+29.1:ne c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+29.1:le c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/cmp@+29.1:ge c["put_snap_days"] == c["no_close"] + c["no_expiry"] + c["no_strike"] + c["put_in_tolerance"]
put_feasibility/call@+31.1:drop str(tried[0])
put_feasibility/test@+31.1:negate tried
put_feasibility/call@+31.2:drop str(tried[-1])
put_feasibility/test@+31.2:negate tried
NOT LISTED other-call 17
NOT LISTED subscript 23
NOT LISTED binop 7
NOT LISTED augassign 3
NOT LISTED int-constant 15
CONJUNCTS 30
MISSING put_feasibility/cmp@+9.1:lt
MISSING put_feasibility/cmp@+9.1:gt
MISSING put_feasibility/cmp@+9.2:lt
MISSING put_feasibility/cmp@+9.2:gt
MISSING put_feasibility/and@+10.1:swap
MISSING put_feasibility/opnd@+10.1:drop
MISSING put_feasibility/cmp@+10.1:lt
MISSING put_feasibility/cmp@+10.1:gt
MISSING put_feasibility/opnd@+10.2:drop
MISSING put_feasibility/cmp@+10.2:ge
MISSING put_feasibility/cmp@+10.2:le
MISSING put_feasibility/cmp@+15.1:in
MISSING put_feasibility/or@+21.1:swap
MISSING put_feasibility/opnd@+21.1:drop
MISSING put_feasibility/cmp@+21.1:is-not
MISSING put_feasibility/opnd@+21.2:drop
MISSING put_feasibility/cmp@+21.2:in
MISSING put_feasibility/cmp@+24.1:ne
MISSING put_feasibility/cmp@+24.1:le
MISSING put_feasibility/cmp@+24.1:ge
MISSING put_feasibility/cmp@+24.2:ge
MISSING put_feasibility/cmp@+24.2:le
MISSING put_feasibility/cmp@+26.1:is-not
MISSING put_feasibility/cmp@+29.1:ne
MISSING put_feasibility/cmp@+29.1:le
MISSING put_feasibility/cmp@+29.1:ge
MISSING put_feasibility/call@+31.1:drop
MISSING put_feasibility/test@+31.1:negate
MISSING put_feasibility/call@+31.2:drop
MISSING put_feasibility/test@+31.2:negate
CHECK 0 of 30 listed covered, 30 missing, 0 unknown
(exit 1)
$ python3 scripts/conjuncts.py ccbot/realtest.py main --check work/149/06-verification.md
main/test@+10.1:negate a.tickers
main/test@+11.1:negate a.put_feasibility
main/and@+24.1:swap "SPY" not in tks and (Path(a.data) / "prices" / "SPY.csv").exists()
main/opnd@+24.1:drop "SPY" not in tks
main/cmp@+24.1:in "SPY" not in tks
main/opnd@+24.2:drop (Path(a.data) / "prices" / "SPY.csv").exists()
NOT LISTED other-call 32
NOT LISTED subscript 13
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 8
CONJUNCTS 6
MISSING main/test@+10.1:negate
MISSING main/test@+11.1:negate
MISSING main/and@+24.1:swap
MISSING main/opnd@+24.1:drop
MISSING main/cmp@+24.1:in
MISSING main/opnd@+24.2:drop
CHECK 0 of 6 listed covered, 6 missing, 0 unknown
(exit 1)
```

## Real-data effect (diff_reports output, pasted)
Round 2 (this round):
- Before: I2's round 1 base full run at 75870bc, `/tmp/scratchpad/i2-149-r1-dbigry6k/before` (22 files; its `before-time.txt` says `real 11m25.090s`). I reuse it as a base only (items 068/073). The same-inputs check holds:
  - 75870bc is the item's own base commit and an ancestor of 4e1c199.
  - `git diff --stat 75870bc 4e1c199 -- data/ config/ ccbot/costs.py ccbot/expiries.py ccbot/config.py ccbot/pricing.py` prints nothing; the only ccbot/ change is ccbot/realtest.py, which is this item's.
  - The data hash `(cd data/real && find . -type f | sort | xargs sha256sum | sha256sum)` is `fa29a0e8ca1d448c424c6dc4041d98f7fae44e003b4e8517ee9c98ae337798ba` in the main checkout and in my head worktree, the same as 05's.
  - Python 3.13.18, pandas 3.0.5.
- After: my own full head run, made after 05 and its addendum existed, in my own worktree `/tmp/scratchpad/i3-149-r2-q8lmepz8/head` (detached at 4e1c199), with the Bash tool's background option. Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i3-149-r2-q8lmepz8/pyc-u5hpwgwx python3 -m ccbot.realtest --data /tmp/scratchpad/i3-149-r2-q8lmepz8/head/data/real --out /tmp/scratchpad/i3-149-r2-q8lmepz8/full-head` (no `--tickers`, a new scratch `--out`, not 05's or the orchestrator's `full-head`).
  - Log: /tmp/scratchpad/i3-149-r2-q8lmepz8/full-head.log.
  - Time: 04:30:57-04:42:57 UTC, `real 12m0.284s`, `exit 0`, 22 output files.
- Command: `python3 scripts/diff_reports.py /tmp/scratchpad/i2-149-r1-dbigry6k/before /tmp/scratchpad/i3-149-r2-q8lmepz8/full-head` (no `--max-rows`, as 05). Exit 0. Whole output, saved to /tmp/scratchpad/i3-149-r2-q8lmepz8/diff.txt with my `echo` of the exit code as its last line:
```
CSV bot_rule_by_ticker.csv: match key, rows 54 -> 54, matched 54, added 0, removed 0, changed 0; by column: none
CSV grid_in_sample.csv: match key, rows 1020 -> 1020, matched 1020, added 0, removed 0, changed 0; by column: none
JSON summary.json: NaN tokens: before 0, after 0; changes 0
CSV trades_AAL.csv: match key, rows 4 -> 4, matched 4, added 0, removed 0, changed 0; by column: none
CSV trades_BAC.csv: match key, rows 22 -> 22, matched 22, added 0, removed 0, changed 0; by column: none
CSV trades_BMY.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_CMCSA.csv: match key, rows 12 -> 12, matched 12, added 0, removed 0, changed 0; by column: none
CSV trades_CSX.csv: match key, rows 38 -> 38, matched 38, added 0, removed 0, changed 0; by column: none
CSV trades_F.csv: match key, rows 11 -> 11, matched 11, added 0, removed 0, changed 0; by column: none
CSV trades_HBAN.csv: match key, rows 15 -> 15, matched 15, added 0, removed 0, changed 0; by column: none
CSV trades_KEY.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_KMI.csv: match key, rows 16 -> 16, matched 16, added 0, removed 0, changed 0; by column: none
CSV trades_MDLZ.csv: match key, rows 31 -> 31, matched 31, added 0, removed 0, changed 0; by column: none
CSV trades_MO.csv: match key, rows 21 -> 21, matched 21, added 0, removed 0, changed 0; by column: none
CSV trades_OXY.csv: match key, rows 7 -> 7, matched 7, added 0, removed 0, changed 0; by column: none
CSV trades_PFE.csv: match key, rows 12 -> 12, matched 12, added 0, removed 0, changed 0; by column: none
CSV trades_PYPL.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_T.csv: match key, rows 1 -> 1, matched 1, added 0, removed 0, changed 0; by column: none
CSV trades_USB.csv: match key, rows 10 -> 10, matched 10, added 0, removed 0, changed 0; by column: none
CSV trades_VZ.csv: match key, rows 3 -> 3, matched 3, added 0, removed 0, changed 0; by column: none
CSV walkforward_by_ticker.csv: match key, rows 17 -> 17, matched 17, added 0, removed 0, changed 0; by column: none
CSV walkforward_picks.csv: match key, rows 10 -> 10, matched 10, added 0, removed 0, changed 0; by column: none
TOTAL: files 22, only-before 0, only-after 0, not compared 0, json changes 0, csv rows changed 0 added 0 removed 0, columns changed 0
no change
exit 0
```
TOTAL is all zero, the same as the TOTAL in 05's round 1 section and in the orchestrator addendum (065bca3). `cmp /tmp/scratchpad/i3-149-r2-q8lmepz8/diff.txt /tmp/scratchpad/i2-149-r1-dbigry6k/diff.txt` exits 0 (identical, exit line included). Against the addendum's pasted lines, the 25 lines are the same.

Round 1:
Before: I2's base full run at 75870bc, `/tmp/scratchpad/i2-149-r1-dbigry6k/before` (05: 23:51:49-00:03:14 UTC), reused under items 068/073 as a base only. The same-inputs check holds: the base commit is 75870bc itself, so `git diff --stat 75870bc 75870bc -- ccbot/ config/` is trivially empty. The data dir is the same, `--data /home/claude/cover-calls/data/real`, with content hash `(cd data/real && find . -type f | sort | xargs sha256sum | sha256sum)` = `fa29a0e8ca1d448c424c6dc4041d98f7fae44e003b4e8517ee9c98ae337798ba` (my run, the same as 05's). `git diff --stat 75870bc 1cd0e7a -- data/ config/` prints nothing. Python 3.13.18, pandas 3.0.5 (`python3 -c 'import sys, pandas; ...'` in my head worktree: `True /tmp/scratchpad/i3-149-r1-kw8zksgf/pyc-u9huw3f0 3.13.18 3.0.5`), the same as 05.
After: my own full head run, made after 05 existed, in my own worktree `/tmp/scratchpad/i3-149-r1-kw8zksgf/head` (detached at 1cd0e7a): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratchpad/i3-149-r1-kw8zksgf/pyc-u9huw3f0 python3 -m ccbot.realtest --data /home/claude/cover-calls/data/real --out /tmp/scratchpad/i3-149-r1-kw8zksgf/i3-after`. No `--tickers`. Log /tmp/scratchpad/i3-149-r1-kw8zksgf/headrun.log, exit 0. Wall time 01:47:41-01:59:14 UTC (11 min 33 s; the full suite and my mutant runs ran at the same time). Its stdout JSON (tickers, skipped, period, bxm_vs_spy) equals the base run's (`diff` exit 0).
Command: `python3 scripts/diff_reports.py /tmp/scratchpad/i2-149-r1-dbigry6k/before /tmp/scratchpad/i3-149-r1-kw8zksgf/i3-after` (no `--max-rows`, as 05), exit 0, whole output:
```
CSV bot_rule_by_ticker.csv: match key, rows 54 -> 54, matched 54, added 0, removed 0, changed 0; by column: none
CSV grid_in_sample.csv: match key, rows 1020 -> 1020, matched 1020, added 0, removed 0, changed 0; by column: none
JSON summary.json: NaN tokens: before 0, after 0; changes 0
CSV trades_AAL.csv: match key, rows 4 -> 4, matched 4, added 0, removed 0, changed 0; by column: none
CSV trades_BAC.csv: match key, rows 22 -> 22, matched 22, added 0, removed 0, changed 0; by column: none
CSV trades_BMY.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_CMCSA.csv: match key, rows 12 -> 12, matched 12, added 0, removed 0, changed 0; by column: none
CSV trades_CSX.csv: match key, rows 38 -> 38, matched 38, added 0, removed 0, changed 0; by column: none
CSV trades_F.csv: match key, rows 11 -> 11, matched 11, added 0, removed 0, changed 0; by column: none
CSV trades_HBAN.csv: match key, rows 15 -> 15, matched 15, added 0, removed 0, changed 0; by column: none
CSV trades_KEY.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_KMI.csv: match key, rows 16 -> 16, matched 16, added 0, removed 0, changed 0; by column: none
CSV trades_MDLZ.csv: match key, rows 31 -> 31, matched 31, added 0, removed 0, changed 0; by column: none
CSV trades_MO.csv: match key, rows 21 -> 21, matched 21, added 0, removed 0, changed 0; by column: none
CSV trades_OXY.csv: match key, rows 7 -> 7, matched 7, added 0, removed 0, changed 0; by column: none
CSV trades_PFE.csv: match key, rows 12 -> 12, matched 12, added 0, removed 0, changed 0; by column: none
CSV trades_PYPL.csv: match key, rows 13 -> 13, matched 13, added 0, removed 0, changed 0; by column: none
CSV trades_T.csv: match key, rows 1 -> 1, matched 1, added 0, removed 0, changed 0; by column: none
CSV trades_USB.csv: match key, rows 10 -> 10, matched 10, added 0, removed 0, changed 0; by column: none
CSV trades_VZ.csv: match key, rows 3 -> 3, matched 3, added 0, removed 0, changed 0; by column: none
CSV walkforward_by_ticker.csv: match key, rows 17 -> 17, matched 17, added 0, removed 0, changed 0; by column: none
CSV walkforward_picks.csv: match key, rows 10 -> 10, matched 10, added 0, removed 0, changed 0; by column: none
TOTAL: files 22, only-before 0, only-after 0, not compared 0, json changes 0, csv rows changed 0 added 0 removed 0, columns changed 0
no change
```
TOTAL is all zero, the same as 05's TOTAL line. `cmp` against 05's saved output /tmp/scratchpad/i2-149-r1-dbigry6k/diff.txt: differs only at its line 25. `diff` prints `24a25 > exit 0`: I2 appended the exit code to that file, and all 24 diff_reports lines are identical.

## Recurring issues checked (step 0)
Recurring issues checked: round 2: RI-001, RI-002, RI-003, RI-004, RI-005, RI-006, RI-007, RI-008, RI-009, RI-010, RI-011, RI-012, RI-013, RI-014, RI-015, RI-016, RI-017, RI-018 (logs/recurring-issues.md read first, this round). Round 1's list is the same, with its notes below.
- RI-001 (ESCALATED): 7 feasibility/behaviour tests re-run (7 passed). The new end-of-window count is pinned by f5 legs 0/0/2/1 and by 4 KILLED window-edge mutants. I recounted the A-2 count of 12 empty chunks (weekday 94 -> chunk 5, weekday 265 -> chunk 14). The real after-last-close count is left to the VPS run and is not claimed.
- RI-002 (GUARDED): put-back defaults on the new paths are KILLED: falsy `rows` read as `[]` (i3-ri002-rows-falsy-default), a truthy guard (i3-rows-truthy-guard), a missing COUNT row read as 0 (i3-ri002-count-default), and a bad spec skipped silently (i3-spec-silent-skip). The one new empty-page rule needs Success + exact echo + COUNT(*) 0.
- RI-003: no calendar change.
- RI-004 / RI-005: f5 worked-example legs re-run; 04's chunk numbers recomputed.
- RI-006: every count is copied from a command: suite line, BASE/ROWS lines, CHECK lines, diff_reports TOTAL.
- RI-007: code committed with 05 (065bca3); `UNTRACKED CHANGE: none`; 149 commits no data.
- RI-008: the python3.11 compile test passed; python3.10 is not on PATH.
- RI-009 / RI-011 / RI-014: my worktrees are inside my scratch dir only; no stash; no branch or clone-depth logic touched.
- RI-010: every step of my checklist is done and pasted (handoff, suite, connectivity, grep, mutants, conjuncts 05 and 06, my own full realtest run, pipeline line, `--log`).
- RI-012 (GUARDED): F-2 closed. The classifier is by type, with three in-text negatives. The substring and startswith shapes are KILLED.
- RI-013 (GUARDED): my own full head run; whole-output diff; TOTAL all zero.
- RI-015: item-107 check line pasted above my mutant results; each runner child prints `ENV True <pyc dir>`. Item-141 line pasted for my one `-I` run.
- RI-016: both runs FILE-hash the build files at 4e1c199; `CLEAN 0 lines`.
- RI-017 (OPEN): no HTML comment added.
- RI-018: probe baseline file tests/test_realtest.py is BASE 70 passed at 4e1c199 (my run 2).

Round 1 notes:
- RI-001 (ESCALATED): I re-ran each feasibility test (4 passed). The counts the text cites match my runs: BAC yearly 8, 16 verify pairs, f5 3/0/1/1/1/2, FRED 2 written / 2 skipped, 0 non-call rows on 22 files. Window edges of put_feasibility: start edge counted, end edge silently excluded (A-1, for I1).
- RI-002 (GUARDED): 4 put-back defaults KILLED (table above). Missing-data grep unchanged (38 = 38). Absent `rows` on a strict empty page is A-2 (fails closed).
- RI-003: no calendar change; feasibility uses realtest's third_fridays on the extended trading calendar.
- RI-004 / RI-005: f5 worked example re-run (passes); 16-pair count re-computed from the data.
- RI-006: every count here is copied from a command: suite line, runner BASE/ROWS lines, conjuncts CHECK lines, diff_reports TOTAL.
- RI-007: 4 build files + 05 committed together (afbdc41, 2d07b5b, 1cd0e7a); `UNTRACKED CHANGE: none`; no data/real commit in 149.
- RI-008: python3.11 compile test ran and passed; python3.10 is not on PATH (noted above).
- RI-009 / RI-011 / RI-014: my worktrees are only inside my scratch dir; no stash; no branch or clone-depth logic touched.
- RI-010: every step of my checklist is done and pasted here (handoff, suite, connectivity, grep, mutants, conjuncts 05 and 06, real-data run, pipeline line, log via `--log`).
- RI-012: F-2. A prefix text classifier in `verify_pair` with no in-text negative test; i3-unexp-substring SURVIVED. The other text checks are whole-value with negatives.
- RI-013: my own whole-output diff: TOTAL all zero.
- RI-015: item-107 check line pasted above the mutant results; every runner child prints `ENV True <pyc dir>`.
- RI-016: both runs FILE-hash the build files at 1cd0e7a (`== 1cd0e7aa1186:<file>`), `CLEAN 0 lines`.
- RI-017 (OPEN): this file has no HTML comment.
- RI-018: the probe baseline file tests/test_realtest.py gives BASE 70 passed at 1cd0e7a (run 2).

## Pipeline line (step 2)
check_pipeline line: `149: awaiting A1 (FULL)`

Round 2: run after this file, 07-audit-task.md and my `--log` line (`04:46 | I3 | 149 | PASS | sent to audit: yes`) were written, exit 1. The only non-none lines are 122's (`I3 FAIL: 122`, `LOOP LIMIT: 122 ...`), which is the parked baseline. INCOMPLETE, UNTRACKED CHANGE, UNCOMMITTED STEP, STASH, REAL-DATA FIELD, SKIPPED and A1 FAIL are none. Round 1's line was `149: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))`.

## Sent back / sent to Audit
Round 2: PASS, sent to Audit: work/149/07-audit-task.md.

Round 1 (FAIL, sent back to I1 I2; closed in round 2):
Sent back (round 1 FAIL); no 07 written.
- To I1:
  - F-1: 04 Compound checks has two targets named `main` (scripts/fetch_real_data.py, ccbot/realtest.py). Their `--check 05` runs cannot both exit 0 (item 125; conjuncts.py known gap "two files with one function name share a key prefix"). Re-plan so that every target's `--check 05` exits 0. One way is I2's option (a): move the `--put-feasibility` branch body into a named helper in ccbot/realtest.py, make it the target in place of realtest `main`, and give realtest `main`'s rows non-key ids, so they are not read as `main/` keys. Another way is to keep realtest `main` and give the fetcher's `main` work to a named helper (e.g. a `_run(a)` function). State which rows move or are renamed.
  - F-2: plan the item-059 negative test(s) for `verify_pair`'s `str(e).startswith(UNEXPECTED)`: a RuntimeError whose text holds `unexpected response: ` after other text must give `request failed: RuntimeError`. Optionally also add a non-RuntimeError whose text starts with the prefix, which would turn 05's equivalent fr024 into a kill. Correct 04's RI-012 line.
  - Decide A-1 (put days after the last close: count or name them), A-2 (Success + exact echo + absent/null `rows` on an empty page: error or empty page) and A-3 (malformed SPEC: traceback or named FAIL).
- To I2, after I1's round-2 plan: build F-1 and F-2 (and any A-1..A-3 change I1 plans). The new negative test must kill a mutant like i3-unexp-substring. Re-run the affected mutant rows and every conjuncts `--check 05`; all 9 must exit 0. Commit code with its 05 change.
