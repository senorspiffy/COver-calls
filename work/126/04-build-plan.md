# 04 Build plan - 126
Fit verdict: FIT WITH CHANGES

I1 has no shell, so it ran no test, PyYAML call, pip or git command. Repo facts were read with Read/Grep on branch daily-fixes/2026-11-29 (2026-11-29/30) and are cited as path:line. Builds run one at a time. 126 touches only tests/test_agent_tools.py. I2 makes its own scratch dir with the i2 mkdtemp command (`prefix="i2-126-r<round>-"`). The 6.0.1 venv, the probe, the runner, every pyc dir and the mutant worktree all go inside that dir and nowhere else.

Recurring issues checked (item 013; logs/recurring-issues.md read first):
- RI-001 (ESCALATED): every selector has a dated, non-zero count that a test pins (Guardrail tests, Feasibility).
  - kp/kf ids in CASES: 5 today (I1 Grep `\bk[pf]\d+_`, L786-L790, plus 5 docstring hits L118-L126) → 14 after the build. Pinned by `test_known_disagreements_named` (`assert pinned`, `named == pinned`) and by K1/K2.
  - "not checked" in the normalised `__doc__`: 3 today (I1 multiline Grep `(?i)not\s+checked`: L46, L63, L64, and no wrapped hit) → 0 after the build. Pinned by `test_no_unprobed_label` and U1/U2.
  - `ag` ids: 0 today → 6 after the build (I1 Grep `"ag\d`: 0 hits).
  - Probe rows: 35, listed one by one in 03.
  - The plan says "every" only together with a count.
