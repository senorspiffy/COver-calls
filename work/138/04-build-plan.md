# 04 Build plan - 138
Fit verdict: FIT WITH CHANGES

Inputs: work/138/request.md, 01-research.md, 02-improvements.md, 03-handoff.md (Status: READY, check_handoff PASS 2026-11-30 23:41 UTC). I1 has no shell. Repo facts below come from Read/Grep on this checkout (branch daily-fixes/2026-11-30, 2026-11-30) and are cited as path:line. I1 ran no command, test or mutant. Every result below is a prediction until I2/I3 print it.

Fit check:
- ~$3k account and strategy rules: no effect. No ccbot/, config/ or scripts/ file changes. No rule the person follows when trading (001: slack, tolerance, cap) changes, so no 001 text update is needed.
- Existing code: the plan fits the item-124 block in tests/test_pipeline_check.py (L6247-L6449: MB_SENTENCE L6251-L6254, MB_AGENT L6256-L6259, MB_AGENT_OLD L6260, test_mutant_base_template_lines L6422-L6432, test_mutant_base_agent_texts L6442-L6449) and tests/test_mutants.py (module object `mutants` at L19-L21; `mutants.main(...)` at L104). scripts/mutants.py L285 `--ref` is `required=True`, L286 `--rows` is required, L287 `--paths` is optional. Row files may be `.md`: `_load_rows` (L66-L95) checks only that keys exist, are strings and are repo-relative. Compile runs only for `.py` (L419).
- Other pins on run-item.md (tests/test_agent_tools.py L951-L953; tests/test_commit_step.py L268-L269, L400-L401; tests/test_pipeline_check.py L4067-L4068, L4076, L5389, L5800, L5820, L5832, L6641-L6644, L8146-L8148; tests/test_real_data_field.py L164-L166) are counts, `in` checks or `index` order on text this item does not touch. BYTECODE (L5805-L5813) is counted once in run-item.md. The new line holds none of BYTECODE's text, so its count stays 1. No test reads run-item.md's last line.
- Same branch, built before 138: Grep of work/131-137 (request.md and every 04 present) finds no item that edits run-item.md, templates/build-report.md or templates/verification.md. 133/04 L113 only proposes a later template request (not built here). 135 and 137 change tests/test_pipeline_check.py, and 132 and 131 change tests/test_mutants.py. 138 only appends tests and changes the item-124 constants, so I2 edits by anchor text, not by 03's line numbers (line numbers will have moved).
- Change C1 (why WITH CHANGES): 03's D5 clause says a run under `-I`/`-E` "sets the guard as `-B -X pycache_prefix=<pyc dir>`". That fixes the process run with the flag, but its children do not get it. Flags are not inherited by a plain `subprocess` call to `sys.executable` (RI-015 near miss: "child check_pipeline ignores parent `-B`; 126 A1 r3 Tests 5", logs/recurring-issues.md L171). The variables are what reach children (run-item.md L21: "child processes inherit both"). If the line were read as "flags instead of variables", a `-I` pytest run that starts check_pipeline.py children would lose the guard in those children. The plan keeps both variables and adds the flags. It is measured in step 1 (M4, M5) and pinned by mutants T4 and T5.
- Change C2: the step 5 mutant table gains row T5 for C1's new clause. The anchors for T4 change to match C1's text.

