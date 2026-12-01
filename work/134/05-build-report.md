# 05 Build report - 134
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-6_n1xwl2

The first dir is this run's own (made by the mkdtemp command after the restart; everything pasted below comes from it): `pyc-eteyc5vj` (bytecode prefix for every run), `base-wt` (detached worktree at the parent 2607768 for the base runs), `rows.json` (04's json block, extracted with awk, `cmp` equal to the earlier run's copy), `runs` (the mutant runner's `--scratch`). The second dir belongs to the earlier I2 run of this same round, which was cut off by a container restart (Deviations). It was only read, never written. Nothing from it is used as evidence here.

## Changes made (file: what changed)
- `tests/test_agent_tools.py`: the block in 04 Files 1, inserted word for word directly after `test_no_unprobed_label` (after the line `assert "not checked" not in text, ...`) and before `SIX = `, with two blank lines between top-level items: helper `_doc_paragraph(doc, prefix)`, dict `OPEN_CLASS_PINS` (4 pins), `test_open_class_wording_pinned` (parametrized over the 4 pins), `test_doc_paragraph_pick_one`, dict `DOC_PICK_REFUSED` (none, two, inside), `test_doc_paragraph_pick_refuses`. The module docstring, CASES and the parser are unchanged.
- Fix in this run (Deviations): the earlier commit 4beb8fe also changed `SIX = "Read, ...` to `SIX ="Read, ...` (one space lost when the block was inserted). The plan says no other line changes, so this run put the space back. After the fix, `git diff 2607768 -- tests/test_agent_tools.py` has 0 `-` lines. Its `+` lines (with the `+` stripped) are byte-equal to 04's python block plus the two blank lines before `SIX` (`diff` exit 0).

File count (step 4), run in the main checkout before the fix commit (01:44:13 UTC, HEAD 4beb8fe00991):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M tests/test_agent_tools.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
1
```
This run made the one listed path (the `SIX` fix); no other path is listed. The log field uses this `1`. Re-run at 01:51:09 UTC after the fix commit 257c9a8 and with this section written, it printed no path, `git exit 0` and `0`, because the fix is committed and every other change is under work/. Across the item (`git diff --stat 2607768`) the only file changed outside work/ and logs/ is tests/test_agent_tools.py, which matches 04 (`1 files planned`).

## Connectivity check
- [x] every new function/rule is used: `_doc_paragraph` is called by `test_open_class_wording_pinned`, `test_doc_paragraph_pick_one` and `test_doc_paragraph_pick_refuses`. `OPEN_CLASS_PINS` and `DOC_PICK_REFUSED` feed the two parametrize decorators and are read in the test bodies. All 8 new ids are collected and pass (Test output, step 2).
- [x] every input has a source, every output has a consumer: the input is the module `__doc__` (and the synthetic strings in the test file). The output is a pass or fail of the suite, read by I2, I3, A1 and the mutant runner.
- [x] every branch ends in a defined result: `__doc__` missing (-OO) -> named AssertionError `module docstring missing (run without -OO)` (step 3, 4 failed). 0 or 2+ paragraphs starting with the prefix -> named AssertionError `<n> module docstring paragraphs start with ..., not 1 (item 134)`, pinned for 0 and 2 by `test_doc_paragraph_pick_refuses`. Phrase gone -> named AssertionError naming the prefix and the phrase. No branch passes silently.
- [x] no leftover TODOs or unused files: the item's added lines hold no `TODO`, and no scratch file is in the repo (the porcelain listing above shows only tests/test_agent_tools.py).

Missing-data policy (item 014): `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` printed `38`. None of those hits is new or changed: `git diff --stat 2607768 -- ccbot/ config/` printed nothing. I also ran the same pattern on the item's added lines of tests/test_agent_tools.py, adding `TODO`, `: float = `, ` > ` and ` < `. It matched one line, the `_doc_paragraph` docstring: `or 0` there is the tail of "for 0" in the prose "(pinned for 0 and 2)", not code. No dataclass field was added. The only new order test is `len(paras) == 1`, which compares two ints and is never NaN.

## Test output (pasted, not summarized)
Every command below set `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/pyc-eteyc5vj` on the command itself (the `$` lines below omit that prefix to stay readable). `-p no:cacheprovider` keeps `.pytest_cache` out. Base runs were made in the detached worktree `base-wt` at 2607768. Build runs were made in the main checkout at 257c9a8c8223 with a clean tree (`git status --porcelain -uall -- tests` printed nothing).

Env check (item 107), same variables as every run:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/pyc-eteyc5vj python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/pyc-eteyc5vj
```

