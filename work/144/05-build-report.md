# 05 Build report - 144
Scratch dir: /home/claude/scratch/i2-144-r1-jm_ki8cp

Round 1, I2, branch daily-fixes/2026-12-09. Parent (04 Tests step 1) = 2486e9c32e8e1a7e3ac3f31cb756800019905001 (`Item 143: 00:57 | I3 | 143 | PASS | sent to audit: yes`), the head after 143's build and I3, with no 144 edit; `git status --porcelain -uall` printed nothing before the edit.

Anchor check at the parent (04 C5, Tests step 1): /home/claude/scratch/i2-144-r1-jm_ki8cp/anchors.py counts each anchor with `git show 2486e9c:<file>`:
```
1 scripts/conjuncts.py 'f"(?:{h})" for h in cp.RUN_HEADING.values()'
1 scripts/conjuncts.py 'window[0] <= node.lineno <= window[1]'
1 scripts/conjuncts.py 'if i > starts[-1] and inside]'
1 tests/test_agent_tools.py 'assert len(paras) == 1, f"'
1 tests/test_agent_tools.py 'if p.startswith(prefix)]'
1 scripts/check_pipeline.py '    for p in paths:\n        held, why = _git_ok("ls-tree"'
1 scripts/check_pipeline.py '        print(f"{ref}: k = {res[\'k\']} (bases {\', \'.join(b[:7] for b in res[\'bases\']
1 scripts/check_pipeline.py 'print(ADDED_USAGE'
1 scripts/check_pipeline.py '{ref}: not computed'
1 scripts/check_pipeline.py '{ref}: k ='
1 scripts/check_pipeline.py '  {ref}:{path}'
2 scripts/check_pipeline.py 'read, fetch_coverage'
1 scripts/check_pipeline.py 'a path matching no file in HEAD'
1 tests/test_pipeline_check.py 'def test_added_docstrings'
1 tests/test_pipeline_check.py 'and node.args'
1 tests/test_agent_tools.py 'def test_doc_paragraph_pick_refuses'
3 tests/test_agent_tools.py 'DOC_PICK_REFUSED'
1 tests/test_agent_tools.py '(pinned for 0 and 2)'
1 tests/test_agent_tools.py '0 or 2 paragraphs'
```
Every mutant anchor occurs once. `read, fetch_coverage` occurs twice in the file: once mid-line in another docstring (L2123, "after a successful branch read, fetch_coverage"), and once at the start of a line, in `added_report` (L2343). 04 Files 3 names "the line that starts" with it, and only that one starts a line, so the edit target is unique (the edit script asserted the whole old 4-line block occurs once). `DOC_PICK_REFUSED` is a name, not an anchor: definition plus 2 uses.

## Changes made (file: what changed)
- `tests/test_conjuncts.py`:
  - B1 rows `ix-outputs` (`# kills x1`) and `x-key-first` (`# kills x2`), as in 04 Files 1.
  - New `A3_SRC` and `test_a3_window_on_multiline_compare` with ids `3-3` and `4-4` (`# kills x4 (A1 133)`), placed after `test_a2_bare_namedexpr_constant_binop_tests`.
- `tests/test_agent_tools.py`:
  - New helper `_refuse_re(n)`, used by `test_doc_paragraph_pick_refuses` in place of its inline pattern.
  - DOC_PICK_REFUSED row `three`.
  - New `test_doc_paragraph_refuse_anchor`.
  - The 3 docstring edits from 04 Files 2. `import re` was already there (L167), so nothing was added.
- `scripts/check_pipeline.py`: the `added_report` docstring only. Its tail is now 04 Files 3's 4 lines word for word. No code changed.
- `tests/test_pipeline_check.py`:
  - New `ADDED_GUARD_CLAUSES` (8 phrases), right after `A127`.
  - `test_added_docstrings`:
    - The `-OO` assert comes first.
    - `doc` is normalised once, A127 and every clause are checked in it, and a missing clause is named in the failure message.
    - New local `_shape`. The walk takes every `print` call (the `and node.args` skip is gone, C2), and an unknown shape fails as `print at L<n>: unknown first-argument shape`.
    - Asserts `usage` x1 and `ref-first` x2.
    - The text join now reads only `literal` prints.
    - Asserts `len(ADDED_GUARD_CLAUSES) == len(guards)`.
    - The 04 docstring sentence is added.

## Connectivity check
- [x] every new function/rule is used:
  - `_refuse_re` is called by `test_doc_paragraph_pick_refuses` and `test_doc_paragraph_refuse_anchor`.
  - `A3_SRC` is used by `test_a3_window_on_multiline_compare`.
  - `ADDED_GUARD_CLAUSES` and `_shape` are used by `test_added_docstrings`.
  - The B1 rows run through the existing `test_b1_round_scope` parametrise, and `three` runs through the `sorted(DOC_PICK_REFUSED)` parametrise.
  - All 6 new ids are in the collected-id diff below.
- [x] every input has a source, every output has a consumer: the inputs are in-test fixtures, plus scripts/check_pipeline.py read by `ast.parse` and `cp.added_report.__doc__`. The outputs are pytest pass/fail, read by the suite, I3 and the mutant runner.
- [x] every branch ends in a defined result:
  - `_shape` returns one of 4 labels, and `unknown` (no args, Starred, BinOp, another Name, an empty JoinedStr, another field first) fails with its line.
  - A `None` docstring fails with a message, and a missing clause fails with its name.
  - Window `4-4` pins the 0-key result (`ERROR empty window`, exit 2).
