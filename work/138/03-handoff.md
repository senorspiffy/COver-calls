# 03 Research hand-off - 138
Status: READY

Type EFFICIENCY, Scope FULL (request.md). Rule text plus text pins: `.claude/commands/run-item.md` (one new paragraph), `templates/build-report.md` L13 and `templates/verification.md` L11 (one clause each), `tests/test_pipeline_check.py` (constants and 3 tests), `tests/test_mutants.py` (1 test). No ccbot/, config/ or scripts/ change. run-item.md and both templates are RULE_PATHS files, so the person must OK them in the PR (request L7). This branch (daily-fixes/2026-11-30) is a rules branch; build on it (run-item.md L12, item 049).
R3 has no shell, so R3 ran no command, test, mutant or git command. Repo facts come from Read/Grep on this checkout (2026-11-30) and are cited as path:line. Web quotes were re-fetched by R3 with WebFetch on 2026-11-30. Every test or mutant result below is an R3 hand trace and stays a prediction until I2/I3 print it.

Decisions (R3, from R1 open questions and R2):
- D1 (01 OQ4): the env-fact rule is a new last paragraph of run-item.md (after the L21 paragraph), one line, pinned as a whole line (`splitlines().count(...) == 1`). It goes after L21 because it amends item 107's guard for `-I` runs.
- D2 (01 OQ1, 02 FOR 1, Hole 2, Hole 3): the quoted command uses the interpreter and flags of the step that relies on the fact, prints a module's `__file__` with its version, and carries the UTC time it ran.
- D3 (02 FOR 2): the label is `(unverified)`, and no step plans on an unverified fact (126/04 L27 is the case: I1 planned a venv on one).
- D4 (02 Hole 4): scope is the request's "installed versions, paths". Behaviour facts (114/03 L27 "a top-level list gives NO_KEY") are out. Stated under Limits.
- D5 (01 OQ2, 02 AGAINST 1, Hole 1): the sentence says quoting a flag does not recommend it, and that a run under `-I` or `-E` sets the bytecode guard as `-B -X pycache_prefix=<pyc dir>` and prints the item-107 check line under the same flags. Sources: docs (-E ignores every `PYTHON*` variable; the two flags are the stated equivalents) and a measurement already in the repo (work/119/05 L48-L53: `python3 -I -B -X pycache_prefix=<scratch>/iso ...` printed `dont_write_bytecode True pycache_prefix <scratch>/iso`). I2 measures both again in step 1 (M1, M2).
- D6 (01 OQ3, 02 FOR 3, Hole 7): (b) aligns the whole leading clause to MB_AGENT, including `--ref <that sha>` (scripts/mutants.py L285 `required=True`), and keeps `python3`. MB_SENTENCE changes in the same commit. "Old text found 0 times" is scoped to the 2 templates and the i2/i3/a1 agent files (5 files); history in work/ and logs/ keeps the phrase.
- D7 (01 OQ5, 02 AGAINST 2): no new 03-06 template field (not asked). Stated under Limits.

Recurring issues checked (item 013; logs/recurring-issues.md read first). Open and ESCALATED entries:
- RI-001 (ESCALATED): there is no filter or window rule. Each text pin has a computed count in the Feasibility column (lines and files, by R3 Grep 2026-11-30). This file says "every" only with a count.
- RI-014 (OPEN): no git or clone path changes. Not applicable.
- RI-016 (OPEN): (b) changes the RI-016 rule text (wording only). Step 5 runs through scripts/mutants.py at a commit that holds both the build and its 05, with `--ref <that sha>`. Each anchor is checked to occur once in its built file (Self-check 9), and no row changes the collected ids.
- GUARDED entries also checked:
  - RI-002: an environment fact without its command and output is labelled `(unverified)` and never planned on. It is never filled from memory (Missing inputs).
  - RI-004/RI-005: every count in the map (8 new ids, 4 mutant rows with 2/1/1/1 failed, 0 old-phrase lines in 5 files) is re-derived in the Self-check.
  - RI-006: totals come from check_handoff (orchestrator). I2/I3 copy `Mutant rows:` and `Mutant base:` from the runner's lines.
  - RI-007: Scope FULL. The test edits are code, so I1-I3 run.
  - RI-008: the new test code uses Python 3.10 syntax only. I3 runs python3.11 py_compile.
  - RI-010: the new duty lives in run-item.md text only (D7). This is stated as a limit, with A1's audit count as the watch.
  - RI-012: the pins are whole-line or whole-sentence equality counts, not substring guesses. The old-phrase test is a negative (count 0).
  - RI-015: step 1 M1 measures that `-I` drops the env-var guard. M2 measures the flag form. Mutant runs go through mutants.py, which sets the guard itself (scripts/mutants.py L22-L23, L138).