- RI-014 (OPEN): no git, clone or check_pipeline path changes. Not applicable.
- RI-016 (OPEN): every mutant row runs in I2's scratch worktree. Each row has a sha256 check that the file equals the build file, and the runner has a BUILD (unmutated) run with exit 0. Change 2 below corrects 03's "same collected ids as every row": K2 and K3 rename one parametrized id each. A kill counts only for a failed id that passed in BUILD.
- RI-002 (GUARDED; 126 is a near miss, not counted): no loader verdict is assumed. A missing verdict, a non-`yaml.YAMLError` raise or a missing version line stops the build (03 D-P). A missing `__doc__` fails closed. Change 3 adds the measured -OO run (C-OO) for both guards.
- RI-004/RI-005: I1 re-traced kf2, kf3, kp7, ag4 and H-3 against the code at L295-L434 (`_node`, `_frontmatter_error`) and L139-L148 (VALUE_START_RE, KEY_RE, AFTER_CLOSE_RE). Each agrees with 03 Self-check rows 1, 2, 6, 10 and 11. The expected counts below are re-derived: F0 + 15, F0 + 16, and 1 failed per mutant row.
- RI-006 (GUARDED): `MUTANT_ROWS_FROM = 124` (scripts/check_pipeline.py L486), so 126's 05 needs a `Mutant rows:` marker, the table and the runner's fenced `ROWS <n>` line (templates/build-report.md L12-L13). The probe table and the C-OO result carry no marker. The plan lists mutant ids only and never types a total.
- RI-010 (GUARDED): the orchestrator writes the log line. This plan ends with the field text only.
- RI-012 (GUARDED): the new guard matches a fixed phrase over the whole normalised text, so it does not guess an error type. KNOWN_RE is unchanged, uses fullmatch on keys, and has both mismatch directions (K1, K2).
- RI-015 (GUARDED): every probe, mutant and C-OO run uses PYTHONDONTWRITEBYTECODE=1 (or `-B`) and a fresh pyc dir made by mkdtemp. 05 pastes the `True <pyc dir>` line. C-OO needs a prefix that no -O run has used (119/04 Extra research 2).
- Not applicable: RI-003 (no calendar), RI-007 (Scope FULL, every step runs), RI-008 (plain 3.10 syntax; `python3.11 -m py_compile` where available), RI-009 (this branch only; other items' uncommitted files are named in 05 and never touched), RI-011 (no branch diff), RI-013 (no realtest change).

## Fit check
- Account and strategy: test-only. There is no ccbot/, config/ or scripts/ change, so no $3k limit and no 001 rule applies. No rule the person follows (slack, tolerance, cap) changes, and no template or agent file changes. The real tree is unchanged: 7 agent files, 21 frontmatter lines, no parser change (03 F5).
- Existing code: nothing outside tests/test_agent_tools.py reads its docstring or CASES (I1 Grep `CASES|__doc__` over tests/: only L517-L822 in this file). `test_agent_tools_parser` (L794) parametrizes over `sorted(CASES)`, so the 15 new keys only add cases. The anchors are each present once: `"kk2_plain_on_open_item": (` at L784, directly before the `# Item 119:` comment at L785; `"kp4_block_blank_wider": (` at L790, directly before `}` at L791; `"""` + newline + `import re` at L129-L130. The constants that the AG/PINS blocks use exist: NO_KEY L506, UNCLOSED L498, AFTER L500, FLOW_AFTER L503, TOOLS L515. `_fm` (L493-L494) is `"---\n" + "\n".join(lines) + "\n---\nbody\n"`, so 03's step 1 equality assert holds by construction.
- Why "WITH CHANGES": I1 makes three plan changes before the build. They are not measured contradictions (D-P):
  1. **Where 6.0.1 comes from (orchestrator fact, 2026-11-29).** Only PyYAML 6.0.3 is installed system-wide. 03 step 1 (i) assumes `python3 -I` reaches a system 6.0.1, as in 119 (119/05 L52: /usr/lib/python3/dist-packages). That copy is no longer there. I2 must create a scratch venv inside its own scratch dir (Files 1). The version, the loader and the probe texts do not change; only the install location does.
  2. **RI-016 collected-ids rule.** K2 renames `test_agent_tools_parser[kf2_col0_item_after_plain]` to `[ag7_col0_item_after_plain]`, and K3 renames `[kp7_at_value]` to `[kf6_at_value]`. So 03 step 5's "the same collected ids as every row" cannot hold for those two rows. The runner rule becomes: each row collects BUILD's ids, except that for K2 and K3 exactly one named parametrized id is replaced by its renamed id. Each row's single failed id must be one that passed in BUILD (`test_no_unprobed_label` or `test_known_disagreements_named`).
  3. **C-OO**, a measured absent-case run for 03 Missing inputs row 6 (module `__doc__` under -OO, i1 step 1a). 03 states the result for both guards but plans no run that shows it.

## Extra research (with sources)
1. **6.0.1 has no CPython 3.13 wheel, so pip builds it from the sdist.** The PyPI 6.0.1 page lists the sdist PyYAML-6.0.1.tar.gz (uploaded July 18, 2023), and its wheel table covers CPython 3.6 through 3.12 only. The machine's python3 is 3.13 (119/05 L63: `/root/.local/lib/python3.13/...`). So `pip install PyYAML==6.0.1` builds from source here, and the build decides whether the libyaml extension exists. Source: https://pypi.org/project/PyYAML/6.0.1/ (WebFetch 2026-11-30).
2. **How to force a pure build.** In 6.0.1's setup.py, `ext_status` reads `os.environ.get('PYYAML_FORCE_{0}'.format(ext.feature_name.upper()))`, which is `PYYAML_FORCE_LIBYAML`.
   - A falsy value (`0`) skips the extension.
   - Unset means "build by default", and a failed compile falls back to pure Python with a warning.
   - `--without-libyaml` alone falls through to the env var, so it may not skip the build.
   - `package_dir={'': 'lib'}`, and `Extension('yaml._yaml', ['yaml/_yaml.pyx'])`. pyproject.toml requires `setuptools`, `wheel` and `Cython<3.0`.

   So `PYYAML_FORCE_LIBYAML=0` makes `__with_libyaml__` False on purpose, not by a lucky failed compile. The pure sources are under `lib/yaml/` in the sdist, which is the fallback in Files 1. Sources: https://raw.githubusercontent.com/yaml/pyyaml/6.0.1/setup.py and https://raw.githubusercontent.com/yaml/pyyaml/6.0.1/pyproject.toml (WebFetch 2026-11-30).
3. **Edge case R3 missed: the probe imports pytest.** The probe imports `agent_tools` and `_fm` from tests/test_agent_tools.py, which runs `import pytest` (L132) and `from conftest import REPO` (L134). conftest.py runs `import pytest` (L5) and needs only the stdlib otherwise. A fresh venv has no pytest, so run (i) would stop on an ImportError before any row printed. `--system-site-packages` is not a safe fix: it can put system or user-site 6.0.3 on the same path. The venv therefore installs `pytest` (unpinned, imported only for its decorators) next to PyYAML 6.0.1, with no system site packages. The probe prints `pytest.__version__` and `yaml.__file__`, and asserts that `yaml.__file__` is inside the venv. The test-result column does not depend on PyYAML, so pytest's version does not change it.

## Files to create/change
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).
This plan needs neither command, because it compares no other branch's text.

