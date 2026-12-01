# 05 Build report - 134
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-134-r1-6_n1xwl2

Inside it: `pyc-570zgmqz` (bytecode prefix for every run), `base-suite.txt` (baseline full suite at the parent 2607768), `rows.json` (04's rows, exact), `runs` (the mutant runner's `--scratch`), `build-suite.txt` (full suite after the build). No worktree of my own; the runner makes its own inside `runs`.

## Changes made (file: what changed)
- `tests/test_agent_tools.py`: the block in 04 Files 1, inserted word for word directly after `test_no_unprobed_label` (after the line `assert "not checked" not in text, ...`) and before `SIX = `, with two blank lines between top-level items: helper `_doc_paragraph(doc, prefix)`, dict `OPEN_CLASS_PINS` (4 pins), `test_open_class_wording_pinned` (parametrized over the 4 pins), `test_doc_paragraph_pick_one`, dict `DOC_PICK_REFUSED` (none, two, inside), `test_doc_paragraph_pick_refuses`. No other line changed. The module docstring, CASES and the parser are unchanged.

File count (step 4), run in the main checkout BEFORE the build commit (01:40:16 UTC, HEAD 260776880d96):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M tests/test_agent_tools.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
1
```
The one listed path was made by this round; no other path is listed. Matches 04 (`1 files planned`).

## Connectivity check
- [x] every new function/rule is used: `_doc_paragraph` is called by `test_open_class_wording_pinned`, `test_doc_paragraph_pick_one` and `test_doc_paragraph_pick_refuses`; `OPEN_CLASS_PINS` and `DOC_PICK_REFUSED` feed the two parametrize decorators and are read in the test bodies. All 8 new ids are collected and pass (Test output, step 2).
- [x] every input has a source, every output has a consumer: the input is the module `__doc__` (and the synthetic strings in the test file); the output is a pass/fail of the suite, read by I2/I3/A1 and the mutant runner.
- [x] every branch ends in a defined result: `__doc__` missing (-OO) -> named AssertionError `module docstring missing (run without -OO)` (step 3, 4 failed); 0 or 2+ paragraphs starting with the prefix -> named AssertionError `<n> module docstring paragraphs start with ..., not 1 (item 134)` (pinned for 0 and 2 by `test_doc_paragraph_pick_refuses`); phrase gone -> named AssertionError naming the prefix and the phrase. No branch passes silently.
- [x] no leftover TODOs or unused files: the diff's added lines hold no `TODO`; no scratch file is in the repo (`git status --porcelain` lists only ` M tests/test_agent_tools.py` before the commit).

Missing-data policy (item 014): `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` -> `38`; none is new or changed (`git diff --stat -- ccbot/ config/` printed nothing). The same pattern on the added lines of tests/test_agent_tools.py (plus `TODO`, `: float = `, ` > `, ` < `) matched one line, the `_doc_paragraph` docstring: `or 0` is the tail of "for 0" in the prose "(pinned for 0 and 2)", not code. No dataclass field was added. The only new order test is `len(paras) == 1` (two ints, never NaN).
