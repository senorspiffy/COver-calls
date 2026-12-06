# 06 Verification - 146
Verdict: PASS (round 2; earlier rounds: FAIL r1)
Sent back to: none
Scratch dir: /tmp/sp/i3-146-r1-mmrwikvp
Scratch dir: /tmp/sp/i3-146-r2-ukgnvyd7

## Round 2 result (PASS)
Verified by I3 on 2026-12-06 at head 8420341 (I1 round 2 plan 0775bb8, I2 round 2 build 0ddae7f + log commit 8420341; `git diff --stat 0ddae7f 8420341` lists only work/146/05-build-report.md and logs/implementation/2026-12-06.md). Worktrees `/tmp/sp/i3-146-r2-ukgnvyd7/wt` (tests, full suite) and `/tmp/sp/i3-146-r2-ukgnvyd7/wt2` (hand probes), both `git worktree add --detach 8420341`. No `git stash` was run (`git stash list` printed nothing); `git rev-parse --is-shallow-repository` printed `false`.
- Round 1 problem 1 (a02, r24) is closed: 04 `## Round 2` R2-C1 adds k9 and k10 exactly as I asked, R2-C2 adds the real-file pin; the build is those 8 test lines and nothing else; my own runner shows a02 KILLED (k9, test_baseline_exclude_shipped) and r24 KILLED (k10).
- Round 1 problem 2 is answered: R2-C3 says No (a SURVIVED row plus an indented bullet is not the column-0 equivalent), and 05's round 2 run section has 11 column-0 `equivalent:` lines; r20 stays the one named out-of-scope gap.
- Ruling on I2's two flagged limits (05 Deviations, round 2), measured below under `## Tests re-run (round 2)`, ruling R1/R2:
  - R1, b05/b06/b08/b10 (`if rc != 0 or bad:`): **not equivalent**. The input that breaks the reason is one the repo already pins as real: a `pytest_sessionfinish` hook that sets `session.exitstatus` (tests/test_mutants.py::test_b2_base_exit_1_with_0_failed_stops[hook], item 124, the RI-016 122 shape). Measured on a fixture with that hook: the unmutated code prints `ERROR (baseline: exit 1, 0 failed, 2 passed, 0 errors, 0 skipped)`, while b06, b05 and b08 print `1 failed, 1 passed, 0 errors, 0 skipped | HOLDS`; with exit forced to 0 over a failing target, b10 and b05 print `ERROR (baseline: target failed)` where the code prints `ERROR (baseline: exit 0, 1 failed, 1 passed, ...)`. Under R2-C3 these four keys are named gaps like r20, not equivalents: the line is unchanged since b54c1b2 (item 074), outside 146's scope (03 Not in scope; the person's rule of 2026-12-04 against self-made follow-ups), so nothing is built here and A1 notes them for the person (07). 05 Deviations round 2 says this is what follows if I3 judges so, so this ruling supersedes 05's four `equivalent:` lines for those keys; I do not send it back, because no code, test or mutant outcome changes and `conjuncts.py --check` on 05 still exits 0 on the SURVIVED rows (rule h). b09 (`rc > 0`) stays equivalent: it needs only rc in {0, 1}, which the `elif` above guarantees for every input.
  - R2, r16 (drop `not ok`): **equivalent accepted**, with I2's stated limit. Breaking it needs a module under test whose failed import leaves exactly the probed file's resolved absolute path as its last stderr line (e.g. `sys.exit(<that path>)` or an exception note equal to it), i.e. output written to match this one comparison; no pytest or Python feature produces it in normal use and nothing in the repo does it. The distinction from R1: R1's input is a documented pytest feature used for its own purpose and already pinned in the repo as a real shape. A1 sees the limit in 07.
- r27 (on a 146 line) and ro1: equivalent as 05 states; targets come only from PROBES, pinned whole by test_shipped_probes_well_formed and test_baseline_exclude_shipped.
- Everything re-run holds: check_handoff PASS, item tests 33 passed (+ compile test on 3.11), full suite `1 failed, 1674 passed, 1 skipped` (only the known 122 line), my 24-row runner equals 05's runner on all 24 rows (outcome and failed count), conjuncts `--check` on 05 exits 0 for all three functions. scripts/probe_guardrails.py is byte-equal to ea74f41 (sha256 bb0702571f0f), so round 1's Done line (10 of 10 hold on origin/main bfb46fd, my own run) still applies.

## Round 1 record
Verified by I3 on 2026-12-06 at head 87201dc (build ea74f41 + I2 log commit; `git diff --stat ea74f41 87201dc -- scripts tests` printed nothing). Worktrees: `/tmp/sp/i3-146-r1-mmrwikvp/wt` (tests, full suite, Done-line probe run) and `/tmp/sp/i3-146-r1-mmrwikvp/wt2` (hand probes), both `git worktree add --detach 87201dc`. No `git stash` was run; `git stash list` printed nothing. `git rev-parse --is-shallow-repository` printed `false`.

## Why FAIL (round 1; problems 1 and 2 closed in round 2, see `## Tests re-run (round 2)`)
1. To I1 (plan gap; I2 was right to stop and not improvise). 04 Guardrail tests says: "Each printed key gets one mutant row (first cell = the key) with the fixture it fails (assert or crash), or a column-0 equivalent". Two keys on lines item 146 added fail no fixture and are not equivalent. My own runner repeats I2's result (rows a02, r24 SURVIVED below), and my hand probe Q1/Q2 shows each one changes the printed output that 03 specifies:
   - `applied_ids/cmp@+2.1:le` (`== test_file` -> `<=`): an exclusion id for another file whose path sorts before the probe's test file is applied and printed. Measured (Q1): `baseline tests/test_known.py: 1 failed, 2 passed, 0 errors, 0 skipped; deselected tests/test_a.py::test_live (other file); 1.1 s`. This breaks 03 step 1c/1d ("exact" file-part match; "none when no id applies"). k2 checks only the other sort direction (`tests/test_mod.py` sorts after `tests/test_known.py`), and the pin checks only `tests/test_mod.py`, which sorts before the shipped file part, so `<=` is False there as well. This is the before-the-window edge of the filter, and no case tests it.
   - `_run_probe/opnd@+41.1:drop` (drop `problem is None`): `target excluded` replaces a dirty baseline's `exit 1, <counts>` reason. Measured (Q2): `ERROR (baseline: target excluded)` where 03 step 1e's order requires `ERROR (baseline: exit 1, 1 failed, 1 passed, 0 errors, 0 skipped)`. No case has a dirty baseline together with an excluded target.
   Ask for I1: add the two cases to 04's fixture table and to the mutant expectations: k9 = k1's probe with exclude `{"tests/test_a.py::test_live": "other file"}`, expecting `ERROR (baseline: exit 1, 1 failed, 2 passed, 0 errors, 0 skipped)` with no `deselected` in out, exit 1 (kills a02); k10 = test_file `tests/test_known_bad.py`, target `tests/test_known_bad.py::test_live`, exclude `{"tests/test_known_bad.py::test_live": "fixture"}`, expecting `ERROR (baseline: exit 1, 1 failed, 1 passed, 0 errors, 0 skipped)` and no `target excluded`, exit 1 (kills r24). Measured in scratch (Q0): both pass on the unmutated build, and each kills its mutant. Test count becomes 22 + 11 = 33 and the suite total parent + 11.
2. To I1 (for the plan text that I2 then follows). 04 asks for a column-0 `<key> <reason>` line for each key that is called equivalent. 05 argues r27 (`_run_probe/call@+41.1:lstrip`, a 146 line) and the unchanged-line keys b05, b06, b08, b09, b10, r09, r10, r11, r12 and r16 only in indented bullets. conjuncts.py `--check` passes because each key has a table row. 04 should say whether a SURVIVED table row plus a bullet satisfies "column-0 equivalent". If it does not, I2 writes the lines next round. The ro1 equivalence (05) holds only for ids that hold `::` and a full file part. The shipped dict meets this (pinned whole), so this is a note, not a problem.
3. Information, not sent back: r20 (`Path(where) < path.resolve()`) is a real gap on a line unchanged since 078. It is outside 146's scope (03 Not in scope); A1 notes it for the person (no self-made follow-up items, person's rule of 2026-12-04).