- [x] no leftover TODOs or unused files: `grep -n "TODO\|FIXME"` over the 4 changed files prints nothing (`grep exit 1`). No new file outside work/144.
- Missing-data policy:
  - `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/` prints 38 lines, all pre-existing, because `git diff --stat -- ccbot/ config/` is empty (0 lines).
  - The same pattern over the added lines (`git diff -U0 | grep '^+'`) gives 3 hits. All are prose in docstrings, not code:
    - (1) `else 0."""` in the rewrapped `added_report` docstring, words unchanged from before.
    - (2) `(pinned for 0, 2 and 3)`, where `or 0` matches "for 0".
    - (3) "never match the pattern for 0", same match.
  - Numeric dataclass defaults (014): no dataclass in the diff.
  - `>`/`<` with NaN (014): the added `>` is inside the `A3_SRC` fixture string, and the `<=` in the parametrise ids is text. There is no new float comparison.
- Feasibility (04 Guardrail tests), measured on the build with /home/claude/scratch/i2-144-r1-jm_ki8cp/shapes.py:
  - 13 prints in `added_report` at L2354-2404, under python3.11 (3.11.18) and python3 (3.13.18): `shapes [('literal', 10), ('ref-first', 2), ('usage', 1)]`, so 0 unknown.
  - 8 clauses = 8 guards, pinned by the assert in `test_added_docstrings`, which passes.
  - Real files with a word char after a run heading: 04 Extra research 2 counted 0 (Grep 2026-12-09). Not re-counted by I2, because 144 changes no reader of work/ files.
## Test output (pasted, not summarized)
Collected ids, parent 2486e9c (scratch worktree /home/claude/scratch/i2-144-r1-jm_ki8cp/wt-parent) against the build (this checkout at fef4117). The command in each dir was `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-144-r1-jm_ki8cp/pyc-nfgdo09z python3 -m pytest -q --collect-only -p no:cacheprovider tests/test_conjuncts.py tests/test_agent_tools.py tests/test_pipeline_check.py`:
```
parent: 1212 tests collected in 0.90s
build:  1218 tests collected in 1.23s
$ diff <(grep :: ids-wt-parent.txt | sort) <(grep :: ids-cover-calls.txt | sort)
208a209
> tests/test_agent_tools.py::test_doc_paragraph_pick_refuses[three]
209a211
> tests/test_agent_tools.py::test_doc_paragraph_refuse_anchor
235a238,239
> tests/test_conjuncts.py::test_a3_window_on_multiline_compare[3-3]
> tests/test_conjuncts.py::test_a3_window_on_multiline_compare[4-4]
241a246
> tests/test_conjuncts.py::test_b1_round_scope[ix-outputs]
246a252
> tests/test_conjuncts.py::test_b1_round_scope[x-key-first]
```
That is 6 new ids, as 04 Tests step 6 expects: 4 in test_conjuncts, 2 in test_agent_tools and 0 in test_pipeline_check. No id is removed.

