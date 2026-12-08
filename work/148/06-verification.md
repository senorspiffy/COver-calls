# 06 Verification - 148
Verdict: PASS (round 2; earlier rounds: FAIL r1)
Sent back to: none
Scratch dir: /home/claude/scratchpad/i3-148-r1-uemtoz3_
Scratch dir: /home/claude/scratchpad/i3-148-r2-kxbok0v3

## Round 2 result (PASS)
Verified by I3 on 2026-12-08 at head e48b7cd (round 2 build b2025b0, tests only; I2 log commit f080dce; 05 fixes 2a13f6c and e48b7cd). `git diff --stat b2025b0 e48b7cd` lists only logs/implementation/2026-12-08.md and work/148/05-build-report.md, and `git diff --stat 649a9ed e48b7cd -- scripts/check_pipeline.py CLAUDE.md work/148/request.md` prints nothing (exit 0). The code, CLAUDE.md and the Adopts line are therefore the round 1 build I checked in round 1 (`## I2 audit`, probes P1-P4), and that audit still holds. Worktree `/home/claude/scratchpad/i3-148-r2-kxbok0v3/wt` (`git worktree add --detach e48b7cd`). `git rev-parse --is-shallow-repository` printed `false`. No `git stash` was run anywhere.

Both round 1 problems are closed:
1. Plan gaps G1-G5 (to I1). 04 `## Round 2` adds fixtures k-G1, k-G2, k-G3 (BLOCKED leg and lowercase `pass` leg), k-G4 and the G5 assert, each from my probe Q or from a hand trace. It also adds k-N1 to k-N4, which pin the read-failure rule (the exit code decides, stdout is never read on a failure, a signal exit -9 included; Python subprocess docs, research 5). In my own runner, the round 1 survivors a33, a36, ao2, a39, M5, M14 (my X3), ao4 and uo2 are all KILLED, each by the fixture 04 names, and so are the crash-only rows a08, a46, a28 and a29.
2. Column-0 equivalents (to I2). I1 ruled that only a04 is equivalent (research 7), and that a05, a13, a31, a34, a45, a48, a50 and a51 get fixtures (research 5-6). I re-checked research 5: `_git` returns `r.returncode` as it is, so a negative exit is a real input and the round 1 "never negative" reason did not hold for a13 and a50. 05's round 2 run section has one column-0 line, `equivalent: adopts/cmp@+10.1:le ...`. I agree with it: `if grep[1] not in (0, 1): return` comes first and `grep is None` returns before that, so the line runs only on {0, 1}, where `<= 0` equals `== 0`. My runner leaves a04 SURVIVED and kills the other eight. `conjuncts.py --check` on 05 exits 0 for both targets.