Everything else checked holds: the code is line-for-line the 04 plan, all ten plan mutants M1-M10 are KILLED by the fixtures 04 names, the Done line measures 10 of 10 hold on origin/main, and the full suite has only the known 122 failure.

## I1 audit (plan vs research)
- 03 is READY; check_handoff re-run (below) PASS, `62 rows -> 53 as-is, 9 fixed, 0 removed`.
- Rule trace: every 03 step (1a-1g, 2, 3, 4, 5), each Missing-inputs row and the Not-in-scope note maps to a plan line or a stated DROPPED (mutants.py reuse and option (c), out of scope per 03). Checked row by row against 03's Implementation map.
- Additions beyond 03 are sourced and labelled C1-C4: k7/k8 (measure prefix and no-match deselect on the installed pytest; source: 03 F14/F15 + the pytest changelog cited in 04 Extra research 1), startswith for `target excluded` (C2, pytest's own rule, 03 F15 source), the pin's `== 5` and startswith (C3, from 03 Feasibility), count 7 -> 9 (C4). Mutant renumbering 03 M1-M7 -> 04 M1-M10 is mapped in the Rule trace. No unsourced addition.
- Gap (problem 1): 03 step 1c/1d/1e state the exact match and the reason order. 04's fixtures pin them in one direction only, so two conjunct keys on new lines can survive. 04's own Guardrail-tests rule ("each printed key ... with the fixture it fails") cannot be met with the planned fixtures. I1 could not have known that without a run, so it goes back as a plan gap, not as an error in the plan.
- Rule the person follows (001): none changed (tooling only); no rule text needed.

## I2 audit (build vs plan)
`git diff cb7b2e3 ea74f41 -- scripts/probe_guardrails.py tests/test_probe_guardrails.py`, read against 04 Files 1-2:
- Docstring sentence: word for word from 03 step 1g. BASELINE_EXCLUDE comment, entry and reason string: as 04. `applied_ids`: as 04.
- `run_pytest(..., deselect=())`: `cmd += [f"--deselect={i}" for i in deselect]` after `cmd = [...]`, and the docstring sentence. As 04.
- `_baseline(..., exclude)`: `ids` first line; `deselect=ids`; `else:` / `ran = [...]` / `if ran:` / `problem = f"excluded id ran: {ran[0]}"`; `named`; the print. As 04.
- `_run_probe(..., exclude)`: `ids` after `tf`, `exclude` to `_baseline`, the `target excluded` line before the status block, `deselect=ids` on the mutant run. As 04.
- `main(..., exclude=BASELINE_EXCLUDE)` -> `_probe_all(..., exclude)` -> `_run_probe`. As 04. `classify`, `read_junit`, `junit_key`, `JunitError`, `_counts`, `_bad_lines`, `_recorded_marker` and PROBES are unchanged (no hunk touches them).
- Tests: FILES entries, `_main_x`, `_EXCLUDE_CASES` k1-k8 with the 04 strings, the k6 wrapper as 04, `_worktrees == 1` per case, the pin with every 04 assertion. Existing tests unchanged (diff adds only).
- Connectivity re-done: `applied_ids` is called at L261, L327 and in the pin; the `deselect` parameter is passed at L263 and L344; `exclude` flows main -> _probe_all -> _run_probe -> _baseline; BASELINE_EXCLUDE is main's default and is pinned; both new FILES entries are used (k1-k4, k7). Every new branch ends in a named result (k2, k3, k4, k6, k7, k8). No TODO and no new file. 05's grep reasons checked: the one hit in the changed files is `scripts/probe_guardrails.py:83`, the pre-existing RI-011-052 anchor string literal, unchanged by the diff (it is not in any hunk above). 0 new hits under ccbot/ (no ccbot/ change).
- Missing data (RI-002): no value is defaulted. An absent excluded id is only named (k8), a running excluded id is an ERROR (k6), and an excluded target is an ERROR (k4, k7). Data-window edges, read as the filter's edges: an id absent from the file (k8: tested), an other-file id that sorts after (k2: tested), an other-file id that sorts before (not tested -> problem 1).
- Text matching (item 059, RI-012): the code classifies by junit key (dict lookup, `junit_key(i) in results`) and by node-id prefix (`startswith`, pytest's own deselect rule, 03 F15), never by free-text search. Negatives with the pattern elsewhere: k2 (same test name `test_live` under another file part: not applied), k1 (target `::test_ok` does not start with excluded `::test_live`: probe runs), k8 (id matches nothing: named only). Present, so no item-059 FAIL.
- Item 062 (simulator calls the bot's pickers): n/a, no simulator or replay.
- 05 deviations: none in code. Check 4 was run on both refs (stated). The two plan gaps were written back to I1 (problem 1).

## Tests re-run (output)
Environment (item 107), pyc dir made by the mkdtemp command inside my scratch dir:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-5an7ev40 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/sp/i3-146-r1-mmrwikvp/pyc-5an7ev40
$ (in wt) PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-5an7ev40 python3 -m pytest --version
pytest 9.1.1
$ python3 --version; which python3.10 python3.11
Python 3.13.18
/usr/bin/python3.11
```

check_handoff (from the repo root):
```
$ python3 scripts/check_handoff.py 146; echo "exit $?"
sources count (unique URLs in 01-research.md): 3
fact-check rows: 62
totals line: 62 rows -> 53 as-is, 9 fixed, 0 removed
PASS
exit 0
```

Item test file and the oldest-Python compile test (in wt, 87201dc):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-5an7ev40 python3 -m pytest -q -p no:cacheprovider tests/test_probe_guardrails.py "tests/test_safety.py::test_every_py_compiles_on_oldest_python" -rs
................................                                         [100%]
32 passed in 37.38s
```
31 = 22 parent + 9 new, as 04 expects; +1 is the compile test. The compile test passed and did not skip: python3.11 is on PATH and python3.10 is not, so it compiled with 3.11 only (items 027, 032).

Full suite (in wt, 87201dc, 00:59:24 to 01:04:42 UTC):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-5an7ev40 python3 -m pytest -q -p no:cacheprovider
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1672 passed, 1 skipped in 316.58s (0:05:16)
```
Same counts as 05 (1663 parent + 9 = 1672). The one failure is the known parked-122 line (I3 FAIL: 122, LOOP LIMIT: 122; item 071), already failing on main. tests/test_mutants.py passes.

Done line (03 step 4, 04 check 4), my own run from the head worktree on a full clone, 00:41:08 to 00:58:21 UTC; whole output saved in /tmp/sp/i3-146-r1-mmrwikvp/probe_main.out (52 lines). Lines kept: ref, the tests/test_pipeline_check.py baseline line, TOTAL, exit:
```
$ (in wt) git fetch origin -q; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-5an7ev40 python3 scripts/probe_guardrails.py --ref origin/main; echo "exit $?"
ref origin/main = bfb46fdcefcfbdffbdaa73e097d6958458c7ae78
baseline tests/test_pipeline_check.py: 0 failed, 817 passed, 0 errors, 0 skipped; deselected tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items (reads the live repo's pipeline state (scripts/check_pipeline.py on HEAD's work/ and logs/, and refs/stash); not a probe target; fails while person-parked item 122 shows I3 FAIL: 122 and LOOP LIMIT: 122; RI-018, item 146); 142.0 s
TOTAL: 10 probes, 10 hold, 0 not held, 0 anchor missing, 0 error; 1032.8 s
exit 0
```
This matches 03 step 4's prediction and 05's run: 817 of 817 ids pass after 1 is deselected (818 -> 817, RI-001 count measured), and 10 of 10 hold, where logs/audit/2026-12-05.md had 5 hold and 5 error. The fix works on main's code.

BUG check (fix and guardrail both present, and the guardrail catches the original error). Hand probes in /tmp/sp/i3-146-r1-mmrwikvp/wt2, each file restored with `git checkout HEAD -- <file>` (git status clean after). Each pytest command was `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-ouoh02e1 python3 -m pytest -q -p no:cacheprovider tests/test_probe_guardrails.py` (Q rows add `-k exclude_cases`); output tails below:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-ouoh02e1 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/sp/i3-146-r1-mmrwikvp/pyc-ouoh02e1
== P1: scripts/probe_guardrails.py from the parent cb7b2e3 (the code that blinded 5 probes) under the head tests
FAILED tests/test_probe_guardrails.py::test_baseline_exclude_cases[k1] - Type...
FAILED tests/test_probe_guardrails.py::test_baseline_exclude_cases[k2] - Type...
FAILED tests/test_probe_guardrails.py::test_baseline_exclude_cases[k3] - Type...
FAILED tests/test_probe_guardrails.py::test_baseline_exclude_cases[k4] - Type...
FAILED tests/test_probe_guardrails.py::test_baseline_exclude_cases[k5] - Type...
FAILED tests/test_probe_guardrails.py::test_baseline_exclude_cases[k6] - Type...
FAILED tests/test_probe_guardrails.py::test_baseline_exclude_cases[k7] - Type...
FAILED tests/test_probe_guardrails.py::test_baseline_exclude_cases[k8] - Type...
FAILED tests/test_probe_guardrails.py::test_baseline_exclude_shipped - Attrib...
9 failed, 22 passed in 25.15s
== P2 (RI-002 analogue: put back the removed exclusion): head code with BASELINE_EXCLUDE = {} (the pre-146 behaviour on the shipped dict)
 scripts/probe_guardrails.py | 7 +------
FAILED tests/test_probe_guardrails.py::test_baseline_exclude_shipped - assert...
1 failed, 30 passed in 36.04s
== Q0: head code, tests + k9 (a02 mirror) and k10 (r24 order), -k exclude_cases
10 passed, 23 deselected in 13.53s
== Q1: a02 (`== test_file` -> `<=`) with k9/k10
E             baseline tests/test_known.py: 1 failed, 2 passed, 0 errors, 0 skipped; deselected tests/test_a.py::test_live (other file); 1.1 s
FAILED tests/test_probe_guardrails.py::test_baseline_exclude_cases[k9] - Asse...
1 failed, 9 passed, 23 deselected in 13.70s
== Q2: r24 (drop `problem is None`) with k9/k10
E             k10 (RI-T): pytest not run; target tests/test_known_bad.py::test_live failed: n/a; ERROR (baseline: target excluded); recorded: none; code check: n/a (fixture: tests/test_mod.py imports pkg/mod.py from the worktree root); 1.1 s
FAILED tests/test_probe_guardrails.py::test_baseline_exclude_cases[k10] - Ass...
1 failed, 9 passed, 23 deselected in 13.35s
```
P1: the parent code fails all 9 new tests. P2: with no exclusion, the pin fails, so dropping the entry (the state that gave 5 of 10 ERROR on 2026-12-05) cannot pass the suite. The fix (BASELINE_EXCLUDE plus deselect in both runs) and the guardrail (k1-k8, the pin, M1-M10 KILLED) are both in place. The guardrail has two gaps on new lines (problem 1).

Compound checks (04 Guardrail tests): `conjuncts.py --check` on 05, my run (from the repo root; the file is byte-equal to ea74f41, FILE sha256 bb0702571f0f in both runners):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-5an7ev40 python3 scripts/conjuncts.py scripts/probe_guardrails.py _baseline --check work/146/05-build-report.md; echo "exit $?"
_baseline/test@+6.1:negate timed_out
_baseline/cmp@+8.1:in rc not in (0, 1)
_baseline/cmp@+15.1:is results is not None
_baseline/cmp@+16.1:not-in s in ("failed", "error")
_baseline/or@+17.1:swap rc != 0 or bad
_baseline/opnd@+17.1:drop rc != 0
_baseline/cmp@+17.1:eq rc != 0
_baseline/cmp@+17.1:lt rc != 0
_baseline/cmp@+17.1:gt rc != 0
_baseline/opnd@+17.2:drop bad
_baseline/cmp@+20.1:not-in junit_key(i) in results
_baseline/test@+21.1:negate ran
_baseline/cmp@+23.1:is results is not None
NOT LISTED other-call 12
NOT LISTED subscript 2
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 13
CHECK 13 of 13 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-5an7ev40 python3 scripts/conjuncts.py scripts/probe_guardrails.py applied_ids --check work/146/05-build-report.md; echo "exit $?"
applied_ids/cmp@+2.1:ne i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:le i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:ge i.split("::", 1)[0] == test_file
NOT LISTED other-call 1
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 3
CHECK 3 of 3 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-5an7ev40 python3 scripts/conjuncts.py scripts/probe_guardrails.py _run_probe --check work/146/05-build-report.md; echo "exit $?"
_run_probe/test@+2.1:negate p.get("module")
_run_probe/not@+7.1:drop not path.is_file()
_run_probe/cmp@+12.1:eq count != 1
_run_probe/cmp@+12.1:lt count != 1
_run_probe/cmp@+12.1:gt count != 1
_run_probe/cmp@+15.1:ne mutated == text
_run_probe/cmp@+15.1:le mutated == text
_run_probe/cmp@+15.1:ge mutated == text
_run_probe/call@+17.1:rstrip p["file"].endswith(".py")
_run_probe/call@+19.1:drop str(path)
_run_probe/call@+22.1:rstrip p["file"].endswith(".json")
_run_probe/call@+26.1:drop str(e)
_run_probe/test@+28.1:negate p.get("module")
_run_probe/cmp@+30.1:in mkey not in modules
_run_probe/or@+33.1:swap not ok or Path(where) != path.resolve()
_run_probe/opnd@+33.1:drop not ok
_run_probe/not@+33.1:drop not ok
_run_probe/opnd@+33.2:drop Path(where) != path.resolve()
_run_probe/cmp@+33.1:eq Path(where) != path.resolve()
_run_probe/cmp@+33.1:lt Path(where) != path.resolve()
_run_probe/cmp@+33.1:gt Path(where) != path.resolve()
_run_probe/cmp@+38.1:in tf not in baselines
_run_probe/and@+41.1:swap problem is None and any(p["target"].startswith(i) for i in ids)
_run_probe/opnd@+41.1:drop problem is None
_run_probe/cmp@+41.1:is-not problem is None
_run_probe/opnd@+41.2:drop any(p["target"].startswith(i) for i in ids)
_run_probe/call@+41.1:lstrip p["target"].startswith(i)
_run_probe/cmp@+43.1:is-not problem is None
_run_probe/cmp@+45.1:is-not status is None
_run_probe/cmp@+47.1:eq status != "passed"
_run_probe/cmp@+49.1:is problem is not None
_run_probe/test@+57.1:negate timed_out
NOT LISTED other-call 25
NOT LISTED subscript 21
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 32
CHECK 32 of 32 listed covered, 0 missing, 0 unknown
exit 0
```
All three exit 0 (item 125).

`--check` on this 06 (my table names only the keys on lines 146 added; the keys on unchanged lines are in 05's table, so they show as missing here by design):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-5an7ev40 python3 scripts/conjuncts.py scripts/probe_guardrails.py _baseline --check work/146/06-verification.md; echo "exit $?"
_baseline/test@+6.1:negate timed_out
_baseline/cmp@+8.1:in rc not in (0, 1)
_baseline/cmp@+15.1:is results is not None
_baseline/cmp@+16.1:not-in s in ("failed", "error")
_baseline/or@+17.1:swap rc != 0 or bad
_baseline/opnd@+17.1:drop rc != 0
_baseline/cmp@+17.1:eq rc != 0
_baseline/cmp@+17.1:lt rc != 0
_baseline/cmp@+17.1:gt rc != 0
_baseline/opnd@+17.2:drop bad
_baseline/cmp@+20.1:not-in junit_key(i) in results
_baseline/test@+21.1:negate ran
_baseline/cmp@+23.1:is results is not None
NOT LISTED other-call 12
NOT LISTED subscript 2
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 13
MISSING _baseline/test@+6.1:negate
MISSING _baseline/cmp@+8.1:in
MISSING _baseline/cmp@+15.1:is
MISSING _baseline/cmp@+16.1:not-in
MISSING _baseline/or@+17.1:swap
MISSING _baseline/opnd@+17.1:drop
MISSING _baseline/cmp@+17.1:eq
MISSING _baseline/cmp@+17.1:lt
MISSING _baseline/cmp@+17.1:gt
MISSING _baseline/opnd@+17.2:drop
MISSING _baseline/cmp@+23.1:is
CHECK 2 of 13 listed covered, 11 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-5an7ev40 python3 scripts/conjuncts.py scripts/probe_guardrails.py applied_ids --check work/146/06-verification.md; echo "exit $?"
applied_ids/cmp@+2.1:ne i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:le i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:ge i.split("::", 1)[0] == test_file
NOT LISTED other-call 1
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 3
CHECK 3 of 3 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-5an7ev40 python3 scripts/conjuncts.py scripts/probe_guardrails.py _run_probe --check work/146/06-verification.md; echo "exit $?"
_run_probe/test@+2.1:negate p.get("module")
_run_probe/not@+7.1:drop not path.is_file()
_run_probe/cmp@+12.1:eq count != 1
_run_probe/cmp@+12.1:lt count != 1
_run_probe/cmp@+12.1:gt count != 1
_run_probe/cmp@+15.1:ne mutated == text
_run_probe/cmp@+15.1:le mutated == text
_run_probe/cmp@+15.1:ge mutated == text
_run_probe/call@+17.1:rstrip p["file"].endswith(".py")
_run_probe/call@+19.1:drop str(path)
_run_probe/call@+22.1:rstrip p["file"].endswith(".json")
_run_probe/call@+26.1:drop str(e)
_run_probe/test@+28.1:negate p.get("module")
_run_probe/cmp@+30.1:in mkey not in modules
_run_probe/or@+33.1:swap not ok or Path(where) != path.resolve()
_run_probe/opnd@+33.1:drop not ok
_run_probe/not@+33.1:drop not ok
_run_probe/opnd@+33.2:drop Path(where) != path.resolve()
_run_probe/cmp@+33.1:eq Path(where) != path.resolve()
_run_probe/cmp@+33.1:lt Path(where) != path.resolve()
_run_probe/cmp@+33.1:gt Path(where) != path.resolve()
_run_probe/cmp@+38.1:in tf not in baselines
_run_probe/and@+41.1:swap problem is None and any(p["target"].startswith(i) for i in ids)
_run_probe/opnd@+41.1:drop problem is None
_run_probe/cmp@+41.1:is-not problem is None
_run_probe/opnd@+41.2:drop any(p["target"].startswith(i) for i in ids)
_run_probe/call@+41.1:lstrip p["target"].startswith(i)
_run_probe/cmp@+43.1:is-not problem is None
_run_probe/cmp@+45.1:is-not status is None
_run_probe/cmp@+47.1:eq status != "passed"
_run_probe/cmp@+49.1:is problem is not None
_run_probe/test@+57.1:negate timed_out
NOT LISTED other-call 25
NOT LISTED subscript 21
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 32
MISSING _run_probe/test@+2.1:negate
MISSING _run_probe/not@+7.1:drop
MISSING _run_probe/cmp@+12.1:eq
MISSING _run_probe/cmp@+12.1:lt
MISSING _run_probe/cmp@+12.1:gt
MISSING _run_probe/cmp@+15.1:ne
MISSING _run_probe/cmp@+15.1:le
MISSING _run_probe/cmp@+15.1:ge
MISSING _run_probe/call@+17.1:rstrip
MISSING _run_probe/call@+19.1:drop
MISSING _run_probe/call@+22.1:rstrip
MISSING _run_probe/call@+26.1:drop
MISSING _run_probe/test@+28.1:negate
MISSING _run_probe/cmp@+30.1:in
MISSING _run_probe/or@+33.1:swap
MISSING _run_probe/opnd@+33.1:drop
MISSING _run_probe/not@+33.1:drop
MISSING _run_probe/opnd@+33.2:drop
MISSING _run_probe/cmp@+33.1:eq
MISSING _run_probe/cmp@+33.1:lt
MISSING _run_probe/cmp@+33.1:gt
MISSING _run_probe/cmp@+38.1:in
MISSING _run_probe/call@+41.1:lstrip
MISSING _run_probe/cmp@+43.1:is-not
MISSING _run_probe/cmp@+45.1:is-not
MISSING _run_probe/cmp@+47.1:eq
MISSING _run_probe/cmp@+49.1:is
MISSING _run_probe/test@+57.1:negate
CHECK 4 of 32 listed covered, 28 missing, 0 unknown
exit 1
```

Mutants, my own runner at 87201dc (holds the build and 05, items 053/124). Rows file /tmp/sp/i3-146-r1-mmrwikvp/gen/rows.json, written by /tmp/sp/i3-146-r1-mmrwikvp/gen/mk_rows.py. It exits 1 unless each anchor occurs once at the ref; it printed `rows 20`. The rows are the 04 plan rows M1-M10 (anchors from 04 Tests and checks 3), every conjunct key on a line 146 added (a01-a03, b11, b12, r23-r26), and ro1. I did not re-run the keys on unchanged lines (05 covered them; out of scope). For reference, 05's runner printed ROWS 67 with BASE 31 ids at ea74f41cf5a2.
Command (00:41:07 to 00:53:39 UTC): `(ulimit -v 3000000; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r1-mmrwikvp/pyc-5an7ev40 python3 scripts/mutants.py --ref 87201dc --rows /tmp/sp/i3-146-r1-mmrwikvp/gen/rows.json --paths tests/test_probe_guardrails.py --scratch /tmp/sp/i3-146-r1-mmrwikvp/mut --timeout 300)`. Whole output:
```
REF 87201dc = 87201dce5ccd856383eff94245ccab9c9708ea83
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 87201dce5ccd:pyproject.toml
FILE scripts/probe_guardrails.py sha256 bb0702571f0fa3f73506004cada22854b10f70d9b32ab633a164dfec8575822e == 87201dce5ccd:scripts/probe_guardrails.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 87201dce5ccd:tests/conftest.py
FILE tests/test_probe_guardrails.py sha256 b6cbae97e70e7819dbf41bf01e876794ef51920d61b663037e165607f1be6c63 == 87201dce5ccd:tests/test_probe_guardrails.py
CLEAN 0 lines
SELECT tests/test_probe_guardrails.py
ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-base-45_5x9dk
BASE exit 0 | 31 ids | 87201dce5ccd | 31 passed, 0 skipped
M1 KILLED | 5 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-0-geb_c5qn
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M2 KILLED | 2 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-1-snuoum4t
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M3 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-2-8pc2qvcy
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M4 KILLED | 2 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-3-syu49bwd
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M5 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-4-enhuaz7f
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M6 KILLED | 5 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-5-945pxghw
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M7 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-6-qpk06838
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M8 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-7-_dj2ppq_
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M9 KILLED | 3 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-8-6qygodyn
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M10 KILLED | 5 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-9-ojfeu3nk
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
a01 KILLED | 9 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-10-w93jv0qx
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
a02 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-11-7dujcgmz
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
a03 KILLED | 2 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-12-_5fd1qe9
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b11 KILLED | 5 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-13-7d1set9u
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b12 KILLED | 12 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-14-8tn8fkgt
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r23 KILLED | 9 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-15-28oek4wx
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r24 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-16-vml1qm_m
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r25 KILLED | 2 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-17-edorqyej
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r26 KILLED | 9 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-18-veelhduz
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ro1 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i3-146-r1-mmrwikvp/mut/tmpa0uypm77/pyc-19-knu6bpuq
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ROWS 20
mutants exit 0
```

Mutant base: 31 ids at 87201dce5ccd
Mutant rows: 20

| Key or id | Runner id | Mutation | Outcome | Failed (from the runner) |
|---|---|---|---|---|
| M1 | M1 | no --deselect on the command line | KILLED | k1, k3, k4, k5, k7 |
| M2 | M2 | applied_ids returns every id | KILLED | k2, test_baseline_exclude_shipped |
| M3 | M3 | mutant run without deselect | KILLED | k1 |
| M4 | M4 | no `target excluded` check | KILLED | k4, k7 |
| M5 | M5 | target excluded by equality, not startswith | KILLED | k7 |
| M6 | M6 | no dirty-baseline check | KILLED | k2, k3, k5, test_mixed_run_reports_every_probe, test_skip_entry_and_json_cases |
| M7 | M7 | no `excluded id ran` check | KILLED | k6 |
| M8 | M8 | extra shipped entry | KILLED | test_baseline_exclude_shipped |
| M9 | M9 | baseline line names no deselected id | KILLED | k1, k7, k8 |
| M10 | M10 | baseline run without deselect | KILLED | k1, k3, k4, k5, k7 |
| applied_ids/cmp@+2.1:ne | a01 | `== test_file` -> `!=` | KILLED | k1-k8, test_baseline_exclude_shipped |
| applied_ids/cmp@+2.1:le | a02 | `== test_file` -> `<=` | SURVIVED | none (problem 1; k9 kills it, Q1) |
| applied_ids/cmp@+2.1:ge | a03 | `== test_file` -> `>=` | KILLED | k2, test_baseline_exclude_shipped |
| _baseline/cmp@+20.1:not-in | b11 | `junit_key(i) in results` -> `not in` | KILLED | k1, k4, k6, k7, k8 |
| _baseline/test@+21.1:negate | b12 | `if ran:` -> `if not ran:` | KILLED | k1, k4, k6, k7, k8 and 7 existing tests |
| _run_probe/and@+41.1:swap | r23 | `problem is None and any(...)` -> `or` | KILLED | k1, k8 and 7 existing tests |
| _run_probe/opnd@+41.1:drop | r24 | drop `problem is None` | SURVIVED | none (problem 1; k10 kills it, Q2) |
| _run_probe/cmp@+41.1:is-not | r25 | `problem is None` -> `is not None` | KILLED | k4, k7 |
| _run_probe/opnd@+41.2:drop | r26 | drop `any(...startswith...)` | KILLED | k1, k8 and 7 existing tests |
| ro1 | ro1 | _run_probe `ids = applied_ids(exclude, tf)` -> `list(exclude)` | SURVIVED | none (equivalent for ids with `::` and a full file part, see problem 2) |

(kN = test_baseline_exclude_cases[kN].) Outcomes: 17 KILLED, 3 SURVIVED, 0 ERROR, BASE exit 0, 31 ids on every row (no IDS CHANGED). These match I2's outcomes for the same mutations (05: M1-M10, a01, a03, b11, b12, r23, r25 and r26 KILLED; a02, r24 and ro1 SURVIVED).

## Tests re-run (round 2)
### I1 audit, round 2 (04 `## Round 2`, 0775bb8)
- Answers my round 1 findings: problem 1 -> R2-C1 (k9, k10 with my measured texts, each re-traced by hand in 04's Fixture traces) and R2-C2; problem 2 -> R2-C3 (No; 11 column-0 `equivalent:` lines in the round 2 run section, r20 the named exception); problem 3 -> Rule trace "DROPPED from the build: out of scope", named for A1. Every row of the round 2 Rule trace maps to a plan line or a stated DROPPED.
- Additions are sourced: research 4 (Python str ordering, docs.python.org 6.10.1) explains a02; research 5 (the real-file sort sides) is re-measured by me at 8420341: `{'tests/test_realtest.py': 2, 'tests/test_diff_reports.py': 1, 'tests/test_missing_inputs.py': 1, 'tests/test_pipeline_check.py': 5, 'tests/test_webull_sandbox.py': 1}`, `others 4 before ['tests/test_diff_reports.py', 'tests/test_missing_inputs.py'] after ['tests/test_realtest.py', 'tests/test_webull_sandbox.py']` (RI-001: the pinned 4, and 2/2, match). Research 6 explains r24 from 03 step 1e. No unsourced addition.
- One plan statement I do not accept: R2-C3 states the general form for b05/b06/b10 (pytest exits 1 exactly when a test failed or errored). That holds for pytest's own exit codes but not for every input at the line, which R2-C3 itself requires; ruling R1 below. It changes a label on an unchanged line, not code, tests or outcomes, so it is recorded here and not sent back.
- No rule the person follows (001) changes; no rule text needed.

### I2 audit, round 2 (0ddae7f)
- `git diff a257499 0ddae7f -- tests scripts` is 8 added lines in tests/test_probe_guardrails.py: the k9 and k10 rows of `_EXCLUDE_CASES` and the three R2-C2 lines in test_baseline_exclude_shipped, word for word as 04 R2-C1/R2-C2. scripts/probe_guardrails.py has no hunk (runner FILE sha256 bb0702571f0f, as at ea74f41 and 87201dc).
- Connectivity re-done: k9/k10 are rows of the parametrized table (33 ids collected, below); the R2-C2 assertions sit in the collected pin; no new function, file, input or output. Code committed with 05's round 2 build part (0ddae7f), mutants after that commit (items 053/124). 05's grep reasons: no new hit (tests-only diff; 38 under ccbot/, unchanged, 0 in the diff).
- Data-window edges of the file-part filter: before-side (k9, and on real files tests/test_diff_reports.py, tests/test_missing_inputs.py under a03), after-side (k2, and tests/test_realtest.py, tests/test_webull_sandbox.py under a02), equal (k1, pin), absent id (k8). All tested now.
- Text matching (item 059, RI-012): k9 is the in-text negative (the same name `test_live` under another file part that sorts before).
- 05 deviations, round 2: none in code; the two limits are ruled below (R1, R2).

### Re-runs
Environment (item 107), pyc dir made by the mkdtemp command inside my round 2 scratch dir:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi
$ (in wt) PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi python3 -m pytest --version
pytest 9.1.1
$ which python3.10 python3.11
/usr/bin/python3.11
```

check_handoff (repo root):
```
$ python3 scripts/check_handoff.py 146; echo "exit $?"
sources count (unique URLs in 01-research.md): 3
fact-check rows: 62
totals line: 62 rows -> 53 as-is, 9 fixed, 0 removed
PASS
exit 0
```

Item test file and the oldest-Python compile test (in wt, 8420341):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi python3 -m pytest -q -p no:cacheprovider tests/test_probe_guardrails.py "tests/test_safety.py::test_every_py_compiles_on_oldest_python" -rs
..................................                                       [100%]
34 passed in 40.86s
```
33 = 22 parent + 11 (k1-k10 and the pin), as 04 round 2 check 3 expects; +1 is the compile test, which ran (python3.11 on PATH, python3.10 not; items 027, 032).

Full suite (in wt, 8420341, 02:04:49 to 02:10:45 UTC; whole output /tmp/sp/i3-146-r2-ukgnvyd7/suite.out):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi python3 -m pytest -q -p no:cacheprovider
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1674 passed, 1 skipped in 354.47s (0:05:54)
```
Same counts as 05 round 2 (1663 + 11). The one failure is the known parked-122 line (it also lists 146 I3 FAIL until this round's log line). tests/test_mutants.py passes.

Done line: not re-run. scripts/probe_guardrails.py is byte-equal to the code my round 1 Done-line run used (sha256 bb0702571f0f in both runners' FILE lines), so that run (`TOTAL: 10 probes, 10 hold, 0 not held, 0 anchor missing, 0 error`, exit 0, origin/main bfb46fd) still measures this code, as 04 round 2 check 6 says. No TRIGGER file changed, so no head run is required (item 073).

### Rulings on 05's two flagged limits (hand probes)
Probe test `/tmp/sp/i3-146-r2-ukgnvyd7/gen/test_i3_hook.py` (scratch only; copied into wt2/tests for the run, then deleted; wt2 `git status --short` empty after). It reuses tests/test_probe_guardrails.py's `_fixture`/`_probe`/`_main_x` with `tests/conftest.py` = `def pytest_sessionfinish(session, exitstatus): session.exitstatus = N` (the hook shape of tests/test_mutants.py::test_b2_base_exit_1_with_0_failed_stops[hook], item 124). h1: test_mod (both pass), exit forced to 1, so rc 1 with 0 bad. h0: test_red with target test_bad (fails), exit forced to 0, so rc 0 with 1 bad. It asserts the probe line holds `ERROR (baseline: exit`. Each mutant was applied with a one-line replace of `        if rc != 0 or bad:` in wt2 and restored with `git checkout HEAD -- scripts/probe_guardrails.py`. Every command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi python3 -m pytest -q -p no:cacheprovider -s tests/test_i3_hook.py` (the env-check line above holds for this pyc dir). Lines kept (LINE = the probe line's first and third fields; in the first run a failing case's LINE was hidden by my grep, so the h0 lines were re-run on their own):
```
== unmutated
LINE h1 q (RI-T): pytest not run | ERROR (baseline: exit 1, 0 failed, 2 passed, 0 errors, 0 skipped)
LINE h0 q (RI-T): pytest not run | ERROR (baseline: exit 0, 1 failed, 1 passed, 0 errors, 0 skipped)
2 passed in 3.20s
== b06 (if bad:)
LINE h1 q (RI-T): 1 failed, 1 passed, 0 errors, 0 skipped | HOLDS
1 failed, 1 passed in 3.97s
== b10 (if rc != 0:)
LINE h1 q (RI-T): pytest not run | ERROR (baseline: exit 1, 0 failed, 2 passed, 0 errors, 0 skipped)
1 failed, 1 passed in 2.63s
== b05 (if rc != 0 and bad:)
LINE h1 q (RI-T): 1 failed, 1 passed, 0 errors, 0 skipped | HOLDS
2 failed in 3.72s
== second run, -k h0 only (`tests/test_i3_hook.py::test_hook[h0]`), for the failing h0 lines
== b10 h0
LINE h0 q (RI-T): pytest not run | ERROR (baseline: target failed)
== b05 h0
LINE h0 q (RI-T): pytest not run | ERROR (baseline: target failed)
== b08 (if rc < 0 or bad:)
LINE h1 q (RI-T): 1 failed, 1 passed, 0 errors, 0 skipped | HOLDS
1 failed, 1 passed in 3.86s
```
R1: under b05/b06/b08 a baseline whose pytest run exited 1 is read as clean and the probe HOLDS; under b05/b10 a baseline that exited 0 with a failed test is labelled by the target-status block instead (and with a failing non-target test it would HOLD on a dirty baseline). The repo already treats this hook shape as a real input (item 124 tests it in mutants.py), so the "pytest exits 1 exactly when..." reason does not hold for every input at the line: these four are named gaps (like r20), on a line unchanged since b54c1b2 (item 074, `git log -S`), outside 146's scope. No probe line in 146's fixtures or in the shipped run reaches this shape (`git grep -n "exitstatus\|pytest.exit"` hits only tests/test_mutants.py, which no probe uses). For A1 (07).
R2: r16 accepted as equivalent (reasoning above under `## Round 2 result`); no probe built, because the breaking input has to be written to equal the probed file's resolved path.

### Compound checks (item 125), on 05, my run from the repo root (scripts/probe_guardrails.py sha256 bb0702571f0f, byte-equal to the build)
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi python3 scripts/conjuncts.py scripts/probe_guardrails.py _baseline --check work/146/05-build-report.md; echo "exit $?"
_baseline/test@+6.1:negate timed_out
_baseline/cmp@+8.1:in rc not in (0, 1)
_baseline/cmp@+15.1:is results is not None
_baseline/cmp@+16.1:not-in s in ("failed", "error")
_baseline/or@+17.1:swap rc != 0 or bad
_baseline/opnd@+17.1:drop rc != 0
_baseline/cmp@+17.1:eq rc != 0
_baseline/cmp@+17.1:lt rc != 0
_baseline/cmp@+17.1:gt rc != 0
_baseline/opnd@+17.2:drop bad
_baseline/cmp@+20.1:not-in junit_key(i) in results
_baseline/test@+21.1:negate ran
_baseline/cmp@+23.1:is results is not None
NOT LISTED other-call 12
NOT LISTED subscript 2
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 13
CHECK 13 of 13 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi python3 scripts/conjuncts.py scripts/probe_guardrails.py applied_ids --check work/146/05-build-report.md; echo "exit $?"
applied_ids/cmp@+2.1:ne i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:le i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:ge i.split("::", 1)[0] == test_file
NOT LISTED other-call 1
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 3
CHECK 3 of 3 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi python3 scripts/conjuncts.py scripts/probe_guardrails.py _run_probe --check work/146/05-build-report.md; echo "exit $?"
_run_probe/test@+2.1:negate p.get("module")
_run_probe/not@+7.1:drop not path.is_file()
_run_probe/cmp@+12.1:eq count != 1
_run_probe/cmp@+12.1:lt count != 1
_run_probe/cmp@+12.1:gt count != 1
_run_probe/cmp@+15.1:ne mutated == text
_run_probe/cmp@+15.1:le mutated == text
_run_probe/cmp@+15.1:ge mutated == text
_run_probe/call@+17.1:rstrip p["file"].endswith(".py")
_run_probe/call@+19.1:drop str(path)
_run_probe/call@+22.1:rstrip p["file"].endswith(".json")
_run_probe/call@+26.1:drop str(e)
_run_probe/test@+28.1:negate p.get("module")
_run_probe/cmp@+30.1:in mkey not in modules
_run_probe/or@+33.1:swap not ok or Path(where) != path.resolve()
_run_probe/opnd@+33.1:drop not ok
_run_probe/not@+33.1:drop not ok
_run_probe/opnd@+33.2:drop Path(where) != path.resolve()
_run_probe/cmp@+33.1:eq Path(where) != path.resolve()
_run_probe/cmp@+33.1:lt Path(where) != path.resolve()
_run_probe/cmp@+33.1:gt Path(where) != path.resolve()
_run_probe/cmp@+38.1:in tf not in baselines
_run_probe/and@+41.1:swap problem is None and any(p["target"].startswith(i) for i in ids)
_run_probe/opnd@+41.1:drop problem is None
_run_probe/cmp@+41.1:is-not problem is None
_run_probe/opnd@+41.2:drop any(p["target"].startswith(i) for i in ids)
_run_probe/call@+41.1:lstrip p["target"].startswith(i)
_run_probe/cmp@+43.1:is-not problem is None
_run_probe/cmp@+45.1:is-not status is None
_run_probe/cmp@+47.1:eq status != "passed"
_run_probe/cmp@+49.1:is problem is not None
_run_probe/test@+57.1:negate timed_out
NOT LISTED other-call 25
NOT LISTED subscript 21
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 32
CHECK 32 of 32 listed covered, 0 missing, 0 unknown
exit 0
```

Mutants, my own runner at 8420341 (holds the round 2 build and the whole round 2 05; items 053/124). Rows file `/tmp/sp/i3-146-r2-ukgnvyd7/gen/rows.json`, written by `/tmp/sp/i3-146-r2-ukgnvyd7/gen/mk_rows.py` (my round 1 generator, copied read-only from my round 1 dir, plus rows r27, b06, b10, r16 for the rulings; it exits 1 unless each anchor occurs once at the ref; it printed `rows 24`). Rows: M1-M10, every conjunct key on a line 146 added (a01-a03, b11, b12, r23-r27), ro1, and b06/b10/r16. Selection tests/test_probe_guardrails.py. 05's round 2 runner printed `ROWS 67` and `BASE exit 0 | 33 ids | 0ddae7faad1b | 33 passed, 0 skipped`; a script (`/tmp/sp/i3-146-r2-ukgnvyd7/gen/cmp05.py`) compared my 24 row lines with 05's runner lines for the same ids: `my rows 24 | in 05 24 | equal outcome+failed count 24 | differ []`. Command (02:04:02 to 02:21:33 UTC): `(ulimit -v 3000000; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi python3 scripts/mutants.py --ref 8420341 --rows /tmp/sp/i3-146-r2-ukgnvyd7/gen/rows.json --paths tests/test_probe_guardrails.py --scratch /tmp/sp/i3-146-r2-ukgnvyd7/mut --timeout 300; echo "mutants exit $?")`. Whole output:
```
REF 8420341 = 8420341a13fd8112e18be6500fd38fd396a1f084
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8420341a13fd:pyproject.toml
FILE scripts/probe_guardrails.py sha256 bb0702571f0fa3f73506004cada22854b10f70d9b32ab633a164dfec8575822e == 8420341a13fd:scripts/probe_guardrails.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 8420341a13fd:tests/conftest.py
FILE tests/test_probe_guardrails.py sha256 afd1474bd16ba3173dbadb05cebe3bc22d0afb979e9837a4c5482593da994a22 == 8420341a13fd:tests/test_probe_guardrails.py
CLEAN 0 lines
SELECT tests/test_probe_guardrails.py
ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-base-8z9c_b97
BASE exit 0 | 33 ids | 8420341a13fd | 33 passed, 0 skipped
M1 KILLED | 6 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-0-5cihqxf6
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M2 KILLED | 3 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-1-q9g0dxyd
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M3 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-2-2e4j0taf
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M4 KILLED | 2 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-3-nle33hx6
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M5 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-4-t07xoawn
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M6 KILLED | 7 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-5-of2oystm
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M7 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-6-w5lw9lh1
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M8 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-7-0yriryzn
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M9 KILLED | 3 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-8-96ym4hk8
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M10 KILLED | 6 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-9-93yknnok
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
a01 KILLED | 11 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-10-1m78d7tg
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
a02 KILLED | 2 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-11-rb99_st_
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
a03 KILLED | 2 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-12-nw8wsj_c
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b11 KILLED | 5 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-13-udky6gm3
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b12 KILLED | 12 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-14-6fd9mruo
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r23 KILLED | 10 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-15-u_ypp6bh
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r24 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-16-5inbmht_
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r25 KILLED | 3 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-17-ki0do_oq
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r26 KILLED | 9 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-18-veegzcjq
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ro1 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-19-2utit7tc
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r27 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-20-pq429lfh
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b06 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-21-0ojum5sk
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b10 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-22-lykna7pa
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r16 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i3-146-r2-ukgnvyd7/mut/tmp5bjqqhal/pyc-23-bxeuqbek
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ROWS 24
mutants exit 0
```

Mutant base: 33 ids at 8420341a13fd
Mutant rows: 24

| Key or id | Runner id | Mutation | Outcome | Failed (from the runner) |
|---|---|---|---|---|
| M1 | M1 | no --deselect on the command line | KILLED | k10, k1, k3, k4, k5, k7 |
| M2 | M2 | applied_ids returns every id | KILLED | k2, k9, test_baseline_exclude_shipped |
| M3 | M3 | mutant run without deselect | KILLED | k1 |
| M4 | M4 | no `target excluded` check | KILLED | k4, k7 |
| M5 | M5 | target excluded by equality, not startswith | KILLED | k7 |
| M6 | M6 | no dirty-baseline check | KILLED | k10, k2, k3, k5, k9, test_mixed_run_reports_every_probe, test_skip_entry_and_json_cases |
| M7 | M7 | no `excluded id ran` check | KILLED | k6 |
| M8 | M8 | extra shipped entry | KILLED | test_baseline_exclude_shipped |
| M9 | M9 | baseline line names no deselected id | KILLED | k1, k7, k8 |
| M10 | M10 | baseline run without deselect | KILLED | k10, k1, k3, k4, k5, k7 |
| applied_ids/cmp@+2.1:ne | a01 | `== test_file` -> `!=` | KILLED | k10, k1, k2, k3, k4, k5, k6, k7, k8, k9, test_baseline_exclude_shipped |
| applied_ids/cmp@+2.1:le | a02 | `== test_file` -> `<=` | KILLED | k9, test_baseline_exclude_shipped |
| applied_ids/cmp@+2.1:ge | a03 | `== test_file` -> `>=` | KILLED | k2, test_baseline_exclude_shipped |
| _baseline/cmp@+20.1:not-in | b11 | `junit_key(i) in results` -> `not in` | KILLED | k1, k4, k6, k7, k8 |
| _baseline/test@+21.1:negate | b12 | `if ran:` -> `if not ran:` | KILLED | k1, k4, k6, k7, k8, test_holds_exits_0, test_mixed_run_reports_every_probe, test_recorded_failed_count_differs_is_marked, test_recorded_failed_count_same_is_not_marked, test_recorded_with_trailing_text_is_unreadable, test_skip_entry_and_json_cases, test_unrestored_worktree_stops |
| _run_probe/and@+41.1:swap | r23 | `problem is None and any(...)` -> `or` | KILLED | k10, k1, k8, test_holds_exits_0, test_mixed_run_reports_every_probe, test_recorded_failed_count_differs_is_marked, test_recorded_failed_count_same_is_not_marked, test_recorded_with_trailing_text_is_unreadable, test_skip_entry_and_json_cases, test_unrestored_worktree_stops |
| _run_probe/opnd@+41.1:drop | r24 | drop `problem is None` | KILLED | k10 |
| _run_probe/cmp@+41.1:is-not | r25 | `problem is None` -> `is not None` | KILLED | k10, k4, k7 |
| _run_probe/opnd@+41.2:drop | r26 | drop `any(...startswith...)` | KILLED | k1, k8, test_holds_exits_0, test_mixed_run_reports_every_probe, test_recorded_failed_count_differs_is_marked, test_recorded_failed_count_same_is_not_marked, test_recorded_with_trailing_text_is_unreadable, test_skip_entry_and_json_cases, test_unrestored_worktree_stops |
| ro1 | ro1 | _run_probe `ids = applied_ids(exclude, tf)` -> `list(exclude)` | SURVIVED | none |
| _run_probe/call@+41.1:lstrip | r27 | `p["target"].startswith(i)` -> `.lstrip().startswith` | SURVIVED | none |
| _baseline/opnd@+17.1:drop | b06 | `if rc != 0 or bad:` -> `if bad:` | SURVIVED | none |
| _baseline/opnd@+17.2:drop | b10 | `if rc != 0 or bad:` -> `if rc != 0:` | SURVIVED | none |
| _run_probe/opnd@+33.1:drop | r16 | `if not ok or Path(where) != ...` -> `if Path(where) != ...` | SURVIVED | none |

(kN = test_baseline_exclude_cases[kN]; table written by `/tmp/sp/i3-146-r2-ukgnvyd7/gen/mktable.py` from the runner lines.) Outcomes: 19 KILLED, 5 SURVIVED, 0 ERROR; BASE exit 0, 33 ids on every row (`grep -c "IDS CHANGED"` printed 0). a02 and r24, my round 1 survivors, are KILLED. Survivors: ro1, r27, r16 (equivalent, accepted), b06 and b10 (named gaps, ruling R1).

Compound checks on this 06 (`--check` reads the latest run section, which names only the keys on lines 146 added plus b06/b10/r16; the other keys are in 05's round 2 table and `equivalent:` lines, so they show as missing here by design, as in round 1):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi python3 scripts/conjuncts.py scripts/probe_guardrails.py _baseline --check work/146/06-verification.md; echo "exit $?"
_baseline/test@+6.1:negate timed_out
_baseline/cmp@+8.1:in rc not in (0, 1)
_baseline/cmp@+15.1:is results is not None
_baseline/cmp@+16.1:not-in s in ("failed", "error")
_baseline/or@+17.1:swap rc != 0 or bad
_baseline/opnd@+17.1:drop rc != 0
_baseline/cmp@+17.1:eq rc != 0
_baseline/cmp@+17.1:lt rc != 0
_baseline/cmp@+17.1:gt rc != 0
_baseline/opnd@+17.2:drop bad
_baseline/cmp@+20.1:not-in junit_key(i) in results
_baseline/test@+21.1:negate ran
_baseline/cmp@+23.1:is results is not None
NOT LISTED other-call 12
NOT LISTED subscript 2
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 13
MISSING _baseline/test@+6.1:negate
MISSING _baseline/cmp@+8.1:in
MISSING _baseline/cmp@+15.1:is
MISSING _baseline/cmp@+16.1:not-in
MISSING _baseline/or@+17.1:swap
MISSING _baseline/cmp@+17.1:eq
MISSING _baseline/cmp@+17.1:lt
MISSING _baseline/cmp@+17.1:gt
MISSING _baseline/cmp@+23.1:is
CHECK 4 of 13 listed covered, 9 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi python3 scripts/conjuncts.py scripts/probe_guardrails.py applied_ids --check work/146/06-verification.md; echo "exit $?"
applied_ids/cmp@+2.1:ne i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:le i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:ge i.split("::", 1)[0] == test_file
NOT LISTED other-call 1
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 3
CHECK 3 of 3 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi python3 scripts/conjuncts.py scripts/probe_guardrails.py _run_probe --check work/146/06-verification.md; echo "exit $?"
_run_probe/test@+2.1:negate p.get("module")
_run_probe/not@+7.1:drop not path.is_file()
_run_probe/cmp@+12.1:eq count != 1
_run_probe/cmp@+12.1:lt count != 1
_run_probe/cmp@+12.1:gt count != 1
_run_probe/cmp@+15.1:ne mutated == text
_run_probe/cmp@+15.1:le mutated == text
_run_probe/cmp@+15.1:ge mutated == text
_run_probe/call@+17.1:rstrip p["file"].endswith(".py")
_run_probe/call@+19.1:drop str(path)
_run_probe/call@+22.1:rstrip p["file"].endswith(".json")
_run_probe/call@+26.1:drop str(e)
_run_probe/test@+28.1:negate p.get("module")
_run_probe/cmp@+30.1:in mkey not in modules
_run_probe/or@+33.1:swap not ok or Path(where) != path.resolve()
_run_probe/opnd@+33.1:drop not ok
_run_probe/not@+33.1:drop not ok
_run_probe/opnd@+33.2:drop Path(where) != path.resolve()
_run_probe/cmp@+33.1:eq Path(where) != path.resolve()
_run_probe/cmp@+33.1:lt Path(where) != path.resolve()
_run_probe/cmp@+33.1:gt Path(where) != path.resolve()
_run_probe/cmp@+38.1:in tf not in baselines
_run_probe/and@+41.1:swap problem is None and any(p["target"].startswith(i) for i in ids)
_run_probe/opnd@+41.1:drop problem is None
_run_probe/cmp@+41.1:is-not problem is None
_run_probe/opnd@+41.2:drop any(p["target"].startswith(i) for i in ids)
_run_probe/call@+41.1:lstrip p["target"].startswith(i)
_run_probe/cmp@+43.1:is-not problem is None
_run_probe/cmp@+45.1:is-not status is None
_run_probe/cmp@+47.1:eq status != "passed"
_run_probe/cmp@+49.1:is problem is not None
_run_probe/test@+57.1:negate timed_out
NOT LISTED other-call 25
NOT LISTED subscript 21
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 32
MISSING _run_probe/test@+2.1:negate
MISSING _run_probe/not@+7.1:drop
MISSING _run_probe/cmp@+12.1:eq
MISSING _run_probe/cmp@+12.1:lt
MISSING _run_probe/cmp@+12.1:gt
MISSING _run_probe/cmp@+15.1:ne
MISSING _run_probe/cmp@+15.1:le
MISSING _run_probe/cmp@+15.1:ge
MISSING _run_probe/call@+17.1:rstrip
MISSING _run_probe/call@+19.1:drop
MISSING _run_probe/call@+22.1:rstrip
MISSING _run_probe/call@+26.1:drop
MISSING _run_probe/test@+28.1:negate
MISSING _run_probe/cmp@+30.1:in
MISSING _run_probe/or@+33.1:swap
MISSING _run_probe/not@+33.1:drop
MISSING _run_probe/opnd@+33.2:drop
MISSING _run_probe/cmp@+33.1:eq
MISSING _run_probe/cmp@+33.1:lt
MISSING _run_probe/cmp@+33.1:gt
MISSING _run_probe/cmp@+38.1:in
MISSING _run_probe/cmp@+43.1:is-not
MISSING _run_probe/cmp@+45.1:is-not
MISSING _run_probe/cmp@+47.1:eq
MISSING _run_probe/cmp@+49.1:is
MISSING _run_probe/test@+57.1:negate
CHECK 6 of 32 listed covered, 26 missing, 0 unknown
exit 1
```

## Real-data effect (diff_reports output, pasted)
not required (round 2: `git diff --stat a257499 8420341` lists tests/test_probe_guardrails.py, work/146/04-build-plan.md, work/146/05-build-report.md and logs/implementation/2026-12-06.md; round 1: `git diff --stat cb7b2e3 87201dc` lists scripts/probe_guardrails.py, tests/test_probe_guardrails.py and work/146/05-build-report.md; none is in TRIGGER or TRIGGER_DIRS)

## Recurring issues checked (step 0)
Recurring issues checked: round 2: RI-001, RI-014, RI-015, RI-016, RI-017, RI-018, RI-002, RI-006, RI-007, RI-009, RI-012. RI-001 (ESCALATED): R2-C2's count re-measured at 8420341 (4 other test files, 2 before and 2 after the shipped file part), matches the pinned `len(others) == 4`; 5 of 10 probes on tests/test_pipeline_check.py unchanged. RI-014 (OPEN): full clone (`is-shallow-repository` false); no Done-line re-run needed (code byte-equal). RI-015: every pytest, probe, conjuncts and mutant command carried PYTHONDONTWRITEBYTECODE=1 and PYTHONPYCACHEPREFIX=/tmp/sp/i3-146-r2-ukgnvyd7/pyc-gs7ibvwi; the `True <pyc dir>` line is pasted above the results; runner ENV True per row. RI-016 (OPEN): runner FILE sha256 == blob for 4 files, CLEAN 0 lines, BASE exit 0, 33 ids on every row, 0 IDS CHANGED; my 24 rows equal 05's runner by script. RI-017 (OPEN): no HTML comment added; nothing under logs/recurring-issues.md, templates/ or .claude/ edited. RI-018 (OPEN, this item): fix holds (10 of 10, round 1 run, code unchanged); both new-line survivors a02/r24 now KILLED; ready for A1's GUARDED call, with b05/b06/b08/b10 named as gaps on the unchanged line (07). RI-002: no value defaulted; k9 (foreign id never named as deselected) and k10 (dirty baseline never relabelled); ruling R1 records a fail-open shape (rc and junit disagree) on an unchanged line, outside scope, for A1. RI-006: `Mutant base: 33 ids at 8420341a13fd` and `Mutant rows: 24` copied from my fenced BASE and ROWS lines; 05's ROWS 67 quoted in prose. RI-007: round 2 code committed with 05 (0ddae7f) before mutants; check_pipeline UNTRACKED CHANGE none. RI-009: all runs in my worktrees under /tmp/sp/i3-146-r2-ukgnvyd7; no main-checkout edit outside 06/07; no stash. RI-012: classification by exact file part and node-id prefix; k9 is the in-text negative. Round 1: RI-001, RI-014, RI-015, RI-016, RI-017, RI-018, RI-002, RI-006, RI-007, RI-009, RI-012. RI-001 (ESCALATED): I re-ran the feasibility counts: 5 of 10 probes use tests/test_pipeline_check.py (the pin passes), and 818 -> 817 with 817 of 817 passing is measured in my Done-line run; the numbers in 03/04 match. RI-014 (OPEN): the Done line ran on a full clone (`is-shallow-repository` false). RI-015: every mutant and probe command carried both variables, and the `True <pyc dir>` lines are pasted above the results. RI-016 (OPEN): mutants.py FILE sha256 equals the commit, CLEAN 0 lines, BASE exit 0, 31 ids on every row. RI-017 (OPEN): this 06 adds no HTML comment and edits nothing under logs/recurring-issues.md, templates/ or .claude/. RI-018 (OPEN, this item): the fix holds (10 of 10 hold), the guardrail has two unpinned new lines (problem 1), so it is not yet ready for A1's GUARDED call. RI-002: no value is defaulted, and the absent and edge inputs are checked (the before-edge is missing, problem 1). RI-006: `Mutant rows: 20` and `Mutant base:` are copied from my fenced ROWS and BASE lines. RI-007: code was committed with 05 (ea74f41); no UNTRACKED CHANGE. RI-009: all probes ran in my worktrees under /tmp/sp; the main checkout was not edited and no stash was made. RI-012: classification is by junit key and node-id prefix, with negatives k1, k2 and k8.

## Pipeline line (step 2)
check_pipeline line: `146: awaiting A1 (FULL)`

Round 2: run after this 06, 07 and my `--log` line (`02:24 | I3 | 146 | PASS | sent to audit: yes`) were written (`python3 scripts/check_pipeline.py`, exit 1). The exit-1 lines are `I3 FAIL: 122` and `LOOP LIMIT: 122` (parked, item 071), not 146. `AWAITING A1: 146`; SKIPPED none, INCOMPLETE none, UNTRACKED CHANGE none, STASH none; LOG TIME and LOG BATCH do not name 146.

Round 1 line was `146: I3 FAIL (FULL; sent back to I1, needs a later PASS round in 06 (item 071))`. Run after this 06 and my `--log` line were written (`python3 scripts/check_pipeline.py`, exit 1). The other exit-1 lines are `I3 FAIL: 122` / `LOOP LIMIT: 122` (parked, item 071) and this FAIL round. SKIPPED none, INCOMPLETE none, UNTRACKED CHANGE none, STASH none, LOG TIME and LOG BATCH do not name 146.

## Sent back / sent to Audit
Round 2: PASS, sent to Audit: work/146/07-audit-task.md (Done line on main, the temporary exclusion, rulings R1/R2, r20, mutant re-run on main).

Round 1: Sent back to I1 (problems 1 and 2). The next step after I1 is I2 (build k9 and k10 and re-run the mutants), then I3 round 2. No 07 is written in a FAIL round.
