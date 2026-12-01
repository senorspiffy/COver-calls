# 06 Verification - 133
Verdict: PASS (round 1)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1

A previous I3 run for this item was cut off by a container restart before it wrote anything; its worktrees were removed. This run started fresh in a new scratch dir made by mkdtemp (the line above). The cut-off run's dir `i3-133-r1-d6ua25jr` was not opened, reused or written. Inside my dir: `pyc-_bd2wdyz` (bytecode prefix for every command after it was made), `head` (detached worktree at 2607768, the item's head: build 7d3fdac + full 05 + I2 log line), `runs` (the mutant runner's `--scratch`), `gen_rows.py` / `rows.json` (my own rows, written from the 04 mutant list and the lister keys, not copied from I2's dir), `table.py` (turns the runner output into the table below), `probe_edges.py`, `c125.py`, `pre133_conjuncts.py`. The only command run before the pyc dir existed was the mkdtemp line itself (`python3 -c 'import tempfile; ...'`, no repo import). No `git stash`, nothing run in /home/claude/cover-calls except check_pipeline.py, the `--log` line and commit_step.py (item 134's I2 has uncommitted files there; none was touched).

## I1 audit (plan vs research)
- 04 maps every 03 map step: steps 1-3 (a1 four ids, a2, k24 with the comment after the colon), step 4 (`_last_run_rows` with the opener taken from `check_pipeline.RUN_HEADING`, close from `_section_flags`, no-opener md read whole, docstring rule h and Known gaps), step 5 pins (i), (i-06), (ii), (iii), (iii-b), (iv), (v-fence), (v-indent), (vii), step 6 (mutants via scripts/mutants.py), step 7 (a)/(b) plus an info run (c), step 8 (i3x6 open, no "c7 fully pinned" claim). The 04 Rule trace has one row per 03 rule and one per Missing-inputs row; only "python3.10 positions" is DROPPED, with a reason (not installed, RI-008).
- Additions beyond 03, each with its reason: C1 pin (viii) (a whole-md fallback when the last section is empty survives every 03 pin; RI-002 shape); C2 pin (vi) (the no-opener rule had no pin with a `## ` heading in it); C3 (agent-placement rule goes in the docstring now, template text as a follow-up request, because b2 was rejected and the Compound checks line is pinned word for word). Extra research 1 cites bugs.python.org issue39474 and cpython issue 77701 (sources given); 2 and 3 are code readings of `_section_flags`/`_md_lines` that I checked (`_section_flags` L1762-L1776: the opener row gets False, `#{1,2} ` closes; `_md_lines` L743 drops closed comments first). No unsourced addition.
- 03's numbers re-derived: a1 windows 1/1/0/0, a2 CONJUNCTS 3 with binop 1 and int-constant 1, `gone` = `P1_KEYS[5]` = `fx/cmp@+1.2:gt`, 125/05 78 of 78. All match what the build prints (Tests re-run below).

## I2 audit (build vs plan)
`git diff 686a1f6 7d3fdac -- scripts/ tests/` read line by line against 04 Files 1-2:
- `_last_run_rows(cp, rows)`: the five body lines equal 04's planned body character for character (opener join of `(?:...)`-wrapped RUN_HEADING values, `starts` by `state == "out" and re.match(opener, line)`, `if not starts: return rows`, `cp._section_flags(rows, opener)`, `i > starts[-1] and inside`). Docstring as planned. No fallback when the last section is empty (C1).
- `coverage`: only the loop source changed, to `_last_run_rows(cp, cp._md_lines(text)[0])`. The "out" filter, EQUIV_RE, split, KEY_RE, prefix check and covered/unknown handling are unchanged.
- Docstring rule h rewritten with every clause 04 lists (last run section per md, `### ` does not close, rows/equivalent lines elsewhere neither cover nor count as UNKNOWN, each round repeats the full table and equivalent lines, no-opener md read whole, `|` with or without a space). Known gaps gains the no-run-heading clause. Rule c7 text unchanged, as 04 says.
- tests/test_conjuncts.py: appended only (no existing test changed). a1 has the 4 ids and the 4 expected tuples of 04; a2 has 04's 9-line expected list; k24 is `_table(LESS) + f"|{GONE}|KILLED|\n"` with `# kills a1-pipe-space` after the colon; `test_b1_round_scope` has the 11 ids i, i-06, ii, iii, iii-b, iv, v-fence, v-indent, vi, vii, viii with 04's fixtures and expected tuples (MISS_GONE = `(1, [*P1, "MISSING fx/cmp@+1.2:gt", _check_line(45, 1, 0)])`; viii = all 45 MISSING, `_check_line(45, 45, 0)`).
- Files: `git diff --stat 686a1f6 2607768 -- ccbot config data scripts tests` lists only scripts/conjuncts.py (32 +-) and tests/test_conjuncts.py (58 +); 04 planned 2 files. The I2 log says `2 files changed`.
- Deviations 1-6 checked: (1) (iv) also fails on the parent: true by construction (the stale row sits under a `## Deviations` heading, which the pooled code read); (2) one row serves `b1-first-not-last` and the 04 subscript hand row: they are the same edit; (3) alternate hand forms where a lister row already had the natural form: fine; (4) the unguarded python3.11 py_compile wrote two git-ignored cpython-311 files, deleted, new pyc dir: an RI-015 near miss, disclosed; `ls -l scripts/__pycache__ tests/__pycache__` in /home/claude/cover-calls at 01:50:39 UTC lists only cpython-313 files dated 2026-11-30T23:16:51 to 23:56:47 (no cpython-311 file, no conjuncts or test_conjuncts file), so none from 133 is left; (5) parent 686a1f6 vs baseline 98c1694: `git diff --stat 98c1694 686a1f6` is work/ and logs/audit only, as stated; (6) the C3 follow-up is named for the orchestrator. I found no `work/` request for it yet (`ls work` ends at 139; no request mentions the template clause), so it stays a follow-up (below), not a FAIL: the docstring states the rule and a stale placement fails closed (`MISSING`, exit 1).
- Connectivity re-done in my head worktree: `grep -rn "_last_run_rows" --include=*.py .` -> scripts/conjuncts.py:429 (def) and :443 (the one call, in `coverage`); `grep -rln conjuncts --include=*.py .` -> only scripts/conjuncts.py and tests/test_conjuncts.py. Every new test id is collected and passes (89 passed with the compile test, below). Missing-data grep on the added lines (`git diff 686a1f6 2607768 -- scripts tests | grep -E '^\+' | grep -nE "fillna|nan_to_num|or 0|else 0|TODO|max\(1,|\.get\([^)]*, 0\)"`) prints one line, the rule h prose `... exit 1 if m + u > 0, else 0. An unreadable`: an existing docstring sentence, not code. Same as 05's grep reason.
- Grep reasons in 05 checked: the `_last_run_rows` grep (L429 def, L443 call) and the missing-data grep give the same lines here.
- Measurements re-run (outputs below): (a) dogfood `--check` on 05, both targets exit 0; (b) 125/05 78 of 78, exit 0; (c) 125/06 78 of 78, exit 0. For contrast the pre-133 file (`git show 686a1f6:scripts/conjuncts.py`) also prints 78 of 78 on 125/05: the new rule loses no coverage on 125's real file.
- Data-window edges (my own probe, `probe_edges.py`, run on the head worktree's `conjuncts.coverage`, keys `f/cmp@+1.1:eq` and `:lt`; nothing in the repo written). Before the first opener, after the last line, after a close, and between sections:
```
rows-before-first-opener-only (['f/cmp@+1.1:eq', 'f/cmp@+1.1:lt'], [])
opener-is-last-line (['f/cmp@+1.1:eq', 'f/cmp@+1.1:lt'], [])
rows-after-close-only (['f/cmp@+1.1:eq', 'f/cmp@+1.1:lt'], [])
h3-inside-last ([], [])
h1-closes (['f/cmp@+1.1:lt'], [])
opener-in-closed-comment ([], [])
opener-in-unclosed-comment (['f/cmp@+1.1:eq', 'f/cmp@+1.1:lt'], [])
opener-in-prose ([], [])
opener-in-table-cell ([], [])
h3-run-heading-not-opener ([], [])
test-outputs-word ([], [])
```
  Rows only before the first opener, or after the last opener's close, or an opener on the very last line: every key MISSING (fail closed). A `# ` heading closes too. A run heading in prose, in a table cell or as `### ` does not open. `## Test outputs` does not open (the `\b` in RUN_HEADING) and closes the section like any `## ` line. A run heading inside a closed HTML comment is dropped by `_md_lines`; inside an unclosed one it still opens (04 Extra research 3: fails closed here).
- RI-012 / item 059 (code matching a code word in text): the opener is a heading text matched with `re.match` at column 0 on "out" lines. Negative tests with the heading inside other text: (v-indent) (two spaces before it) and (v-fence) (inside a fence). They bind: my `l06` (`re.match` -> `re.search`) is KILLED by `test_b1_round_scope[v-indent]` and `l02` (state check dropped) by `[v-fence]`. My prose and table-cell probes above add the same result for text before the heading. Pass.
- Item 062: no simulator or replay; not applicable. Rule 001: not changed (no ccbot/, config/, broker or order change).
- Not a BUG item (EFFICIENCY), so step 3's fix/guardrail duty does not apply. The RI-002 analogue (a default put back) is my row `b1-fallback-whole-when-last-empty` (an empty last section falls back to the whole md): KILLED by `test_b1_round_scope[viii]`, in the runner output below.
## Tests re-run (output)
Bytecode guard (item 107; RI-015). Every python command below ran with both variables set on the command itself (paths shortened to `<scratch>` = my scratch dir in the pasted `$` lines only):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/pyc-_bd2wdyz python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/pyc-_bd2wdyz
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/pyc-_bd2wdyz python3.11 -X pycache_prefix=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/pyc-_bd2wdyz -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/pyc-_bd2wdyz
```

Environment (run 01:45:59 UTC, `<scratch>/head` = detached worktree of 2607768):
```
$ which python3.10 python3.11 python3; python3 --version; python3.11 --version
/usr/bin/python3.11
/usr/local/bin/python3
Python 3.13.18
Python 3.11.18
```
python3.10 is not on PATH (`which` printed nothing for it), so 3.10 was not run (RI-008). `tests/test_safety.py::test_every_py_compiles_on_oldest_python` did not skip: it passed by name (below) and in the full suite.

check_handoff (03 exists), run in `<scratch>/head` at 01:45:59 UTC:
```
$ python3 scripts/check_handoff.py 133
sources count (unique URLs in 01-research.md): 3
fact-check rows: 48
totals line: 48 rows -> 41 as-is, 6 fixed, 1 removed
PASS
exit 0
```

Full suite at the head 2607768 (`<scratch>/head`, start 01:43:39 UTC, end 01:47:40 UTC; item 076 form `python3 -m pytest -q` from the worktree root):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-_bd2wdyz python3 -m pytest -q -p no:cacheprovider
........................................................................ [  4%]
........................................................................ [  9%]
........................................................................ [ 13%]
....................................................s................... [ 18%]
........................................................................ [ 22%]
........................................................................ [ 27%]
........................................................................ [ 31%]
..............................................................F......... [ 36%]
........................................................................ [ 40%]
........................................................................ [ 45%]
........................................................................ [ 49%]
........................................................................ [ 54%]
........................................................................ [ 58%]
........................................................................ [ 63%]
........................................................................ [ 67%]
........................................................................ [ 72%]
........................................................................ [ 76%]
........................................................................ [ 81%]
........................................................................ [ 85%]
........................................................................ [ 90%]
........................................................................ [ 94%]
........................................................................ [ 99%]
.........                                                                [100%]
=================================== FAILURES ===================================
___________________ test_repo_pipeline_has_no_skipped_items ____________________

tmp_path = PosixPath('/tmp/pytest-of-root/pytest-456/test_repo_pipeline_has_no_skip0')

    @NO_GIT
    def test_repo_pipeline_has_no_skipped_items(tmp_path):
        """The committed work/ folder: no item may skip a step (RI-007). Runs on a detached worktree of
        HEAD, so another item's uncommitted step files in this tree don't fail it (item 066); run
        check_pipeline.py in the tree for uncommitted files (run-item.md)."""
        flag = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=REPO, capture_output=True,
                              text=True, encoding="utf-8")
        if flag.returncode != 0 or flag.stdout.strip() != "false":
            pytest.skip("REPO is a shallow clone: 083 is judged strictly (item 084); run git fetch --unshallow")
        stash = subprocess.run(["git", "stash", "list"], cwd=REPO, capture_output=True, text=True, encoding="utf-8",
                               errors="replace")         # item 097: the HEAD worktree shares refs/stash
        assert stash.returncode == 0, stash.stderr
        code, out = _run_head(REPO, tmp_path, "check_pipeline.py")
        if stash.stdout.strip():                           # a stash entry: exit 1 by the STASH line alone
            n = len([l for l in stash.stdout.splitlines() if l.strip()])
            assert code == 1, out
            assert _pick(out, "STASH:").startswith(f"STASH: {n} (first: "), out
        else:
>           assert code == 0, out
E           AssertionError: 001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
E             002: complete (FULL)
E             003: complete (FULL)
E             004: LEGACY (07 is combined in work/003/07-audit-task.md)
E             005: LEGACY (07 is combined in work/003/07-audit-task.md)
E             006: LEGACY (07 is combined in work/003/07-audit-task.md)
E             007: LEGACY (07 is combined in work/003/07-audit-task.md)
E             008: LEGACY (07 is combined in work/003/07-audit-task.md)
E             009: complete (FULL)
E             010: complete (FULL)
E             011: complete (FULL)
E             012: complete (FULL)
E             013: complete (FULL)
E             014: complete (FULL)
E             015: complete (FULL)
E             016: complete (FULL)
E             017: complete (FULL)
E             018: complete (FULL)
E             019: complete (FULL)
E             020: complete (FULL)
E             021: complete (FULL)
E             022: complete (FULL)
E             023: complete (RESEARCH ONLY; Waived: 02 (A1, 2026-10-31, item 026: the screen was already delivered; R3's fact check was run afterwards in 026; the person can ask for the R2 language search))
E             024: complete (FULL; Waived: 01 02 03 04 (person, 2026-10-31: approved by merging PR #6, which asked for this waiver by name. Written by A1 in item 026: built and merged before the step check existed; the rule is the person's own decision in 001; I3 ran afterwards in 026. Who-field updated in item 031.))
E             025: complete (FULL)
E             026: complete (FULL)
E             027: complete (FULL)
E             028: complete (FULL)
E             029: complete (FULL)
E             030: complete (FULL)
E             031: complete (FULL)
E             032: complete (FULL)
E             033: complete (FULL)
E             034: complete (FULL)
E             035: complete (FULL)
E             036: complete (FULL)
E             037: complete (FULL)
E             038: complete (FULL)
E             039: complete (FULL)
E             040: complete (FAST)
E             041: complete (FULL)
E             042: complete (FULL)
E             043: complete (FULL)
E             044: complete (FULL)
E             045: complete (FULL)
E             046: complete (FULL)
E             047: complete (FULL)
E             048: complete (FULL)
E             049: complete (FULL)
E             050: complete (FULL)
E             051: complete (FULL)
E             052: complete (FULL)
E             053: complete (FULL)
E             054: complete (FULL)
E             055: complete (FULL)
E             056: complete (FULL)
E             057: complete (RESEARCH ONLY)
E             058: complete (FULL)
E             059: complete (FULL)
E             060: complete (FULL)
E             061: complete (FULL)
E             062: complete (FULL)
E             063: complete (FULL)
E             064: complete (FULL)
E             065: complete (FULL)
E             066: complete (FULL)
E             067: complete (FULL)
E             068: complete (FULL)
E             069: complete (FULL)
E             070: complete (FULL)
E             071: complete (FULL)
E             072: complete (FULL)
E             073: complete (FULL)
E             074: complete (FULL)
E             075: complete (FULL)
E             076: complete (FULL)
E             077: complete (FULL)
E             078: complete (FULL)
E             079: complete (FULL)
E             080: complete (FULL)
E             081: complete (FULL)
E             082: complete (FULL)
E             083: complete (FULL)
E             084: complete (FULL)
E             085: complete (FULL)
E             086: complete (FULL)
E             087: complete (FULL)
E             088: complete (FULL)
E             089: complete (FULL)
E             090: complete (FULL)
E             091: complete (FULL)
E             092: complete (FULL)
E             093: complete (FULL)
E             094: complete (FULL)
E             095: complete (FULL)
E             096: complete (FULL)
E             097: complete (FULL)
E             098: complete (FULL)
E             099: complete (FULL)
E             100: complete (FULL)
E             101: complete (FULL)
E             102: complete (FULL)
E             103: complete (FULL)
E             104: complete (FULL)
E             105: complete (FULL)
E             106: complete (FULL)
E             107: complete (FULL)
E             108: complete (FULL)
E             109: complete (FULL)
E             110: complete (FULL)
E             111: complete (FULL)
E             112: complete (FULL)
E             113: complete (FULL)
E             114: complete (FULL)
E             115: complete (FULL)
E             116: complete (FULL)
E             117: complete (FULL)
E             118: complete (FULL)
E             119: complete (FULL)
E             120: complete (FULL)
E             121: complete (FULL)
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             123: complete (FULL)
E             124: complete (FULL)
E             125: complete (FULL)
E             126: complete (FULL)
E             127: complete (FULL)
E             128: complete (FULL)
E             129: complete (FULL)
E             130: complete (FULL)
E             131: complete (FULL)
E             132: complete (FULL)
E             133: in progress (FULL: next 06)
E             134: IN PR (origin/daily-fixes/2026-11-30 has 01 02 03 04 05; was in progress here)
E             135: complete (FULL)
E             136: in progress (FULL: next 05)
E             137: complete (FULL)
E             138: complete (FULL)
E             139: in progress (FULL: next 05)
E             STUCK: none
E             AWAITING A1: none
E             IN PR: 134
E             OPEN BRANCHES (not merged into HEAD):
E               origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-11-29 (2 days)
E               origin/daily-fixes/2026-11-26: items none; merges cleanly; last commit 2026-11-29 (2 days)
E               origin/daily-fixes/2026-11-30: items 134; merges cleanly; last commit 2026-12-01 (0 days)
E             RULES BRANCH: none
E             ID CLASH: none
E             I3 FAIL: 122
E             A1 FAIL: none
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: none
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
E             LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
E             RESEARCH CODE: none
E             REAL-DATA FIELD: none
E             UNCOMMITTED STEP: none
E             STASH: none
E             ORPHAN LOG: none
E             UNREADABLE: none
E             INBOX: none
E             SKIPPED: none
E             
E           assert 1 == 0

tests/test_pipeline_check.py:247: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1591 passed, 1 skipped in 238.58s (0:03:58)
exit 1
```
Suite: 1 failed, 1591 passed, 1 skipped in 238.58s (0:03:58). Same counts as 05 (`1 failed, 1591 passed, 1 skipped in 271.50s`). The one failure is `test_repo_pipeline_has_no_skipped_items`; its non-`none` lines are the branch baseline that 05 names at the parent (`I3 FAIL: 122`, `LOOP LIMIT: 122`, `RULE NOT SEEN: 083`, `UNTRACKED CHANGE: ab4effa ...`); `INCOMPLETE:` is `none` at this head (05 had `INCOMPLETE: 133` because its run was before the I2 log line). Nothing new from 133. The skip is at the 18% mark, not the compile test.

Item tests and the oldest-python compile test by name, then python3.11 py_compile (RI-008):
```
$ python3 -m pytest -q -p no:cacheprovider -rs tests/test_safety.py::test_every_py_compiles_on_oldest_python tests/test_conjuncts.py
........................................................................ [ 80%]
.................                                                        [100%]
89 passed in 4.79s
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-_bd2wdyz python3.11 -X pycache_prefix=<scratch>/pyc-_bd2wdyz -m py_compile scripts/conjuncts.py tests/test_conjuncts.py
py_compile exit 0
$ git status --porcelain --untracked-files=all | wc -l
0
```

Measurements (b) and (c) re-done (01:46 UTC, `<scratch>/head`; `<scratch>/c125.py` = `git show 78ee5ad:scripts/conjuncts.py`; `git diff --quiet 78ee5ad 686a1f6 -- scripts/conjuncts.py` exit 0, so it is also the pre-133 file), last two lines and exit of each; the whole (b) output, saved and compared with `diff` against the block 05 pastes, is identical (85 lines):
```
$ python3 scripts/conjuncts.py <scratch>/c125.py coverage --check work/125/05-build-report.md
CONJUNCTS 78
CHECK 78 of 78 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py <scratch>/c125.py coverage --check work/125/06-verification.md
CONJUNCTS 78
CHECK 78 of 78 listed covered, 0 missing, 0 unknown
exit 0
$ python3 <scratch>/pre133_conjuncts.py <scratch>/c125.py coverage --check work/125/05-build-report.md   # pooled pre-133 code, for contrast
CONJUNCTS 78
CHECK 78 of 78 listed covered, 0 missing, 0 unknown
```

Compound checks (item 125), 04 targets `scripts/conjuncts.py::coverage` and `scripts/conjuncts.py::_last_run_rows`. `--check` on 05, re-run by me in `<scratch>/head` (05 as committed in 2607768) at 01:46:03 UTC, whole output; both exit 0:
```
$ python3 scripts/conjuncts.py scripts/conjuncts.py coverage --check work/133/05-build-report.md
coverage/cmp@+5.1:eq state != "out"
coverage/call@+7.1:to-match EQUIV_RE.fullmatch(line)
coverage/call@+7.1:to-search EQUIV_RE.fullmatch(line)
coverage/test@+8.1:negate m
coverage/call@+8.1:drop re.split(r"(?<!\\)\|", line)[1].strip()
coverage/call@+8.2:lstrip line.startswith("|")
coverage/call@+9.1:to-match KEY_RE.fullmatch(key)
coverage/call@+9.1:to-search KEY_RE.fullmatch(key)
coverage/or@+10.1:swap not k or k[1] != func_name
coverage/opnd@+10.1:drop not k
coverage/not@+10.1:drop not k
coverage/opnd@+10.2:drop k[1] != func_name
coverage/cmp@+10.1:eq k[1] != func_name
coverage/cmp@+10.1:lt k[1] != func_name
coverage/cmp@+10.1:gt k[1] != func_name
coverage/cmp@+12.1:not-in key in listed
coverage/cmp@+14.1:in key not in unknown
coverage/cmp@+16.1:in k not in covered
coverage/np@EQUIV_RE.1:hand re.compile argument is not a str literal
coverage/re@+8.1:drop (?<!\\)
coverage/re@+8.2:drop \\
coverage/re@+8.3:drop \|
coverage/re@KEY_RE.1:drop ([A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.2:drop [A-Za-z_]
coverage/re@KEY_RE.2:widen [A-Za-z_]
coverage/re@KEY_RE.3:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.3:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.3:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.3:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.4:drop /
coverage/re@KEY_RE.5:drop (opnd|and|or|not|cmp|call|re|np|test)
coverage/re@KEY_RE.6:drop opnd
coverage/re@KEY_RE.7:drop opnd
coverage/re@KEY_RE.8:drop and
coverage/re@KEY_RE.9:drop and
coverage/re@KEY_RE.10:drop or
coverage/re@KEY_RE.11:drop or
coverage/re@KEY_RE.12:drop not
coverage/re@KEY_RE.13:drop not
coverage/re@KEY_RE.14:drop cmp
coverage/re@KEY_RE.15:drop cmp
coverage/re@KEY_RE.16:drop call
coverage/re@KEY_RE.17:drop call
coverage/re@KEY_RE.18:drop re
coverage/re@KEY_RE.19:drop re
coverage/re@KEY_RE.20:drop np
coverage/re@KEY_RE.21:drop np
coverage/re@KEY_RE.22:drop test
coverage/re@KEY_RE.23:drop test
coverage/re@KEY_RE.24:drop @
coverage/re@KEY_RE.25:drop (\+[0-9]+|[A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.26:drop \+[0-9]+
coverage/re@KEY_RE.27:drop \+
coverage/re@KEY_RE.28:drop [0-9]+
coverage/re@KEY_RE.28:widen [0-9]+
coverage/re@KEY_RE.28:star [0-9]+
coverage/re@KEY_RE.28:opt [0-9]+
coverage/re@KEY_RE.29:drop [A-Za-z_][A-Za-z0-9_]*
coverage/re@KEY_RE.30:drop [A-Za-z_]
coverage/re@KEY_RE.30:widen [A-Za-z_]
coverage/re@KEY_RE.31:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.31:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.31:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.31:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.32:drop \.
coverage/re@KEY_RE.33:drop [1-9]
coverage/re@KEY_RE.33:widen [1-9]
coverage/re@KEY_RE.34:drop [0-9]*
coverage/re@KEY_RE.34:widen [0-9]*
coverage/re@KEY_RE.34:plus [0-9]*
coverage/re@KEY_RE.34:opt [0-9]*
coverage/re@KEY_RE.35:drop :
coverage/re@KEY_RE.36:drop [a-z]
coverage/re@KEY_RE.36:widen [a-z]
coverage/re@KEY_RE.37:drop [a-z-]*
coverage/re@KEY_RE.37:widen [a-z-]*
coverage/re@KEY_RE.37:plus [a-z-]*
coverage/re@KEY_RE.37:opt [a-z-]*
NOT LISTED other-call 8
NOT LISTED subscript 4
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 78
CHECK 78 of 78 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py scripts/conjuncts.py _last_run_rows --check work/133/05-build-report.md
_last_run_rows/and@+3.1:swap state == "out" and re.match(opener, line)
_last_run_rows/opnd@+3.1:drop state == "out"
_last_run_rows/cmp@+3.1:ne state == "out"
_last_run_rows/opnd@+3.2:drop re.match(opener, line)
_last_run_rows/call@+3.1:to-fullmatch re.match(opener, line)
_last_run_rows/call@+3.1:to-search re.match(opener, line)
_last_run_rows/not@+4.1:drop not starts
_last_run_rows/and@+7.1:swap i > starts[-1] and inside
_last_run_rows/opnd@+7.1:drop i > starts[-1]
_last_run_rows/cmp@+7.1:ge i > starts[-1]
_last_run_rows/cmp@+7.1:le i > starts[-1]
_last_run_rows/opnd@+7.2:drop inside
_last_run_rows/np@+3.1:hand re.match argument is not a str literal
NOT LISTED other-call 6
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 13
CHECK 13 of 13 listed covered, 0 missing, 0 unknown
exit 0
```

Compound checks on my own 06 (item 125), run from /home/claude/cover-calls (where this 06 is) with the conjuncts.py of `<scratch>/head` (sha256 eb824d58617c, the build's), after this section was written; re-run after the paste gave the same output; whole output:
```
$ python3 scripts/conjuncts.py scripts/conjuncts.py coverage --check work/133/06-verification.md
coverage/cmp@+5.1:eq state != "out"
coverage/call@+7.1:to-match EQUIV_RE.fullmatch(line)
coverage/call@+7.1:to-search EQUIV_RE.fullmatch(line)
coverage/test@+8.1:negate m
coverage/call@+8.1:drop re.split(r"(?<!\\)\|", line)[1].strip()
coverage/call@+8.2:lstrip line.startswith("|")
coverage/call@+9.1:to-match KEY_RE.fullmatch(key)
coverage/call@+9.1:to-search KEY_RE.fullmatch(key)
coverage/or@+10.1:swap not k or k[1] != func_name
coverage/opnd@+10.1:drop not k
coverage/not@+10.1:drop not k
coverage/opnd@+10.2:drop k[1] != func_name
coverage/cmp@+10.1:eq k[1] != func_name
coverage/cmp@+10.1:lt k[1] != func_name
coverage/cmp@+10.1:gt k[1] != func_name
coverage/cmp@+12.1:not-in key in listed
coverage/cmp@+14.1:in key not in unknown
coverage/cmp@+16.1:in k not in covered
coverage/np@EQUIV_RE.1:hand re.compile argument is not a str literal
coverage/re@+8.1:drop (?<!\\)
coverage/re@+8.2:drop \\
coverage/re@+8.3:drop \|
coverage/re@KEY_RE.1:drop ([A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.2:drop [A-Za-z_]
coverage/re@KEY_RE.2:widen [A-Za-z_]
coverage/re@KEY_RE.3:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.3:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.3:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.3:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.4:drop /
coverage/re@KEY_RE.5:drop (opnd|and|or|not|cmp|call|re|np|test)
coverage/re@KEY_RE.6:drop opnd
coverage/re@KEY_RE.7:drop opnd
coverage/re@KEY_RE.8:drop and
coverage/re@KEY_RE.9:drop and
coverage/re@KEY_RE.10:drop or
coverage/re@KEY_RE.11:drop or
coverage/re@KEY_RE.12:drop not
coverage/re@KEY_RE.13:drop not
coverage/re@KEY_RE.14:drop cmp
coverage/re@KEY_RE.15:drop cmp
coverage/re@KEY_RE.16:drop call
coverage/re@KEY_RE.17:drop call
coverage/re@KEY_RE.18:drop re
coverage/re@KEY_RE.19:drop re
coverage/re@KEY_RE.20:drop np
coverage/re@KEY_RE.21:drop np
coverage/re@KEY_RE.22:drop test
coverage/re@KEY_RE.23:drop test
coverage/re@KEY_RE.24:drop @
coverage/re@KEY_RE.25:drop (\+[0-9]+|[A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.26:drop \+[0-9]+
coverage/re@KEY_RE.27:drop \+
coverage/re@KEY_RE.28:drop [0-9]+
coverage/re@KEY_RE.28:widen [0-9]+
coverage/re@KEY_RE.28:star [0-9]+
coverage/re@KEY_RE.28:opt [0-9]+
coverage/re@KEY_RE.29:drop [A-Za-z_][A-Za-z0-9_]*
coverage/re@KEY_RE.30:drop [A-Za-z_]
coverage/re@KEY_RE.30:widen [A-Za-z_]
coverage/re@KEY_RE.31:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.31:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.31:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.31:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.32:drop \.
coverage/re@KEY_RE.33:drop [1-9]
coverage/re@KEY_RE.33:widen [1-9]
coverage/re@KEY_RE.34:drop [0-9]*
coverage/re@KEY_RE.34:widen [0-9]*
coverage/re@KEY_RE.34:plus [0-9]*
coverage/re@KEY_RE.34:opt [0-9]*
coverage/re@KEY_RE.35:drop :
coverage/re@KEY_RE.36:drop [a-z]
coverage/re@KEY_RE.36:widen [a-z]
coverage/re@KEY_RE.37:drop [a-z-]*
coverage/re@KEY_RE.37:widen [a-z-]*
coverage/re@KEY_RE.37:plus [a-z-]*
coverage/re@KEY_RE.37:opt [a-z-]*
NOT LISTED other-call 8
NOT LISTED subscript 4
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 78
CHECK 78 of 78 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py scripts/conjuncts.py _last_run_rows --check work/133/06-verification.md
_last_run_rows/and@+3.1:swap state == "out" and re.match(opener, line)
_last_run_rows/opnd@+3.1:drop state == "out"
_last_run_rows/cmp@+3.1:ne state == "out"
_last_run_rows/opnd@+3.2:drop re.match(opener, line)
_last_run_rows/call@+3.1:to-fullmatch re.match(opener, line)
_last_run_rows/call@+3.1:to-search re.match(opener, line)
_last_run_rows/not@+4.1:drop not starts
_last_run_rows/and@+7.1:swap i > starts[-1] and inside
_last_run_rows/opnd@+7.1:drop i > starts[-1]
_last_run_rows/cmp@+7.1:ge i > starts[-1]
_last_run_rows/cmp@+7.1:le i > starts[-1]
_last_run_rows/opnd@+7.2:drop inside
_last_run_rows/np@+3.1:hand re.match argument is not a str literal
NOT LISTED other-call 6
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 13
CHECK 13 of 13 listed covered, 0 missing, 0 unknown
exit 0
```

My own mutant run (item 124): `scripts/mutants.py` from `<scratch>/head` at `--ref 2607768` (holds the build 7d3fdac and the whole 05; `git diff --stat 7d3fdac 2607768 -- scripts tests` is empty), selection tests/test_conjuncts.py, start 01:45:51 UTC, end 01:48:52 UTC. Rows: `<scratch>/rows.json`, 114 rows written by my `gen_rows.py` (each anchor checked to occur once; each mutated file compiled, and each KEY_RE pattern re.compiled, before the run): one row per key the lister prints for both 04 targets (78 + 13), the NOT LISTED hand rows (ho1, mh4, hs1-hs4, ls-int), the 6 request targets and the 10 b1 hand rows of 04. Forms are mine; where they differ from 05: `i3x1` reads the If/While node's line only for If/While (`_in(node if isinstance(node, (ast.If, ast.While)) else t, window)`); `l13` cuts the trailing `\b` from each RUN_HEADING value (05 used `"".join`); `b1-equivalent-file-wide` keeps last-section rows plus any equivalent line of the md; `b1-ignore-fence-state` marks every row of the read section `out`; `b1-close-even-without-opener` cuts a headless md at its first `#`/`##` line. Command:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-_bd2wdyz python3 scripts/mutants.py --ref 260776880d96557fd167000cba079fcb61a5dc58 --rows <scratch>/rows.json --paths tests/test_conjuncts.py --scratch <scratch>/runs
```

Result: 108 KILLED, 6 SURVIVED (c02, c07, r02, r03, l10, l13), 0 ERROR, exit 0. All 6 request targets are KILLED by the named tests (i3x1 by `test_a1_window_on_multiline_test_node`, 4 ids; i3x7, i3x8, i3x9 and a1r3-i3x7-namedexpr by `test_a2_bare_namedexpr_constant_binop_tests`; a1-pipe-space by `test_k24_no_space_row_covers`). All 10 b1 hand rows are KILLED. The first five survivors are the five 05 reports (05 row c19 = my c07); I re-checked each reason against the code and give my own below. `l13` is a survivor 05 did not have, because its form differs: it is not equivalent (see Follow-ups 2).
05's own run is quoted here in prose, not as evidence of mine: its BASE line reads `BASE exit 0 | 88 ids | 7d3fdac75853 | 88 passed, 0 skipped` and its ROWS line `ROWS 114`. Mine is at a different sha (2607768) with the same 88 ids.

Mutant base: 88 ids at 260776880d96
Mutant rows: 114

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| coverage/cmp@+5.1:eq | c01 | `state != "out"` -> `==` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/call@+7.1:to-match | c02 | EQUIV_RE `.fullmatch` -> `.match` | SURVIVED | none |
| coverage/call@+7.1:to-search | c03 | EQUIV_RE `.fullmatch` -> `.search` | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r] |
| coverage/test@+8.1:negate | c04 | IfExp test `m` -> `not m` | KILLED | 46 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/call@+8.1:drop | c05 | first cell `.strip()` dropped | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/call@+8.2:lstrip | c06 | `line.startswith` -> `line.lstrip().startswith` | KILLED | test_k13_indented_row_does_not_cover |
| coverage/re@+8.1:drop | c07 | split lookbehind `(?<!\\)` dropped | SURVIVED | none |
| coverage/re@+8.2:drop | c08 | lookbehind body `\\` dropped | KILLED | 45 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@+8.3:drop | c09 | split `\\|` dropped | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/call@+9.1:to-match | c10 | KEY_RE `.fullmatch` -> `.match` | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/call@+9.1:to-search | c11 | KEY_RE `.fullmatch` -> `.search` | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/or@+10.1:swap | c12 | `or` -> `and` | KILLED | 46 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/opnd@+10.1:drop | c13 | operand `not k` dropped | KILLED | 46 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/not@+10.1:drop | c14 | `not k` -> `k` | KILLED | 46 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/opnd@+10.2:drop | c15 | operand `k[1] != func_name` dropped | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a], test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:eq | c16 | `!=` -> `==` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/cmp@+10.1:lt | c17 | `!=` -> `<` | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:gt | c18 | `!=` -> `>` | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+12.1:not-in | c19 | `in listed` -> `not in` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/cmp@+14.1:in | c20 | `not in unknown` -> `in` | KILLED | 4 ids, first test_k19_one_letter_op_is_a_key_shape, test_k23_duplicate_unknown_is_reported_once[one-md] |
| coverage/cmp@+16.1:in | c21 | `not in covered` -> `in` | KILLED | 46 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/np@EQUIV_RE.1:hand | c22 | EQUIV_RE reason `(.*\S.*)` -> `(.*)` | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ] |
| coverage/re@KEY_RE.1:drop | r01 | KEY_RE atom 1 drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.2:drop | r02 | KEY_RE atom 2 drop | SURVIVED | none |
| coverage/re@KEY_RE.2:widen | r03 | KEY_RE atom 2 widen | SURVIVED | none |
| coverage/re@KEY_RE.3:drop | r04 | KEY_RE atom 3 drop | KILLED | 42 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.3:widen | r05 | KEY_RE atom 3 widen | KILLED | test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.3:plus | r06 | KEY_RE atom 3 plus | KILLED | test_k15_one_letter_function, test_k18_three_digit_ord |
| coverage/re@KEY_RE.3:opt | r07 | KEY_RE atom 3 opt | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.4:drop | r08 | KEY_RE atom 4 drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.5:drop | r09 | KEY_RE atom 5 drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.6:drop | r10 | KEY_RE atom 6 drop | KILLED | 42 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.7:drop | r11 | KEY_RE atom 7 drop | KILLED | 42 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.8:drop | r12 | KEY_RE atom 8 drop | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.9:drop | r13 | KEY_RE atom 9 drop | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.10:drop | r14 | KEY_RE atom 10 drop | KILLED | 42 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.11:drop | r15 | KEY_RE atom 11 drop | KILLED | 42 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.12:drop | r16 | KEY_RE atom 12 drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.13:drop | r17 | KEY_RE atom 13 drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.14:drop | r18 | KEY_RE atom 14 drop | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.15:drop | r19 | KEY_RE atom 15 drop | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.16:drop | r20 | KEY_RE atom 16 drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.17:drop | r21 | KEY_RE atom 17 drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.18:drop | r22 | KEY_RE atom 18 drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.19:drop | r23 | KEY_RE atom 19 drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.20:drop | r24 | KEY_RE atom 20 drop | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.21:drop | r25 | KEY_RE atom 21 drop | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.22:drop | r26 | KEY_RE atom 22 drop | KILLED | test_k21_test_keys_are_key_shapes |
| coverage/re@KEY_RE.23:drop | r27 | KEY_RE atom 23 drop | KILLED | test_k21_test_keys_are_key_shapes |
| coverage/re@KEY_RE.24:drop | r28 | KEY_RE atom 24 drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.25:drop | r29 | KEY_RE atom 25 drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.26:drop | r30 | KEY_RE atom 26 drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.27:drop | r31 | KEY_RE atom 27 drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.28:drop | r32 | KEY_RE atom 28 drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.28:widen | r33 | KEY_RE atom 28 widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le], test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.28:star | r34 | KEY_RE atom 28 star | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le] |
| coverage/re@KEY_RE.28:opt | r35 | KEY_RE atom 28 opt | KILLED | 6 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.29:drop | r36 | KEY_RE atom 29 drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.30:drop | r37 | KEY_RE atom 30 drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le] |
| coverage/re@KEY_RE.30:widen | r38 | KEY_RE atom 30 widen | KILLED | 4 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le] |
| coverage/re@KEY_RE.31:drop | r39 | KEY_RE atom 31 drop | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.31:widen | r40 | KEY_RE atom 31 widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop] |
| coverage/re@KEY_RE.31:plus | r41 | KEY_RE atom 31 plus | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.31:opt | r42 | KEY_RE atom 31 opt | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.32:drop | r43 | KEY_RE atom 32 drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.33:drop | r44 | KEY_RE atom 33 drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le] |
| coverage/re@KEY_RE.33:widen | r45 | KEY_RE atom 33 widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le] |
| coverage/re@KEY_RE.34:drop | r46 | KEY_RE atom 34 drop | KILLED | test_k16_long_name_two_digit_loc_and_ord, test_k18_three_digit_ord |
| coverage/re@KEY_RE.34:widen | r47 | KEY_RE atom 34 widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le], test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.34:plus | r48 | KEY_RE atom 34 plus | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.34:opt | r49 | KEY_RE atom 34 opt | KILLED | test_k18_three_digit_ord |
| coverage/re@KEY_RE.35:drop | r50 | KEY_RE atom 35 drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.36:drop | r51 | KEY_RE atom 36 drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:] |
| coverage/re@KEY_RE.36:widen | r52 | KEY_RE atom 36 widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le] |
| coverage/re@KEY_RE.37:drop | r53 | KEY_RE atom 37 drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.37:widen | r54 | KEY_RE atom 37 widen | KILLED | 5 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)] |
| coverage/re@KEY_RE.37:plus | r55 | KEY_RE atom 37 plus | KILLED | test_k19_one_letter_op_is_a_key_shape |
| coverage/re@KEY_RE.37:opt | r56 | KEY_RE atom 37 opt | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| ho1 | ho1 | other-call `covered.add(key)` -> `pass` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| mh4 | mh4 | other-call `unknown.append(key)` -> `pass` | KILLED | 4 ids, first test_k19_one_letter_op_is_a_key_shape, test_k23_duplicate_unknown_is_reported_once[one-md] |
| hs1 | hs1 | subscript `_md_lines(text)[0]` -> `[1]` | KILLED | 46 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| hs2 | hs2 | subscript `m[1]` -> `m[0]` | KILLED | test_b1_round_scope[iii-b], test_k20_equivalent_reason_naming_another_key_covers, test_k4_equivalent_line_covers |
| hs3 | hs3 | subscript first cell `[1]` -> `[2]` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| hs4 | hs4 | subscript `k[1]` -> `k[2]` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/and@+3.1:swap | l01 | `and` -> `or` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/opnd@+3.1:drop | l02 | operand `state == "out"` dropped | KILLED | test_b1_round_scope[v-fence] |
| _last_run_rows/cmp@+3.1:ne | l03 | `==` -> `!=` | KILLED | 6 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/opnd@+3.2:drop | l04 | operand `re.match(opener, line)` dropped | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/call@+3.1:to-fullmatch | l05 | `re.match` -> `re.fullmatch` | KILLED | 5 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/call@+3.1:to-search | l06 | `re.match` -> `re.search` | KILLED | test_b1_round_scope[v-indent] |
| _last_run_rows/not@+4.1:drop | l07 | `not starts` -> `starts` | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/and@+7.1:swap | l08 | `and` -> `or` | KILLED | 5 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/opnd@+7.1:drop | l09 | operand `i > starts[-1]` dropped | KILLED | 4 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/cmp@+7.1:ge | l10 | `>` -> `>=` | SURVIVED | none |
| _last_run_rows/cmp@+7.1:le | l11 | `>` -> `<` | KILLED | 10 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/opnd@+7.2:drop | l12 | operand `inside` dropped | KILLED | test_b1_round_scope[iv] |
| _last_run_rows/np@+3.1:hand | l13 | opener: `\b` cut from each RUN_HEADING value | SURVIVED | none |
| ls-int | ls-int | int-constant `starts[-1]` -> `starts[-2]` | KILLED | 8 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| i3x1 | i3x1 | test window on the If/While statement line, not the test node | KILLED | 4 ids, first test_a1_window_on_multiline_test_node[2-2], test_a1_window_on_multiline_test_node[3-3] |
| i3x7 | i3x7 | NamedExpr counted as keyed | KILLED | test_a2_bare_namedexpr_constant_binop_tests |
| i3x8 | i3x8 | Constant counted as keyed | KILLED | test_a2_bare_namedexpr_constant_binop_tests |
| i3x9 | i3x9 | BinOp counted as keyed | KILLED | test_a2_bare_namedexpr_constant_binop_tests |
| a1r3-i3x7-namedexpr | a1r3-i3x7-namedexpr | `isinstance(t, ast.NamedExpr) or` prepended in `_keyed` | KILLED | test_a2_bare_namedexpr_constant_binop_tests |
| a1-pipe-space | a1-pipe-space | `line.startswith("\|")` -> `line.startswith("\| ")` | KILLED | test_k24_no_space_row_covers |
| b1-read-all-sections | b1-read-all-sections | `_last_run_rows(...)` call removed (whole md, pre-133 pooling) | KILLED | 5 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| b1-first-not-last | b1-first-not-last | `starts[-1]` -> `starts[0]` | KILLED | 4 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| b1-only-05-opener | b1-only-05-opener | opener from the 05 heading only | KILLED | test_b1_round_scope[i-06] |
| b1-only-06-opener | b1-only-06-opener | opener from the 06 heading only | KILLED | 4 ids, first test_b1_round_scope[i], test_b1_round_scope[iii] |
| b1-equivalent-file-wide | b1-equivalent-file-wide | `equivalent:` lines read from the whole md, rows from the last section | KILLED | test_b1_round_scope[iii] |
| b1-no-close-at-h2 | b1-no-close-at-h2 | `_section_flags` replaced by all-True | KILLED | test_b1_round_scope[iv] |
| b1-ignore-fence-state | b1-ignore-fence-state | every row of the section given state `out` | KILLED | test_k3_row_inside_a_fence |
| b1-fallback-whole-when-last-empty | b1-fallback-whole-when-last-empty | last section with no row or equivalent line -> whole md | KILLED | test_b1_round_scope[viii] |
| b1-headless-reads-nothing | b1-headless-reads-nothing | no opener -> no rows | KILLED | 35 ids, first test_b1_round_scope[vi], test_k10_two_mds_are_pooled |
| b1-close-even-without-opener | b1-close-even-without-opener | no opener -> rows only up to the first `#`/`##` out line | KILLED | test_b1_round_scope[vi] |

equivalent: coverage/call@+7.1:to-match EQUIV_RE ends in `(.*\S.*)` and an md line from splitlines holds no line break, so a `.match` that succeeds runs its last greedy `.*` to the end of the line: `.match` and `.fullmatch` accept the same lines with the same group 1.
equivalent: coverage/re@+8.1:drop only the first cell is used; with the lookbehind a first cell holding `\|` keeps it, without it the cell ends in `\`; neither text can fullmatch KEY_RE (no `|` or backslash in any part of it), so such a row is ignored either way, and a cell with no `\|` splits the same.
equivalent: coverage/re@KEY_RE.2:drop a key counts only when group 1 equals func_name, an identifier found by find_function; such a group 1 also matches `[A-Za-z_][A-Za-z0-9_]*`, the rest of the pattern is unchanged, and a non-identifier group 1 is skipped by the `!=` test either way.
equivalent: coverage/re@KEY_RE.2:widen same reason: `.` admits only extra first characters (a digit, `/`, others), and any group 1 holding one is not func_name, so the key is skipped either way; `[A-Za-z0-9_]` holds no `/`, so the split point does not move.
equivalent: _last_run_rows/cmp@+7.1:ge the only extra index `>=` admits is `starts[-1]` itself, the last opener row, and `_section_flags` (check_pipeline L1768-L1770) appends False for an opener row, so the `and inside` drops it either way.

Runner output, whole:
```
REF 260776880d96557fd167000cba079fcb61a5dc58 = 260776880d96557fd167000cba079fcb61a5dc58
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 260776880d96:pyproject.toml
FILE scripts/conjuncts.py sha256 eb824d58617c73babd712e5f65407db5a3488ecd89456ee1a20339a2ba837a46 == 260776880d96:scripts/conjuncts.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 260776880d96:tests/conftest.py
FILE tests/test_conjuncts.py sha256 7d14a4751e9573288a7e427319723e3b650c64df3cd4ab70858948048a91cfa6 == 260776880d96:tests/test_conjuncts.py
CLEAN 0 lines
SELECT tests/test_conjuncts.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-base-_ngyvh9n
BASE exit 0 | 88 ids | 260776880d96 | 88 passed, 0 skipped
c01 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-0-hfnxs7kv
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c02 SURVIVED | 0 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-1-6x_2luhm
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c03 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-2-qqy9kihd
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c04 KILLED | 46 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-3-bcwa5z63
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c05 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-4-40sw54x2
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c06 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-5-p0e4uvzw
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c07 SURVIVED | 0 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-6-tnoq3bj_
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c08 KILLED | 45 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-7-vuza52y_
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c09 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-8-fw180efe
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c10 KILLED | 3 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-9-d70ps2jw
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c11 KILLED | 3 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-10-86xgd5mw
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c12 KILLED | 46 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-11-9ybj2ujo
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c13 KILLED | 46 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-12-djps22hx
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c14 KILLED | 46 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-13-iqyr7_53
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c15 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-14-si9kariz
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c16 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-15-b74yib6p
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c17 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-16-e675cuo6
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c18 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-17-kh7126j_
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c19 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-18-l8wa4dsi
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c20 KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-19-c13mtp98
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c21 KILLED | 46 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-20-62a9z_i0
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c22 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-21-hmfpn_4y
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r01 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-22-pshi3_5y
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r02 SURVIVED | 0 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-23-9amluade
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r03 SURVIVED | 0 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-24-zc2qk61x
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r04 KILLED | 42 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-25-jpnkui2g
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r05 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-26-on622t1r
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r06 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-27-kd857p9t
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r07 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-28-ott8cz49
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r08 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-29-k3kbmgqj
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r09 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-30-xlp6fn67
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r10 KILLED | 42 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-31-9xfmeg8y
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r11 KILLED | 42 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-32-2qtpkfx6
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r12 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-33-h_7xesp7
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r13 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-34-k928jzyu
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r14 KILLED | 42 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-35-9lnhix52
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r15 KILLED | 42 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-36-kxagos6v
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r16 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-37-gy390rcr
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r17 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-38-n7z2ql5u
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r18 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-39-njz5h_f6
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r19 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-40-usqp77m4
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r20 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-41-y22478ul
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r21 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-42-4rye4j6r
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r22 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-43-4n1m1fml
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r23 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-44-pwn_7h22
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r24 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-45-h6tnyg9r
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r25 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-46-7055wvfi
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r26 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-47-vm49fn0a
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r27 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-48-6bwabb0w
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r28 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-49-cq_2184_
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r29 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-50-597wivy6
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r30 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-51-rhrrdi2w
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r31 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-52-uc5mn0xm
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r32 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-53-1pv96x2o
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r33 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-54-216smm5s
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r34 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-55-vw0ejvgr
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r35 KILLED | 6 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-56-4crc0434
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r36 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-57-_llgioh4
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r37 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-58-l89h9ij9
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r38 KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-59-gm4xz39p
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r39 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-60-5o3k8ekq
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r40 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-61-sst97ff6
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r41 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-62-jwqc3e3f
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r42 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-63-bm5pc09g
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r43 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-64-yww670sx
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r44 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-65-jsydqt9_
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r45 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-66-t1jf1mva
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r46 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-67-ftcnps4h
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r47 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-68-w44he5fe
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r48 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-69-3rik59l4
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r49 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-70-tr68grsq
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r50 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-71-s74wl193
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r51 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-72-v69v5uc0
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r52 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-73-uce9fk2_
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r53 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-74-mdm0ehcf
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r54 KILLED | 5 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-75-basdd3el
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r55 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-76-0gjw8hqs
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r56 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-77-o1rw14w0
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
ho1 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-78-2lk9xsg4
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
mh4 KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-79-gclcmk6q
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
hs1 KILLED | 46 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-80-l8nzqlan
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
hs2 KILLED | 3 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-81-5ogxy8g7
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 eb824d58617c
hs3 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-82-x7ax7ely
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
hs4 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-83-osccy9mc
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l01 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-84-p8y9pm_1
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l02 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-85-ii8re658
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l03 KILLED | 6 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-86-z4ms9t2q
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l04 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-87-hdmlq3lo
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l05 KILLED | 5 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-88-qfp1xdrj
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l06 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-89-jgge4syh
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l07 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-90-ko5onzu3
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l08 KILLED | 5 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-91-tpaxrtt7
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l09 KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-92-bu1ijydz
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l10 SURVIVED | 0 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-93-2wv2lhnl
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l11 KILLED | 10 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-94-b282h4nr
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l12 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-95-wmfr5_5j
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l13 SURVIVED | 0 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-96-asb2sewf
RESTORED scripts/conjuncts.py sha256 eb824d58617c
ls-int KILLED | 8 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-97-0bdmd19z
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
i3x1 KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-98-vw6weeio
    FAILED tests.test_conjuncts::test_a1_window_on_multiline_test_node[2-2]
    FAILED tests.test_conjuncts::test_a1_window_on_multiline_test_node[3-3]
    FAILED tests.test_conjuncts::test_a1_window_on_multiline_test_node[6-6]
    FAILED tests.test_conjuncts::test_a1_window_on_multiline_test_node[7-7]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
i3x7 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-99-5xihcw74
    FAILED tests.test_conjuncts::test_a2_bare_namedexpr_constant_binop_tests
RESTORED scripts/conjuncts.py sha256 eb824d58617c
i3x8 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-100-6wwkmuvp
    FAILED tests.test_conjuncts::test_a2_bare_namedexpr_constant_binop_tests
RESTORED scripts/conjuncts.py sha256 eb824d58617c
i3x9 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-101-aq555gpt
    FAILED tests.test_conjuncts::test_a2_bare_namedexpr_constant_binop_tests
RESTORED scripts/conjuncts.py sha256 eb824d58617c
a1r3-i3x7-namedexpr KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-102-pw3e531l
    FAILED tests.test_conjuncts::test_a2_bare_namedexpr_constant_binop_tests
RESTORED scripts/conjuncts.py sha256 eb824d58617c
a1-pipe-space KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-103-g6ke08np
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-read-all-sections KILLED | 5 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-104-4sief30a
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-first-not-last KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-105-as875gmo
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-only-05-opener KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-106-luhulwwy
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-only-06-opener KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-107-aez9wzj2
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-equivalent-file-wide KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-108-124yemn3
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-no-close-at-h2 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-109-5u91wemj
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-ignore-fence-state KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-110-13cg461b
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-fallback-whole-when-last-empty KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-111-u45pvftg
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-headless-reads-nothing KILLED | 35 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-112-f3m7purk
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-close-even-without-opener KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-133-r1-_ybr__c1/runs/tmplz36xo7w/pyc-113-uy_4kjr8
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
ROWS 114
exit 0
01:48:52
```
Every row line shows `ENV True <its own pyc- dir>` (RI-015); four FILE lines hash equal to 260776880d96 and `CLEAN 0 lines` (RI-016); no `IDS CHANGED`, `STALE`, `ERROR` or `ANCHOR MISSING` line; every row restored to sha256 eb824d58617c.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 686a1f6 2607768 -- ccbot config data scripts tests` lists only scripts/conjuncts.py and tests/test_conjuncts.py; no TRIGGER path or TRIGGER_DIRS file, so no head run is needed)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-016, RI-017 (open or ESCALATED), plus RI-002, RI-008, RI-010, RI-012, RI-015 (guarded ones this item touches).
- RI-001 (ESCALATED): every window/filter count was measured, not assumed: a1 windows 1/1/0/0 (test output), a2 CONJUNCTS 3, 125/05 and 125/06 78 of 78, and my edge probe (empty last section, rows only before the first opener, opener on the last line: all MISSING). Held.
- RI-014 (OPEN): no git call added to conjuncts.py. The repo-pipeline test in my suite ran to its assertion instead of skipping, so its `git rev-parse --is-shallow-repository` printed false (not a shallow clone). Not touched.
- RI-016 (OPEN): my run used scripts/mutants.py at 2607768: FILE sha256 lines equal to the commit, CLEAN 0 lines, BASE exit 0 with 88 ids, no IDS CHANGED, kills only by ids passing in BASE. Held.
- RI-017 (OPEN): this 06 holds no HTML comment opener anywhere (`grep -c` on my draft parts printed 0 each), so check_pipeline reads its markers (the 138 follow-up shape); the build reads md only through `_md_lines` (closed comments dropped; an unclosed one fails closed, edge probe). Held.
- RI-002: no silent fallback: the empty-last-section fallback row is KILLED by (viii); the no-opener rule is a stated rule, pinned by (vi). Held.
- RI-008: python3.11 py_compile exit 0; the 3.10/3.11 compile test passed; python3.10 not on PATH, stated.
- RI-010: the agent-facing placement clause is in the docstring; the template text is a follow-up (below), not silent.
- RI-012: heading matched with `re.match` on "out" lines; negative tests (v-indent), (v-fence) bind (l06, l02 KILLED).
- RI-015: env line pasted above; every row prints `ENV True <pyc dir>`; I2's one unguarded py_compile (05 Deviation 4) is a near miss for A1 to count or not; nothing from it is left in the tree (listing above).

## Pipeline line (step 2)
check_pipeline line: `133: awaiting A1 (FULL)`

## Sent back / sent to Audit
Verdict PASS, round 1. Sent to Audit: work/133/07-audit-task.md.

Follow-ups (none blocks this item):
1. C3 (04, 05 Deviation 6): no request is open yet for the template clause "each round's run section repeats the full mutant table and any `equivalent:` lines; --check reads only the latest run section (item 133)" beside `Mutant rows:` in templates/build-report.md and templates/verification.md. RULE_PATHS, so the orchestrator opens it and the person approves it. Until then a misplaced row fails closed (`MISSING`, exit 1).
2. My `l13` (the `\b` cut from each RUN_HEADING value inside `_last_run_rows`) SURVIVED. Not equivalent: under it a `## Test outputs ...` or `## Tests re-runs ...` heading would open a section, so rows after such a heading could count, where the build treats that heading as a close (edge probe `test-outputs-word`). No 133 test has such a heading. The build is right today and the word-boundary itself is check_pipeline's; a one-line pin (a `## Test outputs (old)` heading followed by a stale row gives MISSING) would kill it. Small; A1 decides whether it is a new item.
3. 05 Deviation 4 (RI-015 near miss) for A1's count.