- Not applicable: RI-003 (calendar), RI-009 (build on this branch, own scratch dir), RI-011 (no branch diff), RI-013 (no realtest change).

## Fact check
| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 1. 01 Question: (a) and (b) as the request states them | work/138/request.md L7-L9 | VERIFIED | - |
| 2. 01: no RI entry covers environment facts; the nearest is RI-015 | logs/recurring-issues.md (read whole, RI-001 to RI-016) | VERIFIED | - |
| 3. 01: A1 reports `python3 -I` loads 6.0.1 from /usr/lib/python3/dist-packages (dpkg python3-yaml), without `-I` user site 6.0.3 first, venv changed nothing; not re-measured by R1 | logs/audit/2026-11-30-126.md L85-L91; request L11 | VERIFIED | As A1's report. I2 re-measures in step 1 (M3) |
| 4. 01: 126/04 L27 wrong-fact text | work/126/04-build-plan.md L27 | VERIFIED | - |
| 5. 01: A1 drafted "command + output, or it is labelled unverified" | logs/audit/2026-11-30-126.md L112-L115 | VERIFIED | - |
| 6. 01: `-I` "also implies -E, -P and -s", ignores all PYTHON* env vars, added 3.4 | https://docs.python.org/3/using/cmdline.html (WebFetch 2026-11-30) | VERIFIED | - |
| 7. 01: `-s` does not add user site; PYTHONNOUSERSITE equivalent | https://docs.python.org/3/using/cmdline.html | VERIFIED | - |
| 8. 01: `-P` added in 3.11, no unsafe path prepended | https://docs.python.org/3/using/cmdline.html | VERIFIED | - |
| 9. 01: default USER_SITE `~/.local/lib/pythonX.Y[t]/site-packages`; ENABLE_USER_SITE False "with -s or PYTHONNOUSERSITE" | https://docs.python.org/3/library/site.html | VERIFIED | - |
| 10. 01: PEP 370 user site "before the system site directories but after Python's search paths and PYTHONPATH" | https://peps.python.org/pep-0370/ | VERIFIED | - |
| 11. 01: pip `--user` goes to site.USER_BASE; "would lack sys.path precedence and be pointless" (venv conflict case) | https://pip.pypa.io/en/stable/user_guide/ | VERIFIED | - |
| 12. 01: Debian policy, public modules in /usr/lib/python3/dist-packages | https://www.debian.org/doc/packaging-manuals/python-policy/ (section 3.6) | VERIFIED | - |
| 13. 01: sys.flags.isolated reflects `-I`, no_user_site reflects `-s` | https://docs.python.org/3/library/sys.html | VERIFIED | - |
| 14. 01: `python -m site` with no arguments prints sys.path, USER_BASE, USER_SITE, ENABLE_USER_SITE | https://docs.python.org/3/library/site.html | VERIFIED | - |
| 15. 01: importlib.metadata.version() searches metadata on sys.path | https://docs.python.org/3/library/importlib.metadata.html ("This metadata finder search defaults to sys.path") | VERIFIED | - |
| 16. 01: conclusion, "installed system-wide" has no single answer; quote the command and `__file__` | rows 3, 6, 7, 10 (inference) | VERIFIED | Taken (D2) |
| 17. 01: under `-I` the env-var bytecode guard is off (inferred; check line UNVERIFIED) | https://docs.python.org/3/using/cmdline.html (-E: "Ignore all PYTHON* environment variables"); run-item.md L21 | VERIFIED | Taken (D5). Measured in step 1 (M1) |
| 18. 01: "committed build sha" 15 occurrences in 12 files | R3 Grep 2026-11-30: 20 in 14 files, of which 01 (2) and 02 (3) were written after R1's count; 20 - 5 = 15, 14 - 2 = 12 | VERIFIED | - |
| 19. 01: the phrase is in none of the i2, i3, a1 agent files | R3 Grep over .claude: 0 files hold "committed build sha" | VERIFIED | - |
| 20. 01: test_mutant_base_template_lines asserts MB_SENTENCE once and startswith on the line above `Mutant base:` | tests/test_pipeline_check.py L6422-L6432 | VERIFIED | - |
| 21. 01: MB_AGENT has `--ref <that sha>`; the template runner has none; `--ref` required | tests/test_pipeline_check.py L6251, L6256-L6259; templates/build-report.md L13; scripts/mutants.py L285 | VERIFIED | Taken (D6) |
| 22. 01: MB_AGENT_OLD and its count-0 test are the pattern for "old text 0 times" | tests/test_pipeline_check.py L6260, L6442-L6449 | VERIFIED | Copied (step 4) |
| 23. 01: "0 times" cannot mean the whole repo; scope it to templates (+ agent files) | R3 Grep (row 18 files) | VERIFIED | Taken (D6) |
| 24. 01 Fit: no trading or $3k effect | request; this map | VERIFIED | - |
| 25. 01 OQ2: measure with `python3 -I -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'` and both env vars set | https://docs.python.org/3/library/sys.html (dont_write_bytecode, pycache_prefix) | VERIFIED | Taken as M1 (step 1) |
| 26. 01 OQ5: a duty only in run-item.md will be skipped (UNVERIFIED prediction) | none; RI-010 is history, not a prediction for this rule | UNSUPPORTED | Removed. D7 states the limit without the prediction |
| 27. 02 L3/L5: R2 had no shell; full language search, as 124/02 L5 did | work/124/02-improvements.md L3, L5 | VERIFIED | - |
| 28. 02 Past logs: 04 L27 said 6.0.1 was "no longer installed system-wide" | work/126/04-build-plan.md L27 ("That copy is no longer there"); logs/audit/2026-11-30-126.md L85-L86 | WRONG | Fixed: the quoted words are A1's summary (audit L85-L86). 04 L27 says "Only PyYAML 6.0.3 is installed system-wide ... That copy is no longer there" |
| 29. 02: the fact spread 04 -> 05 -> 06 | work/126/05-build-report.md L68-L81 (venv route); work/126/06-verification.md L14 | VERIFIED | - |
| 30. 02: bare "orchestrator fact" lines in 074/03, 076/03, 107/02, 107/03, 114/03, 115/03, 126/04, 126/06, 129/03, 130/04 | R3 Grep `(?i)orchestrator fact` over work/: 13 files, 114/03 has 12 | VERIFIED | - |
| 31. 02: 107/03 L56 removed such a fact as UNSUPPORTED, "R3 has no shell to check" | work/107/03-handoff.md L56 | VERIFIED | - |
| 32. 02: 114/03 L77 and L90 marked task-message facts VERIFIED, no flags recorded | work/114/03-handoff.md L77, L90 | VERIFIED | - |
| 33. 02: RI-015 and run-item.md L21 set the guard as env vars plus the `True <pyc dir>` line | logs/recurring-issues.md L162-L167; .claude/commands/run-item.md L21 | VERIFIED | - |
| 34. 02: RI-010, text-only duties get skipped | logs/recurring-issues.md L120-L124 | VERIFIED | - |
| 35. 02: RI-016 and 124 audit Follow-up 3 are (b)'s source | logs/recurring-issues.md L169-L175; logs/audit/2026-11-30-124.md L148-L150 | VERIFIED | - |
| 36. 02: test coupling lines; no script under scripts/ holds "committed build" or "holds both" | tests/test_pipeline_check.py L6251-L6260, L6430-L6449; R3 Grep scripts/: 0 | VERIFIED | - |
| 37. 02: the 2026-11-29 cycle used German, Korean, Portuguese (124, 125, 127-129) and French, Italian, Turkish (126) | logs/research/2026-11-29.md L10-L18 | VERIFIED | - |
| 38. 02: logs/research/2026-11-30.md "has no R2 line yet" | logs/research/2026-11-30.md L7, L12-L15 (R2 134, 136, 132, 135, 133 at 23:27-23:30, languages N/A), L16 (R2 131, 23:31: Russian, Dutch, Arabic) | WRONG | Fixed: the file had 5 R2 lines, all languages N/A, before 138's. 131 (same minute) also used Russian and Dutch. No rule this item uses depends on it |
| 39. 02 FOR 1: A1 "probably how the orchestrator got 6.0.3"; 04 L27 rests on 119/05's `-I` route | logs/audit/2026-11-30-126.md L89; work/126/04-build-plan.md L27; work/119/05-build-report.md L48, L52 | VERIFIED | - |
| 40. 02 FOR 1: 3.13 docs, "sys.path contains neither the script's directory nor the user's site-packages directory. All PYTHON* environment variables are ignored, too" | https://docs.python.org/3.13/using/cmdline.html (WebFetch 2026-11-30) | VERIFIED | - |
| 41. 02 FOR 1 (Japanese): teratail quotes and translation | https://teratail.com/questions/292770 | VERIFIED | Translation checked against the original |
| 42. 02 FOR 1 (Russian): habr quotes, Brett Cannon translation | https://habr.com/ru/post/475392 (page names "Автор оригинала: BRETT CANNON") | VERIFIED | Translation checked against the original |
| 43. 02 FOR 1 (Hindi): DataCamp quotes and translation | https://www.datacamp.com/hi/tutorial/check-python-version | VERIFIED | Translation checked against the original |
| 44. 02 FOR 1: request L11's evidence line has the model shape (command with flags, then output with `__file__`) | work/138/request.md L11 | VERIFIED | Taken (D2), with placeholders, not A1's values |
| 45. 02 FOR 2: R1, R2, R3 and I1 have no shell | .claude/commands/run-item.md L17 | VERIFIED | - |
| 46. 02 FOR 2: a fixed shape with time and an unverified label gives R3/I1 a form check; pin the label | proposal; D3 | VERIFIED | Taken (D2, D3); the label is inside the pinned line |
| 47. 02 FOR 3: a runner call without `--ref` exits with an argparse error | scripts/mutants.py L285; https://docs.python.org/3/library/argparse.html ("exit with a status code of 2", "the following arguments are required: --foo") | VERIFIED | Pinned by a new test (step 4) |
| 48. 02 FOR 3: change MB_SENTENCE in the same commit; add MB_SENTENCE_OLD count 0 | tests/test_pipeline_check.py L6430, L6432, L6449 | VERIFIED | Taken (step 4) |
| 49. 02 AGAINST 1: `-I` implies -E, -E ignores all PYTHON* vars; ja and es pages say the same | https://docs.python.org/3.13/using/cmdline.html; https://docs.python.org/ja/3.13/using/cmdline.html; https://docs.python.org/es/3.13/using/cmdline.html | VERIFIED | On ja and es the env-var sentence is the untranslated English text |
| 50. 02 AGAINST 1: isolated mode "is generally not suitable for normal application runtime" | https://nocomplexity.github.io/pythonsecurity/fundamentals/isolated-mode | VERIFIED | - |
| 51. 02 AGAINST 1: `-B` and `-X pycache_prefix` are the docs' equivalents; the flag form is UNVERIFIED as a guard under `-I` | https://docs.python.org/3/using/cmdline.html (PYTHONDONTWRITEBYTECODE "equivalent to specifying the -B option"; PYTHONPYCACHEPREFIX "equivalent to specifying the -X pycache_prefix=PATH option"); work/119/05-build-report.md L48, L52-L53 | VERIFIED | Fixed with a new source: 119's I2 measured `python3 -I -B -X pycache_prefix=<scratch>/iso` -> `dont_write_bytecode True pycache_prefix <scratch>/iso`. Re-measured as M2 |
| 52. 02 AGAINST 2: task-message facts leave no file (114/03 L90); the error spread to 06 | work/114/03-handoff.md L90; work/126/06-verification.md L14 | VERIFIED | - |
| 53. 02 AGAINST 2: run-item.md L12, L15, L17, L21 are single dense paragraphs | .claude/commands/run-item.md (Read) | VERIFIED | The new text is its own paragraph (D1) |
| 54. 02 AGAINST 3: drift, 119/05 6.0.1 under `-I`, 114/115 facts 6.0.3, dist-info mtime 2026-11-20 10:56 | work/119/05-build-report.md L52; work/114/03-handoff.md L9-L11; logs/audit/2026-11-30-126.md L88 | VERIFIED | Taken: UTC time in the fact (D2) |
| 55. 02 AGAINST 3: edge examples, 107/02 L62 (PYTHONPYCACHEPREFIX unset) and 114/03 L27 (NO_KEY) | work/107/02-improvements.md L62; work/114/03-handoff.md L27 | VERIFIED | Scope decided (D4) |
| 56. 02 AGAINST 3 / English row: "python-list, P. J. Holzer, 2025-04-18" | https://mail.python.org/pipermail/python-list/2025-April/913249.html | WRONG | Fixed: that URL is Thomas Passin's post of 2025-04-19, which quotes Peter J. Holzer. The words are Holzer's; the date of Holzer's own message was not read |
| 57. 02 English row: "Oscar's suggestion ... -s in the shebang" | same URL (Holzer, quoted by Passin) | VERIFIED | - |
| 58. 02 Mandarin: zh-cn site docs quotes and translation | https://docs.python.org/zh-cn/3.13/library/site.html | VERIFIED | Translation checked against the original |
| 59. 02 Mandarin: v2ex, two copies (user site and /usr/local), fix via PYTHONPATH; quotes | https://v2ex.com/t/361999 | VERIFIED | Translation checked; the second quote is the middle of a longer sentence starting "以及" |
| 60. 02 Mandarin: "The thread itself never checks which copy loaded" | https://v2ex.com/t/361999 (OP reports the PYTHONPATH fix solved it) | UNSUPPORTED | Removed. Nothing in the map rests on it |
| 61. 02 Spanish: es site quotes; es cmdline `-I` first sentence translated, rest English | https://docs.python.org/es/3.13/library/site.html; https://docs.python.org/es/3.13/using/cmdline.html | VERIFIED | Translation checked against the original |
| 62. 02 Japanese: ja cmdline `-I` sentence and translation | https://docs.python.org/ja/3.13/using/cmdline.html | VERIFIED | Translation checked against the original |
| 63. 02 Russian: ru docs pages for `-I` and site are untranslated English | https://docs.python.org/ru/3/using/cmdline.html; https://docs.python.org/ru/3/library/site.html | VERIFIED | - |
| 64. 02 Dutch: python-nl quotes and translation (Floris van Manen; Ronald Oussoren) | https://mail.python.org/pipermail/python-nl/2011-May/002011.html | VERIFIED | Translation checked against the original |
| 65. 02 Dutch: "the thread has no recorded answer" | same URL (a "Next message" with the same subject exists; R3 did not read it) | UNSUPPORTED | Fixed: "this message has no reply with the `type pip` output; the next message in the thread was not read". Nothing in the map rests on it |
| 66. 02 "Sources tried and not used" list | not opened by R3 | UNSUPPORTED | Removed. Not used by R2 or the map |
| 67. 02: no source in any language describes the 126 pattern (one flag set measured, another consumed) | a negative search claim; not checkable | UNSUPPORTED | Removed. The map rests on repo evidence (rows 3, 4, 29) |
| 68. 02 Holes 1-9 | rows 17, 21, 33, 36, 47, 48, 51, 54, 55 | VERIFIED | Mapped to D1-D7 and steps 1-6 |
**Totals:** 68 rows checked → **59 VERIFIED as-is**, **5 fixed**, **4 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

