# 06 Verification - 134
Verdict: PASS (round 1; earlier rounds: none)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2

Everything below ran in this dir: `wt` (detached worktree at the head 15b9a50, which holds the build 4beb8fe + 257c9a8 and the full 05), `base-wt` (detached worktree at the parent 2607768), `pyc-zh6pv9nc` (bytecode prefix), `rows.json` (extracted with awk from 04's json block, 16 rows), `runs` (mutant runner scratch). No test ran in /home/claude/cover-calls; there I only wrote this file and 07, ran `check_pipeline.py` and committed. No `git stash` was used.

## I1 audit (plan vs research)
- 04 keeps 03's design: the 4 pins in `OPEN_CLASS_PINS`, the test id, docstring, the `__doc__ is not None` assert and both messages are 03's text word for word (compared by hand with 03 "Step 2 code"). 03's 7 mutant rows (A1-r3-4, W1, W2, S1, H1, H2, F1), their anchors and expected failed sets are copied unchanged in 04's rows.json and table.
- The one design change (C1, the pick moved into `_doc_paragraph` with synthetic fixtures; C2; C3 nine C-* rows) is sourced to repo files (scripts/conjuncts.py `ast.Eq: ("ne", "le", "ge")`, scripts/mutants.py one anchor per row, templates/build-plan.md "Compound checks") and is required by the compound-checks rule: the `ge` key of `len(paras) == 1` cannot be killed by a one-anchor code row against the real docstring. It implements 03's Missing inputs row 2 ("never a pick of the first one") from the code side. Not an unsourced addition.
- Extra research 1-2 cite pytest and Python docs (URLs given); neither is used as a fact the build depends on beyond `match=` using re.search (anchored with `^`).
- Removed claim 1 (why pytest keeps asserts under -O) is not used: 04 step 3 makes the `doc_paragraph_pick` -OO run info only.
- Rule trace covers every 03 map row, Missing inputs row, Limit and Self-check row; the only DROPPED row is Removed claim 1. No 001 rule (slack, tolerance, cap) is touched.
- 03 check_handoff re-run (in `wt`, PYTHONDONTWRITEBYTECODE=1 and PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/pyc-zh6pv9nc set):
```
$ python3 scripts/check_handoff.py 134
sources count (unique URLs in 01-research.md): 2
fact-check rows: 44
totals line: 44 rows -> 31 as-is, 12 fixed, 1 removed
PASS
exit 0
```

## I2 audit (build vs plan)
- Line by line: the `+` lines of `git diff 2607768 15b9a50 -- tests/test_agent_tools.py` (prefix stripped) are byte-equal to 04's python block plus the two blank lines before `SIX = `; the diff has 0 `-` lines. So 4beb8fe's lost space in `SIX =` is restored by 257c9a8 and nothing outside the plan changed.
```
$ git diff --stat 2607768 15b9a50
 logs/implementation/2026-12-01.md |   1 +
 tests/test_agent_tools.py         |  43 +++
 work/134/05-build-report.md       | 783 ++++++++++++++++++++++++++++++++++++++
 3 files changed, 827 insertions(+)
$ git diff 2607768 15b9a50 -- tests/ | grep -c '^-[^-]'
0
$ diff plan.py added.txt; echo "diff exit $?"
diff exit 0
```
- One file changed outside work/ and logs/ (tests/test_agent_tools.py), as 04 plans (`1 files planned`).
- Connectivity re-done: `_doc_paragraph` is called by `test_open_class_wording_pinned`, `test_doc_paragraph_pick_one` and `test_doc_paragraph_pick_refuses`; `OPEN_CLASS_PINS` and `DOC_PICK_REFUSED` feed the two parametrize decorators and are read in the bodies; all 8 new ids are collected and pass (below). Every branch ends in a named AssertionError (-OO: 4 failed with the message, counted 4 below; 0/2 matches: R-none, R-inside, R-two pin the message with `^{n}`; C-le shows an IndexError is not accepted). No TODO, no new file.
- Grep reasons in 05 checked: the item-014 pattern plus `TODO|: float = | > | < ` on the added lines matches only the `_doc_paragraph` docstring line 2 (`or 0` inside the prose "pinned for 0 and 2"), as 05 says. `git diff --stat 2607768 15b9a50 -- ccbot/ config/ data/` printed nothing.
- Data-hole edges: the "data" here is the paragraph list. Edges checked: 0 matches (R-none; H1 on the real docstring), a match only inside a paragraph, not at its start (R-inside), 2 matches (R-two; H2), the last paragraph (the 119 paragraph is the docstring's last, ending "file.\n" with no blank line; its pins pass). 3+ matches are not tested (05 Limits, last bullet).
- RI-012 (text matching): the pick matches a prefix with `startswith`; the negative test `test_doc_paragraph_pick_refuses[inside]` puts "Item 9: a" inside other text ("Lead: see Item 9: a") and requires 0 matches; C-lstrip (a non-prefix match) is KILLED by it. Present, so no item-059 FAIL.
- Item 062 (simulator calls the bot's pickers): not applicable, no simulator or replay.
- Rule the person follows (001): not changed; no rule text update or request needed.
- Type is EFFICIENCY, not BUG, so step 3's BUG checks (RI-002 removed-default probe) do not apply; no default was removed. The fail-closed behaviour is instead shown by the mutant rows C-le/C-ge/C-ne/H1/H2 below.
- Deviations in 05 (restart, SIX fix, three helper commands without the bytecode variables, none a mutant or probe run) are stated and do not affect the evidence: my runs below are all independent, made at 15b9a50.

## Tests re-run (output)
Every command below set `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/pyc-zh6pv9nc` on the command (the `$` lines omit them). Base runs in `base-wt` (2607768), head runs in `wt` (15b9a50).

Env check (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/pyc-zh6pv9nc python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/pyc-zh6pv9nc
```

File-level, collect, -OO, py_compile:
```
$ base 2607768: python3 -m pytest tests/test_agent_tools.py -q -p no:cacheprovider | tail -1
222 passed in 0.13s
exit 0
$ head 15b9a50: python3 -m pytest tests/test_agent_tools.py -q -p no:cacheprovider | tail -1
230 passed in 0.13s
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
$ python3 -OO -B -m pytest tests/test_agent_tools.py -q -p no:cacheprovider --tb=line -k open_class_wording 2>&1 | grep -vE "^\s*$" | tail -12
/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/wt/tests/test_agent_tools.py:903: AssertionError: module docstring missing (run without -OO)
=============================== warnings summary ===============================
../../../../../../../usr/local/lib/python3.13/site-packages/_pytest/config/__init__.py:1346
  /usr/local/lib/python3.13/site-packages/_pytest/config/__init__.py:1346: PytestConfigWarning: assertions not in test modules or plugins will be ignored because assert statements are not executed by the underlying Python interpreter (are you using python -O?)
    self._warn_about_missing_assertion(mode)
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_agent_tools.py::test_open_class_wording_pinned[096-at-least-one]
FAILED tests/test_agent_tools.py::test_open_class_wording_pinned[096-not-all-named]
FAILED tests/test_agent_tools.py::test_open_class_wording_pinned[119-loads-rejected]
FAILED tests/test_agent_tools.py::test_open_class_wording_pinned[119-rejects-passes]
4 failed, 226 deselected, 1 warning in 0.04s
exit 1
$ (same) | grep -c "^E   AssertionError: module docstring missing (run without -OO)"
4
$ python3 -OO -B -m pytest tests/test_agent_tools.py -q -p no:cacheprovider --tb=line -k doc_paragraph_pick 2>&1 | tail -1   (info only, 04 step 3)
4 passed, 226 deselected, 1 warning in 0.03s
$ for v in python3.10 python3.11; do which $v && $v -m py_compile tests/test_agent_tools.py; echo "$v exit $?"; done
python3.10 exit 1
/usr/bin/python3.11
python3.11 exit 0
```
python3.10 is not on PATH (`which` exit 1); python3.11 compiles the file (exit 0). `tests/test_safety.py::test_every_py_compiles_on_oldest_python` did not skip: `python3 -m pytest -q -p no:cacheprovider -rs tests/test_safety.py::test_every_py_compiles_on_oldest_python` printed `1 passed in 0.18s`.

Full suite at head (wt, 15b9a50; started 01:52:50 UTC, ended 01:56:50 UTC), whole output:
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

tmp_path = PosixPath('/tmp/pytest-of-root/pytest-576/test_repo_pipeline_has_no_skip0')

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
1 failed, 1599 passed, 1 skipped in 238.95s (0:03:58)
exit 1
```
Head `1 failed, 1599 passed, 1 skipped` against 05's base `1 failed, 1591 passed, 1 skipped` (2607768): 1599 = 1591 + 8, same skipped count, and it equals 05's build line. The one failure is the pre-existing `test_repo_pipeline_has_no_skipped_items` on `I3 FAIL: 122`, `LOOP LIMIT: 122`, `RULE NOT SEEN: 083` and `UNTRACKED CHANGE: ab4effa ...`, none from this item; at this HEAD it reads `134: in progress (FULL: next 06)`, `INCOMPLETE: none`, `IN PR: none`, `RULES BRANCH: none`.

Conjuncts `--check` on 05 (Compound checks targets in 04; each exits 0):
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

Mutants: run at 15b9a50 (holds the build and the full 05; 05's own runner ran at 257c9a8, which also holds the build with the 05 build part, and the file sha256 `025a4afe9e28...` is the same at both) with `scripts/mutants.py` from that commit and rows.json from 04's json block. Env check line above (same variables on the runner call). Whole output with the exit code appended:
```
$ python3 scripts/mutants.py --ref 15b9a50 --rows /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/rows.json --paths tests/test_agent_tools.py --scratch /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs
REF 15b9a50 = 15b9a5056de1d578fe6b1586deae0273ba762aee
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 15b9a5056de1:pyproject.toml
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 15b9a5056de1:tests/conftest.py
FILE tests/test_agent_tools.py sha256 025a4afe9e28d8d71bae84a75eb05c0dce4be13fb489f5aa199b73403be638c6 == 15b9a5056de1:tests/test_agent_tools.py
CLEAN 0 lines
SELECT tests/test_agent_tools.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-base-xx0gsd44
BASE exit 0 | 230 ids | 15b9a5056de1 | 230 passed, 0 skipped
A1-r3-4 KILLED | 1 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-0-y1rmg5oe
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
W1 KILLED | 1 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-1-0vy5bovp
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
W2 KILLED | 1 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-2-_zxk3esa
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
S1 KILLED | 1 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-3-zgra0xcs
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
H1 KILLED | 2 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-4-e_f0v0ub
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
H2 KILLED | 2 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-5-zcwgc7yd
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
F1 SURVIVED | 0 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-6-5gjo6lg6
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-is KILLED | 4 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-7-rfwlfwps
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-lstrip KILLED | 7 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-8-n8_817n8
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_one
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[inside]
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[none]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-ne KILLED | 8 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-9-yln4z9f5
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_one
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[inside]
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[none]
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[two]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-le KILLED | 2 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-10-ay73my_j
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[inside]
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[none]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-ge KILLED | 1 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-11-5ywrvit4
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[two]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-notin KILLED | 4 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-12-ov2r7rx4
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-flat KILLED | 4 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-13-broi9ce_
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_one
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-split KILLED | 5 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-14-sndwgznt
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_one
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-at-least-one]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[096-not-all-named]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-loads-rejected]
    FAILED tests.test_agent_tools::test_open_class_wording_pinned[119-rejects-passes]
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
C-eq1 KILLED | 1 failed of 230 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-134-r1-e1ryrfh2/runs/tmp36p_fu7m/pyc-15-zpj40mn8
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_one
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
ROWS 16
exit 0
```
Every row's failed set equals 04's expected table: F1 SURVIVED (the rewrap false-kill check) and the other 15 rows KILLED with exactly the predicted ids. W1, W2 and A1-r3-4 are KILLED, so request "Done looks like" holds. The failed sets also equal 05's (05's runner printed `ROWS 16` and `BASE exit 0 | 230 ids | 257c9a8c8223 | 230 passed, 0 skipped`). Rows with a conjuncts key use the key as the first cell.

Mutant base: 230 ids at 15b9a5056de1
Mutant rows: 16

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from my runner) |
|---|---|---|---|---|
| A1-r3-4 | A1-r3-4 | docstring "and not all of them are named" -> "and all of them are named" | KILLED | test_open_class_wording_pinned[096-not-all-named] |
| W1 | W1 | docstring "at least one measured shape for" -> "all of them, for" | KILLED | test_open_class_wording_pinned[096-at-least-one] |
| W2 | W2 | docstring "That does not show ... loads is rejected." removed | KILLED | test_open_class_wording_pinned[119-loads-rejected] |
| S1 | S1 | docstring 119 copy of "That does not show ... rejects passes." removed | KILLED | test_open_class_wording_pinned[119-rejects-passes] |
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

Conjuncts `--check` on this 06 (run after the table above was written; each exits 0):
```
$ python3 scripts/conjuncts.py tests/test_agent_tools.py _doc_paragraph --check /home/claude/cover-calls/work/134/06-verification.md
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
$ python3 scripts/conjuncts.py tests/test_agent_tools.py test_open_class_wording_pinned --check /home/claude/cover-calls/work/134/06-verification.md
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
$ python3 scripts/conjuncts.py tests/test_agent_tools.py test_doc_paragraph_pick_one --check /home/claude/cover-calls/work/134/06-verification.md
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
(Run from `wt` against this file in the main checkout, since 06 is not yet committed; the source file read is `wt`'s tests/test_agent_tools.py at 15b9a50.)

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 2607768 15b9a50` lists only logs/implementation/2026-12-01.md, tests/test_agent_tools.py, work/134/05-build-report.md; none is in TRIGGER or TRIGGER_DIRS of scripts/check_pipeline.py, and `git diff --stat 2607768 15b9a50 -- ccbot/ config/ data/` printed nothing)

## Recurring issues checked (step 0)
logs/recurring-issues.md read first. Open and ESCALATED entries: RI-001 (ESCALATED), RI-014, RI-016, RI-017 (OPEN).
Recurring issues checked: RI-001, RI-014, RI-016, RI-017, plus guarded RI-002, RI-006, RI-008, RI-012, RI-015
- RI-001: held. Each selector's count is measured, not assumed: "Item 096:" and "Item 119:" each start exactly 1 docstring paragraph (the 4 pins pass in BASE; H1 gives 0 and H2 gives 2, both fail). Synthetic counts 1/0/2/0 are pinned by P1 and R-* (C-le, C-ge, C-ne KILLED). 04/05 cite no other number.
- RI-014: not applicable (no git or clone-depth path touched).
- RI-016: held. My runner: `FILE ... ==` sha256 lines equal the commit, `CLEAN 0 lines`, `BASE exit 0 | 230 ids`, the same 230 ids in every row, no `ANCHOR MISSING`, `STALE`, `IDS CHANGED` or `ERROR`.
- RI-017: held. This 06 has no HTML comment of its own; logs/recurring-issues.md was not edited (fix branch).
- RI-002: no default removed; every missing branch fails with a named message (-OO counted 4; C-le shows IndexError is not accepted).
- RI-006: `Mutant base:` and `Mutant rows:` copied from my runner's BASE and `ROWS 16` lines; no typed total.
- RI-008: python3.11 py_compile exit 0; python3.10 not on PATH; the oldest-python test passed.
- RI-012: `startswith` with the negative fixture `[inside]` (see I2 audit).
- RI-015: env line pasted; every run set both variables on the command.

## Pipeline line (step 2)
check_pipeline line: `134: in progress (FULL: next 07)`

Run in /home/claude/cover-calls at 01:58 UTC after this file and the `--log` line `01:58 | I3 | 134 | PASS | sent to audit: yes` were written, before 07 existed; exit 1 from other items only (`INCOMPLETE: 136` from I2 work in progress, `I3 FAIL: 122`, `LOOP LIMIT: 122`, `UNTRACKED CHANGE: ab4effa ...`); for 134 no SKIPPED, INCOMPLETE, LOG TIME, LOG BATCH or UNTRACKED CHANGE entry, `STASH: none`, `RULES BRANCH: none`, `IN PR: none`.

## Sent back / sent to Audit
PASS, sent to Audit (07-audit-task.md). Not sent back.