04 Tests step 4: `ast.dump` of args[0] for the 5 named prints, from /home/claude/scratch/i2-144-r1-jm_ki8cp/shapes.py run on the build's scripts/check_pipeline.py:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-144-r1-jm_ki8cp/pyc-nfgdo09z python3.11 /home/claude/scratch/i2-144-r1-jm_ki8cp/shapes.py scripts/check_pipeline.py
3.11.18
prints 13 lines [2354, 2359, 2363, 2367, 2372, 2376, 2379, 2384, 2387, 2391, 2397, 2402, 2404]
L2354 [print(ADDED_USAGE] Name(id='ADDED_USAGE', ctx=Load())
L2367 [is a glob or pathspec magic] JoinedStr(values=[Constant(value='ADDED: not computed (path '), FormattedValue(value=Name(id='p', ctx=Load()), conversion=-1), Constant(value=' is a glob or pathspec magic; give literal paths or directories) (item 121)')])
L2397 [{ref}: not computed] JoinedStr(values=[FormattedValue(value=Name(id='ref', ctx=Load()), conversion=-1), Constant(value=': not computed ('), FormattedValue(value=Name(id='why', ctx=Load()), conversion=-1), Constant(value=')')])
L2402 [{ref}: k =] JoinedStr(values=[FormattedValue(value=Name(id='ref', ctx=Load()), conversion=-1), Constant(value=': k = '), FormattedValue(value=Subscript(value=Name(id='res', ctx=Load()), slice=Constant(value='k'), ctx=Load()), conversion=-1), Constant(value=' (bases '), FormattedValue(value=Call(func=Attribute(value=Constant(value=', '), attr='join', ctx=Load()), args=[GeneratorExp(elt=Subscript(value=Name(id='b', ctx=Load()), slice=Slice(upper=Constant(value=7)), ctx=Load()), generators=[comprehension(target=Name(id='b', ctx=Store()), iter=Subscript(value=Name(id='res', ctx=Load()), slice=Constant(value='bases'), ctx=Load()), ifs=[], is_async=0)])], keywords=[]), conversion=-1), FormattedValue(value=Name(id='more', ctx=Load()), conversion=-1), Constant(value=')')])
L2404 [  {ref}:{path}] JoinedStr(values=[Constant(value='  '), FormattedValue(value=Name(id='ref', ctx=Load()), conversion=-1), Constant(value=':'), FormattedValue(value=Name(id='path', ctx=Load()), conversion=-1), Constant(value=': '), FormattedValue(value=Name(id='text', ctx=Load()), conversion=-1)])
shapes [('literal', 10), ('ref-first', 2), ('usage', 1)]
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-144-r1-jm_ki8cp/pyc-nfgdo09z python3 /home/claude/scratch/i2-144-r1-jm_ki8cp/shapes.py scripts/check_pipeline.py
3.13.18
prints 13 lines [2354, 2359, 2363, 2367, 2372, 2376, 2379, 2384, 2387, 2391, 2397, 2402, 2404]
L2354 [print(ADDED_USAGE] Name(id='ADDED_USAGE', ctx=Load())
L2367 [is a glob or pathspec magic] JoinedStr(values=[Constant(value='ADDED: not computed (path '), FormattedValue(value=Name(id='p', ctx=Load()), conversion=-1), Constant(value=' is a glob or pathspec magic; give literal paths or directories) (item 121)')])
L2397 [{ref}: not computed] JoinedStr(values=[FormattedValue(value=Name(id='ref', ctx=Load()), conversion=-1), Constant(value=': not computed ('), FormattedValue(value=Name(id='why', ctx=Load()), conversion=-1), Constant(value=')')])
L2402 [{ref}: k =] JoinedStr(values=[FormattedValue(value=Name(id='ref', ctx=Load()), conversion=-1), Constant(value=': k = '), FormattedValue(value=Subscript(value=Name(id='res', ctx=Load()), slice=Constant(value='k'), ctx=Load()), conversion=-1), Constant(value=' (bases '), FormattedValue(value=Call(func=Attribute(value=Constant(value=', '), attr='join', ctx=Load()), args=[GeneratorExp(elt=Subscript(value=Name(id='b', ctx=Load()), slice=Slice(upper=Constant(value=7)), ctx=Load()), generators=[comprehension(target=Name(id='b', ctx=Store()), iter=Subscript(value=Name(id='res', ctx=Load()), slice=Constant(value='bases'), ctx=Load()), is_async=0)])]), conversion=-1), FormattedValue(value=Name(id='more', ctx=Load()), conversion=-1), Constant(value=')')])
L2404 [  {ref}:{path}] JoinedStr(values=[Constant(value='  '), FormattedValue(value=Name(id='ref', ctx=Load()), conversion=-1), Constant(value=':'), FormattedValue(value=Name(id='path', ctx=Load()), conversion=-1), Constant(value=': '), FormattedValue(value=Name(id='text', ctx=Load()), conversion=-1)])
shapes [('literal', 10), ('ref-first', 2), ('usage', 1)]
$ python3.10 /home/claude/scratch/i2-144-r1-jm_ki8cp/shapes.py scripts/check_pipeline.py
/bin/bash: line 1: python3.10: command not found
exit 127
```
The 5 dumps are the same on 3.11.18 and 3.13.18, except for 3.13's dump format: it leaves out empty `ifs=[]` and `keywords=[]` fields inside a FormattedValue, and those fields are not read by `_shape`. Each first value is the same node type in both versions. 3.10 not checked (not installed, RI-008).

04 Tests step 5 (RI-008): the builtin `compile()` on Python 3.11 (see Deviation 3):
```
$ for f in scripts/check_pipeline.py tests/test_conjuncts.py tests/test_agent_tools.py tests/test_pipeline_check.py; do PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-144-r1-jm_ki8cp/pyc-nfgdo09z python3.11 -c "import sys; compile(open(sys.argv[1],'rb').read(), sys.argv[1], 'exec', dont_inherit=True); print('compiled', sys.argv[1])" $f; done
compiled scripts/check_pipeline.py
compiled tests/test_conjuncts.py
compiled tests/test_agent_tools.py
compiled tests/test_pipeline_check.py
```

04 Tests step 6, the full suite: `python3 -m pytest -q` from the repo root, run in this checkout at fef4117 from 01:03 to 01:07 UTC. The whole output follows; the last line, `pytest exit 1`, was appended by the shell:
```
........................................................................ [  3%]
........................................................................ [  7%]
........................................................................ [ 11%]
..............................................................s......... [ 14%]
........................................................................ [ 18%]
........................................................................ [ 22%]
........................................................................ [ 26%]
........................................................................ [ 29%]
........................................................................ [ 33%]
.................................F...................................... [ 37%]
........................................................................ [ 41%]
........................................................................ [ 44%]
........................................................................ [ 48%]
........................................................................ [ 52%]
........................................................................ [ 56%]
........................................................................ [ 59%]
........................................................................ [ 63%]
........................................................................ [ 67%]
........................................................................ [ 71%]
........................................................................ [ 74%]
........................................................................ [ 78%]
........................................................................ [ 82%]
........................................................................ [ 86%]
........................................................................ [ 89%]
........................................................................ [ 93%]
........................................................................ [ 97%]
.................................................                        [100%]
=================================== FAILURES ===================================
___________________ test_repo_pipeline_has_no_skipped_items ____________________

tmp_path = PosixPath('/tmp/pytest-of-root/pytest-181/test_repo_pipeline_has_no_skip0')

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
        assert "UNTRACKED CHANGE: none" in out.splitlines(), out   # item 148: before the exit-code branch (RI-018)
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
E             133: complete (FULL)
E             134: complete (FULL)
E             135: complete (FULL)
E             136: complete (FULL)
E             137: complete (FULL)
E             138: complete (FULL)
E             139: complete (FULL)
E             140: complete (FULL)
E             141: complete (FULL)
E             142: complete (FULL)
E             143: awaiting A1 (FULL)
E             144: in progress (FULL: next 06)
E             145: complete (FULL)
E             146: complete (FULL)
E             148: complete (FULL)
E             STUCK: none
E             AWAITING A1: 143
E             IN PR: none
E             OPEN BRANCHES (not merged into HEAD):
E               origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-09 (1 days)
E               origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (3 days)
E             RULES BRANCH: none
E             ID CLASH: none
E             I3 FAIL: 122
E             A1 FAIL: none
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: 144 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
E             LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
E             UNTRACKED CHANGE: none
E             ADOPTS: 148 f98d552 CLEARED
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

tests/test_pipeline_check.py:248: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1919 passed, 1 skipped in 234.78s (0:03:54)
pytest exit 1
```
Suite: 1 failed, 1919 passed, 1 skipped in 234.78s (0:03:54)

The only red test is `test_repo_pipeline_has_no_skipped_items`. Its failing lines come from the whole `check_pipeline.py` output (item 143 parent-commit clause). The parent is the build commit's first parent: `git rev-parse fef4117^` = 2486e9c32e8e1a7e3ac3f31cb756800019905001. `python3 scripts/check_pipeline.py` was run in the detached worktree /home/claude/scratch/i2-144-r1-jm_ki8cp/wt-parent of that commit, and exited 1. No line holds `shallow clone; run git fetch --unshallow`, `single-branch clone; run git remote set-branches` or `not checked (no git)` (grep exit 1). Its whole output:
```
001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
002: complete (FULL)
003: complete (FULL)
004: LEGACY (07 is combined in work/003/07-audit-task.md)
005: LEGACY (07 is combined in work/003/07-audit-task.md)
006: LEGACY (07 is combined in work/003/07-audit-task.md)
007: LEGACY (07 is combined in work/003/07-audit-task.md)
008: LEGACY (07 is combined in work/003/07-audit-task.md)
009: complete (FULL)
010: complete (FULL)
011: complete (FULL)
012: complete (FULL)
013: complete (FULL)
014: complete (FULL)
015: complete (FULL)
016: complete (FULL)
017: complete (FULL)
018: complete (FULL)
019: complete (FULL)
020: complete (FULL)
021: complete (FULL)
022: complete (FULL)
023: complete (RESEARCH ONLY; Waived: 02 (A1, 2026-10-31, item 026: the screen was already delivered; R3's fact check was run afterwards in 026; the person can ask for the R2 language search))
024: complete (FULL; Waived: 01 02 03 04 (person, 2026-10-31: approved by merging PR #6, which asked for this waiver by name. Written by A1 in item 026: built and merged before the step check existed; the rule is the person's own decision in 001; I3 ran afterwards in 026. Who-field updated in item 031.))
025: complete (FULL)
026: complete (FULL)
027: complete (FULL)
028: complete (FULL)
029: complete (FULL)
030: complete (FULL)
031: complete (FULL)
032: complete (FULL)
033: complete (FULL)
034: complete (FULL)
035: complete (FULL)
036: complete (FULL)
037: complete (FULL)
038: complete (FULL)
039: complete (FULL)
040: complete (FAST)
041: complete (FULL)
042: complete (FULL)
043: complete (FULL)
044: complete (FULL)
045: complete (FULL)
046: complete (FULL)
047: complete (FULL)
048: complete (FULL)
049: complete (FULL)
050: complete (FULL)
051: complete (FULL)
052: complete (FULL)
053: complete (FULL)
054: complete (FULL)
055: complete (FULL)
056: complete (FULL)
057: complete (RESEARCH ONLY)
058: complete (FULL)
059: complete (FULL)
060: complete (FULL)
061: complete (FULL)
062: complete (FULL)
063: complete (FULL)
064: complete (FULL)
065: complete (FULL)
066: complete (FULL)
067: complete (FULL)
068: complete (FULL)
069: complete (FULL)
070: complete (FULL)
071: complete (FULL)
072: complete (FULL)
073: complete (FULL)
074: complete (FULL)
075: complete (FULL)
076: complete (FULL)
077: complete (FULL)
078: complete (FULL)
079: complete (FULL)
080: complete (FULL)
081: complete (FULL)
082: complete (FULL)
083: complete (FULL)
084: complete (FULL)
085: complete (FULL)
086: complete (FULL)
087: complete (FULL)
088: complete (FULL)
089: complete (FULL)
090: complete (FULL)
091: complete (FULL)
092: complete (FULL)
093: complete (FULL)
094: complete (FULL)
095: complete (FULL)
096: complete (FULL)
097: complete (FULL)
098: complete (FULL)
099: complete (FULL)
100: complete (FULL)
101: complete (FULL)
102: complete (FULL)
103: complete (FULL)
104: complete (FULL)
105: complete (FULL)
106: complete (FULL)
107: complete (FULL)
108: complete (FULL)
109: complete (FULL)
110: complete (FULL)
111: complete (FULL)
112: complete (FULL)
113: complete (FULL)
114: complete (FULL)
115: complete (FULL)
116: complete (FULL)
117: complete (FULL)
118: complete (FULL)
119: complete (FULL)
120: complete (FULL)
121: complete (FULL)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
123: complete (FULL)
124: complete (FULL)
125: complete (FULL)
126: complete (FULL)
127: complete (FULL)
128: complete (FULL)
129: complete (FULL)
130: complete (FULL)
131: complete (FULL)
132: complete (FULL)
133: complete (FULL)
134: complete (FULL)
135: complete (FULL)
136: complete (FULL)
137: complete (FULL)
138: complete (FULL)
139: complete (FULL)
140: complete (FULL)
141: complete (FULL)
142: complete (FULL)
143: awaiting A1 (FULL)
144: in progress (FULL: next 05)
145: complete (FULL)
146: complete (FULL)
148: complete (FULL)
STUCK: none
AWAITING A1: 143
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-09 (1 days)
  origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (3 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: none
ADOPTS: 148 f98d552 CLEARED
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
```
At the build, `python3 scripts/check_pipeline.py` was run in this checkout. HEAD was then 0b5114a, which is 143's A1 commit by another agent on top of fef4117. The working tree was clean, and the run exited 1. `diff` between the parent output and this one:
```
143,144c143,144
< 143: awaiting A1 (FULL)
< 144: in progress (FULL: next 05)
---
> 143: complete (FULL)
> 144: in progress (FULL: next 06)
149c149
< AWAITING A1: 143
---
> AWAITING A1: none
159c159
< INCOMPLETE: none
---
> INCOMPLETE: 144 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
```
The failing lines at the build:
- `122: I3 FAIL (...)`, `I3 FAIL: 122` and `LOOP LIMIT: 122 (...)` are identical at the parent, character for character, so the parent-commit clause covers them. 122 is an item sent back, so this is also the item-071 case. The suite's assertion message (above) shows the same three lines.
- `INCOMPLETE: 144 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))` is not covered. It is this item's own state before this 05's test part and the I2 log line exist. Writing this section and `check_pipeline.py --log I2 144` clears it, and I3's step 2 check_pipeline run shows whether it is gone.
- The other changed lines (`143: complete (FULL)`, `AWAITING A1: none`) come from 143's A1 commit, not from this build, and none of them is a failure.

Mutants, 04 Tests steps 2-3. The build commit fef4117 holds the build and this 05's build part (items 053, 124). Each run uses `scripts/mutants.py` from the checkout. The selections are those of 04 step 2. The rows files are in /home/claude/scratch/i2-144-r1-jm_ki8cp/rows/. Each was checked before the run with `git show <sha>:<file>`: each anchor occurs exactly once at the sha, and the mutated file compiles with the builtin `compile()`. That check found that the K6c anchor, as 04 wrote it, does not compile (Deviation 2). The 3 build runs and 3 parent runs each have their own BASE and their own `Mutant base:` / `Mutant rows:` pair and table. At most 4 rows run per command.

Item-107 check line (each runner child also prints its own `ENV True <prefix>` line inside the fences):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-144-r1-jm_ki8cp/pyc-nfgdo09z python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratch/i2-144-r1-jm_ki8cp/pyc-nfgdo09z
```

Build runs (fef4117):

Run B1 (01:01:37 to 01:01:44 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-144-r1-jm_ki8cp/pyc-nfgdo09z python3 scripts/mutants.py --ref fef4117 --rows /home/claude/scratch/i2-144-r1-jm_ki8cp/rows/build-conj.json --paths tests/test_conjuncts.py --scratch /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b1 --timeout 300` (the last `exit` line was appended by the shell):
```
SCRATCH created /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b1
REF fef4117 = fef41174fcaf215c746dccef09a01fe28cbd492b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == fef41174fcaf:pyproject.toml
FILE scripts/conjuncts.py sha256 eb824d58617c73babd712e5f65407db5a3488ecd89456ee1a20339a2ba837a46 == fef41174fcaf:scripts/conjuncts.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == fef41174fcaf:tests/conftest.py
FILE tests/test_conjuncts.py sha256 efbbe93732286f48f28e60c61e2d21daf40dcc256597296773f862cf041da92c == fef41174fcaf:tests/test_conjuncts.py
CLEAN 0 lines
SELECT tests/test_conjuncts.py
ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b1/tmpnq671pxu/pyc-base-w46994e6
BASE exit 0 | 92 ids | fef41174fcaf | 92 passed, 0 skipped
x1 KILLED | 1 failed of 92 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b1/tmpnq671pxu/pyc-0-aitql1gt
    FAILED tests.test_conjuncts::test_b1_round_scope[ix-outputs]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
x4 KILLED | 2 failed of 92 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b1/tmpnq671pxu/pyc-1-6bfyf9zg
    FAILED tests.test_conjuncts::test_a3_window_on_multiline_compare[3-3]
    FAILED tests.test_conjuncts::test_a3_window_on_multiline_compare[4-4]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
x2 KILLED | 1 failed of 92 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b1/tmpnq671pxu/pyc-2-9s9loswn
    FAILED tests.test_conjuncts::test_b1_round_scope[x-key-first]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
ROWS 3
exit 0
```
Mutant base: 92 ids at fef41174fcaf
Mutant rows: 3

| Id | File: anchor -> replacement (04 Tests step 3) | Result | Failed ids | 04 expected |
|---|---|---|---|---|
| x1 | scripts/conjuncts.py: `f"(?:{h})" for h ...` -> `f"(?:{h[:-2]})" ...` | KILLED | `test_b1_round_scope[ix-outputs]` | KILLED by `[ix-outputs]` |
| x4 | scripts/conjuncts.py: `node.lineno` -> `node.end_lineno` in the window test | KILLED | `test_a3_window_on_multiline_compare[3-3]`, `[4-4]` | KILLED by `[3-3]` and `[4-4]` |
| x2 | scripts/conjuncts.py: `if i > starts[-1] and inside]` -> `... + 1 and inside]` | KILLED | `test_b1_round_scope[x-key-first]` | KILLED by `[x-key-first]` |

Run B2 (01:01:47 to 01:01:53 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-144-r1-jm_ki8cp/pyc-nfgdo09z python3 scripts/mutants.py --ref fef4117 --rows /home/claude/scratch/i2-144-r1-jm_ki8cp/rows/build-agent.json --paths tests/test_agent_tools.py --scratch /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b2 --timeout 300` (the last `exit` line was appended by the shell):
```
SCRATCH created /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b2
REF fef4117 = fef41174fcaf215c746dccef09a01fe28cbd492b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == fef41174fcaf:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == fef41174fcaf:tests/conftest.py
FILE tests/test_agent_tools.py sha256 61802671d856246a1f6824f19ae7eb0e184a2ff10efa97806ea782412ab49be5 == fef41174fcaf:tests/test_agent_tools.py
CLEAN 0 lines
SELECT tests/test_agent_tools.py
ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b2/tmpq65iwd02/pyc-base-meh1r_mo
BASE exit 0 | 232 ids | fef41174fcaf | 232 passed, 0 skipped
m3prime KILLED | 1 failed of 232 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b2/tmpq65iwd02/pyc-0-5fssebyc
    FAILED tests.test_agent_tools::test_doc_paragraph_refuse_anchor
RESTORED tests/test_agent_tools.py sha256 61802671d856
K5a KILLED | 1 failed of 232 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b2/tmpq65iwd02/pyc-1-o2ha3xcq
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[three]
RESTORED tests/test_agent_tools.py sha256 61802671d856
K5b KILLED | 2 failed of 232 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b2/tmpq65iwd02/pyc-2-xiodv0ip
    FAILED tests.test_agent_tools::test_doc_paragraph_pick_refuses[three]
    FAILED tests.test_agent_tools::test_doc_paragraph_refuse_anchor
RESTORED tests/test_agent_tools.py sha256 61802671d856
ROWS 3
exit 0
```
Mutant base: 232 ids at fef41174fcaf
Mutant rows: 3

| Id | File: anchor -> replacement (04 Tests step 3) | Result | Failed ids | 04 expected |
|---|---|---|---|---|
| m3prime | tests/test_agent_tools.py: `rf"^{n} module` -> `rf"{n} module` (in `_refuse_re`) | KILLED | `test_doc_paragraph_refuse_anchor` | 04 id m3'; KILLED by `refuse_anchor` only |
| K5a | tests/test_agent_tools.py: `len(paras) == 1` -> `len(paras) % 2 == 1` | KILLED | `test_doc_paragraph_pick_refuses[three]` | KILLED by `[three]` |
| K5b | tests/test_agent_tools.py: `if p.startswith(prefix)]` -> `...][:2]` | KILLED | `test_doc_paragraph_pick_refuses[three]`, `test_doc_paragraph_refuse_anchor` | KILLED by `[three]` (and `refuse_anchor`) |

Run B3 (01:01:56 to 01:02:33 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-144-r1-jm_ki8cp/pyc-nfgdo09z python3 scripts/mutants.py --ref fef4117 --rows /home/claude/scratch/i2-144-r1-jm_ki8cp/rows/build-pipe.json --paths tests/test_pipeline_check.py -k "test_added_" --scratch /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b3 --timeout 400` (the last `exit` line was appended by the shell):
```
SCRATCH created /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b3
REF fef4117 = fef41174fcaf215c746dccef09a01fe28cbd492b
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == fef41174fcaf:pyproject.toml
FILE scripts/check_pipeline.py sha256 39e69a4448b91be267995d2981c050ccf3ad364ab48faad00c25927fa08bd882 == fef41174fcaf:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == fef41174fcaf:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 a18a90230e0a92245b1c0b083d2f50be0884f82c3a99c291261d2c397b3f6419 == fef41174fcaf:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k test_added_
ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b3/tmphkl6lqd7/pyc-base-_jxm249w
BASE exit 0 | 64 ids | fef41174fcaf | 64 passed, 0 skipped
A-name KILLED | 1 failed of 64 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b3/tmphkl6lqd7/pyc-0-5rca6qy8
    FAILED tests.test_pipeline_check::test_added_docstrings
RESTORED scripts/check_pipeline.py sha256 39e69a4448b9
A-fieldfirst KILLED | 1 failed of 64 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b3/tmphkl6lqd7/pyc-1-kznc4rft
    FAILED tests.test_pipeline_check::test_added_docstrings
RESTORED scripts/check_pipeline.py sha256 39e69a4448b9
K6c KILLED | 1 failed of 64 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b3/tmphkl6lqd7/pyc-2-3bed3tt1
    FAILED tests.test_pipeline_check::test_added_docstrings
RESTORED scripts/check_pipeline.py sha256 39e69a4448b9
K7a KILLED | 1 failed of 64 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-b3/tmphkl6lqd7/pyc-3-a9w_rc4z
    FAILED tests.test_pipeline_check::test_added_docstrings
RESTORED scripts/check_pipeline.py sha256 39e69a4448b9
ROWS 4
exit 0
```
Mutant base: 64 ids at fef41174fcaf
Mutant rows: 4

| Id | File: anchor -> replacement (04 Tests step 3) | Result | Failed ids | 04 expected |
|---|---|---|---|---|
| A-name | scripts/check_pipeline.py: `CC_144_PROBE` block with `print(msg)` before the ls-tree loop | KILLED | `test_added_docstrings` | KILLED by `test_added_docstrings` |
| A-fieldfirst | scripts/check_pipeline.py: `CC_144_PROBE` block with `print(f"{'ADDED'}: ...")` before the ls-tree loop | KILLED | `test_added_docstrings` | KILLED by `test_added_docstrings` |
| K6c | scripts/check_pipeline.py: `CC_144_PROBE` `print(f"{ref}: probe")` after the `{ref}: k =` print line | KILLED | `test_added_docstrings` | KILLED by `test_added_docstrings` |
| K7a | scripts/check_pipeline.py: docstring `a path git ls-tree fails on (an empty path` -> `a path (an empty path` | KILLED | `test_added_docstrings` | KILLED by `test_added_docstrings` |

Parent runs (2486e9c). m3' and K7a are not run at the parent, because their anchors are code this build adds: the `_refuse_re` helper does not exist there, and `git show 2486e9c:scripts/check_pipeline.py` has 0 occurrences of the K7a anchor. That is the 04 parent column.

Run P1 (01:02:37 to 01:02:44 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-144-r1-jm_ki8cp/pyc-nfgdo09z python3 scripts/mutants.py --ref 2486e9c --rows /home/claude/scratch/i2-144-r1-jm_ki8cp/rows/parent-conj.json --paths tests/test_conjuncts.py --scratch /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-conj --timeout 300` (the last `exit` line was appended by the shell):
```
SCRATCH created /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-conj
REF 2486e9c = 2486e9c32e8e1a7e3ac3f31cb756800019905001
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 2486e9c32e8e:pyproject.toml
FILE scripts/conjuncts.py sha256 eb824d58617c73babd712e5f65407db5a3488ecd89456ee1a20339a2ba837a46 == 2486e9c32e8e:scripts/conjuncts.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 2486e9c32e8e:tests/conftest.py
FILE tests/test_conjuncts.py sha256 7d14a4751e9573288a7e427319723e3b650c64df3cd4ab70858948048a91cfa6 == 2486e9c32e8e:tests/test_conjuncts.py
CLEAN 0 lines
SELECT tests/test_conjuncts.py
ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-conj/tmp87pualay/pyc-base-admxqcno
BASE exit 0 | 88 ids | 2486e9c32e8e | 88 passed, 0 skipped
x1 SURVIVED | 0 failed of 88 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-conj/tmp87pualay/pyc-0-ef4rjy1h
RESTORED scripts/conjuncts.py sha256 eb824d58617c
x4 SURVIVED | 0 failed of 88 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-conj/tmp87pualay/pyc-1-ula2bk0z
RESTORED scripts/conjuncts.py sha256 eb824d58617c
x2 SURVIVED | 0 failed of 88 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-conj/tmp87pualay/pyc-2-pclkikic
RESTORED scripts/conjuncts.py sha256 eb824d58617c
ROWS 3
exit 0
```
Mutant base: 88 ids at 2486e9c32e8e
Mutant rows: 3

| Id | File: anchor -> replacement (04 Tests step 3) | Result | Failed ids | 04 expected |
|---|---|---|---|---|
| x1 | scripts/conjuncts.py: `f"(?:{h})" for h ...` -> `f"(?:{h[:-2]})" ...` | SURVIVED | none | SURVIVED |
| x4 | scripts/conjuncts.py: `node.lineno` -> `node.end_lineno` in the window test | SURVIVED | none | SURVIVED |
| x2 | scripts/conjuncts.py: `if i > starts[-1] and inside]` -> `... + 1 and inside]` | SURVIVED | none | SURVIVED |

Run P2 (01:02:44 to 01:02:49 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-144-r1-jm_ki8cp/pyc-nfgdo09z python3 scripts/mutants.py --ref 2486e9c --rows /home/claude/scratch/i2-144-r1-jm_ki8cp/rows/parent-agent.json --paths tests/test_agent_tools.py --scratch /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-agent --timeout 300` (the last `exit` line was appended by the shell):
```
SCRATCH created /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-agent
REF 2486e9c = 2486e9c32e8e1a7e3ac3f31cb756800019905001
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 2486e9c32e8e:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 2486e9c32e8e:tests/conftest.py
FILE tests/test_agent_tools.py sha256 025a4afe9e28d8d71bae84a75eb05c0dce4be13fb489f5aa199b73403be638c6 == 2486e9c32e8e:tests/test_agent_tools.py
CLEAN 0 lines
SELECT tests/test_agent_tools.py
ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-agent/tmp0t8y3e91/pyc-base-k4xppi3k
BASE exit 0 | 230 ids | 2486e9c32e8e | 230 passed, 0 skipped
K5a SURVIVED | 0 failed of 230 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-agent/tmp0t8y3e91/pyc-0-dow34_s4
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
K5b SURVIVED | 0 failed of 230 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-agent/tmp0t8y3e91/pyc-1-vh4b5wew
RESTORED tests/test_agent_tools.py sha256 025a4afe9e28
ROWS 2
exit 0
```
Mutant base: 230 ids at 2486e9c32e8e
Mutant rows: 2

| Id | File: anchor -> replacement (04 Tests step 3) | Result | Failed ids | 04 expected |
|---|---|---|---|---|
| K5a | tests/test_agent_tools.py: `len(paras) == 1` -> `len(paras) % 2 == 1` | SURVIVED | none | SURVIVED (I2 measures) |
| K5b | tests/test_agent_tools.py: `if p.startswith(prefix)]` -> `...][:2]` | SURVIVED | none | SURVIVED (I2 measures) |

Run P3 (01:02:52 to 01:03:22 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-144-r1-jm_ki8cp/pyc-nfgdo09z python3 scripts/mutants.py --ref 2486e9c --rows /home/claude/scratch/i2-144-r1-jm_ki8cp/rows/parent-pipe.json --paths tests/test_pipeline_check.py -k "test_added_" --scratch /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-pipe --timeout 400` (the last `exit` line was appended by the shell):
```
SCRATCH created /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-pipe
REF 2486e9c = 2486e9c32e8e1a7e3ac3f31cb756800019905001
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 2486e9c32e8e:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == 2486e9c32e8e:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 2486e9c32e8e:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 490f48cd5e752416e06678eaeb3610abde91e317a83b734bb2ffd52ab103a181 == 2486e9c32e8e:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k test_added_
ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-pipe/tmp4ctrqc_6/pyc-base-_d_h_a2v
BASE exit 0 | 64 ids | 2486e9c32e8e | 64 passed, 0 skipped
A-name SURVIVED | 0 failed of 64 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-pipe/tmp4ctrqc_6/pyc-0-n0bsm_x5
RESTORED scripts/check_pipeline.py sha256 defc5957a485
A-fieldfirst SURVIVED | 0 failed of 64 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-pipe/tmp4ctrqc_6/pyc-1-8ajnfsca
RESTORED scripts/check_pipeline.py sha256 defc5957a485
K6c SURVIVED | 0 failed of 64 ids | ENV True /home/claude/scratch/i2-144-r1-jm_ki8cp/mut-p-pipe/tmp4ctrqc_6/pyc-2-q6io5o_k
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 3
exit 0
```
Mutant base: 64 ids at 2486e9c32e8e
Mutant rows: 3

| Id | File: anchor -> replacement (04 Tests step 3) | Result | Failed ids | 04 expected |
|---|---|---|---|---|
| A-name | scripts/check_pipeline.py: `CC_144_PROBE` block with `print(msg)` before the ls-tree loop | SURVIVED | none | SURVIVED |
| A-fieldfirst | scripts/check_pipeline.py: `CC_144_PROBE` block with `print(f"{'ADDED'}: ...")` before the ls-tree loop | SURVIVED | none | SURVIVED |
| K6c | scripts/check_pipeline.py: `CC_144_PROBE` `print(f"{ref}: probe")` after the `{ref}: k =` print line | SURVIVED | none | SURVIVED (I2 measures) |

Result: all 10 build rows are KILLED by the test 04 names (B1-B3), and all 8 parent rows SURVIVED (P1-P3). Every run printed `BASE exit 0` and exit 0, and every row had the same ids as its BASE.

Files changed this round, counted by command (item 123). This run was made in this checkout before the build commit fef4117, so the 4 build files were still uncommitted:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M scripts/check_pipeline.py
 M tests/test_agent_tools.py
 M tests/test_conjuncts.py
 M tests/test_pipeline_check.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
4
```
All 4 paths are from this round. After the build commit, the same two commands print `git exit 0` and `0`, so no path is left over outside work/ and logs/. Log field: `4 files changed`.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 2486e9c fef4117 -- ccbot/ config/` is empty; files changed: scripts/check_pipeline.py (docstring only), tests/test_agent_tools.py, tests/test_conjuncts.py, tests/test_pipeline_check.py, work/144/05-build-report.md)

## Deviations from plan
1. Mutant id `m3'` is run as `m3prime`. The runner accepts only ids that match `[A-Za-z][A-Za-z0-9_.-]*` (scripts/mutants.py `ROW_ID`), and `'` is not allowed. The row, its anchor, its replacement and its expected killer are the same as 04's m3'.
2. K6c anchor. 04 step 3 quotes the anchor line as ending in `{more})"`, but the real line ends in `{more})")`, with the closing paren of `print(`. Inserting the probe right after 04's quoted string would put it inside the print call. The pre-run `compile()` check gave `SYNTAX invalid syntax (check_pipeline.py, line 2403)`, at both fef4117 and 2486e9c. 04 says to "insert after the anchor line", so the row uses the whole line (04's string + `)`) as the anchor, which occurs once at both shas. The inserted lines are 04's, unchanged. A1 or I3 can re-run it from /home/claude/scratch/i2-144-r1-jm_ki8cp/rows/build-pipe.json.
3. 04 Tests step 5 says `python3.11 -m py_compile`. i2-builder.md says `py_compile` writes a `.pyc` whatever `-B` says and that syntax must be checked with the builtin `compile()`, as `tests/test_safety.py::test_every_py_compiles_on_oldest_python` does. So the 4 files were compiled with `compile()` under python3.11. That is the same syntax check without writing bytecode.
4. HEAD moved during the round. 143's A1 commit 0b5114a (another agent) landed on top of the build commit fef4117. The build commit's first parent is still 2486e9c, the commit 04 names, so the parent-commit clause compares against 2486e9c. The I2 log and test-part commit go on top of 0b5114a. 0b5114a touched none of the 4 build files: they hash equal in the runs above, and every mutant run was pinned to `--ref fef4117`.
5. 04 Guardrail tests say the 13 prints sit at L2338-2405 (read 2026-12-09). At the build they are at L2354-2404, inside `added_report`, which starts at L2338. This is not a code change: the line numbers in 04 are the function span.

Recurring issues checked (item 013), against this build. The open and ESCALATED entries in logs/recurring-issues.md are RI-001 (ESCALATED), RI-014 (OPEN) and RI-017 (OPEN):
RI-001: ESCALATED, unchanged. Every count 144 relies on is measured at the build: 13 prints = 10 literal + 1 usage + 2 ref-first and 0 unknown, on 3.11 and 3.13; 8 clauses = 8 guards; 6 new ids from `--collect-only`. Nothing is claimed as "always".
RI-014: OPEN, not touched. No git walk or clone-depth logic changed. The parent check_pipeline output has no shallow, single-branch or no-git line.
RI-017: OPEN, checked. This 05 has no HTML comment. Its code fences are paired: 26 fence lines in the generated test section, all opened and closed. `check_pipeline.py` reads the 05 Mutant markers (see I3's step 2 run).
RI-002: GUARDED. 144 closes the 133/134 survivors named in its request. Every print shape is classified, and an unknown one, a no-arg print or a `None` docstring fails with a reason. Nothing is skipped (C2).
RI-006: GUARDED. Each `Mutant rows:` and `Mutant base:` value is copied from its fenced runner line (generated by /home/claude/scratch/i2-144-r1-jm_ki8cp/gen05.py, which asserts each table's row count against ROWS and each row's result against the runner line).
RI-008: GUARDED. All 4 files compile on 3.11 with `compile()`. 3.10 is not checked (not installed).
RI-009: GUARDED. Every mutant ran in the runner's own detached worktrees under the scratch dir, and the parent check ran in a detached worktree. Nothing was stashed.
RI-012: GUARDED. 144 adds the anchored negative text check (`refuse_anchor`) and the exact shape list.
RI-015 / RI-016: GUARDED. Every run has the item-107 env line, `BASE exit 0`, the same ids in every row, and `--ref` set to the commit that holds the build and 05.
RI-003, RI-004, RI-005, RI-007, RI-010, RI-011, RI-013, RI-018: checked; not affected. 144 changes no calendar, worked example, threshold, scope or step file, branch diff, real-data report or probe baseline. No `UNTRACKED CHANGE:` entry at the build.

`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