## Removed claims
1. 01 OQ5: the prediction that a run-item-only duty will be skipped (row 26).
2. 02 Mandarin: "The thread itself never checks which copy loaded" (row 60).
3. 02 "Sources tried and not used" list (row 66).
4. 02: "No source in any language described the exact 126 pattern" (row 67).

None of these may appear in 04/05/06 as a reason or a fact.

## Implementation map
S0 = I2's own full-suite count before step 2 (other items share the branch). `<pyc dir>` is a new dir from the run-item mkdtemp command with prefix `pyc-` in I2's scratch dir.

| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | No edit. Measure, and paste each command, its UTC time and its whole output in 05 (this item's own facts, in the new form): S0 = full suite with the item-107 guard. M1 = `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -I -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'`. M2 = `python3 -I -B -X pycache_prefix=<pyc dir> -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'`. M3 = `python3 -I -c "import yaml; print(yaml.__version__, yaml.__file__)"` and the same without `-I` | unedited branch | S0, M1, M2, M3 lines | M1 prints `False None` and M2 prints `True <pyc dir>` (Self-check 8). If M1 or M2 differs, stop: D5's clause is wrong, back to R3. M3 is recorded only; the rule text holds no version, so a value other than A1's changes nothing | - |
| 2 | `.claude/commands/run-item.md`: add the ENV_FACT_RULE line below as a new last paragraph (a blank line, then the line) after the L21 paragraph. No other line changes | file after step 1 | 1 new line | `splitlines().count(ENV_FACT_RULE) == 1` (step 4 test). The existing run-item pins (tests/test_commit_step.py L268-L269, L400-L401; tests/test_pipeline_check.py L4067-L4068, L4076, L5389, L5832, L6641-L6644, L8146-L8148; tests/test_agent_tools.py L951-L953) still pass: each is a count or `in` on text that this step does not touch | ENV_FACT_RULE lines in run-item.md: 0 now, 1 after (R3 Grep "unverified" and "item 138" in run-item.md: 0 each today) |
| 3 | `templates/build-report.md` L13 and `templates/verification.md` L11: replace the leading clause (old text in Self-check 1) with the new line start below. The rest of each line (incl. verification.md's 06 clause) is unchanged | files after step 2 | 2 changed lines | `test_mutant_base_template_lines` (2 ids) passes with the new MB_SENTENCE; `test_mutant_base_template_is_b1_value_entry` (2 ids) still passes | Old phrase: 1 + 1 lines now (L13, L11), 0 in each of the 2 templates after |
| 4 | `tests/test_pipeline_check.py` (item-124 block, L6251-L6260 and after L6449): MB_SENTENCE gets the new clause; add MB_SENTENCE_OLD, MB_COMMIT, MB_RUNNER, ENV_FACT_RULE and 3 tests (code below). `tests/test_mutants.py`: add `test_ref_is_required` (code below), using the module object `mutants` the file already loads (L19-L21; called as `mutants.main(...)` at L104) | files after step 3 | 4 new tests, 8 ids | `pytest tests/test_pipeline_check.py tests/test_mutants.py -k "mutant_base or env_fact or ref_is_required"` passes with 8 more ids than before the edit. `python3.11 -m py_compile` on both files exit 0 | Old phrase in the 5 scoped files: 2 now (templates), 0 after (agent files are 0 today, R3 Grep) |
| 5 | No edit. Commit build + 05 (one commit, item 053), then `python3 scripts/mutants.py --ref <that sha> --rows <scratch>/rows.json --paths tests/test_pipeline_check.py tests/test_mutants.py -k "mutant_base or env_fact or ref_is_required" --scratch <scratch>` with the 4 rows below | committed build | runner output pasted whole; `Mutant base:` and `Mutant rows: 4` from its BASE and `ROWS 4` lines | BASE exit 0. Expected (Self-check 7): T1 KILLED by `test_mutant_base_template_lines[templates/build-report.md]` and `test_mutant_base_old_text_gone[templates/build-report.md]`; T2 KILLED by `test_env_fact_rule_in_run_item`; T3 KILLED by `test_mutant_base_template_lines[templates/verification.md]`; T4 KILLED by `test_env_fact_rule_in_run_item`. Any other failed set, ANCHOR MISSING or IDS CHANGED is a Deviation (paste it, back to R3) | 4 rows, 4 predicted KILLED; each anchor occurs once in its built file (Self-check 9) |
| 6 | No edit. Full suite, check_pipeline, Grep | repo after step 4 | pytest line; check_pipeline output; Grep counts | Full suite S0 + 8 passed, same skipped count, no new failure. Grep `committed build sha` gives 0 in templates/ and .claude/; history files keep it. `check_pipeline.py`: 138 not SKIPPED or INCOMPLETE | 0 of 5 scoped files hold the old phrase after |

Step 2 line (exact, one line in run-item.md):
```
Environment facts (item 138): an environment fact the orchestrator gives an agent (an installed version, a path) is quoted as the exact command, with its interpreter and flags (e.g. `-I`), the UTC time it ran and its whole output, e.g. `python3 -I -c "import yaml; print(yaml.__version__, yaml.__file__)"` -> `<version> <path>`; the command uses the interpreter and flags of the step that relies on the fact and prints a module's `__file__` with its version. A fact given without its command and output is labelled `(unverified)`, and no step plans on it. A hand-off that repeats such a fact quotes the same command, time and output, never `orchestrator fact` alone. Quoting a flag does not recommend it: `-I` and `-E` make Python ignore every `PYTHON*` variable, item 107's bytecode guard included, so a run under either sets the guard as `-B -X pycache_prefix=<pyc dir>` and prints the item-107 check line under the same flags.
```

Step 3: old leading clause (both templates):
```
Run mutants only with `python3 scripts/mutants.py` at the committed build sha;
```
New line (build-report.md L13; verification.md L11 is the same up to and including "is not evidence", then keeps its existing "; 05's BASE line is quoted in prose, never in a fence (item 124)."):
```
Run mutants only at a commit that holds both the build and its item's 05, with `python3 scripts/mutants.py --ref <that sha>`; paste its whole output in the same fence as its `ROWS` line; put one `Mutant base:` line per run directly above that run's `Mutant rows:` marker, never between the marker and its table; copy n and the 12-hex sha from the fenced `BASE exit 0` line; a run that exits 2 is not evidence (item 124).
```

Step 4 code (Python 3.10; ENV_FACT_RULE is the step 2 line, character for character, written as a parenthesized string; its double quotes need a single-quoted Python literal or escapes):
```python
MB_SENTENCE = ("Run mutants only at a commit that holds both the build and its item's 05, with "
               "`python3 scripts/mutants.py --ref <that sha>`; paste its whole output "
               "in the same fence as its `ROWS` line; put one `Mutant base:` line per run directly above that run's "
               "`Mutant rows:` marker, never between the marker and its table; copy n and the 12-hex sha from the "
               "fenced `BASE exit 0` line; a run that exits 2 is not evidence")
MB_SENTENCE_OLD = "at the committed build sha"   # item 138: the template wording before alignment to MB_AGENT
MB_COMMIT = "at a commit that holds both the build and its item's 05"
MB_RUNNER = "scripts/mutants.py --ref <that sha>`"
ENV_FACT_RULE = (...)   # the step 2 line


@pytest.mark.parametrize("f", ["templates/build-report.md", "templates/verification.md",
                               ".claude/agents/i2-builder.md", ".claude/agents/i3-verifier.md",
                               ".claude/agents/a1-auditor.md"])
def test_mutant_base_old_text_gone(f):
    """Item 138 (b): the pre-alignment commit phrase is in none of the two templates and three agent texts."""
    assert (REPO / f).read_text(encoding="utf-8").count(MB_SENTENCE_OLD) == 0, f


def test_mutant_base_sentence_matches_agent():
    """Item 138 (b): the template sentence and the agent sentence name the same commit and the same runner call."""
    for part in (MB_COMMIT, MB_RUNNER):
        assert part in MB_SENTENCE and part in MB_AGENT, part


def test_env_fact_rule_in_run_item():
    """Item 138 (a): the environment-fact rule is one whole line of run-item.md."""
    lines = (REPO / ".claude" / "commands" / "run-item.md").read_text(encoding="utf-8").splitlines()
    assert lines.count(ENV_FACT_RULE) == 1
```
tests/test_mutants.py:
```python
def test_ref_is_required(capsys):
    """Item 138 (b): the templates name `--ref <that sha>` because the runner refuses to start without it."""
    with pytest.raises(SystemExit) as e:
        mutants.main(["--rows", "x"])
    assert e.value.code == 2
    assert "the following arguments are required: --ref" in capsys.readouterr().err
```

Step 5 rows.json (exact; anchors are the built text):
```json
[
  {"id": "T1", "file": "templates/build-report.md", "anchor": "at a commit that holds both the build and its item's 05, with `python3 scripts/mutants.py --ref <that sha>`", "replacement": "with `python3 scripts/mutants.py` at the committed build sha"},
  {"id": "T2", "file": ".claude/commands/run-item.md", "anchor": "is labelled `(unverified)`, and no step plans on it", "replacement": "is labelled unverified"},
  {"id": "T3", "file": "templates/verification.md", "anchor": "`python3 scripts/mutants.py --ref <that sha>`", "replacement": "`python3 scripts/mutants.py`"},
  {"id": "T4", "file": ".claude/commands/run-item.md", "anchor": ", so a run under either sets the guard as `-B -X pycache_prefix=<pyc dir>` and prints the item-107 check line under the same flags", "replacement": ""}
]
```

Limits (05 must restate these in plain words):
- The pins prove the text is present, not that anyone follows it. No script checks task messages or hand-offs for a bare "orchestrator fact" (D7; RI-010). Watch: A1's next audits count "orchestrator fact" lines without a command and output. If one appears, open a check_pipeline item then.
- Behaviour facts (e.g. "a top-level list gives NO_KEY") are outside the rule (D4).
- A quoted fact is a snapshot. The UTC time shows its age. The rule does not force a re-run.
- History files (work/124-126, logs/, work/138) keep "committed build sha" on purpose.

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| Command, flags, UTC time or output of an environment fact (any task message or hand-off, after step 2) | any part missing | The fact is labelled `(unverified)` and no step plans on it. Never filled from memory or from an earlier item |
| M1/M2 output (step 1) | not run, or not `False None` / `True <pyc dir>` | Stop before step 2: "D5 not measured" or "D5 contradicted: <output>". Back to R3. The clause is never written on the docs alone |
| M3 output (step 1) | not run, or values differ from A1's | Recorded as printed, with its time. No effect on the rule text (placeholders only). Never replaced by A1's values |
| S0 (steps 4, 6) | other items move the branch | I2 measures it in step 1. If S0 has a failure, stop and report |
| A mutant anchor (step 5) | count is not 1 in its built file | mutants.py `ANCHOR MISSING (count n)`, exit 1. A Deviation, back to R3. Never edited to fit |

## Self-check
R3 traced these by hand (no shell) on the files as read on 2026-11-30.

Rule text vs fixtures (item 121):
- Template clause "at a commit that holds both the build and its item's 05": the build-at-that-sha part is spoken to by tests/test_mutants.py `test_d_stale_test_file_stops_before_base` (L211): a probed file not equal to the ref's blob stops before BASE. Holds. The "and its 05" part is spoken to by `test_new_item_step_file_covers_code` (tests/test_pipeline_check.py L1104-L1116): code committed with only request.md gives `UNTRACKED CHANGE: <sha> ccbot/z.py (item 053 ...`, exit 1; code committed with a step file gives none. Holds.
- Template clause "with `python3 scripts/mutants.py --ref <that sha>`": `test_ref_is_required` (new; exit 2 without `--ref`). Holds.
- The rest of the template line is unchanged and spoken to by the item-124 b-cases (L6298-L6323) and `test_mutant_base_b18_line_between_marker_and_table` (L6333). Holds.
- ENV_FACT_RULE "quoted as the exact command ... UTC time ... output": step 1 writes this item's own facts M1-M3 in that shape (05). Text pinned by `test_env_fact_rule_in_run_item`; T2/T4 mutants. Holds.
- "labelled `(unverified)`, and no step plans on it" and "a hand-off that repeats ...": text pin only (T2). No checker exists (Limits). Holds as text.
- "`-I` and `-E` make Python ignore every `PYTHON*` variable": M1 (`False None`). "a run under either sets the guard as `-B -X pycache_prefix=<pyc dir>`": M2 (`True <pyc dir>`); 119/05 L52-L53 already measured it. Holds if printed (else step 1 stops).
- Test docstrings: "in none of the two templates and three agent texts" = 5 parametrized files; "the same commit and the same runner call" = MB_COMMIT and MB_RUNNER; "one whole line" = `splitlines().count == 1`; "refuses to start without it" = exit 2 with the argparse message. Hold.

| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| 1. Template line keeps the startswith pin | `lines[i-1].startswith(MB_SENTENCE)` (L6432) | New L13 = new MB_SENTENCE + " (item 124)."; new verification L11 = new MB_SENTENCE + "; 05's BASE line is quoted in prose, never in a fence (item 124)." Only the leading clause changes (old: "Run mutants only with `python3 scripts/mutants.py` at the committed build sha;"), and MB_SENTENCE changes the same way | holds, both files |
| 2. MB_SENTENCE once per template | `text.count(MB_SENTENCE) == 1` (L6430) | Each template holds one sentence line (L13, L11); "holds both" occurs 0 times in templates/ today (R3 Grep), so the new text is nowhere else | 1 and 1 |
| 3. MB_06_CLAUSE | count 1 in verification.md, 0 in build-report.md (L6431) | Step 3 does not touch the tail | 1 / 0, unchanged |
| 4. Old phrase gone | `count(MB_SENTENCE_OLD) == 0` in 5 files | Now: build-report 1, verification 1, i2 0, i3 0, a1 0 = 2. After step 3: 0 + 0 + 0 + 0 + 0 = 0 | 5 of 5 pass |
| 5. Tie to MB_AGENT | `part in MB_SENTENCE and part in MB_AGENT` | MB_COMMIT: MB_AGENT L6256 "Run mutants only at a commit that holds both the build and its item's 05 (I2..." holds it; new MB_SENTENCE holds it. MB_RUNNER "scripts/mutants.py --ref <that sha>`": MB_AGENT L6258 "`scripts/mutants.py --ref <that sha>` (no" holds it; new MB_SENTENCE "`python3 scripts/mutants.py --ref <that sha>`;" holds it | 2 of 2 parts |
| 6. New ids | count of collected ids added | old_text_gone 5 + sentence_matches_agent 1 + env_fact_rule 1 + ref_is_required 1 = 8 | S0 + 8 |
| 7. Mutant expected failures | failed ids that passed in BASE | T1 restores the old line exactly ("Run mutants only " + "with `python3 scripts/mutants.py` at the committed build sha" + "; paste..."): MB_SENTENCE count 0, so template_lines[build-report] fails; old phrase count 1, so old_text_gone[build-report] fails; = 2. T2: the line differs from ENV_FACT_RULE, so env_fact_rule fails; = 1. T3: verification.md no longer holds MB_SENTENCE, so template_lines[verification] fails; old phrase still 0, so old_text_gone passes; b1_value_entry reads only `Mutant base:` lines and fences, so it passes; = 1. T4: same as T2; = 1. No row edits a .py file and the ids are fixed lists, so no IDS CHANGED | 2, 1, 1, 1; ROWS 4 |
| 8. M1/M2 expected lines | docs + 119/05 | M1: -I implies -E, and -E ignores PYTHONDONTWRITEBYTECODE and PYTHONPYCACHEPREFIX, so `sys.dont_write_bytecode` = False and `sys.pycache_prefix` = None, printed `False None`. M2: -B sets dont_write_bytecode True; -X pycache_prefix sets the prefix (command line wins, sys docs); 119/05 L52-L53 printed `True <scratch>/iso` for the same flags | `False None`; `True <pyc dir>` |
| 9. Anchor uniqueness in built files | mutants.py: anchor occurs once | T1: in build-report.md only L13 holds "at a commit that holds both" (Grep today: 0 in templates/). T2: "unverified" occurs 0 times in run-item.md today, so only the new line holds it. T3: "`python3 scripts/mutants.py --ref <that sha>`" in verification.md only on L11 (L10 names no runner call). T4: the lower-case "pycache_prefix=<pyc dir>" occurs only in the new line (L21 has `PYTHONPYCACHEPREFIX=<pyc dir>` and `sys.pycache_prefix`, neither followed by "=<pyc dir>" in lower case) | 4 of 4 once |
| 10. `--ref` required | argparse on `mutants.main(["--rows", "x"])` | mutants.py L285 `--ref` required, L286 `--rows` given, L287 `--paths` optional, so only `--ref` is missing; argparse prints "the following arguments are required: --ref" and exits with status 2 (argparse docs) before main's L294 | exit 2, message holds `--ref` |
| 11. Done looks like (request L18) | 3 parts | run-item sentence present and pinned: rule 6 / test env_fact_rule. Two template lines match the agent sentence: rules 1, 2, 5. Old text 0 times: rule 4 | 3 of 3 |
| 12. Totals | as-is + fixed + removed = rows | 59 + 5 + 4 = 68 | 68 |

`check_handoff output (run by the orchestrator 2026-11-30 23:41 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 7
fact-check rows: 68
totals line: 68 rows -> 59 as-is, 5 fixed, 4 removed
PASS
```