Step 1, base (2607768, worktree), F0: `222 passed`, 0 failed.
```
$ python3 -m pytest tests/test_agent_tools.py -q -p no:cacheprovider   (tail -3)
........................................................................ [ 97%]
......                                                                   [100%]
222 passed in 0.13s
exit 0
```
Step 1, base full suite S0 (worktree at 2607768, whole output):
```
$ python3 -m pytest -q -p no:cacheprovider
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

tmp_path = PosixPath('/tmp/pytest-of-root/pytest-457/test_repo_pipeline_has_no_skip0')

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
1 failed, 1591 passed, 1 skipped in 238.19s (0:03:58)
exit 1
```

Step 2, build (257c9a8c8223): `230 passed` = F0 + 8, 0 failed. The collect-only listing shows exactly 04's 8 ids.
```
$ python3 -m pytest tests/test_agent_tools.py -q -p no:cacheprovider
230 passed in 0.12s
exit 0
$ python3 -m pytest tests/test_agent_tools.py -q -p no:cacheprovider --collect-only -k "open_class_wording or doc_paragraph_pick"
tests/test_agent_tools.py::test_open_class_wording_pinned[096-at-least-one]
tests/test_agent_tools.py::test_open_class_wording_pinned[096-not-all-named]
tests/test_agent_tools.py::test_open_class_wording_pinned[119-loads-rejected]
tests/test_agent_tools.py::test_open_class_wording_pinned[119-rejects-passes]
tests/test_agent_tools.py::test_doc_paragraph_pick_one
tests/test_agent_tools.py::test_doc_paragraph_pick_refuses[inside]
tests/test_agent_tools.py::test_doc_paragraph_pick_refuses[none]
tests/test_agent_tools.py::test_doc_paragraph_pick_refuses[two]

8/230 tests collected (222 deselected) in 0.03s
exit 0
```

Step 3, -OO: 4 failed, each with `module docstring missing (run without -OO)`, as 04 predicts. The `-k doc_paragraph_pick` run is info only (4 passed; no prediction made, see 04 Tests step 3).
```
$ python3 -OO -B -m pytest tests/test_agent_tools.py -q -p no:cacheprovider --tb=line -k open_class_wording
FFFF                                                                     [100%]
=================================== FAILURES ===================================
E   AssertionError: module docstring missing (run without -OO)
    assert None is not None
/home/claude/cover-calls/tests/test_agent_tools.py:903: AssertionError: module docstring missing (run without -OO)
E   AssertionError: module docstring missing (run without -OO)
    assert None is not None
/home/claude/cover-calls/tests/test_agent_tools.py:903: AssertionError: module docstring missing (run without -OO)
E   AssertionError: module docstring missing (run without -OO)
    assert None is not None
/home/claude/cover-calls/tests/test_agent_tools.py:903: AssertionError: module docstring missing (run without -OO)
E   AssertionError: module docstring missing (run without -OO)
    assert None is not None
/home/claude/cover-calls/tests/test_agent_tools.py:903: AssertionError: module docstring missing (run without -OO)
=============================== warnings summary ===============================
../../../usr/local/lib/python3.13/site-packages/_pytest/config/__init__.py:1346
  /usr/local/lib/python3.13/site-packages/_pytest/config/__init__.py:1346: PytestConfigWarning: assertions not in test modules or plugins will be ignored because assert statements are not executed by the underlying Python interpreter (are you using python -O?)
  
    self._warn_about_missing_assertion(mode)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_agent_tools.py::test_open_class_wording_pinned[096-at-least-one]
FAILED tests/test_agent_tools.py::test_open_class_wording_pinned[096-not-all-named]
FAILED tests/test_agent_tools.py::test_open_class_wording_pinned[119-loads-rejected]
FAILED tests/test_agent_tools.py::test_open_class_wording_pinned[119-rejects-passes]
4 failed, 226 deselected, 1 warning in 0.03s
exit 1
$ python3 -OO -B -m pytest tests/test_agent_tools.py -q -p no:cacheprovider --tb=line -k doc_paragraph_pick
....                                                                     [100%]
=============================== warnings summary ===============================
../../../usr/local/lib/python3.13/site-packages/_pytest/config/__init__.py:1346
  /usr/local/lib/python3.13/site-packages/_pytest/config/__init__.py:1346: PytestConfigWarning: assertions not in test modules or plugins will be ignored because assert statements are not executed by the underlying Python interpreter (are you using python -O?)
  
    self._warn_about_missing_assertion(mode)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
4 passed, 226 deselected, 1 warning in 0.04s
exit 0
```