Nothing is left to send back. The full suite has only the known 122 failure (its first assert is still 148's step-6 line with `ADOPTED (148)`, as 04 predicts before A1 PASS). Details under `## Tests re-run (round 2)`.

## Round 1 record

Verified by I3 on 2026-12-08 at head 7928683 (build 649a9ed + I2 log commit 7928683; `git diff --stat 649a9ed 7928683` lists only work/148/05-build-report.md and logs/implementation/2026-12-08.md). Worktrees `/home/claude/scratchpad/i3-148-r1-uemtoz3_/wt` (full suite) and `/home/claude/scratchpad/i3-148-r1-uemtoz3_/wt2` (hand probes, base run, S-F4), both `git worktree add --detach 7928683`. `git rev-parse --is-shallow-repository` printed `false`; `remote.origin.fetch` is `+refs/heads/*:refs/remotes/origin/*`; `git fetch origin` exit 0. No `git stash` was run anywhere.

## Why FAIL (round 1; problems 1 and 2 closed in round 2, see `## Round 2 result`)
The code is line-for-line the plan and does what 03 c1-c6 say (my probes P1-P4 below), the suite has only the known 122 failure, and both guardrails are in. It fails on the plan's own test bar: 04 Expected result says "Every mutant id above is KILLED by a named test, or recorded as EQUIVALENT with a measured reason", and 04 Guardrail tests says each printed conjunct key fails a fixture "or a column-0 equivalent: <key> <reason>". Neither holds.

1. To I1 (plan gaps G1-G5; I2 was right to stop and write them back, not improvise; same shape as 146 r1 problem 1). Survivors on lines item 148 added that are not equivalent. My own runner repeats them (rows M5, G1a, G1b, G2, G3, G4 SURVIVED below) and my scratch fixtures (probe Q below) show the build passes each proposed fixture and each fixture kills its mutant:
   - G1 (I2 a33, a36, ao2; my G1a, G1b): c4 "last unit that added the SHA" is pinned only when the Adopts line is the last edit of request.md. This path is real: a `Waived:` or `Loop limit:` line added to request.md after A1 PASS. Probe P2 on the real repo shows the build keeps `ADOPTS: 148 f98d552 CLEARED` after such an edit; the mutants turn it into ADDED_AFTER_CLOSE. Ask: add fixture k-G1 = T2's repo plus a later commit that appends `Waived: none (later edit)` to request.md, expecting `UNTRACKED CHANGE: none (cutoff ...)`, `ADOPTS: 151 <u7> CLEARED`, exit 0. Measured (Q): passes on the build, kills a33, a36, ao2.
   - G3 (04's own plan id M5): no fixture has a last `A1 result:` word that is neither PASS nor FAIL, so M5 survives, against 04 Expected result. Probe P3 shows the build gives ADOPTED for `A1 result: BLOCKED`, while M5 would clear it. Ask: k-G3 = 07 `x\nA1 result: BLOCKED (x)\n`, expecting `... ADOPTED (151)`, `ADOPTS: 151 <u7> ADOPTED`, exit 1. Measured (Q): passes on the build, kills M5. Also add a lowercase `A1 result: pass (x)` leg expecting CLEARED (04 Files 1 step 6 says case-insensitive; my X3, `.upper()` dropped, SURVIVED).
   - G2 (I2 a39; my G2): "no adding unit -> ADDED_AFTER_CLOSE" (04 step 5) has no fixture. I2's in-process T7b-shape fixture (05 Deviations 7) is the ask; it needs I1 to name it.
   - G4 (I2 ao4; my G4): c3 reads the item at `sha^1`; no fixture has a unit that adds code, an item's step files and that item's closing 07 in one commit. Ask: the fixture 05 Deviations 7 G4 describes, expecting `REFUSED NOT_UNTRACKED`.
   - G5 (I2 uo2): the ADOPTS line for a full-clone walk error is unasserted. Ask: in test_cutoff_missing_in_full_repo_fails, assert the line starts `ADOPTS: not checked (cutoff 0000000 not in HEAD's history`. Measured (Q): passes on the build, kills uo2. (My G5 row, the text replaced by `none`, is already KILLED by T13; uo2's wrap-only change is not.)
2. To I2 (form, after I1's round). 05 argues the equivalents a04, a05, a13, a31, a34, a45, a48, a50, a51 only in indented bullets under a SURVIVED table row; 04 asks for a column-0 `equivalent: <key> <reason>` line per key (conjuncts.py EQUIV_RE). Same ruling as 146 r1 problem 2 / R2-C3: a SURVIVED row plus a bullet is not the column-0 equivalent. I checked each reason and agree with all nine (a34: after the last adding unit every later unit has the SHA in `before`, so the last unit with the SHA absent before is the adding unit; a31: a unit not touching request.md has equal sets at c and c^1). The crash-only rows a08, a46, a28, a29 are not equivalents (TypeError, fails loud); 04 should say whether they are named gaps (I1) or need a fixture.

Not sent back (notes):
- My X7 row was a weak mutant (its `['PASS']` branch runs only when `_git` returns None mid-run), so it SURVIVED for the same reason as I2's a45/a48; it is not a finding.
- python3.10 is not on PATH (`env: 'python3.10': No such file or directory`); python3.11 compile exit 0, and `test_every_py_compiles_on_oldest_python` ran (passed) on 3.11, not skipped.

## I1 audit (plan vs research)
- 03 Status READY; check_handoff re-run PASS (below), `77 rows -> 71 as-is, 6 fixed, 0 removed`.
- Rule trace: every 03 clause c1-c6 and map steps 1-8 map to a plan line (04 Rule trace, checked row by row against 03's Implementation map and Missing inputs). DROPPED rows: CI (c) to the person (03 open question 7) and the templates/request.md Adopts field (not in 03's map, orchestrator constraint); both stated and offered as follow-ups.
- Additions beyond 03, each sourced: (1) c4 from `_walk`'s per-unit file lists, not a path-limited `git log` (git-log docs, History Simplification, quoted); (2) git grep exit codes and the `git show` per candidate (fences/comments need the full text); (3) `Code paths:` line format so the drift test can parse it; (4) step 6 assert placed before the exit-code branch (RI-018; tests/test_pipeline_check.py L247); (5) ADOPTS order and BAD_LINE form; T16 added. Research 1 (Projects docs: project threads load root CLAUDE.md, not hooks) supports the CLAUDE.md channel. No unsourced addition.
- One correction to 03 map step 1 ("one git call for the lines") is stated in the Rule trace with its reason. Mutant ids M9-M13 are 04 additions for the new branches.
- Gap: 04's fixture list cannot kill M5 (its own id) or the c4 "last" clause when request.md changes after the adding unit; I1 could not see that without a run, so it goes back as a plan gap (problem 1).
- Rule the person follows (001): none changed; no rule text needed. Nothing under ccbot/ or config/ changes (`git diff --stat a58ffab 7928683 -- ccbot/ config/` prints nothing).

## I2 audit (build vs plan)
`git diff a58ffab 649a9ed`, read against 04 Files 1-4:
- scripts/check_pipeline.py: ADOPT_LINE exactly as 04 (fullmatch only, lowercase hex); ADOPT_PATH is 04 step 1's path fullmatch as a constant. `adopts(units)` follows steps 1-6 in order: one `git grep -l -e '^Adopts:' HEAD -- 'work/*/request.md'` (exit 1 none, 2+ not checked, failed True), `git show HEAD:` per candidate through `_md_lines`, BAD_LINE, dedup, c2 `sha not in walked`, c3 the same test as the 053 entry rule, c4 last adding unit from the walk's file lists with `_adopt_set(c)` vs `_adopt_set(c^1)` and `_open_at(added^1)`, c5 last `A1 result:` PASS case-insensitive. `untracked_changes` returns a third element; walk error / below give not checked with failed False and no adoption; CLEARED dropped, ADOPTED appended; `main()` prints ADOPTS after UNTRACKED CHANGE and ORs `untracked[2][1]`. Docstring ADOPTS paragraph holds c1-c6, the pattern text, BAD_LINE form, order and limits.
- Deviations 1-8 in 05: each is forced by 04's third tuple element (three existing call sites read `[:2]`/unpack three; GIT_CENSUS +4 with reasons), or is a helper naming 04's own steps (`_adopt_rows`, `_adopt_set`, `_not_checked` to avoid `not checked (not checked (`), or a test merge (T2/T3 one test, T16 second leg). None changes a rule. Accepted.
- tests: T0-T16 with T3b, T6b, T7b, T13b present as `test_adopt_t*` (20 tests), `test_adopt_rule_in_docstring`, `test_claude_md_names_code_paths` (one `Code paths:` line, fullmatch, tuple == CODE_PATHS, < 200 lines, no `<!--`), and the step-6 assert at L242 before the exit-code branch.
- CLAUDE.md: 19 lines, every 04 Files 3 element present, no HTML comment, no fence. work/148/request.md: column-0 `Adopts: f98d552fbceadb60d6fad169ced2dceee01f8e06` after `Date:`, added in 649a9ed together with code and 05; `git show 649a9ed^1:work/148/07-audit-task.md` fails (exit 128), so 148 was open at the adding commit's parent (S-A2).
- RI-012 negative tests: T12 has the pattern inside other text (`Adopts: <sha> extra` -> BAD_LINE; fenced, commented, indented and lowercase lines ignored); T4 short and uppercase SHAs. Present.
- Connectivity re-done: every new name has a caller (grep in check_pipeline.py: ADOPT_LINE in `_adopt_rows`; ADOPT_PATH, `_adopt_set` in `adopts`; `_adopt_rows` in `adopts`/`_adopt_set`; `_not_checked` and `adopts` in `untracked_changes`; `untracked[2]` in `main()`), every output is read (ADOPTS line by the T fixtures and A1's daily run; exit term by X6-killing tests).
- Grep reasons in 05: the two missing-data grep hits (`files is not None and path in files`, `audit is not None and audit[1] == 0`) both fail closed: a unit with no file list is never an adding unit (-> ADDED_AFTER_CLOSE), an unreadable 07 gives no verdicts (-> ADOPTED). Agreed. The `< 200` hit is the drift test's line count. Agreed.
- Data-window edges (c4 is a window over the walk): before the first value (line present at or before the cutoff -> no adding unit -> ADDED_AFTER_CLOSE: rule present, unpinned = G2), after the last value (request.md edited after the adding unit = G1, unpinned), and a gap (line removed then re-added: T9 leg 2, pinned). Two of three edges are unpinned; that is problem 1.

## plan30k report (05) checked against 03
Every number in 05's plan30k section matches 03's Self-check: S8 total 30,000; S3 monthly 2 lots <= $35.25, 3 lots <= $23.50; S6 weekly 2 <= $31.50, 3 <= $21.00; S5 reserve 2,200 and 28,200 > 23,500; S-F1 estimate dates; S-F2 0 of 8; S-F3 OXY 9 entry days Dec 9, 10, 11, 15, 16, 17, 18, 22, 23, NO_EXPIRY Dec 24/28; X1 wording as R3 corrected it (first passing bench in list order, same scan). The text states adoption is not approval of plan30k, offers Project instructions to the person (note ii) and carries note (i) for A1 on RI-001's "Mon/Tue weekly -> None" text. RI-001 feasibility re-run with the bot's own pickers (S-F4, below): 9 Tuesdays, 0 Mondays, same nine dates as 03 and 05. No config/ change is proposed in the PR; config questions go to the person.

## Tests re-run (output)
Bytecode guard (item 107), on every python3 command below:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i3-148-r1-uemtoz3_/pyc-73jha8lj python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratchpad/i3-148-r1-uemtoz3_/pyc-73jha8lj
```
check_handoff (03 exists):
```
$ python3 scripts/check_handoff.py 148
sources count (unique URLs in 01-research.md): 8
fact-check rows: 77
totals line: 77 rows -> 71 as-is, 6 fixed, 0 removed
PASS
exit 0
```
Compile (RI-008): `python3.11 -m py_compile scripts/check_pipeline.py tests/test_pipeline_check.py` exit 0; `python3.10`: `env: 'python3.10': No such file or directory` (not on PATH). tests/test_safety.py: `9 passed in 2.13s` (compile test ran on 3.11).

New tests (worktree wt): `22 passed, 818 deselected in 14.90s` (`-k "adopt or claude_md"`).

Full suite, worktree wt at 7928683, 01:00:16 to 01:05:04 UTC, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider`, exit 1, tail:
```
E         UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py ADOPTED (148) (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
E         ADOPTS: 148 f98d552 ADOPTED
...
tests/test_pipeline_check.py:242: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1697 passed, 1 skipped in 286.31s (0:04:46)
```
Same counts as 05 (1 failed, 1697 passed, 1 skipped). The one failure is the known 122 test; its first failing assert is now 148's step-6 line with the `ADOPTED (148)` entry, the state 04's step 6 risk note predicts before 148's A1 PASS (the dump still shows `I3 FAIL: 122` and `LOOP LIMIT: 122`).

Branch HEAD check (04 Tests and checks; feasibility 1 eligible SHA of 1 entry), main checkout at 7928683, exit 1:
```
UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py ADOPTED (148) (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
ADOPTS: 148 f98d552 ADOPTED
$ git show 649a9ed^1:work/148/07-audit-task.md
fatal: path 'work/148/07-audit-task.md' does not exist in '649a9ed^1'
show exit 128
```
Guardrail would have caught it (BUG): at the base a58ffab (wt2) the same run prints only `UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py (item 053: ...)` with no ADOPTS line and no way to clear it (exit 1 every day). With the build, the entry is ADOPTED (exit 1 held) until A1 PASS. Probes in wt2 (scratch commits on a detached worktree, never pushed; exit 1 in each is 122's):
```
--- P1: 07 with A1 result: PASS
UNTRACKED CHANGE: none
ADOPTS: 148 f98d552 CLEARED
--- P2 (G1): request.md edited after PASS, Adopts line kept
UNTRACKED CHANGE: none
ADOPTS: 148 f98d552 CLEARED
--- P3 (G3): last A1 result BLOCKED
UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py ADOPTED (148) (item 053: ...)
ADOPTS: 148 f98d552 ADOPTED
--- P4: last A1 result FAIL
UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py ADOPTED (148) (item 053: ...)
ADOPTS: 148 f98d552 ADOPTED
```
The prevention half (root CLAUDE.md read by project threads) cannot be run here; it is pinned by test_claude_md_names_code_paths (C1, C4 KILLED below).

S-F4 re-run (RI-001), bot's own `scan_calendar`, `fridays`, `pick_expiry(d, fridays(cal), (5, 9))`, every Mon/Tue 2026-01-01..2028-12-31 that is a trading day, script `/home/claude/scratchpad/i3-148-r1-uemtoz3_/sf4.py`:
```
Tuesdays: 9 ['2026-03-24 2026-04-02 9', '2026-06-09 2026-06-18 9', '2026-06-23 2026-07-02 9', '2026-12-15 2026-12-24 9', '2026-12-22 2026-12-31 9', '2027-03-16 2027-03-25 9', '2027-06-08 2027-06-17 9', '2027-12-14 2027-12-23 9', '2028-04-04 2028-04-13 9']
Mondays: 0
skipped (scan_calendar raised): 44
```
Probe Q (proposed fixtures, scratch file `/home/claude/scratchpad/i3-148-r1-uemtoz3_/test_i3_probe.py` copied into wt2/tests and removed after; each mutant applied to wt2's check_pipeline.py and restored with `git checkout HEAD -- scripts/check_pipeline.py`, `cmp` with the saved copy printed `restored`):
```
== build
3 passed in 2.71s
== a33
FAILED tests/test_i3_probe.py::test_g1_request_edit_after_close_keeps_cleared
1 failed, 2 passed in 2.93s
== a36
FAILED tests/test_i3_probe.py::test_g1_request_edit_after_close_keeps_cleared
1 failed, 2 passed in 1.85s
== ao2
FAILED tests/test_i3_probe.py::test_g1_request_edit_after_close_keeps_cleared
1 failed, 2 passed in 2.14s
== M5
FAILED tests/test_i3_probe.py::test_g3_last_a1_word_not_pass_is_adopted
1 failed, 2 passed in 1.74s
== uo2
FAILED tests/test_i3_probe.py::test_g5_walk_error_adopts_not_checked
1 failed, 2 passed in 2.13s
```

Compound checks (item 125), `conjuncts.py --check` on 05 (both exit 0):
```
$ python3 scripts/conjuncts.py scripts/check_pipeline.py adopts --check work/148/05-build-report.md
adopts/cmp@+6.1:is-not grep is None
adopts/cmp@+8.1:in grep[1] not in (0, 1)
adopts/cmp@+10.1:ne grep[1] == 0
adopts/cmp@+10.1:le grep[1] == 0
adopts/cmp@+10.1:ge grep[1] == 0
adopts/test@+11.1:negate m
adopts/or@+17.1:swap show is None or show[1] != 0
adopts/opnd@+17.1:drop show is None
adopts/cmp@+17.1:is-not show is None
adopts/opnd@+17.2:drop show[1] != 0
adopts/cmp@+17.2:eq show[1] != 0
adopts/cmp@+17.2:lt show[1] != 0
adopts/cmp@+17.2:gt show[1] != 0
adopts/cmp@+18.1:is-not show is None
adopts/cmp@+23.1:is-not sha is None
adopts/cmp@+27.1:not-in sha in seen
adopts/cmp@+31.1:in sha not in walked
adopts/or@+35.1:swap files is None or not [f for f in files if _is_code(f, CODE_PATHS)] \ or any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/opnd@+35.1:drop files is None
adopts/cmp@+35.1:is-not files is None
adopts/opnd@+35.2:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/not@+35.1:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/test@+35.1:negate _is_code(f, CODE_PATHS)
adopts/opnd@+36.1:drop any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/test@+36.1:negate m
adopts/cmp@+38.1:is-not code is None
adopts/cmp@+39.1:is-not changes is None
adopts/and@+41.1:swap files is not None and path in files
adopts/opnd@+41.1:drop files is not None
adopts/cmp@+41.1:is files is not None
adopts/opnd@+41.2:drop path in files
adopts/cmp@+41.2:not-in path in files
adopts/and@+44.1:swap sha in now and sha not in before
adopts/opnd@+44.1:drop sha in now
adopts/cmp@+44.1:not-in sha in now
adopts/opnd@+44.2:drop sha not in before
adopts/cmp@+44.2:in sha not in before
adopts/or@+46.1:swap added is None or not _open_at(f"{added}^1", item)
adopts/opnd@+46.1:drop added is None
adopts/cmp@+46.1:is-not added is None
adopts/opnd@+46.2:drop not _open_at(f"{added}^1", item)
adopts/not@+46.1:drop not _open_at(f"{added}^1", item)
adopts/cmp@+48.1:is code is not None
adopts/cmp@+52.1:is-not cleared is None
adopts/and@+54.1:swap audit is not None and audit[1] == 0
adopts/opnd@+54.1:drop audit is not None
adopts/cmp@+54.1:is audit is not None
adopts/opnd@+54.2:drop audit[1] == 0
adopts/cmp@+54.2:ne audit[1] == 0
adopts/cmp@+54.2:le audit[1] == 0
adopts/cmp@+54.2:ge audit[1] == 0
adopts/and@+55.1:swap bool(verdicts) and verdicts[-1].upper() == "PASS"
adopts/opnd@+55.1:drop bool(verdicts)
adopts/opnd@+55.2:drop verdicts[-1].upper() == "PASS"
adopts/cmp@+55.1:ne verdicts[-1].upper() == "PASS"
adopts/test@+56.1:negate cleared
NOT LISTED other-call 25
NOT LISTED subscript 15
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 19
CONJUNCTS 56
CHECK 56 of 56 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ python3 scripts/conjuncts.py scripts/check_pipeline.py untracked_changes --check work/148/05-build-report.md
untracked_changes/cmp@+5.1:is-not _git("rev-parse", "HEAD") is None
untracked_changes/or@+8.1:swap walked or _walk(cutoff)
untracked_changes/opnd@+8.1:drop walked
untracked_changes/opnd@+8.2:drop _walk(cutoff)
untracked_changes/test@+9.1:negate error
untracked_changes/cmp@+13.1:is-not files is None
untracked_changes/test@+16.1:negate _is_code(f, CODE_PATHS)
untracked_changes/not@+17.1:drop not code
untracked_changes/test@+19.1:negate m
untracked_changes/not@+20.1:drop not any(_open_at(f"{c}^1", i) for i in items)
untracked_changes/test@+22.1:negate below
untracked_changes/not@+24.1:drop not entries
untracked_changes/test@+28.1:negate isinstance(got[0], str)
untracked_changes/or@+32.1:swap "; ".join(rows) or "none"
untracked_changes/opnd@+32.1:drop "; ".join(rows)
untracked_changes/opnd@+32.2:drop "none"
untracked_changes/test@+35.1:negate any(state == "CLEARED" for _, state in states)
untracked_changes/cmp@+35.1:ne state == "CLEARED"
untracked_changes/cmp@+37.1:ne state == "ADOPTED"
untracked_changes/test@+38.1:negate ids
untracked_changes/not@+39.1:drop not kept
NOT LISTED other-call 26
NOT LISTED subscript 7
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 21
CHECK 21 of 21 listed covered, 0 missing, 0 unknown
exit 0
```

Same commands with `--check` on this 06 (run on this file before this block was inserted; my table rows use plan/gap ids, not conjunct keys, so every key is MISSING here; 05 carries the per-key table and its run exits 0):
```
$ python3 scripts/conjuncts.py scripts/check_pipeline.py adopts --check work/148/06-verification.md
adopts/cmp@+6.1:is-not grep is None
adopts/cmp@+8.1:in grep[1] not in (0, 1)
adopts/cmp@+10.1:ne grep[1] == 0
adopts/cmp@+10.1:le grep[1] == 0
adopts/cmp@+10.1:ge grep[1] == 0
adopts/test@+11.1:negate m
adopts/or@+17.1:swap show is None or show[1] != 0
adopts/opnd@+17.1:drop show is None
adopts/cmp@+17.1:is-not show is None
adopts/opnd@+17.2:drop show[1] != 0
adopts/cmp@+17.2:eq show[1] != 0
adopts/cmp@+17.2:lt show[1] != 0
adopts/cmp@+17.2:gt show[1] != 0
adopts/cmp@+18.1:is-not show is None
adopts/cmp@+23.1:is-not sha is None
adopts/cmp@+27.1:not-in sha in seen
adopts/cmp@+31.1:in sha not in walked
adopts/or@+35.1:swap files is None or not [f for f in files if _is_code(f, CODE_PATHS)] \ or any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/opnd@+35.1:drop files is None
adopts/cmp@+35.1:is-not files is None
adopts/opnd@+35.2:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/not@+35.1:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/test@+35.1:negate _is_code(f, CODE_PATHS)
adopts/opnd@+36.1:drop any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/test@+36.1:negate m
adopts/cmp@+38.1:is-not code is None
adopts/cmp@+39.1:is-not changes is None
adopts/and@+41.1:swap files is not None and path in files
adopts/opnd@+41.1:drop files is not None
adopts/cmp@+41.1:is files is not None
adopts/opnd@+41.2:drop path in files
adopts/cmp@+41.2:not-in path in files
adopts/and@+44.1:swap sha in now and sha not in before
adopts/opnd@+44.1:drop sha in now
adopts/cmp@+44.1:not-in sha in now
adopts/opnd@+44.2:drop sha not in before
adopts/cmp@+44.2:in sha not in before
adopts/or@+46.1:swap added is None or not _open_at(f"{added}^1", item)
adopts/opnd@+46.1:drop added is None
adopts/cmp@+46.1:is-not added is None
adopts/opnd@+46.2:drop not _open_at(f"{added}^1", item)
adopts/not@+46.1:drop not _open_at(f"{added}^1", item)
adopts/cmp@+48.1:is code is not None
adopts/cmp@+52.1:is-not cleared is None
adopts/and@+54.1:swap audit is not None and audit[1] == 0
adopts/opnd@+54.1:drop audit is not None
adopts/cmp@+54.1:is audit is not None
adopts/opnd@+54.2:drop audit[1] == 0
adopts/cmp@+54.2:ne audit[1] == 0
adopts/cmp@+54.2:le audit[1] == 0
adopts/cmp@+54.2:ge audit[1] == 0
adopts/and@+55.1:swap bool(verdicts) and verdicts[-1].upper() == "PASS"
adopts/opnd@+55.1:drop bool(verdicts)
adopts/opnd@+55.2:drop verdicts[-1].upper() == "PASS"
adopts/cmp@+55.1:ne verdicts[-1].upper() == "PASS"
adopts/test@+56.1:negate cleared
NOT LISTED other-call 25
NOT LISTED subscript 15
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 19
CONJUNCTS 56
MISSING adopts/cmp@+6.1:is-not
MISSING adopts/cmp@+8.1:in
MISSING adopts/cmp@+10.1:ne
MISSING adopts/cmp@+10.1:le
MISSING adopts/cmp@+10.1:ge
MISSING adopts/test@+11.1:negate
MISSING adopts/or@+17.1:swap
MISSING adopts/opnd@+17.1:drop
MISSING adopts/cmp@+17.1:is-not
MISSING adopts/opnd@+17.2:drop
MISSING adopts/cmp@+17.2:eq
MISSING adopts/cmp@+17.2:lt
MISSING adopts/cmp@+17.2:gt
MISSING adopts/cmp@+18.1:is-not
MISSING adopts/cmp@+23.1:is-not
MISSING adopts/cmp@+27.1:not-in
MISSING adopts/cmp@+31.1:in
MISSING adopts/or@+35.1:swap
MISSING adopts/opnd@+35.1:drop
MISSING adopts/cmp@+35.1:is-not
MISSING adopts/opnd@+35.2:drop
MISSING adopts/not@+35.1:drop
MISSING adopts/test@+35.1:negate
MISSING adopts/opnd@+36.1:drop
MISSING adopts/test@+36.1:negate
MISSING adopts/cmp@+38.1:is-not
MISSING adopts/cmp@+39.1:is-not
MISSING adopts/and@+41.1:swap
MISSING adopts/opnd@+41.1:drop
MISSING adopts/cmp@+41.1:is
MISSING adopts/opnd@+41.2:drop
MISSING adopts/cmp@+41.2:not-in
MISSING adopts/and@+44.1:swap
MISSING adopts/opnd@+44.1:drop
MISSING adopts/cmp@+44.1:not-in
MISSING adopts/opnd@+44.2:drop
MISSING adopts/cmp@+44.2:in
MISSING adopts/or@+46.1:swap
MISSING adopts/opnd@+46.1:drop
MISSING adopts/cmp@+46.1:is-not
MISSING adopts/opnd@+46.2:drop
MISSING adopts/not@+46.1:drop
MISSING adopts/cmp@+48.1:is
MISSING adopts/cmp@+52.1:is-not
MISSING adopts/and@+54.1:swap
MISSING adopts/opnd@+54.1:drop
MISSING adopts/cmp@+54.1:is
MISSING adopts/opnd@+54.2:drop
MISSING adopts/cmp@+54.2:ne
MISSING adopts/cmp@+54.2:le
MISSING adopts/cmp@+54.2:ge
MISSING adopts/and@+55.1:swap
MISSING adopts/opnd@+55.1:drop
MISSING adopts/opnd@+55.2:drop
MISSING adopts/cmp@+55.1:ne
MISSING adopts/test@+56.1:negate
CHECK 0 of 56 listed covered, 56 missing, 0 unknown
exit 1
```
```
$ python3 scripts/conjuncts.py scripts/check_pipeline.py untracked_changes --check work/148/06-verification.md
untracked_changes/cmp@+5.1:is-not _git("rev-parse", "HEAD") is None
untracked_changes/or@+8.1:swap walked or _walk(cutoff)
untracked_changes/opnd@+8.1:drop walked
untracked_changes/opnd@+8.2:drop _walk(cutoff)
untracked_changes/test@+9.1:negate error
untracked_changes/cmp@+13.1:is-not files is None
untracked_changes/test@+16.1:negate _is_code(f, CODE_PATHS)
untracked_changes/not@+17.1:drop not code
untracked_changes/test@+19.1:negate m
untracked_changes/not@+20.1:drop not any(_open_at(f"{c}^1", i) for i in items)
untracked_changes/test@+22.1:negate below
untracked_changes/not@+24.1:drop not entries
untracked_changes/test@+28.1:negate isinstance(got[0], str)
untracked_changes/or@+32.1:swap "; ".join(rows) or "none"
untracked_changes/opnd@+32.1:drop "; ".join(rows)
untracked_changes/opnd@+32.2:drop "none"
untracked_changes/test@+35.1:negate any(state == "CLEARED" for _, state in states)
untracked_changes/cmp@+35.1:ne state == "CLEARED"
untracked_changes/cmp@+37.1:ne state == "ADOPTED"
untracked_changes/test@+38.1:negate ids
untracked_changes/not@+39.1:drop not kept
NOT LISTED other-call 26
NOT LISTED subscript 7
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 21
MISSING untracked_changes/cmp@+5.1:is-not
MISSING untracked_changes/or@+8.1:swap
MISSING untracked_changes/opnd@+8.1:drop
MISSING untracked_changes/opnd@+8.2:drop
MISSING untracked_changes/test@+9.1:negate
MISSING untracked_changes/cmp@+13.1:is-not
MISSING untracked_changes/test@+16.1:negate
MISSING untracked_changes/not@+17.1:drop
MISSING untracked_changes/test@+19.1:negate
MISSING untracked_changes/not@+20.1:drop
MISSING untracked_changes/test@+22.1:negate
MISSING untracked_changes/not@+24.1:drop
MISSING untracked_changes/test@+28.1:negate
MISSING untracked_changes/or@+32.1:swap
MISSING untracked_changes/opnd@+32.1:drop
MISSING untracked_changes/opnd@+32.2:drop
MISSING untracked_changes/test@+35.1:negate
MISSING untracked_changes/cmp@+35.1:ne
MISSING untracked_changes/cmp@+37.1:ne
MISSING untracked_changes/test@+38.1:negate
MISSING untracked_changes/not@+39.1:drop
CHECK 0 of 21 listed covered, 21 missing, 0 unknown
exit 1
```

Mutants: my own rows (28: the plan ids M1-M13 in my own forms, C1, C4, the gap rows G1a-G5, extra probes X1-X7), `/home/claude/scratchpad/i3-148-r1-uemtoz3_/gen/rows.json` from `gen/rows.py` (exits 1 unless each anchor occurs once at 7928683), at 7928683 (build + 05), 01:01:18 to 01:16:54 UTC. Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i3-148-r1-uemtoz3_/pyc-73jha8lj python3 scripts/mutants.py --ref 7928683 --rows /home/claude/scratchpad/i3-148-r1-uemtoz3_/gen/rows.json --paths tests/test_pipeline_check.py -k "adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk" --deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items --scratch /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut --timeout 300`, exit 0 (the `exit 0` line was appended by the shell). Whole runner output:
```
REF 7928683 = 7928683a1ecf83ab8009f7f5576a2a1ea829aea1
FILE CLAUDE.md sha256 45019dcbf448e86c7c39a82d3d02e832646b5c085abcefdf8e16c0340392300a == 7928683a1ecf:CLAUDE.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7928683a1ecf:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == 7928683a1ecf:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7928683a1ecf:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 3cf6b463a674ed20a86571c671068de0667b48b0b3ab2197dc3fde7de08210d2 == 7928683a1ecf:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-base-l6wgofcz
BASE exit 0 | 144 ids | 7928683a1ecf | 144 passed, 0 skipped
M1 KILLED | 1 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-0-rxpnwymi
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M2 KILLED | 3 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-1-h9oajyep
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M3 KILLED | 1 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-2-keyw3o2a
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M4 KILLED | 2 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-3-xgthbpge
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M5 SURVIVED | 0 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-4-414n26mj
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M6 KILLED | 3 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-5-ry8zyhd4
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_git_call_census
    FAILED tests.test_pipeline_check::test_read_census
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M7 KILLED | 2 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-6-lqxog2t8
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M8 KILLED | 2 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-7-cf5_zjq7
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M9 KILLED | 1 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-8-c6b7bxfk
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M10 KILLED | 1 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-9-dsgyqk8y
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M11 KILLED | 5 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-10-93zsr1fk
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M12 KILLED | 1 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-11-s_x51ugm
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M13 KILLED | 1 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-12-ly5yqtlv
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
C1 KILLED | 1 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-13-0e8z3vjz
    FAILED tests.test_pipeline_check::test_claude_md_names_code_paths
RESTORED CLAUDE.md sha256 45019dcbf448
C4 KILLED | 1 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-14-8kgke583
    FAILED tests.test_pipeline_check::test_claude_md_names_code_paths
RESTORED CLAUDE.md sha256 45019dcbf448
G1a SURVIVED | 0 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-15-wznom67l
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
G1b SURVIVED | 0 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-16-wmn9_2j9
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
G2 SURVIVED | 0 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-17-rwgs7ijp
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
G3 SURVIVED | 0 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-18-eutncyw4
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
G4 SURVIVED | 0 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-19-u59og2ma
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
G5 KILLED | 1 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-20-p2dkcq_x
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
X1 KILLED | 2 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-21-5hom1enm
    FAILED tests.test_pipeline_check::test_adopt_rule_in_docstring
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
X2 KILLED | 1 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-22-4vg82o15
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
X3 SURVIVED | 0 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-23-yf436l_x
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
X4 KILLED | 1 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-24-sapm8ass
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
X5 KILLED | 18 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-25-e9igzwb5
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t13b_no_git
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
X6 KILLED | 4 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-26-w1fhwmld
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
X7 SURVIVED | 0 failed of 144 ids | ENV True /home/claude/scratchpad/i3-148-r1-uemtoz3_/mut/tmp2rp3u7zq/pyc-27-ybd5y4ba
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 28
exit 0
```

Mutant base: 144 ids at 7928683a1ecf
Mutant rows: 28

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| M1 | M1 | `ADOPT_LINE.fullmatch` -> `.search` | KILLED | test_adopt_t12_fenced_indented_lowercase_ignored |
| M2 | M2 | no c2 unit check | KILLED | test_adopt_t5_unknown_sha_not_a_unit, test_adopt_t6_second_parent_commit_not_a_unit, test_adopt_t6b_cutoff_sha_not_a_unit |
| M3 | M3 | no c3 code-file check | KILLED | test_adopt_t8_non_code_unit_not_untracked |
| M4 | M4 | no c4 forgery check (`_open_at(added^1)` dropped) | KILLED | test_adopt_t10_legacy_item_added_after_close, test_adopt_t9_added_after_close |
| M5 | M5 | clear on `not _open_at(HEAD)` instead of last PASS | SURVIVED | none |
| M6 | M6 | read request.md from the working tree | KILLED | test_adopt_t16_git_grep_or_show_failure_not_checked, test_git_call_census, test_read_census |
| M7 | M7 | ADOPTED-only entries give failed False | KILLED | test_adopt_t1_open_item_keeps_entry_and_exit_1, test_adopt_t3b_07_without_a1_line_is_adopted |
| M8 | M8 | shallow `below` block removed (adopts runs) | KILLED | test_adopt_t13_shallow_never_cleared, test_shallow_boundary_below_cutoff_entries_unconfirmed |
| M9 | M9 | c4 takes the first adding unit (`reversed`) | KILLED | test_adopt_t9_added_after_close |
| M10 | M10 | grep exit 2+ read as candidates | KILLED | test_adopt_t16_git_grep_or_show_failure_not_checked |
| M11 | M11 | REFUSED does not set failed | KILLED | test_adopt_t5_unknown_sha_not_a_unit, test_adopt_t6b_cutoff_sha_not_a_unit, test_adopt_t7_covered_unit_not_untracked, test_adopt_t7b_failed_diff_tree_not_untracked, test_adopt_t8_non_code_unit_not_untracked |
| M12 | M12 | clear needs every adopter CLEARED | KILLED | test_adopt_t15_any_passing_adopter_clears |
| M13 | M13 | fence/comment filter removed | KILLED | test_adopt_t12_fenced_indented_lowercase_ignored |
| C1 | C1 | drop `templates/` from CLAUDE.md | KILLED | test_claude_md_names_code_paths |
| C4 | C4 | second `Code paths:` line in CLAUDE.md | KILLED | test_claude_md_names_code_paths |
| G1a | G1a | c4 `sha in now and sha not in before` -> `sha in now` (I2 a36 shape) | SURVIVED | none |
| G1b | G1b | c4 `_adopt_set(c^1)` -> `set()` (I2 ao2) | SURVIVED | none |
| G2 | G2 | `added is None` no longer refuses (I2 a39) | SURVIVED | none |
| G3 | G3 | clear when last word != FAIL (I2 M5 shape) | SURVIVED | none |
| G4 | G4 | c3 `_open_at(sha^1)` -> `_open_at(sha)` (I2 ao4) | SURVIVED | none |
| G5 | G5 | walk-error ADOPTS text -> `none` (I2 uo2 neighbour) | KILLED | test_adopt_t13_shallow_never_cleared |
| X1 | X1 | ADOPT_LINE accepts uppercase hex | KILLED | test_adopt_rule_in_docstring, test_adopt_t4_short_and_uppercase_sha_bad_line |
| X2 | X2 | duplicate-SHA `seen` check removed | KILLED | test_adopt_t15_any_passing_adopter_clears |
| X3 | X3 | `.upper()` dropped in c5 | SURVIVED | none |
| X4 | X4 | `_not_checked` always wraps | KILLED | test_adopt_t13_shallow_never_cleared |
| X5 | X5 | ADOPTS print line removed | KILLED | test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close, test_adopt_t11_uncommitted_line_is_not_read, test_adopt_t12_fenced_indented_lowercase_ignored, test_adopt_t13_shallow_never_cleared, test_adopt_t13b_no_git, test_adopt_t14_fix_merged_as_merge_commit_self_covers, test_adopt_t15_any_passing_adopter_clears, test_adopt_t1_open_item_keeps_entry_and_exit_1, test_adopt_t2_t3_cleared_only_at_last_a1_pass, test_adopt_t3b_07_without_a1_line_is_adopted, test_adopt_t4_short_and_uppercase_sha_bad_line, test_adopt_t5_unknown_sha_not_a_unit, test_adopt_t6_second_parent_commit_not_a_unit, test_adopt_t6b_cutoff_sha_not_a_unit, test_adopt_t7_covered_unit_not_untracked, test_adopt_t8_non_code_unit_not_untracked, test_adopt_t9_added_after_close |
| X6 | X6 | ADOPTS failed term dropped from exit code | KILLED | test_adopt_t5_unknown_sha_not_a_unit, test_adopt_t6b_cutoff_sha_not_a_unit, test_adopt_t7_covered_unit_not_untracked, test_adopt_t8_non_code_unit_not_untracked |
| X7 | X7 | `audit[1] == 0` guard -> `['PASS']` only when audit is None | SURVIVED | none |

Outcomes: 20 KILLED, 8 SURVIVED, 0 ERROR; BASE exit 0 with 144 ids, no IDS CHANGED. Compared with 05: I2's run 1 printed `ROWS 107` and run 2 `ROWS 2`, BASE 116 and 96 ids at 649a9ed62687 (same check_pipeline.py and test file sha256 as my 7928683). M5 SURVIVED in both runs; M1-M4, M6-M13, C1, C4 KILLED in both; G1a/G1b/G2/G3/G4 repeat I2's a36/ao2/a39/M5/ao4. X3 (case) is a new survivor folded into problem 1; X7 is a weak mutant (note above).

## Tests re-run (round 2)
### I1 audit, round 2 (04 `## Round 2`, 1c65737)
- Scope: tests only. scripts/check_pipeline.py, CLAUDE.md and request.md stay byte-equal to 649a9ed (checked above). No rule the person follows (001) changes, and nothing under ccbot/ or config/ changes.
- Each 06 round 1 ask maps to a plan line: G1 to k-G1 (my exact fixture and expectation), G2 to k-G2 (I2's T7b-shape in-process fixture, 05 Deviations 7), G3 to k-G3 leg 1 plus the lowercase leg 2 I asked for (M14 = my X3), G4 to k-G4, G5 to the assert in test_cutoff_missing_in_full_repo_fails. The crash-only decision (R2-C3: fixtures, not named gaps) is reasoned from the runner's KILLED rule. Each expected text is either measured (probe Q) or traced from L2443-L2547; I re-read each trace against the `adopts` code and agree.
- Additions beyond my asks, each sourced: k-N1 to k-N4 (research 5, Python docs `CompletedProcess.returncode`, quoted; research 6, read determinism; 146 R2-C3 bar "holds for every input"). No unsourced addition. k-G3 leg 2 does not assert the exit code, with a stated reason (how classify treats a lowercase A1 word is outside 148). That is acceptable, because both of its lines pin c5's case rule and M14 is killed.
- Data-window edges of c4 (my round 1 note): before the first value is k-G2 (no adding unit, a39 KILLED), after the last value is k-G1 and k-N4 leg b (a later request.md edit, a33/a36/ao2/a34 KILLED), and a gap is T9 leg 2 (unchanged; my X8 KILLED by it). All three are now pinned.

### I2 audit, round 2 (b2025b0)
- `git diff 1c65737 b2025b0 -- tests/test_pipeline_check.py`: +163 lines. These are the G5 assert (2 lines, after the first `_untracked` leg, as 04) and eight `@NO_GIT` tests named `test_adopt_k_*`, placed after `test_adopt_t16_...`. I checked each against 04's tables: setup, patch keys and expected tuples match R2-C1/R2-C2 word for word (k-G2's `walked=` value and entry text; k-N1 legs None and `("", -9)` with `(exit none)`/`(exit -9)`; k-N2 legs None, -9 and 128 with PASS text on stdout; k-N3 T16's grep tuple with exit 1; k-N4's `B in dict(units)` / `Q in dict(units)` precondition and legs a/b). Legs are separated by `monkeypatch.undo()` plus `chdir`, as T16 does. No helper, docstring or code edit. Matches the plan line by line. No deviation is needed and 05 claims none beyond the A+B mutant split (Deviation 9).
- 05 round 2 form: the `## Test output (round 2, pasted)` / `### Round 2 build` heading (item 098). The 108 rows are pasted as twelve whole chunk outputs, each with its own `Mutant base:` / `Mutant rows:` copied from BASE/ROWS. The totals are 108 of 108, 107 KILLED, 1 SURVIVED (a04), which I re-tallied from the orchestrator's twelve `chunk*.out` files (read only): 107 `KILLED` lines, one `a04 SURVIVED`, 12 `BASE exit 0 | 152 ids | b2025b06f6f2`, 12 `exit 0`. Quoted in prose per item 122: 05's ROWS lines are 9, 9, 9, 9, 9, 7 (part A) and 10, 10, 10, 10, 10, 6 (part B). The single `equivalent:` line is at column 0 outside any fence. I2's killed partial run is named in prose only.
- Connectivity: no new function or name. Each new test is collected by the mutant selection (`adopt` or `cutoff` in its name), and my BASE shows 152 ids (144 + 8).
- Grep reasons (05 round 2): the missing-data grep and the 014 grep on the added test lines print nothing, and there is no ccbot/ or config/ change. Agreed.
- RI-012 negatives (unchanged code): T4/T12 stay. k-N3 adds a candidate path inside a failing grep's stdout, and k-G3 leg 2 adds the verdict word in another case.

### Re-runs
Bytecode guard (item 107), on every python3 command of this round (new pyc dir made by mkdtemp in my round 2 scratch dir):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i3-148-r2-kxbok0v3/pyc-egu6bogf python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratchpad/i3-148-r2-kxbok0v3/pyc-egu6bogf
```
check_handoff (03 exists), worktree wt:
```
$ python3 scripts/check_handoff.py 148
sources count (unique URLs in 01-research.md): 8
fact-check rows: 77
totals line: 77 rows -> 71 as-is, 6 fixed, 0 removed
PASS
exit 0
```
Compile (RI-008): `python3.11 -m py_compile tests/test_pipeline_check.py` printed `py_compile exit 0`. `which python3.10` printed nothing (exit 1): python3.10 is not on PATH. test_safety.py's compile test ran on 3.11 inside the suite (passed, not skipped).

04 check 3, new tests:
```
$ python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "adopt or claude_md or cutoff_missing_in_full"
...............................                                          [100%]
31 passed, 817 deselected in 15.42s
```
Full suite, worktree wt at e48b7cd, 05:18:39 to 05:24:15 UTC, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider`, exit 1, output `/home/claude/scratchpad/i3-148-r2-kxbok0v3/suite.out`, excerpt:
```
>       assert "UNTRACKED CHANGE: none" in out.splitlines(), out   # item 148: before the exit-code branch (RI-018)
E         I3 FAIL: 122, 148
E         LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E         UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py ADOPTED (148) (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new i
E         ADOPTS: 148 f98d552 ADOPTED
tests/test_pipeline_check.py:242: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1705 passed, 1 skipped in 334.48s (0:05:34)
```
The counts are the same as 05 round 2 (`1 failed, 1705 passed, 1 skipped`) and equal round 1's 1697 passed + 8. The one failure is the known 122 test, and its first failing assert is 148's step-6 line (04 risk note; `I3 FAIL: 148` in the dump is my round 1 verdict, which this round replaces).

Guardrail would have caught the original error (BUG, RI-007): unchanged since round 1. At the base a58ffab, f98d552 is an `UNTRACKED CHANGE` with no way to clear it. With the build it shows `ADOPTED (148)` (exit 1 held) until 148's A1 PASS, then `CLEARED` (06 round 1 probes P1-P4). Round 2 adds the pins for the paths P2 (request.md edited after A1 PASS: k-G1) and P3 (A1 word BLOCKED: k-G3), which round 1 showed were unpinned. RI-002 mutation check (a removed fail-closed default put back): a48 (`audit[1] == 0` dropped, so a failed 07 read with PASS text clears) and a46/a08 (the `is None` guards dropped) are each KILLED in my runner (tables below).

### Compound checks (item 125)
`conjuncts.py --check` on 05, my run in worktree wt (both exit 0):
```
$ python3 scripts/conjuncts.py scripts/check_pipeline.py adopts --check work/148/05-build-report.md
adopts/cmp@+6.1:is-not grep is None
adopts/cmp@+8.1:in grep[1] not in (0, 1)
adopts/cmp@+10.1:ne grep[1] == 0
adopts/cmp@+10.1:le grep[1] == 0
adopts/cmp@+10.1:ge grep[1] == 0
adopts/test@+11.1:negate m
adopts/or@+17.1:swap show is None or show[1] != 0
adopts/opnd@+17.1:drop show is None
adopts/cmp@+17.1:is-not show is None
adopts/opnd@+17.2:drop show[1] != 0
adopts/cmp@+17.2:eq show[1] != 0
adopts/cmp@+17.2:lt show[1] != 0
adopts/cmp@+17.2:gt show[1] != 0
adopts/cmp@+18.1:is-not show is None
adopts/cmp@+23.1:is-not sha is None
adopts/cmp@+27.1:not-in sha in seen
adopts/cmp@+31.1:in sha not in walked
adopts/or@+35.1:swap files is None or not [f for f in files if _is_code(f, CODE_PATHS)] \ or any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/opnd@+35.1:drop files is None
adopts/cmp@+35.1:is-not files is None
adopts/opnd@+35.2:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/not@+35.1:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/test@+35.1:negate _is_code(f, CODE_PATHS)
adopts/opnd@+36.1:drop any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/test@+36.1:negate m
adopts/cmp@+38.1:is-not code is None
adopts/cmp@+39.1:is-not changes is None
adopts/and@+41.1:swap files is not None and path in files
adopts/opnd@+41.1:drop files is not None
adopts/cmp@+41.1:is files is not None
adopts/opnd@+41.2:drop path in files
adopts/cmp@+41.2:not-in path in files
adopts/and@+44.1:swap sha in now and sha not in before
adopts/opnd@+44.1:drop sha in now
adopts/cmp@+44.1:not-in sha in now
adopts/opnd@+44.2:drop sha not in before
adopts/cmp@+44.2:in sha not in before
adopts/or@+46.1:swap added is None or not _open_at(f"{added}^1", item)
adopts/opnd@+46.1:drop added is None
adopts/cmp@+46.1:is-not added is None
adopts/opnd@+46.2:drop not _open_at(f"{added}^1", item)
adopts/not@+46.1:drop not _open_at(f"{added}^1", item)
adopts/cmp@+48.1:is code is not None
adopts/cmp@+52.1:is-not cleared is None
adopts/and@+54.1:swap audit is not None and audit[1] == 0
adopts/opnd@+54.1:drop audit is not None
adopts/cmp@+54.1:is audit is not None
adopts/opnd@+54.2:drop audit[1] == 0
adopts/cmp@+54.2:ne audit[1] == 0
adopts/cmp@+54.2:le audit[1] == 0
adopts/cmp@+54.2:ge audit[1] == 0
adopts/and@+55.1:swap bool(verdicts) and verdicts[-1].upper() == "PASS"
adopts/opnd@+55.1:drop bool(verdicts)
adopts/opnd@+55.2:drop verdicts[-1].upper() == "PASS"
adopts/cmp@+55.1:ne verdicts[-1].upper() == "PASS"
adopts/test@+56.1:negate cleared
NOT LISTED other-call 25
NOT LISTED subscript 15
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 19
CONJUNCTS 56
CHECK 56 of 56 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py scripts/check_pipeline.py untracked_changes --check work/148/05-build-report.md
untracked_changes/cmp@+5.1:is-not _git("rev-parse", "HEAD") is None
untracked_changes/or@+8.1:swap walked or _walk(cutoff)
untracked_changes/opnd@+8.1:drop walked
untracked_changes/opnd@+8.2:drop _walk(cutoff)
untracked_changes/test@+9.1:negate error
untracked_changes/cmp@+13.1:is-not files is None
untracked_changes/test@+16.1:negate _is_code(f, CODE_PATHS)
untracked_changes/not@+17.1:drop not code
untracked_changes/test@+19.1:negate m
untracked_changes/not@+20.1:drop not any(_open_at(f"{c}^1", i) for i in items)
untracked_changes/test@+22.1:negate below
untracked_changes/not@+24.1:drop not entries
untracked_changes/test@+28.1:negate isinstance(got[0], str)
untracked_changes/or@+32.1:swap "; ".join(rows) or "none"
untracked_changes/opnd@+32.1:drop "; ".join(rows)
untracked_changes/opnd@+32.2:drop "none"
untracked_changes/test@+35.1:negate any(state == "CLEARED" for _, state in states)
untracked_changes/cmp@+35.1:ne state == "CLEARED"
untracked_changes/cmp@+37.1:ne state == "ADOPTED"
untracked_changes/test@+38.1:negate ids
untracked_changes/not@+39.1:drop not kept
NOT LISTED other-call 26
NOT LISTED subscript 7
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 21
CHECK 21 of 21 listed covered, 0 missing, 0 unknown
exit 0
```

The same commands with `--check` on this 06, run after this round 2 section (my mutant tables included) was in place. My tables name 16 of the 56 `adopts` keys (the rows I ran) and none of the 21 `untracked_changes` keys, so both exit 1 with the rest listed MISSING. That is expected: 05 carries the per-key table for all 77 keys, and its run above exits 0.
```
$ python3 scripts/conjuncts.py scripts/check_pipeline.py adopts --check work/148/06-verification.md
adopts/cmp@+6.1:is-not grep is None
adopts/cmp@+8.1:in grep[1] not in (0, 1)
adopts/cmp@+10.1:ne grep[1] == 0
adopts/cmp@+10.1:le grep[1] == 0
adopts/cmp@+10.1:ge grep[1] == 0
adopts/test@+11.1:negate m
adopts/or@+17.1:swap show is None or show[1] != 0
adopts/opnd@+17.1:drop show is None
adopts/cmp@+17.1:is-not show is None
adopts/opnd@+17.2:drop show[1] != 0
adopts/cmp@+17.2:eq show[1] != 0
adopts/cmp@+17.2:lt show[1] != 0
adopts/cmp@+17.2:gt show[1] != 0
adopts/cmp@+18.1:is-not show is None
adopts/cmp@+23.1:is-not sha is None
adopts/cmp@+27.1:not-in sha in seen
adopts/cmp@+31.1:in sha not in walked
adopts/or@+35.1:swap files is None or not [f for f in files if _is_code(f, CODE_PATHS)] \ or any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/opnd@+35.1:drop files is None
adopts/cmp@+35.1:is-not files is None
adopts/opnd@+35.2:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/not@+35.1:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/test@+35.1:negate _is_code(f, CODE_PATHS)
adopts/opnd@+36.1:drop any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/test@+36.1:negate m
adopts/cmp@+38.1:is-not code is None
adopts/cmp@+39.1:is-not changes is None
adopts/and@+41.1:swap files is not None and path in files
adopts/opnd@+41.1:drop files is not None
adopts/cmp@+41.1:is files is not None
adopts/opnd@+41.2:drop path in files
adopts/cmp@+41.2:not-in path in files
adopts/and@+44.1:swap sha in now and sha not in before
adopts/opnd@+44.1:drop sha in now
adopts/cmp@+44.1:not-in sha in now
adopts/opnd@+44.2:drop sha not in before
adopts/cmp@+44.2:in sha not in before
adopts/or@+46.1:swap added is None or not _open_at(f"{added}^1", item)
adopts/opnd@+46.1:drop added is None
adopts/cmp@+46.1:is-not added is None
adopts/opnd@+46.2:drop not _open_at(f"{added}^1", item)
adopts/not@+46.1:drop not _open_at(f"{added}^1", item)
adopts/cmp@+48.1:is code is not None
adopts/cmp@+52.1:is-not cleared is None
adopts/and@+54.1:swap audit is not None and audit[1] == 0
adopts/opnd@+54.1:drop audit is not None
adopts/cmp@+54.1:is audit is not None
adopts/opnd@+54.2:drop audit[1] == 0
adopts/cmp@+54.2:ne audit[1] == 0
adopts/cmp@+54.2:le audit[1] == 0
adopts/cmp@+54.2:ge audit[1] == 0
adopts/and@+55.1:swap bool(verdicts) and verdicts[-1].upper() == "PASS"
adopts/opnd@+55.1:drop bool(verdicts)
adopts/opnd@+55.2:drop verdicts[-1].upper() == "PASS"
adopts/cmp@+55.1:ne verdicts[-1].upper() == "PASS"
adopts/test@+56.1:negate cleared
NOT LISTED other-call 25
NOT LISTED subscript 15
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 19
CONJUNCTS 56
MISSING adopts/cmp@+6.1:is-not
MISSING adopts/cmp@+8.1:in
MISSING adopts/cmp@+10.1:ne
MISSING adopts/test@+11.1:negate
MISSING adopts/or@+17.1:swap
MISSING adopts/cmp@+17.1:is-not
MISSING adopts/opnd@+17.2:drop
MISSING adopts/cmp@+17.2:eq
MISSING adopts/cmp@+17.2:lt
MISSING adopts/cmp@+18.1:is-not
MISSING adopts/cmp@+23.1:is-not
MISSING adopts/cmp@+27.1:not-in
MISSING adopts/cmp@+31.1:in
MISSING adopts/or@+35.1:swap
MISSING adopts/opnd@+35.1:drop
MISSING adopts/cmp@+35.1:is-not
MISSING adopts/opnd@+35.2:drop
MISSING adopts/not@+35.1:drop
MISSING adopts/test@+35.1:negate
MISSING adopts/opnd@+36.1:drop
MISSING adopts/test@+36.1:negate
MISSING adopts/cmp@+38.1:is-not
MISSING adopts/cmp@+39.1:is-not
MISSING adopts/cmp@+41.1:is
MISSING adopts/cmp@+41.2:not-in
MISSING adopts/cmp@+44.1:not-in
MISSING adopts/cmp@+44.2:in
MISSING adopts/or@+46.1:swap
MISSING adopts/cmp@+46.1:is-not
MISSING adopts/opnd@+46.2:drop
MISSING adopts/not@+46.1:drop
MISSING adopts/cmp@+48.1:is
MISSING adopts/cmp@+52.1:is-not
MISSING adopts/cmp@+54.1:is
MISSING adopts/cmp@+54.2:ne
MISSING adopts/and@+55.1:swap
MISSING adopts/opnd@+55.1:drop
MISSING adopts/opnd@+55.2:drop
MISSING adopts/cmp@+55.1:ne
MISSING adopts/test@+56.1:negate
CHECK 16 of 56 listed covered, 40 missing, 0 unknown
exit 1
$ python3 scripts/conjuncts.py scripts/check_pipeline.py untracked_changes --check work/148/06-verification.md
untracked_changes/cmp@+5.1:is-not _git("rev-parse", "HEAD") is None
untracked_changes/or@+8.1:swap walked or _walk(cutoff)
untracked_changes/opnd@+8.1:drop walked
untracked_changes/opnd@+8.2:drop _walk(cutoff)
untracked_changes/test@+9.1:negate error
untracked_changes/cmp@+13.1:is-not files is None
untracked_changes/test@+16.1:negate _is_code(f, CODE_PATHS)
untracked_changes/not@+17.1:drop not code
untracked_changes/test@+19.1:negate m
untracked_changes/not@+20.1:drop not any(_open_at(f"{c}^1", i) for i in items)
untracked_changes/test@+22.1:negate below
untracked_changes/not@+24.1:drop not entries
untracked_changes/test@+28.1:negate isinstance(got[0], str)
untracked_changes/or@+32.1:swap "; ".join(rows) or "none"
untracked_changes/opnd@+32.1:drop "; ".join(rows)
untracked_changes/opnd@+32.2:drop "none"
untracked_changes/test@+35.1:negate any(state == "CLEARED" for _, state in states)
untracked_changes/cmp@+35.1:ne state == "CLEARED"
untracked_changes/cmp@+37.1:ne state == "ADOPTED"
untracked_changes/test@+38.1:negate ids
untracked_changes/not@+39.1:drop not kept
NOT LISTED other-call 26
NOT LISTED subscript 7
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 21
MISSING untracked_changes/cmp@+5.1:is-not
MISSING untracked_changes/or@+8.1:swap
MISSING untracked_changes/opnd@+8.1:drop
MISSING untracked_changes/opnd@+8.2:drop
MISSING untracked_changes/test@+9.1:negate
MISSING untracked_changes/cmp@+13.1:is-not
MISSING untracked_changes/test@+16.1:negate
MISSING untracked_changes/not@+17.1:drop
MISSING untracked_changes/test@+19.1:negate
MISSING untracked_changes/not@+20.1:drop
MISSING untracked_changes/test@+22.1:negate
MISSING untracked_changes/not@+24.1:drop
MISSING untracked_changes/test@+28.1:negate
MISSING untracked_changes/or@+32.1:swap
MISSING untracked_changes/opnd@+32.1:drop
MISSING untracked_changes/opnd@+32.2:drop
MISSING untracked_changes/test@+35.1:negate
MISSING untracked_changes/cmp@+35.1:ne
MISSING untracked_changes/cmp@+37.1:ne
MISSING untracked_changes/test@+38.1:negate
MISSING untracked_changes/not@+39.1:drop
CHECK 0 of 21 listed covered, 21 missing, 0 unknown
exit 1
```

### Mutants (my own runner)
Rows file: my `gen/rows.py` in `/home/claude/scratchpad/i3-148-r2-kxbok0v3` writes four chunk files (6, 6, 6, 5 rows; the session limit keeps each command under 9 minutes). It exits 1 unless each anchor occurs once in check_pipeline.py at e48b7cd. 21 rows are the round 2 targets in 04's own forms: a04, a05, a08, a13, a28, a29, a31, a33, a34, a36, a39, a45, a46, a48, a50, a51, ao2, ao4, M5, M14 and uo2. A diff against the orchestrator's row files shows each of the 21 has the same anchor and replacement. Two rows are my own probes: X8 (c4 takes the first adding unit) and X9 (c4 open test at the adding unit). The ref is b2025b0, which holds the round 2 build and 05's `### Round 2 build` part (items 053/124; its check_pipeline.py and test file are byte-equal to e48b7cd's, as the FILE sha256 lines show). Each command is `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i3-148-r2-kxbok0v3/pyc-egu6bogf python3 scripts/mutants.py --ref b2025b0 --rows <chunkN.json> --paths tests/test_pipeline_check.py -k "adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk" --deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items --scratch <mutN> --timeout 300`, run from worktree wt. This is the selection and deselect of 05 and of /home/claude/scratch/runchunk.sh.

Chunk 0 (`/home/claude/scratchpad/i3-148-r2-kxbok0v3/chunk0.json`, 05:24:25 to 05:29:14 UTC), whole runner output (`exit` line appended by the shell):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut0/tmpvecw1bha/pyc-base-64dsqink
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
a04 SURVIVED | 0 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut0/tmpvecw1bha/pyc-0-0d9htvxb
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a05 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut0/tmpvecw1bha/pyc-1-id42zsxy
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a08 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut0/tmpvecw1bha/pyc-2-btrheflv
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a13 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut0/tmpvecw1bha/pyc-3-g19ftoq7
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a28 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut0/tmpvecw1bha/pyc-4-1i7vvpqz
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a29 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut0/tmpvecw1bha/pyc-5-3pqlwjiy
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 6
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 6

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| adopts/cmp@+10.1:le | a04 | `grep[1] == 0` -> `<=` | SURVIVED | none |
| adopts/cmp@+10.1:ge | a05 | `grep[1] == 0` -> `>=` | KILLED | test_adopt_k_n3_grep_exit_1_output_ignored |
| adopts/opnd@+17.1:drop | a08 | drop `show is None` (HEAD show) | KILLED | test_adopt_k_n1_head_request_read_failed_not_checked |
| adopts/cmp@+17.2:gt | a13 | `show[1] != 0` -> `>` | KILLED | test_adopt_k_n1_head_request_read_failed_not_checked |
| adopts/and@+41.1:swap | a28 | `files is not None and path in files` -> `or` | KILLED | test_adopt_k_g2_no_adding_unit_refused, test_adopt_k_n4_c4_reads_only_request_md_units |
| adopts/opnd@+41.1:drop | a29 | drop `files is not None` | KILLED | test_adopt_k_g2_no_adding_unit_refused |

Chunk 1 (`/home/claude/scratchpad/i3-148-r2-kxbok0v3/chunk1.json`, 05:29:21 to 05:34:05 UTC), whole runner output (`exit` line appended by the shell):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut1/tmpjrgrtexh/pyc-base-lxskztpx
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
a31 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut1/tmpjrgrtexh/pyc-0-3nrmyt84
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a33 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut1/tmpjrgrtexh/pyc-1-2auzbou_
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a34 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut1/tmpjrgrtexh/pyc-2-eg1hm98t
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a36 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut1/tmpjrgrtexh/pyc-3-k6xyxxrv
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a39 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut1/tmpjrgrtexh/pyc-4-hn7rkesc
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a45 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut1/tmpjrgrtexh/pyc-5-gc013lq9
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 6
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 6

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| adopts/opnd@+41.2:drop | a31 | drop `path in files` | KILLED | test_adopt_k_n4_c4_reads_only_request_md_units |
| adopts/and@+44.1:swap | a33 | `sha in now and sha not in before` -> `or` | KILLED | test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_n4_c4_reads_only_request_md_units |
| adopts/opnd@+44.1:drop | a34 | drop `sha in now` | KILLED | test_adopt_k_n4_c4_reads_only_request_md_units |
| adopts/opnd@+44.2:drop | a36 | drop `sha not in before` | KILLED | test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_n4_c4_reads_only_request_md_units |
| adopts/opnd@+46.1:drop | a39 | drop `added is None` | KILLED | test_adopt_k_g2_no_adding_unit_refused |
| adopts/and@+54.1:swap | a45 | `audit is not None and audit[1] == 0` -> `or` | KILLED | test_adopt_k_n2_unreadable_07_never_clears |

Chunk 2 (`/home/claude/scratchpad/i3-148-r2-kxbok0v3/chunk2.json`, 05:34:10 to 05:38:39 UTC), whole runner output (`exit` line appended by the shell):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut2/tmpmb4hw39e/pyc-base-3p4o6wav
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
a46 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut2/tmpmb4hw39e/pyc-0-uspfi5ei
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a48 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut2/tmpmb4hw39e/pyc-1-o1esuozl
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a50 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut2/tmpmb4hw39e/pyc-2-3g4haiss
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a51 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut2/tmpmb4hw39e/pyc-3-xlkst_uq
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ao2 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut2/tmpmb4hw39e/pyc-4-s9r4dvno
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ao4 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut2/tmpmb4hw39e/pyc-5-jlzitf0x
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 6
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 6

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| adopts/opnd@+54.1:drop | a46 | drop `audit is not None` | KILLED | test_adopt_k_n2_unreadable_07_never_clears |
| adopts/opnd@+54.2:drop | a48 | drop `audit[1] == 0` | KILLED | test_adopt_k_n2_unreadable_07_never_clears |
| adopts/cmp@+54.2:le | a50 | `audit[1] == 0` -> `<=` | KILLED | test_adopt_k_n2_unreadable_07_never_clears |
| adopts/cmp@+54.2:ge | a51 | `audit[1] == 0` -> `>=` | KILLED | test_adopt_k_n2_unreadable_07_never_clears |
| ao2 | ao2 | c4 `_adopt_set(f"{c}^1", path)` -> `set()` | KILLED | test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_n4_c4_reads_only_request_md_units |
| ao4 | ao4 | c3 `_open_at(f"{sha}^1", m[1])` -> `_open_at(sha, m[1])` | KILLED | test_adopt_k_g4_unit_closing_its_item_is_covered |

Chunk 3 (`/home/claude/scratchpad/i3-148-r2-kxbok0v3/chunk3.json`, 05:38:44 to 05:42:49 UTC), whole runner output (`exit` line appended by the shell):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut3/tmps_ifanb2/pyc-base-lcn1_ryk
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
M5 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut3/tmps_ifanb2/pyc-0-xu_v_wx6
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M14 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut3/tmps_ifanb2/pyc-1-8egjskdn
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
uo2 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut3/tmps_ifanb2/pyc-2-fi85q8s7
    FAILED tests.test_pipeline_check::test_cutoff_missing_in_full_repo_fails
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
X8 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut3/tmps_ifanb2/pyc-3-oqq0eqs7
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
X9 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/i3-148-r2-kxbok0v3/mut3/tmps_ifanb2/pyc-4-7ynnxjvi
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 5
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 5

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| M5 | M5 | clear on `not _open_at("HEAD", item)` instead of last PASS | KILLED | test_adopt_k_g3_last_a1_word_not_pass |
| M14 | M14 | c5 `.upper()` dropped | KILLED | test_adopt_k_g3_last_a1_word_not_pass |
| uo2 | uo2 | `_not_checked(error[0])` -> `error[0]` | KILLED | test_cutoff_missing_in_full_repo_fails |
| X8 | X8 | c4 takes the first adding unit (`added = added or c`) | KILLED | test_adopt_t9_added_after_close |
| X9 | X9 | c4 open test at the adding unit, not its parent (`_open_at(added, item)`) | KILLED | test_adopt_t14_fix_merged_as_merge_commit_self_covers |

Outcomes over my four runs: 22 KILLED, 1 SURVIVED (a04, the equivalent agreed above), 0 ERROR. BASE exit 0 with 152 ids in each run, and no IDS CHANGED. Each outcome equals the orchestrator's 108-row result for the same row id at the same ref.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat a58ffab e48b7cd` lists CLAUDE.md, logs/implementation/2026-12-08.md, scripts/check_pipeline.py, tests/test_pipeline_check.py, work/148/04-build-plan.md, work/148/05-build-report.md, work/148/06-verification.md, work/148/request.md; none is in TRIGGER or TRIGGER_DIRS)

## Recurring issues checked (step 0)
Recurring issues checked: round 2: RI-001, RI-007, RI-014, RI-016, RI-017, RI-002, RI-006, RI-008, RI-012, RI-015, RI-018. RI-001 (ESCALATED): round 2 adds no filter; the Adopts selector stays 1 eligible SHA of 1 entry (round 1, measured, code unchanged); every k-fixture expectation is measured (probe Q) or traced, and each passes on the build (31 passed). RI-007 (ESCALATED, this item): both guardrails unchanged and present; the c4/c5 paths that kept round 1 from PASS (G1-G5) are now pinned and their mutants KILLED in my runner; the suite dump at e48b7cd shows `ADOPTS: 148 f98d552 ADOPTED`, exit 1 held until A1 PASS. RI-014 (OPEN): T13 untouched and passing in my BASE; branch-HEAD check not re-run because check 1 printed nothing (04 check 7); full clone (`--is-shallow-repository` false). RI-016 (OPEN): my four mutant runs use scripts/mutants.py --ref b2025b0 with the 122 deselect; BASE exit 0 with 152 ids in each, FILE sha256 lines equal to b2025b0, no IDS CHANGED; rows re-derived by my own gen/rows.py and diffed against the orchestrator's (same). RI-017 (OPEN): this 06 round 2 adds no HTML comment and edits no shared log by hand (log line via --log). RI-002 (GUARDED): k-N1/k-N2 pin that a None or non-zero (including -9) read is never none or PASS; a08, a13, a45, a46, a48, a50, a51 KILLED. RI-006 (GUARDED): `Mutant base:`/`Mutant rows:` copied by gen/tables.py from the fenced BASE/ROWS lines; 05's 108/107/1 re-tallied from the chunk files. RI-008 (GUARDED): python3.11 py_compile exit 0; python3.10 not on PATH. RI-012 (GUARDED): fullmatch-only code unchanged; T4/T12 negatives stay; k-N3 (path inside a failing grep's output) and k-G3 leg 2 (verdict word case) added. RI-015 (GUARDED): bytecode guard line pasted, every python3 command carried both variables. RI-018 (GUARDED): the step-6 assert is still the first failing assert of the 122 test in my suite run; mutant runs deselect the 122 test. Round 1: RI-001 (ESCALATED: Adopts selector measured 1 of 1 at branch HEAD; S-F4 re-run with the bot's pickers, 9/0 as 03 and 05; report counts labelled as traces), RI-007 (ESCALATED: this item; both guardrails present; ADOPTED holds exit 1 until A1 PASS, probes P1-P4; survivors keep it from PASS this round), RI-014 (OPEN: T13 both legs pass, M8 KILLED, no CLEARED in a shallow walk; full clone confirmed), RI-016 (OPEN: my runner via scripts/mutants.py with the 122 deselect, BASE exit 0, sha256 lines equal the build), RI-017 (OPEN: CLAUDE.md has no `<!--`, asserted by the drift test; this 06 adds no HTML comment), RI-002 (GUARDED: absent/unreadable 07 never PASS, grep exit 2 never "none", M10 KILLED), RI-012 (GUARDED: fullmatch only, in-text negatives T4/T12, M1/X1 KILLED), RI-015 (GUARDED: bytecode guard line above), RI-018 (GUARDED: step-6 assert before the exit-code branch, it is the first failing assert in my suite run)

## Pipeline line (step 2)
check_pipeline line: `148: awaiting A1 (FULL)`

Round 2: run in the main checkout at e48b7cd, after this file, 07 and the `--log` line (`05:45 | I3 | 148 | PASS | sent to audit: yes`) were written. Exit 1 comes from `I3 FAIL: 122`, `LOOP LIMIT: 122` and the `ADOPTED (148)` entry, which holds until 148's A1 PASS. Also printed: `ADOPTS: 148 f98d552 ADOPTED`, `INCOMPLETE: none`, `SKIPPED: none`, `STASH: none`, `UNCOMMITTED STEP: none`, `ORPHAN LOG: none`, and LOG TIME / LOG BATCH do not name 148.

Round 1 (FAIL), as written then: `148: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))`

Run after this file and the `--log` line (`01:18 | I3 | 148 | FAIL | sent to audit: no`) were written, exit 1 (from `I3 FAIL: 122, 148` and `LOOP LIMIT: 122`); `INCOMPLETE: none`, `SKIPPED: none`, `STASH: none`, `UNCOMMITTED STEP: none`, LOG TIME and LOG BATCH do not name 148.

## Sent back / sent to Audit
Round 2: PASS, sent to Audit (work/148/07-audit-task.md). Round 1 (FAIL) sent problem 1 to I1 and problem 2 to I2; both are closed (`## Round 2 result`).
