# 05 Build report - 133
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b

Inside it: `pyc-nhzp1ccs` (bytecode prefix for every run), `base` (detached worktree at the parent 98c1694 for the baseline suite), `pre` (detached worktree at 98c1694 with only the new tests/test_conjuncts.py copied in, for the "pins bind" proof), `c125.py` (`git show 78ee5ad:scripts/conjuncts.py`), `gen_rows.py`, `rows.json`, `rows_meta.json`, `runs` (the mutant runner's `--scratch`).

## Changes made (file: what changed)
- `scripts/conjuncts.py`: new helper `_last_run_rows(cp, rows)` placed just above `coverage`, body exactly as 04 Files 1 (opener = the two `check_pipeline.RUN_HEADING` values each in `(?:...)` joined by `|`; `starts` = "out" rows matching it with `re.match`; no opener -> all rows; else `cp._section_flags(rows, opener)` and the rows after `starts[-1]` that are inside). `coverage` iterates `_last_run_rows(cp, cp._md_lines(text)[0])`; nothing else in `coverage` changed. Module docstring rule h rewritten as 04 says (last run section per md, `### ` does not close, rows/`equivalent:` lines elsewhere neither cover nor count as UNKNOWN, each round's run section repeats the full table and `equivalent:` lines, a no-opener md is read whole, a row starts with `|` with or without a space). Known gaps gains "an md with no run heading is read whole, so a non-template md is not round-scoped (item 133)". Rule c7 text unchanged.
- `tests/test_conjuncts.py`: appended block (no existing test changed): `test_a1_window_on_multiline_test_node` [3-3, 7-7, 2-2, 6-6], `test_a2_bare_namedexpr_constant_binop_tests`, `test_k24_no_space_row_covers` (comment `# kills a1-pipe-space`), `test_b1_round_scope` [i, i-06, ii, iii, iii-b, iv, v-fence, v-indent, vi, vii, viii]; each with the whole expected tuple 04 gives.

File count (step 4), run in the main checkout BEFORE the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"   # 01:17:25 UTC, HEAD 4a78170782c0
 M scripts/conjuncts.py
 M tests/test_conjuncts.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
2
```
Both listed paths were made by this round; no other path is listed. Matches 04 (`2 files planned`).

<!-- build part; test output, mutants and measurements follow after the build commit -->