Step 4, conjunct listing (no edit, at 257c9a8c8223). The printed keys are exactly 04's predicted keys. The NOT LISTED counts match 04's mapping: in `_doc_paragraph`, other-call 5 (`doc.split`, `len` in the assert and in the f-string, `" ".join`, `paras[0].split`) is covered by the hand rows C-split and C-flat, and `len` by C-ne/C-le/C-ge as 04 states. In the pin test, other-call 1 is the `_doc_paragraph` call, which 04 maps to "none". In `test_doc_paragraph_pick_one`, other-call 1 is the same call, killed through C-eq1/C-flat. subscript 1 (`paras[0]`) and the `OPEN_CLASS_PINS[pin]` subscript are 04's "none" cases. int-constant 2 (`1`, `0`) is covered by C-ne/C-le/C-ge, plus 04's "none" for `0`. binop and augassign are 0.
```
$ python3 scripts/conjuncts.py tests/test_agent_tools.py _doc_paragraph
_doc_paragraph/call@+2.1:lstrip p.startswith(prefix)
_doc_paragraph/cmp@+3.1:ne len(paras) == 1
_doc_paragraph/cmp@+3.1:le len(paras) == 1
_doc_paragraph/cmp@+3.1:ge len(paras) == 1
NOT LISTED other-call 5
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 4
exit 0
$ python3 scripts/conjuncts.py tests/test_agent_tools.py test_open_class_wording_pinned
test_open_class_wording_pinned/cmp@+2.1:is __doc__ is not None
test_open_class_wording_pinned/cmp@+4.1:not-in phrase in _doc_paragraph(__doc__, prefix)
NOT LISTED other-call 1
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 2
exit 0
$ python3 scripts/conjuncts.py tests/test_agent_tools.py test_doc_paragraph_pick_one
test_doc_paragraph_pick_one/cmp@+2.1:ne _doc_paragraph("Lead: x\n\nItem 9: a\nb\n\nItem 8: c", "Item 9:") == "Item 9: a b"
NOT LISTED other-call 1
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 1
exit 0
```

