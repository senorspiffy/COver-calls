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
This run made the one listed path (the `SIX` fix); no other path is listed. Across the item (`git diff --stat 2607768`) the only file changed outside work/ and logs/ is tests/test_agent_tools.py, which matches 04 (`1 files planned`).

## Connectivity check
- [x] every new function/rule is used: `_doc_paragraph` is called by `test_open_class_wording_pinned`, `test_doc_paragraph_pick_one` and `test_doc_paragraph_pick_refuses`. `OPEN_CLASS_PINS` and `DOC_PICK_REFUSED` feed the two parametrize decorators and are read in the test bodies. All 8 new ids are collected and pass (Test output, step 2).
- [x] every input has a source, every output has a consumer: the input is the module `__doc__` (and the synthetic strings in the test file). The output is a pass or fail of the suite, read by I2, I3, A1 and the mutant runner.
- [x] every branch ends in a defined result: `__doc__` missing (-OO) -> named AssertionError `module docstring missing (run without -OO)` (step 3, 4 failed). 0 or 2+ paragraphs starting with the prefix -> named AssertionError `<n> module docstring paragraphs start with ..., not 1 (item 134)`, pinned for 0 and 2 by `test_doc_paragraph_pick_refuses`. Phrase gone -> named AssertionError naming the prefix and the phrase. No branch passes silently.
- [x] no leftover TODOs or unused files: the item's added lines hold no `TODO`, and no scratch file is in the repo (the porcelain listing above shows only tests/test_agent_tools.py).

Missing-data policy (item 014): `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` printed `38`. None of those hits is new or changed: `git diff --stat 2607768 -- ccbot/ config/` printed nothing. I also ran the same pattern on the item's added lines of tests/test_agent_tools.py, adding `TODO`, `: float = `, ` > ` and ` < `. It matched one line, the `_doc_paragraph` docstring: `or 0` there is the tail of "for 0" in the prose "(pinned for 0 and 2)", not code. No dataclass field was added. The only new order test is `len(paras) == 1`, which compares two ints and is never NaN.
