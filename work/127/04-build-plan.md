# 04 Build plan - 127
Fit verdict: FIT WITH CHANGES

Fit check (I1, 2026-11-29, branch daily-fixes/2026-11-29). This is process tooling only. It does not touch ccbot/, config/, the strategy, orders, the broker or the ticker screen, so the ~$3k account and the 001 rules are not affected, and no rule the person follows changes. I re-read every line 03 cites against the branch and found no drift:
- scripts/check_pipeline.py: L1930 `_PATHSPEC_ENV`; L2012-2020 the `added_report` docstring (L2014 holds "(item 117)` line"); L2035-2038 the env presence loop; L2039-2043 the pre-check.
- tests/test_pipeline_check.py: L7222-7226 `test_added_docstrings`; L7407 `PATHSPEC_ENV_IDS`; L7456-7464 the env test with value `"1"`; L7467-7471 the table test; L7524-7532 the real-path test with no `ids=`.
- Grep outside work/ for "item 117)` line": scripts/check_pipeline.py L2014 is the only code hit (the other is A1's audit text). Grep for "item 117 or 121", "colon-inside" and "any_value": 0 hits, so nothing is built yet and nothing clashes.
- Other items: 124, 125, 128 and 130 may edit the same two files. Builds run one at a time, so this plan covers only 127's hunks. Each hunk sits in the 117/121 block (L2012-2043, L7222-7226, L7456-7532).

The change (C1): 03 step 2 pins the docstring text, but nothing pins its claim that every guard prints item 117 or 121. That claim rests only on R3's hand count (Self-check row 1: 8 of 8). R-121 says a clause no fixture speaks about gets one. So I add one assert to `test_added_docstrings`, with 0 new ids. Every mutation of an existing print site is already killed by the exact-output tests. What the new assert adds is that a future guard with a new item number fails the test until the docstring is updated.

## Extra research (with sources)
1. pytest builds ids for strings from their "usual string representation" (https://docs.pytest.org/en/stable/example/parametrize.html). Without explicit ids, the new values would give the ids `a:b.txt` and `""`. The first puts a `:` inside a node id, next to the `::` separator. The second would be hard to select with `-k`. So 03's explicit `ids=["scripts", "tests", "colon-inside"]` and `ids=["zero", "empty"]` are required, not just neat. Since `scripts` and `tests` are listed explicitly, the two old ids keep their names (121/05 L155-156).
2. I counted the print sites in `added_report` (L2033-2078, read 2026-11-29). 9 `print` calls end in `(item N)`: L2033 117, L2037 121, L2042 121, L2046 117, L2050 117, L2053 117, L2058 117, L2061 117, L2065 117. The set is {117, 121}. 03 counted 8 guard sites. The 9th, L2065 "0 open branches", is not a guard but prints 117, so the set is the same. The ref lines L2071, L2076 and L2078 carry no item. C1 pins this set.
3. The module already does `import ast` (tests L2). `_cp()` imports scripts/check_pipeline.py by path (L1273-1276). C1 parses the source file with `ast` and does not call `inspect`. So it does not depend on `__doc__` (safe under `-OO`) or on how the module was imported.
4. Edge case R3 did not raise: `monkeypatch.setenv(var, "")`. pytest stores the value in `os.environ` unchanged (03 row F28). On Linux CPython calls `putenv` with an empty value, and the name stays in `os.environ`. The `[empty]` id's unmutated pass in I2's run is the measured proof, as 03 step 4 already asks.

## Files to create/change
1. scripts/check_pipeline.py: `added_report` docstring only (03 step 2). In L2014, replace "prints one `ADDED: ... not computed (...) (item 117)` line, exit 1:" with "prints one `ADDED: ... not computed (...) (item 117 or 121)` line, exit 1:". Re-wrap the docstring only if needed; the pin is whitespace-normalised. No executable line changes.
2. tests/test_pipeline_check.py, four hunks:
   a. Near D117/U117 (L6888-6893) or at the top of the 121 block (L7405): add the constant `A127 = "prints one `ADDED: ... not computed (...) (item 117 or 121)` line, exit 1"` (03 step 2, word for word, written as a Python double-quoted string).
   b. `test_added_docstrings` (L7222-7226):
      - Add `assert A127 in " ".join(cp.added_report.__doc__.split())` (03 step 2).
      - C1: parse `(REPO / "scripts/check_pipeline.py").read_text(encoding="utf-8")` with `ast.parse`. Find the top-level `FunctionDef` named `added_report`. For every `ast.Call` whose `func` is `Name("print")`, join the `str` `Constant` values of its first argument (the parts of a `JoinedStr`, or a plain `Constant`). Implicit string concatenation, as at L2041-2042, is already one node after parsing. Collect `re.findall(r"\(item (\d+)\)$", text)`. Assert the set equals `{"117", "121"}`, and that at least 8 calls matched, so an empty walk can't pass.
      - New docstring: "D-117 in added_hits' docstring, U-117 in the module docstring and A-127 in added_report's docstring (whitespace-normalised); every `(item N)` that added_report prints is 117 or 121, as A-127 says (item 127, C1)."
   c. `test_added_real_path_args_pass_precheck` (L7524-7532), 03 step 3:
      - Parametrize becomes `["scripts", "tests", "a:b.txt"], ids=["scripts", "tests", "colon-inside"]`. The body is unchanged.
      - New docstring: "04 C2 (Feasibility): the two args of the 8 logged uses, and `a:b.txt` (a `:` not at position 0, which git reads as part of a literal path: pathspec.c parse_element_magic; item 127), get past the pre-check to the branch read."
   d. Right after `test_added_pathspec_env_table_matches_tuple` (after L7471), under the comment `# Item 127: "any value" pin for the pathspec env loop (RI-012, A1 E-2).`, add the new test `test_added_pathspec_env_any_value_not_computed` exactly as 03 step 4 gives it:
      - `@pytest.mark.parametrize("value", ["0", ""], ids=["zero", "empty"])`.
      - Body: `_no_env121(monkeypatch)`, `monkeypatch.setenv("GIT_LITERAL_PATHSPECS", value)`, `monkeypatch.setattr(cp, "_git", _raise_git)`, `cp.main(["--added", CALLS, "--", "calls.txt"]) == 1`, and stdout exactly `"ADDED: not computed (GIT_LITERAL_PATHSPECS set) (item 121)\n"`.
      - Docstring: 03 step 4's text, word for word.

No other file changes: no template, agent file, config or ccbot/.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

I2 runs these checks in order and pastes each output as printed:
1. Before the build, on the branch head: the selection `-k "test_added_ or census or research_handoff or repo_paths"`, to get the pre-build collected count (from pytest's line, never typed).
2. Measurements:
   - `git ls-files | grep -c ':'` (expect 0).
   - `env | grep -c PATHSPECS` (expect 0).
   - At the repo root, `git ls-files -- ':(top)scripts' | wc -l` four times: with the variable unset, with `GIT_LITERAL_PATHSPECS=0`, with `GIT_LITERAL_PATHSPECS=` (empty) and with `GIT_LITERAL_PATHSPECS=1`. Expect the same n > 0 for the first three and 0 for `=1`. This backs the git clause of the step 4 docstring. A different result is a Deviation, and 03 goes back to R3, because the docstring text is fixed word for word (item 119).
   - `git --version`.
3. After the build:
   - `git diff <base>..<build> --stat` names only the 2 files.
   - The scripts/check_pipeline.py hunk is the docstring only.
   - `grep -c "(item 117)\` line" scripts/check_pipeline.py` = 0.
   - `test_git_call_census` passes unchanged (0 new `_git`/`_git_ok` sites).
4. The full suite, with its pytest line as printed. Then `python3.11 -m py_compile scripts/check_pipeline.py tests/test_pipeline_check.py` (RI-008).
5. The mutant table on the build, same selection. Every run sets PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX and pastes the `True <pyc dir>` env line (RI-015). The BASE row is the unmutated build: exit 0, and the same collected ids as every mutant row (RI-016). The BASE count must equal the step 1 count + 3, both read from pytest.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Step 1: build base, touch only the docstring and the 121 test block, new test after the table test under `# Item 127` | Files 1, 2a-2d; Tests and checks 3 (diff --stat, docstring-only hunk, census) |
| Step 2: docstring "(item 117 or 121)", `A127` constant and assert, test docstring | Files 1, 2a, 2b (the docstring adds C1's clause); MDOC row |
| Step 2 Feasibility: 8 of 8 guard sites print 117 or 121 | C1 assert in 2b (set == {117, 121}, at least 8 calls; I1 count 9 with L2065); MNEW row |
| Step 3: `a:b.txt` with `ids=[scripts, tests, colon-inside]`, new docstring | Files 2c; I-colon-anywhere and colon-p1 rows; MG-colon and MG-dir re-runs |
| Step 3 Feasibility: 0 tracked names with `:` | Tests and checks 2 (`git ls-files \| grep -c ':'`); the fixture is pure, so a tracked `a:b.txt` would not change the result. `test_repo_paths_have_no_pathspec_trigger` still pins the leading-`:` and glob shapes |
| Step 4: new `test_added_pathspec_env_any_value_not_computed`, `zero`/`empty`, code unchanged | Files 2d; A-truthy, A-nonempty, A-notzero, A-gitbool rows |
| Step 4 Feasibility: 0 repo files set PATHSPECS; runner env count 0; live git n | Tests and checks 2 (env count and the 4 ls-files runs) |
| Step 5: suite, py_compile, mutant table with BASE and env line | Tests and checks 4-5 |
| OQ1 keep "any value" (git-reading alternative not built) | Followed: code unchanged; the step 4 docstring says the over-refusal is on purpose. The alternative stays the person's choice (a new item if chosen) |
| OQ2 shape (iii), one variable, 2 values | Files 2d |
| OQ3 explicit ids | Files 2c (Extra research 1 shows they are needed) |
| OQ4 docstring pin in the existing test, 0 new ids | Files 2b |
| OQ5 host test docstring clause | Files 2c |
| OQ6 117 diff-env fixture `"x"` | DROPPED: out of scope per 03; left to A1 as a possible EFFICIENCY follow-up |
| Missing inputs row 1 (env var any value) | Files 2d plus the existing `"1"` ids |
| Missing inputs row 2 (non-leading `:` path) | Files 2c (passes the pre-check). The later "matches no file in HEAD" refusal is already pinned by 117's tests and A1's live run |
| Missing inputs row 3 (`__doc__` stripped under -OO) | The 2b assert raises on `None.split()` (fails, never passes). The C1 half reads the source file, so it is unaffected |

No correction sections in 03. No 001 rule text changes (no slack, tolerance or cap).

## Guardrail tests
- Feasibility: guard print sites carry item 117 or 121 (03 step 2, 8 of 8; I1 count 9 of 9 with L2065) → `test_added_docstrings` (C1 assert, set and at least 8).
- Feasibility: a non-leading-`:` path passes the pre-check (1 of 1 fixture; 8 of 8 logged uses) → `test_added_real_path_args_pass_precheck[colon-inside]`, `[scripts]`, `[tests]`.
- Feasibility: the env loop refuses any value (2 of 2 new values, plus 4 `"1"` ids) → `test_added_pathspec_env_any_value_not_computed[zero]`, `[empty]`; `test_added_pathspec_env_not_computed[*]`.
- Missing inputs: `GIT_*_PATHSPECS` set to `0` or `""` → `test_added_pathspec_env_any_value_not_computed[zero]`, `[empty]`. `added_report.__doc__` absent → the 2b assert errors under -OO (no separate test; the C1 half still runs on source).
- Compound checks:
  - Pre-check, scripts/check_pipeline.py L2040 (`p.startswith(":") or any(c in p for c in "*?[\\")`), two conjuncts:
    - MG-colon (`startswith(":")` dropped) fails glob_or_magic `[top]`, `[exclude]`.
    - MG-dir (121) fails `[scripts]`, `[tests]`.
    - The new negative edge: I-colon-anywhere (`":" in p`) fails `[colon-inside]`; colon-p1 (`or ":" in p[1:]` added) fails `[colon-inside]`.
  - Env loop, L2036 (`var in os.environ`):
    - A-truthy fails `[zero]` and `[empty]`.
    - A-nonempty fails `[empty]`.
    - A-notzero fails `[zero]`.
    - A-gitbool fails `[zero]` and `[empty]`.
    - MP-icase (121, one name dropped from the tuple) is re-run; it fails its `test_added_pathspec_env_not_computed[GIT_ICASE_PATHSPECS]` id and the table test.
  - Docstring L2014: MDOC (back to "(item 117)` line") fails `test_added_docstrings` only.
  - C1: MNEW (a new guard `if paths == ["\0"]:` + `print("ADDED: not computed (x) (item 130)")` + `return 1` inserted before the branch read; no fixture passes `"\0"`) fails `test_added_docstrings` only.
- Info rows: the live `git ls-files -- ':(top)scripts'` runs (unset, `=0`, `=`, `=1`) → the step 4 docstring clause "which git itself reads as off". A result that contradicts it is a Deviation, and 03 goes back to R3 (item 119).
- Guard flags: n/a. No flag tuple is added or changed; `_PATHSPEC_ENV` is unchanged and its table test still holds.
- Mutant ids: MDOC, MNEW, I-colon-anywhere, colon-p1, A-truthy, A-nonempty, A-notzero, A-gitbool, MG-colon, MG-dir, MP-icase (plus BASE). The count is copied from the runner's ROWS line, never typed.

## Expected result
- 3 new ids: `test_added_real_path_args_pass_precheck[colon-inside]`, `test_added_pathspec_env_any_value_not_computed[zero]` and `[empty]`. The assert in `test_added_docstrings` adds 0 ids.
- `[scripts]` and `[tests]` keep their names.
- The full suite passes, with the pre-build total + 3 from pytest's line.
- py_compile on 3.11 is clean.
- Every mutant row fails exactly the ids listed above; there are no survivors. The A1 E-1 survivor (I-colon-anywhere) and the E-2 survivor (A-truthy) are now killed by named tests (request "Done looks like").
- No runtime behaviour changes: the only edit in scripts/check_pipeline.py is the docstring.

## Recurring issues checked
- RI-001 (ESCALATED): every filter or window in the plan has a dated, non-zero count with a pinning test (Guardrail tests, Feasibility). The docstring's 8 of 8 is now pinned by C1, not just hand-counted.
- RI-002 (GUARDED): nothing is defaulted. Any env value fails closed, and a stripped docstring fails the test.
- RI-004 / RI-005: I re-derived each mutant's failure set from the code at L2036/L2040 (matches 03 Self-check rows 3-6).
- RI-006: no typed totals. Counts come from pytest and the ROWS line.
- RI-008: py_compile on 3.11 in Tests and checks 4.
- RI-009: hunks placed in the 117/121 block; only 127's edits.
- RI-010: log line below, written via `--log` by the orchestrator.
- RI-012: colon-inside is the embedded-pattern negative for the short-pattern pre-check.
- RI-014 (OPEN): the new ids stub git; C1 reads a file only. The live git runs are measurements, not tests.
- RI-015 (GUARDED) and RI-016 (OPEN): env line per run and a BASE row with the same collected ids.
- RI-003, RI-007, RI-011, RI-013: checked, not touched.

Log fields: FIT WITH CHANGES | 2 files planned