Step 5, mutants. These ran at 257c9a8 (the build plus this 05's build part, item 053/124) with `scripts/mutants.py` from that commit (`git diff --stat 257c9a8 -- scripts/mutants.py` printed nothing) and rows.json extracted from 04's json block (16 rows, each anchor counted once in the built file). The runner's own child runs print `ENV True <pyc dir>` per row. The env line above was printed with the same variables as the runner call. Whole output, with the runner's exit code appended:
```
$ python3 scripts/mutants.py --ref 257c9a8 --rows <scratch>/rows.json --paths tests/test_agent_tools.py --scratch <scratch>/runs
REF 257c9a8 = 257c9a8c822322b0a82ea79abb02cc1b445d3d14
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 257c9a8c8223:pyproject.toml
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 257c9a8c8223:tests/conftest.py
FILE tests/test_agent_tools.py sha256 025a4afe9e28d8d71bae84a75eb05c0dce4be13fb489f5aa199b73403be638c6 == 257c9a8c8223:tests/test_agent_tools.py
CLEAN 0 lines
SELECT tests/test_agent_tools.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-base-qyncecm1
BASE exit 0 | 230 ids | 257c9a8c8223 | 230 passed, 0 skipped
A1-r3-4 KILLED | 1 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-0-fghdzxbj
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
W1 KILLED | 1 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-1-uq44ndlx
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
W2 KILLED | 1 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-2-xepo1vko
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
S1 KILLED | 1 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-3-wi8yq1cz
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
H1 KILLED | 2 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-4-bq4sd_u6
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
H2 KILLED | 2 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-5-9r5lmubj
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
F1 SURVIVED | 0 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-6-n8z4e61p
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-is KILLED | 4 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-7-r2xpe7ep
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-lstrip KILLED | 7 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-8-tu_mh83d
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_one
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[inside]
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[none]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-ne KILLED | 8 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-9-m1c55ryt
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_one
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[inside]
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[none]
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[two]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-le KILLED | 2 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-10-rp1ep7yi
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[inside]
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[none]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-ge KILLED | 1 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-11-yf5kg08x
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[two]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-notin KILLED | 4 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-12-owvfe6qg
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-flat KILLED | 4 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-13-xj146sbh
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_one
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-split KILLED | 5 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-14-b2x0m3qf
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_one
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-eq1 KILLED | 1 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-pe11fcaa/runs/tmpectu79u9/pyc-15-vc6nig7c
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_one
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
ROWS 16
exit 0
```
Every row's failed set equals 04's expected set: F1 SURVIVED, and the other 15 rows are KILLED with exactly the predicted ids. Request "Done looks like" is met: W1, W2 and A1-r3-4 are KILLED. Rows with a conjuncts key use the key as the first cell. The other rows use the runner id.

Mutant base: 230 ids at 257c9a8c8223
Mutant rows: 16

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| A1-r3-4 | A1-r3-4 | docstring "and not all of them are named" -> "and all of them are named" | KILLED | test_open_class_wording_pinned[096-not-all-named] |
| W1 | W1 | docstring "at least one measured shape for" -> "all of them, for" | KILLED | test_open_class_wording_pinned[096-at-least-one] |
| W2 | W2 | docstring "That does not show ... loads is rejected." removed | KILLED | test_open_class_wording_pinned[119-loads-rejected] |
| S1 | S1 | docstring "That does not show ... rejects passes." removed | KILLED | test_open_class_wording_pinned[119-rejects-passes] |
| H1 | H1 | heading "Item 119:" -> "Item 119 -" | KILLED | test_open_class_wording_pinned[119-loads-rejected], [119-rejects-passes] |
| H2 | H2 | second "Item 096:" paragraph added | KILLED | test_open_class_wording_pinned[096-at-least-one], [096-not-all-named] |
| F1 | F1 | rewrap "not all of them\nare named" | SURVIVED | none (expected: a rewrap is not a change) |
| test_open_class_wording_pinned/cmp@+2.1:is | C-is | `__doc__ is not None` -> `is None` | KILLED | test_open_class_wording_pinned (4 ids) |
| _doc_paragraph/call@+2.1:lstrip | C-lstrip | `p.startswith(prefix)` -> `p.lstrip(prefix)` | KILLED | test_doc_paragraph_pick_one, test_doc_paragraph_pick_refuses[inside], [none], test_open_class_wording_pinned (4 ids) |
| _doc_paragraph/cmp@+3.1:ne | C-ne | `len(paras) == 1` -> `!=` | KILLED | test_doc_paragraph_pick_one, test_doc_paragraph_pick_refuses[inside], [none], [two], test_open_class_wording_pinned (4 ids) |
| _doc_paragraph/cmp@+3.1:le | C-le | `len(paras) == 1` -> `<=` | KILLED | test_doc_paragraph_pick_refuses[inside], [none] |
| _doc_paragraph/cmp@+3.1:ge | C-ge | `len(paras) == 1` -> `>=` | KILLED | test_doc_paragraph_pick_refuses[two] |
| test_open_class_wording_pinned/cmp@+4.1:not-in | C-notin | `phrase in` -> `phrase not in` | KILLED | test_open_class_wording_pinned (4 ids) |
| C-flat | C-flat | `" ".join(paras[0].split())` -> `paras[0]` | KILLED | test_doc_paragraph_pick_one, test_open_class_wording_pinned[096-at-least-one], [119-loads-rejected], [119-rejects-passes] |
| C-split | C-split | `doc.split("\n\n")` -> `doc.split("\n")` | KILLED | test_doc_paragraph_pick_one, test_open_class_wording_pinned (4 ids) |
| test_doc_paragraph_pick_one/cmp@+2.1:ne | C-eq1 | `== "Item 9: a b"` -> `!=` | KILLED | test_doc_paragraph_pick_one |

Step 4, `--check` (run after this table was written, at the final 05 text; each must exit 0):
```
$ python3 scripts/conjuncts.py tests/test_agent_tools.py _doc_paragraph --check work/134/05-build-report.md
_doc_paragraph/call@+2.1:lstrip p.startswith(prefix)
_doc_paragraph/cmp@+3.1:ne len(paras) == 1
_doc_paragraph/cmp@+3.1:le len(paras) == 1
_doc_paragraph/cmp@+3.1:ge len(paras) == 1
NOT LISTED other-call 5
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 4
CHECK 4 of 4 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py tests/test_agent_tools.py test_open_class_wording_pinned --check work/134/05-build-report.md
test_open_class_wording_pinned/cmp@+2.1:is __doc__ is not None
test_open_class_wording_pinned/cmp@+4.1:not-in phrase in _doc_paragraph(__doc__, prefix)
NOT LISTED other-call 1
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 2
CHECK 2 of 2 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py tests/test_agent_tools.py test_doc_paragraph_pick_one --check work/134/05-build-report.md
test_doc_paragraph_pick_one/cmp@+2.1:ne _doc_paragraph("Lead: x\n\nItem 9: a\nb\n\nItem 8: c", "Item 9:") == "Item 9: a b"
NOT LISTED other-call 1
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 1
CHECK 1 of 1 listed covered, 0 missing, 0 unknown
exit 0
```

Step 6, full suite at the build (257c9a8c8223, main checkout, started 01:45:12 UTC), whole output:
```
$ python3 -m pytest -q -p no:cacheprovider
........................................................................ [  4%]
........................................................................ [  8%]
........................................................................ [ 13%]
............................................................s........... [ 17%]
........................................................................ [ 22%]
........................................................................ [ 26%]
........................................................................ [ 31%]
......................................................................F. [ 35%]
........................................................................ [ 40%]
........................................................................ [ 44%]
........................................................................ [ 49%]
........................................................................ [ 53%]
........................................................................ [ 58%]
........................................................................ [ 62%]
........................................................................ [ 67%]
........................................................................ [ 71%]
........................................................................ [ 76%]
........................................................................ [ 80%]
........................................................................ [ 85%]
........................................................................ [ 89%]
........................................................................ [ 94%]
........................................................................ [ 98%]
.................                                                        [100%]
=================================== FAILURES ===================================
___________________ test_repo_pipeline_has_no_skipped_items ____________________

tmp_path = PosixPath('/tmp/pytest-of-root/pytest-458/test_repo_pipeline_has_no_skip0')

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
E             134: in progress (FULL: next 06)
E             135: complete (FULL)
E             136: in progress (FULL: next 05)
E             137: complete (FULL)
E             138: complete (FULL)
E             139: in progress (FULL: next 05)
E             STUCK: none
E             AWAITING A1: none
E             IN PR: none
E             OPEN BRANCHES (not merged into HEAD):
E               origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-11-29 (2 days)
E               origin/daily-fixes/2026-11-26: items none; merges cleanly; last commit 2026-11-29 (2 days)
E             RULES BRANCH: none
E             ID CLASH: none
E             I3 FAIL: 122
E             A1 FAIL: none
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: 134 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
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
1 failed, 1599 passed, 1 skipped in 243.49s (0:04:03)
exit 1
```
Build: `1 failed, 1599 passed, 1 skipped` against base `1 failed, 1591 passed, 1 skipped`, so 1599 = 1591 + 8 with the same skipped count and no new failure. In both runs the one failure is `test_repo_pipeline_has_no_skipped_items`, on the pre-existing lines `I3 FAIL: 122`, `LOOP LIMIT: 122`, `UNTRACKED CHANGE: ab4effa ...` and `RULE NOT SEEN: 083`. These are expected and not a defect of this build. Two other lines differ between the runs, and neither is a defect:
- base `IN PR: 134` plus an `origin/daily-fixes/2026-11-30: items 134` open-branch line. The base worktree sits at 2607768, behind origin, which already holds 4beb8fe (not pushed by this run).
- build `INCOMPLETE: 134 (no log line for I2; 05 has no 'Mutant rows:' line ...; ... 'Mutant base:' ...)`. That suite ran at 257c9a8, before this section and the I2 log line existed. This commit and the `--log` line close it.

py_compile (RI-008):
```
$ python3.11 -m py_compile tests/test_agent_tools.py
exit 0
```

Suite: 1 failed, 1599 passed, 1 skipped in 243.49s (0:04:03)

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 2607768 -- ccbot/ config/ data/` printed nothing; the item changes only tests/test_agent_tools.py)

## Limits (04 Expected result, restated)
- The test only checks that 4 phrases are present. If someone adds a sentence that closes the class again (for example "These are all of them."), the test still passes.
- Some text is not pinned: the 115 copy of "rejects passes." (L123), the 8 "This says nothing about what Claude Code does with such a file." lines, and the 126 round-2 W1-W3 widenings. Removing any of them still passes.
- An honest rewording of a pinned phrase fails the test. The pin then has to be updated in the same change, and the assert message says so.
- The helper's "exactly one paragraph" rule is pinned for 0 and 2 matches only. 3 or more is not tested.

## Deviations from plan
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
Both suite runs printed `RULES BRANCH: none`.

- Restart. An earlier I2 run of this round was cut off by a container restart. Before the restart it had committed the build and a 05 build part as 4beb8fe ("mutants pending"). This run (a new I2 run, same round 1) made a new scratch dir, read the old dir `i2-134-r1-6_n1xwl2` without writing to it, and re-ran every check from scratch: base, build, -OO, conjuncts, mutants and full suite. No result from the old dir is used here.
- Build fix. 4beb8fe had changed one line the plan did not name: `SIX = "Read, ...` became `SIX ="Read, ...`. This is not a plan problem: 04's block was inserted correctly, but the space before `"` on the following `SIX` line was lost. This run restored it, and the fix was committed together with this 05 as 257c9a8. The line's value and behaviour are unchanged (same string). No mutant anchor touches it. The diff against 2607768 is now 04's block plus two blank lines and nothing else (Changes made).
- origin/daily-fixes/2026-11-30 already points at 4beb8fe. This run did not push it, and this run pushes nothing.
- Bytecode guard: three helper commands ran without the two variables: the first mkdtemp, `scripts/mutants.py --help`, and the `commit_step.py` call that made 257c9a8. None of them was a mutant or probe run, and none ran with the pyc dir, so the pyc dir stays clean. `find . -name '*.pyc' -not -path './.git/*' -mmin -20` in the checkout printed nothing, so no `.pyc` in the tree was written during this run.
- No other deviation. Every predicted count, key and failed set matched.

## Recurring issues checked (item 013)
logs/recurring-issues.md read first. Open and ESCALATED entries checked against this output:
- RI-001 (ESCALATED): checked. Every selector has a measured non-zero count. Each of "Item 096:" and "Item 119:" starts exactly 1 paragraph (the pins pass, and H1 and H2 show that 0 and 2 fail). The synthetic fixtures have counts 1/0/2/0 (P1 and R-* pass in BASE, and C-le/C-ge/C-ne show the counts matter).
- RI-014 (OPEN): checked, not applicable (no git or clone-depth path touched).
- RI-016 (OPEN): checked. The runner ran on 257c9a8 with sha256 of each file equal to the commit (`FILE ... ==` lines), `CLEAN 0 lines`, `BASE exit 0`, the same 230 ids in every row and no `ANCHOR MISSING`, `STALE`, `IDS CHANGED` or `ERROR`.
- RI-017 (OPEN): checked. 05 has no `<!--` comment of its own, and logs/recurring-issues.md was not edited.
Guarded entries also kept: RI-002 (every missing-data branch fails with a named message; C-le pins the named message against IndexError), RI-006 (`Mutant rows:` and `Mutant base:` copied from the runner's ROWS and BASE lines; the file count comes from the git command), RI-008 (python3.11 py_compile exit 0), RI-012 (`startswith`, pinned by R-inside and C-lstrip), RI-015 (env line pasted; every run set both variables).
RI-001: held (counts measured and pinned)
RI-014: not applicable
RI-016: held (runner at the build sha, BASE exit 0, ids unchanged)
RI-017: held (no structure edit to shared logs)