## Extra research (with sources)
1. `-E` only stops the interpreter reading its own configuration. Python docs: `-E` "Ignore all `PYTHON*` environment variables, e.g. `PYTHONPATH` and `PYTHONHOME`, that might be set". `-I` "also implies `-E`, `-P` and `-s`". `PYTHONDONTWRITEBYTECODE` "is equivalent to specifying the `-B` option". `PYTHONPYCACHEPREFIX` "is equivalent to specifying the `-X` `pycache_prefix=PATH` option" (https://docs.python.org/3/using/cmdline.html, WebFetch 2026-11-30). The page says nothing about `os.environ` or child processes under `-E`/`-I`. So "children still read the variables" is UNVERIFIED in the docs and is measured as M4.
2. Interpreter flags reach a child only when the parent forwards them on purpose. CPython builds them with `subprocess._args_from_interpreter_flags()`, which multiprocessing's spawn/forkserver use. gh-106723 shows this helper printing `[]` for an `-X` option that was set, so that option "isn't passed to spawned process interpreters" (https://github.com/python/cpython/issues/106723). A plain `subprocess.run([sys.executable, ...])` adds no flags. bpo-34812 is the same class of gap for `-I` itself (https://bugs.python.org/issue34812). This supports C1, and M5 measures it.
3. Repo evidence for C1: logs/recurring-issues.md L171 (RI-015, 2026-11-30 near miss -> 137): the full suite left scripts/__pycache__/check_pipeline.cpython-313.pyc because the child check_pipeline ignored the parent's `-B`.
4. Edge case R3 did not name: `test_mutant_base_sentence_matches_agent` compares two constants in the test file. Alone it is a tautology. It ties the texts together only because MB_SENTENCE is counted in the templates (L6430) and MB_AGENT in the agent files (L6448). That holds, so the test stays as 03 wrote it, and its docstring is accurate. I2 must not drop either count test.

## Files to create/change
5 files. No new file. No ccbot/, config/ or scripts/ change.

1. `.claude/commands/run-item.md` (RULE_PATHS; the person's OK in the PR): add one new last paragraph after the L21 paragraph (a blank line, then the line). No other line changes. The exact line, with C1 applied (this replaces 03's step 2 line; only the last sentence's tail differs):
```
Environment facts (item 138): an environment fact the orchestrator gives an agent (an installed version, a path) is quoted as the exact command, with its interpreter and flags (e.g. `-I`), the UTC time it ran and its whole output, e.g. `python3 -I -c "import yaml; print(yaml.__version__, yaml.__file__)"` -> `<version> <path>`; the command uses the interpreter and flags of the step that relies on the fact and prints a module's `__file__` with its version. A fact given without its command and output is labelled `(unverified)`, and no step plans on it. A hand-off that repeats such a fact quotes the same command, time and output, never `orchestrator fact` alone. Quoting a flag does not recommend it: `-I` and `-E` make Python ignore every `PYTHON*` variable, item 107's bytecode guard included, so a run under either keeps both variables on the command (child processes started without the flag still read them), adds `-B -X pycache_prefix=<pyc dir>`, and prints the item-107 check line under the same flags.
```
2. `templates/build-report.md` L13 (RULE_PATHS): replace the leading clause `Run mutants only with `python3 scripts/mutants.py` at the committed build sha;` with the new start. The full new line:
```
Run mutants only at a commit that holds both the build and its item's 05, with `python3 scripts/mutants.py --ref <that sha>`; paste its whole output in the same fence as its `ROWS` line; put one `Mutant base:` line per run directly above that run's `Mutant rows:` marker, never between the marker and its table; copy n and the 12-hex sha from the fenced `BASE exit 0` line; a run that exits 2 is not evidence (item 124).
```
3. `templates/verification.md` L11 (RULE_PATHS): the same leading-clause replacement. The rest of the line is unchanged, including `; 05's BASE line is quoted in prose, never in a fence (item 124).`
4. `tests/test_pipeline_check.py`, item-124 block (find by the `MB_SENTENCE = (` anchor, not by line number):
   - MB_SENTENCE becomes 03's step 4 value (the new clause, through "is not evidence").
   - Add MB_SENTENCE_OLD, MB_COMMIT, MB_RUNNER and ENV_FACT_RULE as in 03 step 4. ENV_FACT_RULE is the line in file 1 above, character for character (C1 text, not 03's), as a parenthesized string. Its double quotes go inside single-quoted Python literals.
   - After test_mutant_base_agent_texts, add 03's three tests: `test_mutant_base_old_text_gone` (5 parametrized files), `test_mutant_base_sentence_matches_agent` and `test_env_fact_rule_in_run_item`. Use the code exactly as in 03 step 4.
5. `tests/test_mutants.py`: append `test_ref_is_required(capsys)` exactly as 03 step 4 gives it.

Python 3.10 syntax only (RI-008).

## Tests and checks
Step 1 (no edit; I2 pastes each command, its UTC time and its whole output in 05, in the new form). `<pyc dir>` is a new dir from run-item's mkdtemp command with prefix `pyc-` in I2's scratch dir.
- S0: the full suite with the item-107 guard, on the branch as I2 finds it (after 131-137). If S0 has a failure, stop and report.
- M1: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -I -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'`, expect `False None`.
- M2: `python3 -I -B -X pycache_prefix=<pyc dir> -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'`, expect `True <pyc dir>`.
- M3: `python3 -I -c "import yaml; print(yaml.__version__, yaml.__file__)"` and the same without `-I`. Recorded only.
- M4 (new, C1): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -I -B -X pycache_prefix=<pyc dir> -c 'import subprocess, sys; print(sys.dont_write_bytecode, sys.pycache_prefix); subprocess.run([sys.executable, "-c", "import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)"], check=True)'`. Expect two lines, `True <pyc dir>` and `True <pyc dir>`: the parent from the flags, the child from the inherited variables.
- M5 (new, C1): the same as M4 with no `PYTHON*` variables set: `python3 -I -B -X pycache_prefix=<pyc dir> -c '<same code>'`. Expect `True <pyc dir>` and then `False None`: the flags do not reach the child.
- Stop rule: if M1 or M2 differs, stop and go back to R3 (D5). If M4's child line is not `True <pyc dir>`, or M5's child line is not `False None`, stop and go back to I1 (C1 is wrong). Never write the clause on the docs alone.

Steps 2-4: the edits in "Files to create/change". After step 4:
- `python3 -m pytest -q tests/test_pipeline_check.py tests/test_mutants.py -k "mutant_base or env_fact or ref_is_required"` passes, with 8 more ids than the same command before the edit.
- `python3.11 -m py_compile tests/test_pipeline_check.py tests/test_mutants.py` exits 0.

Step 5: commit the build and 05 in one commit (item 053). Then, with the item-107 guard and its check line pasted:
`python3 scripts/mutants.py --ref <that sha> --rows <scratch>/rows.json --paths tests/test_pipeline_check.py tests/test_mutants.py -k "mutant_base or env_fact or ref_is_required" --scratch <scratch>`
rows.json (exact; T1-T3 as in 03; T4 re-anchored and T5 added for C1):
```json
[
  {"id": "T1", "file": "templates/build-report.md", "anchor": "at a commit that holds both the build and its item's 05, with `python3 scripts/mutants.py --ref <that sha>`", "replacement": "with `python3 scripts/mutants.py` at the committed build sha"},
  {"id": "T2", "file": ".claude/commands/run-item.md", "anchor": "is labelled `(unverified)`, and no step plans on it", "replacement": "is labelled unverified"},
  {"id": "T3", "file": "templates/verification.md", "anchor": "`python3 scripts/mutants.py --ref <that sha>`", "replacement": "`python3 scripts/mutants.py`"},
  {"id": "T4", "file": ".claude/commands/run-item.md", "anchor": ", adds `-B -X pycache_prefix=<pyc dir>`, and prints the item-107 check line under the same flags", "replacement": ""},
  {"id": "T5", "file": ".claude/commands/run-item.md", "anchor": "keeps both variables on the command (child processes started without the flag still read them), adds", "replacement": "sets the guard as"}
]
```
Predicted failures (hand trace):
- T1: `test_mutant_base_template_lines[templates/build-report.md]` and `test_mutant_base_old_text_gone[templates/build-report.md]`.
- T2: `test_env_fact_rule_in_run_item`.
- T3: `test_mutant_base_template_lines[templates/verification.md]`.
- T4: `test_env_fact_rule_in_run_item`.
- T5: `test_env_fact_rule_in_run_item`.

Each predicted failure is KILLED. No row edits a `.py` file, so no IDS CHANGED.

Anchor uniqueness in the built files:
- T1: "holds both" appears 0 times in templates/ today, and only on L13 after the build.
- T2: "unverified" appears 0 times in run-item.md today.
- T3: occurs only on verification.md L11.
- T4: the lower-case `pycache_prefix=<pyc dir>` occurs only in the new line. L21 has `PYTHONPYCACHEPREFIX=<pyc dir>` in upper case.
- T5: "keeps both variables" appears 0 times in run-item.md today.

Any other failed set, ANCHOR MISSING or IDS CHANGED is a Deviation: paste it and send it back.

Step 6:
- The full suite gives S0 + 8 passed, the same skipped count, and no new failure.
- Grep `committed build sha` gives 0 in templates/ and .claude/. It stays in tests/test_pipeline_check.py (the MB_SENTENCE_OLD constant), logs/ and work/ (history).
- `python3 scripts/check_pipeline.py`: 138 is not SKIPPED or INCOMPLETE.

05 must restate 03's four Limits in plain words.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Request (a): env fact quotes exact command with flags and output, else unverified | Files 1 (line), test_env_fact_rule_in_run_item, mutant T2 |
| Request (a): hand-offs that repeat a fact quote it the same way | Files 1 (sentence 3, inside the pinned line); test_env_fact_rule_in_run_item. No checker (Limit 1) |
| Request (b): align the two template lines to the agent text | Files 2, 3; test_mutant_base_template_lines (new MB_SENTENCE), test_mutant_base_sentence_matches_agent; mutants T1, T3 |
| Request Done: old text 0 times | test_mutant_base_old_text_gone (5 files); Step 6 Grep |
| D1 new last paragraph, whole-line pin | Files 1; `lines.count(ENV_FACT_RULE) == 1` |
| D2 interpreter and flags of the relying step, `__file__`, UTC time | Files 1 (sentence 1); Step 1 writes M1-M5 in that form |
| D3 `(unverified)` label, no step plans on it | Files 1 (sentence 2); mutant T2 |
| D4 behaviour facts out of scope | Limit 2 restated in 05; no plan line needed |
| D5 `-I`/`-E` drop the env guard; flag form plus the check line | Files 1 (sentence 4), changed by C1 to keep the variables and add the flags; Step 1 M1, M2, M4, M5; mutants T4, T5 |
| D6 whole leading clause incl. `--ref <that sha>`; MB_SENTENCE same commit; scope 5 files | Files 2-4; test_ref_is_required; test_mutant_base_old_text_gone |
| D7 no new template field | DROPPED: not asked (request L7-L9); Limit 1 restated in 05 |
| Map step 1 (S0, M1-M3) | Tests and checks, step 1 (plus M4, M5) |
| Map step 2 | Files 1 (C1 text) |
| Map step 3 | Files 2, 3 |
| Map step 4 | Files 4, 5 |
| Map step 5 (4 rows) | Step 5, with 5 rows (T4 re-anchored and T5 added for C1) |
| Map step 6 | Step 6 |
| Missing input: env fact command/time/output absent | Rule text (sentence 2). Absent-case test: DROPPED: no code reads task messages or hand-offs. A text pin is the only check (Limit 1; RI-010 watch via A1) |
| Missing input: M1/M2 not run or different | Step 1 stop rule (back to R3) |
| Missing input: M3 differs from A1's | Recorded as printed; no effect on text (placeholders) |
| Missing input: S0 moves | I2 measures S0 in step 1; a failure there stops the build |
| Missing input: mutant anchor count not 1 | mutants.py ANCHOR MISSING, exit 1; Deviation, never edited to fit |
| Limits 1-4 | 05 restates them in plain words |
| 001 rule text (slack, tolerance, cap) | Not touched; no 001 update or request needed |

Filter or window rules: none in 03. Each count in 03 is a text-occurrence count (Feasibility column), and each one is pinned by a count test above.

## Guardrail tests
- Feasibility: run-item ENV_FACT_RULE 0 -> 1 line → test_env_fact_rule_in_run_item (`count == 1`). Old phrase 2 -> 0 in 5 files → test_mutant_base_old_text_gone[5]. MB_SENTENCE 1 per template → test_mutant_base_template_lines[2].
- Missing inputs: environment fact without command/output → no code path (text rule only; DROPPED as an absent-case test, reason in the Rule trace). `--ref` absent → test_ref_is_required (exit 2, argparse message names `--ref`).
- Compound checks: none (no Python function with a compound condition is added or changed. The new tests are straight-line asserts. The 2-part `and` in test_mutant_base_sentence_matches_agent is over constants and is pinned by T1/T3 through the count tests).
- Info rows: M3 (yaml version/path under `-I` and without) → request L11 evidence. It is recorded only, and no 03 text rests on its value. M4/M5 → C1's clause. A result that contradicts the clause is a Deviation (stop rule).
- Guard flags: none (no tuple of flags is added or changed).
- Mutant ids: T1, T2, T3, T4, T5

## Expected result
- run-item.md holds one new last line, ENV_FACT_RULE (C1 text). The two template lines start with the MB_AGENT-aligned clause, including `--ref <that sha>`. `committed build sha` appears 0 times in templates/ and .claude/.
- The new test ids are: test_mutant_base_old_text_gone[5], test_mutant_base_sentence_matches_agent, test_env_fact_rule_in_run_item and test_ref_is_required. The full suite gives S0 + 8 passed with no new failure. py_compile under 3.11 exits 0.
- Step 1 prints M1 `False None`, M2 `True <pyc dir>`, M4 `True <pyc dir>` twice, and M5 `True <pyc dir>` then `False None`, each with its command and UTC time.
- The mutant runner gives BASE exit 0 and ROWS 5, all KILLED, with the failed sets as predicted. I2/I3 copy `Mutant base:` and `Mutant rows:` from the runner's lines.
- check_pipeline: 138 is not SKIPPED or INCOMPLETE. The PR names run-item.md and the two templates for the person's OK.

Recurring issues checked (item 013; logs/recurring-issues.md read first):
- RI-001 (ESCALATED): no filter or window rule. Each text count is pinned by a count test (Guardrail tests, Feasibility).
- RI-014 (OPEN): no git or clone-depth code path touched. Not applicable.
- RI-016 (OPEN): step 5 runs only through scripts/mutants.py with `--ref` at a commit holding build + 05. All 5 anchors are checked for uniqueness. No row edits `.py`, so the ids are fixed.
- RI-017 (OPEN, new since 03): no edited line adds or removes `<!--` or `-->`. The comments at build-report.md L17 and verification.md L4/L15 are untouched.
- GUARDED, also checked: RI-002 (an unverified fact is never planned on, and M3 is never filled from A1's values), RI-005/RI-004 (counts re-derived: 8 ids, 5 rows, 2 -> 0 old phrase), RI-006 (no typed mutant total; ids listed only), RI-008 (3.10 syntax, py_compile 3.11), RI-010 (text-only duty stated as a limit), RI-012 (whole-line and whole-sentence counts, negative old-phrase test), RI-015 (C1 keeps the env-var guard for children; M1/M2/M4/M5 measure it).

Log fields: FIT WITH CHANGES | 5 files planned
