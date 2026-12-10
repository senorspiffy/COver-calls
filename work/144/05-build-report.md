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