Order: Files 1 (venv, then the probe, scratch only), then the base counts F0 and S0, then 03 steps 2, 3 and 4, then C-OO, then step 5 (mutants), then step 6. The stop rules are 03 D-P's, word for word.

1. **Scratch only (no repo file): 6.0.1 venv and probe (03 map step 1, with change 1).**
   - Venv, inside I2's own scratch dir:
     - `python3 -m venv <scratch>/venv601` (no `--system-site-packages`).
     - `PYYAML_FORCE_LIBYAML=0 <scratch>/venv601/bin/python -m pip install --no-cache-dir --no-binary PyYAML "PyYAML==6.0.1" pytest`.
     - If pip fails TLS verification, read /root/.ccr/README.md and point PIP_CERT at /root/.ccr/ca-bundle.crt. Never disable verification. A proxy 403/407 is reported, not worked around.
     - Paste the pip output's last lines in 05.
   - Fallback, only if the sdist build fails:
     - `<scratch>/venv601/bin/python -m pip download --no-deps --no-binary :all: "PyYAML==6.0.1" -d <scratch>/dl601`, into a new empty dir.
     - Extract it with Python's tarfile using `filter="data"`, and pass `<extract>/PyYAML-6.0.1/lib` to the probe as an argument. The probe inserts it at `sys.path[0]` (no PYTHONPATH, since -I ignores it).
     - 05 says which route was used.
     - If both routes fail, stop: 03 Missing inputs row 1 ("6.0.1 not available"), with no docstring edit.
   - Run (i): `<scratch>/venv601/bin/python -I -B -X pycache_prefix=<fresh pyc dir> <scratch>/probe.py /home/claude/cover-calls venv601`. It must print `6.0.1 False`, a `yaml.__file__` inside `<scratch>/venv601` (or the fallback lib dir) and the `True <pyc dir>` line. The CSafe column reads "not measured (CSafeLoader absent, 6.0.1)".
   - Run (ii): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<fresh pyc dir> python3 <scratch>/probe.py /home/claude/cover-calls system`. It must print `6.0.3 True`. If it prints False, stop (03 Missing inputs row 3).
   - The probe body is exactly 03 map step 1 and the PROBE list: 35 rows; `fm` built from the args; assert `_fm(*args, TOOLS) == "---\n" + fm + "---\nbody\n"`; print `repr(fm)`, today's `agent_tools(...)`, and `loads <repr>` or `<ExceptionClass>` per loader. A raise that is not a `yaml.YAMLError` is printed as such and stops the build.
   - Output: the 05 probe table (row, repr, test result, predicted, three loader results, = or ≠). If any row is ≠, stop and send 03 back to R3 with the printout.
2. **tests/test_agent_tools.py** (planned file 1 of 1). Every anchor is found by its text and asserted to match once.
   - CASES (a): directly after the line starting `"kk2_plain_on_open_item": (` (L784) and before `    # Item 119:` (L785), insert 03's block AG word for word: the comment line and 6 entries.
   - CASES (b): directly after the line starting `"kp4_block_blank_wider": (` (L790) and before `}`, insert 03's block PINS word for word: 9 entries.
   - The `\x0c`, `\x85` and `\x01` escapes stay escapes in the source, so the file stays ASCII.
   - Module docstring: edits A, B, C1, C2 and C3, word for word from 03 step 3.
     - C1 is made only if run (i) printed 6.0.1 False and run (ii) printed 6.0.3 True.
     - Re-wrap only the 096, 104 and 119 paragraphs, at 77 columns or less, with each backtick span unbreakable. A kp/kf id is never split across a line (119/04 Extra research 3).
     - No backslash and no `"""` appears in the new text.
     - The sentences "That does not show that no other file PyYAML rejects passes." and every "This says nothing about what Claude Code does with such a file." are kept.
   - Test: directly after `test_known_disagreements_named` (it ends at L822 with the `kf entry expects a pass` assert), add `test_no_unprobed_label`, exactly 03 step 4's code, with two blank lines before and after.
   - No parser function, regex constant or other test changes.

## Tests and checks
Every run sets PYTHONDONTWRITEBYTECODE=1 (or `-B`) and a fresh mkdtemp pyc dir. 05 pastes the `True <pyc dir>` line per run.
- Base: after Files 1 and before any edit, I2 runs `python3 -m pytest tests/test_agent_tools.py` and the full `python3 -m pytest -q`. Their lines are F0 and S0, because other items share the branch.
- After step 2: `pytest tests/test_agent_tools.py` → `F0 + 15 passed`, 0 failed.
- After step 3 (docstring): still `F0 + 15 passed`. 05 shows, using `ast.get_docstring` on the file flattened with `" ".join(s.split())`:
  - each of the three edited paragraphs equals 03's text (A, B, and the 119 paragraph with C1-C3);
  - each of the 14 kp/kf ids occurs in `__doc__`, and `sorted(set(KNOWN_RE.findall(__doc__)))` has length 14;
  - `"not checked"` occurs 0 times in the lower-cased, flattened text;
  - no new text contains a backslash.
- After step 4: `F0 + 16 passed`, 0 failed.
- C-OO (I1 addition, change 3), in the scratch worktree:
  - Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<fresh pyc dir, never used by an -O run> python3 -OO -m pytest -p no:cacheprovider "tests/test_agent_tools.py::test_known_disagreements_named" "tests/test_agent_tools.py::test_no_unprobed_label"`.
  - Expected: `2 failed`, each with `module docstring missing (run without -OO)`.
  - Any other result contradicts text that 03 fixed, so it is a Deviation that sends 03 back to R3. 05 pastes the full pytest line.
- Mutants (03 step 5), in a `git worktree add --detach` worktree inside I2's scratch dir, with the built file copied in:
  - Each row is an exact before → after string, asserted to match once. The file is restored from bytes, with a sha256 check against the build file per row.
  - Failed ids are read from `--junitxml`.
  - Mutant ids: BUILD (unmutated, not a row), U1, U2, K1, K2, K3. The texts, failed ids and messages are 03 step 5's.
  - Each row gives exactly 1 failed and `F0 + 15 passed`:
    - U1, U2: `test_no_unprobed_label`.
    - K1: `docstring ids != CASES ids: ['kp5_c0_split_continuation']`.
    - K2: `... ['kf2_col0_item_after_plain']`.
    - K3: `kf entry expects a pass: kf6_at_value`.
  - Collected ids (change 2): BUILD exits 0. U1, U2 and K1 collect exactly BUILD's ids. K2 collects BUILD's ids with `test_agent_tools_parser[kf2_col0_item_after_plain]` replaced by `test_agent_tools_parser[ag7_col0_item_after_plain]`. K3 collects BUILD's ids with `[kp7_at_value]` replaced by `[kf6_at_value]`. The runner asserts these sets. Any other difference stops the runner with a named error.
  - The runner prints `ROWS <n>` in its fenced output, and I2 copies n onto `Mutant rows:` (template L12-L13).
  - A different failed set or message is a Deviation (paste the output). 0 failed on any row means stop and send 03 back to R3.
- Step 6: the full `python3 -m pytest -q` → `S0 + 16 passed`, with S0's skipped count and no new failure. `test_no_shell_agents_leave_commands_to_orchestrator` passes. 05's `Suite:` line is that last line as printed.
- Where python3.11 is available, `python3.11 -m py_compile tests/test_agent_tools.py` runs clean (RI-008).
- File count: from the repo root, `git status --porcelain --no-renames -uall -- . ':!work' ':!logs'` lists tests/test_agent_tools.py, plus any path another item left. 05 names any path this round did not make.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Map step 1: probe, 35 rows, two runs, version and env lines | Files 1 (changed: 6.0.1 comes from a scratch venv, Fit change 1; pytest in the venv, Extra research 3) |
| PROBE list (9 pin, 7 agreement, 19 info rows, predicted results and verdicts) | Files 1 (probe body word for word); Guardrail tests, Info rows |
| Map step 2: blocks AG (6) and PINS (9), anchors by text, no parser change | Files 2, CASES (a)/(b); Tests "After step 2" |
| Map step 3: docstring edits A, B, C1-C3, re-wrap, characters named in words | Files 2, Module docstring; Tests "After step 3" |
| Map step 3 C1 condition (only if 6.0.1 Safe and 6.0.3 Safe+CSafe printed) | Files 1, runs (i)/(ii); Files 2, C1 condition |
| Kept sentences ("That does not show...", "This says nothing...") | Files 2, Module docstring |
| Map step 4: `test_no_unprobed_label` | Files 2, Test; Tests "After step 4"; U1, U2, C-OO |
| Map step 5: mutants U1, U2, K1, K2, K3 with BUILD, sha256, RI-015 env | Tests, Mutants (collected-ids rule changed, Fit change 2) |
| Map step 6: full suite S0 + 16, real tree unchanged | Tests "Step 6" |
| D1: pin-only plus guard, labels removed | Files 2 (no parser change); Tests "After step 3" (label count 0) |
| D2: 9 pin ids | Files 2, PINS; Tests "After step 3" (14 ids) |
| D3: 6 agreement fixtures, nk16 kept | Files 2, AG |
| D4: "PyYAML", never "YAML", in new text; LS/PS info only | Files 2, docstring word for word; Guardrail tests, Info rows |
| D-P bullets 1-5 (probe first, never edited; all 35 rows in three runs; build only on all =; any ≠ or bad raise stops; a contradiction of 03-fixed text is a Deviation) | Files "Order" line; Files 1; Tests C-OO and Mutants (Deviation lines) |
| Prevention guardrail bullets 1-2 | Files 2; Tests Mutants (K1-K3, U1-U2) |
| Follow-up 1 (printable-set check) | DROPPED: not built here (orchestrator scope call, pin-only); left for the person as its own item |
| Follow-up 2 (move the START check) | DROPPED: not built here (pin-only); left for the person |
| Missing inputs 1: 6.0.1 pure run absent | Files 1 (venv, fallback, then stop "6.0.1 not available") |
| Missing inputs 2: CSafe absent in 6.0.1 | Files 1, run (i) ("not measured (CSafeLoader absent, 6.0.1)") |
| Missing inputs 3: CSafe absent in 6.0.3 | Files 1, run (ii) (stop) |
| Missing inputs 4: a row's loader verdict missing or non-YAMLError | Files 1 (stop) |
| Missing inputs 5: a row's test result differs | Files 1 (stop, 03 back to R3) |
| Missing inputs 6: module `__doc__` under -OO | Tests C-OO (I1 addition) |
| Missing inputs 7: F0, S0 | Tests "Base" |
| Missing inputs 8: Claude Code's YAML reader | Files 2 (the disclaimer stays word for word) |
| Removed claims 1-4 | DROPPED: removed by R3. None appears in this plan as a rule, a fixture or a YAML fact |
| Fact-check "fixed" rows (15) | Folded into 03's map and PROBE list, which this plan uses word for word |
| Correction sections | None in 03 |
| Rule the person follows (001 slack, tolerance, cap) | None changed, so no rule text update or request is needed |

## Guardrail tests
- Feasibility: KNOWN_RE ids, 5 on 2026-11-29 (I1 Grep, L786-L790), 14 after → `test_known_disagreements_named` (`assert pinned`, `named == pinned`) and K1/K2.
- Feasibility: "not checked" in the normalised docstring, 3 on 2026-11-29 (L46, L63, L64), 0 after → `test_no_unprobed_label` and U1/U2.
- Feasibility: `ag` ids, 0 → 6 → each is a `test_agent_tools_parser[ag<n>_...]` case (Tests "After step 2").
- Feasibility: probe rows, 35 (03 list) → the 05 probe table, re-run by I3, which must match.
- Feasibility: real-tree frontmatter, 0 of 21 lines with a probed shape (03 F5, 2026-11-29). Information only: there is no parser change, so no rule filters on it. `test_no_shell_agents_leave_commands_to_orchestrator` still passes.
- Missing inputs: module `__doc__` → C-OO (2 failed, both "module docstring missing (run without -OO)").
- Missing inputs: 6.0.1, CSafe in 6.0.3, a loader verdict, a test result → the stop rules in Files 1 (probe output, no test).
- Compound checks, the new `test_no_unprobed_label` (three conjuncts in 03 step 4):
  - `__doc__ is not None`: C-OO.
  - `.lower()`: U1.
  - the whitespace join: U2.
  - The `not in` assert itself is hit by U1 and U2.
  - No conjunct is equivalent.
  - `test_known_disagreements_named` is unchanged. Its conjuncts were covered by 119's G1-G9 and are hit again here by K1 (docstring → CASES), K2 (CASES → docstring) and K3 (kf branch).
- Info rows: the 19 info rows (P1, P4, P5a, P5b, P7, P6-VT/FS/GS/RS, P9-LS/PS, P10-LS/PS, P14, P17, P18, P22, H-2b, H-3) support 03's same-root claims in D2 and the Self-check row 11 trace. None is stated in the docstring. A measured result that contradicts text 03 fixed word for word (a predicted test result or verdict, the 6.0.1/6.0.3 versions in C1, the "every loader agree" wording in A/B) is a Deviation that sends 03 back to R3, the same as a fixture mismatch (item 119).
- Guard flags: none (no tuple of flags is added or changed).
- Mutant ids: U1, U2, K1, K2, K3 (BUILD is not a row). The count comes from the runner's ROWS line.

## Expected result
- Probe: all 35 rows print as predicted in run (i) (venv 6.0.1, pure, SafeLoader) and run (ii) (system 6.0.3, SafeLoader and CSafeLoader). 6.0.1 CSafe reads "not measured (CSafeLoader absent, 6.0.1)".
- tests/test_agent_tools.py: `F0 + 16 passed` (for example, F0 = 206 gives 222).
  - The docstring names 14 kp/kf ids and has 0 "not checked" labels.
  - C1 reads "items 115, 119 and 126".
- C-OO: 2 failed with the -OO message.
- Mutants: each mutant id gives exactly 1 failed with 03's message. The runner's ROWS line is copied onto `Mutant rows:`.
- Suite: `S0 + 16 passed`, with S0's skipped count. The real tree is unchanged.
- One file changed outside work/ and logs/: tests/test_agent_tools.py.

Log fields: FIT WITH CHANGES | 1 files planned
