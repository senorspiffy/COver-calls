# 03 Research hand-off - 135
Status: READY
## Fact check
Sources opened 2026-11-30 by R3 (WebFetch; repo files read in the daily-fixes/2026-11-30 checkout). No non-English sources (02: languages N/A). No shell: every count I could not compute by reading is handed to I2 as a named measurement in the map.

| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 01 F1: diff-env loop is a presence test `if var in os.environ`, prints `ADDED: not computed ({var} set) (item 117)`, returns 1, before the pathspec loop, the path pre-check and any git call | scripts/check_pipeline.py L2217-2230 | VERIFIED | - |
| 01 F2: only fixture is `test_added_diff_env_not_computed[GIT_EXTERNAL_DIFF\|GIT_DIFF_OPTS]`, value `"x"`, `_f_ii` repo, `@NO_GIT`, exit 1 + exact line | tests/test_pipeline_check.py L7345-7354 | VERIFIED | - |
| 01 F3: 127 `any_value` test: `["0", ""]`, ids `zero`/`empty`, `_no_env121`, `_raise_git`, no repo, sets only `GIT_LITERAL_PATHSPECS`, exit 1 + exact line | tests/test_pipeline_check.py L7747-7758 | VERIFIED | - |
| 01 F4: `_no_env121` unsets both 117 diff variables and the four `_PATHSPEC_ENV`; `_raise_git` raises `AssertionError(f"git run: {a}")` | tests/test_pipeline_check.py L7699-7706 | VERIFIED | - |
| 01 F5: `_git_ok` calls module-level `_git`, so patching `cp._git` covers the branch read at L2230, the first git call after the env loops and pre-check | scripts/check_pipeline.py L1921-1931, L2230; `main` dispatches `--added` first, L2660-2661 | VERIFIED | - |
| 01 F6: `test_added_docstrings` walk joins `str` Constant parts of the first print argument, collects `\(item (\d+)\)$`, asserts `>= 8` and `== {"117","121"}`; an untagged print adds nothing | tests/test_pipeline_check.py L7479-7499 | VERIFIED | - |
| 01 F7: 8 prints start `ADDED:` and contain `not computed`: L2219, L2223, L2227-2228, L2232, L2236, L2239, L2244, L2247 (6 x 117, 2 x 121) | scripts/check_pipeline.py L2217-2248; logs/audit/2026-11-30-127.md L46 | VERIFIED | - (I2 measures, map step 2) |
| 01 F8: L2251 has no `not computed`; L2257 joins to `": not computed ("...`; L2214 passes a Name (joined text empty) | scripts/check_pipeline.py L2214, L2251, L2257 | VERIFIED | - |
| 01 F9: docstring "Each guard that can't be met prints one `ADDED: ... not computed (...) (item 117 or 121)` line, exit 1"; pinned as `A127` | scripts/check_pipeline.py L2199-2200; tests L7148 | VERIFIED | - |
| 01 F10: A1 mutant results on 912e2d3: MNEW-untagged, MNEW-items, D-nonempty, D-notx survive (76 passed); MNEW-130 killed by `test_added_docstrings` | logs/audit/2026-11-30-127.md L61-75 | VERIFIED | - |
| 01 F11: survivors fail closed only: same diff sha256 unset / empty / `0` on git 2.43.0 with `--added`'s flags; `GIT_EXTERNAL_DIFF=` without `--no-ext-diff` dies "cannot run :" | logs/audit/2026-11-30-127.md L77-80 | VERIFIED | - |
| 01 F12: `_ADDED_FLAGS` includes `--no-ext-diff` and `-U0` | scripts/check_pipeline.py L2115 | VERIFIED | - |
| 01 F13: os.environ "A mapping object where keys and values are strings that represent the process environment" | https://docs.python.org/3/library/os.html | VERIFIED | - |
| 01 F14: truth value: empty sequences `''` are false; `"0"` is truthy; D-nonempty refuses `"0"`, passes `""` | https://docs.python.org/3/library/stdtypes.html | VERIFIED | - |
| 01 F15: `ast.JoinedStr` / `ast.FormattedValue` descriptions | https://docs.python.org/3/library/ast.html | VERIFIED | - |
| 01 F16: `ast.walk` description | https://docs.python.org/3/library/ast.html | VERIFIED | - |
| 01 F17 (main): adjacent literals concatenate and may mix raw, triple-quoted and formatted literals, so L2227-2228 is one first argument | https://docs.python.org/3/reference/expressions.html (6.2.3.2) | VERIFIED | - |
| 01 F17 (sub-claim): the joined text of L2227-2228 ends `(item 121)`, "supported" by 127's walk (A1 Math row 1) | logs/audit/2026-11-30-127.md L46 | VERIFIED with correction | fixed: A1 row 1 is a count by reading guard sites, not walk output, and `set(items) == {"117","121"}` is met by L2223 alone, so it does not support the sub-claim. Map step 2 has I2 print the 9 `ADDED:` joined texts before writing the assert; the new assert fails on the shipped code if this text does not end `(item 121)` |
| 01 F18: Python 3.14 adds `ast.TemplateStr` / `ast.Interpolation`; no t-string in `added_report` | https://docs.python.org/3/library/ast.html ("Added in version 3.14"); scripts L2198-2265 | VERIFIED | - |
| 01 F19: GIT_EXTERNAL_DIFF "When ... is set, the program named by it is called to generate diffs, and Git does not use its builtin diff machinery." | https://raw.githubusercontent.com/git/git/master/Documentation/git.adoc | VERIFIED | - |
| 01 F20: `external_diff_env.cmd = xstrdup_or_null(getenv("GIT_EXTERNAL_DIFF"));` and `if (external_diff_env.cmd)`: `""` and `"0"` count as set | https://raw.githubusercontent.com/git/git/master/diff.c (`external_diff()`) | VERIFIED | - |
| 01 F21: GIT_DIFF_OPTS "Only valid setting is "--unified=??" or "-u??" ... takes precedence over any "-U" or "--unified" option" | https://raw.githubusercontent.com/git/git/master/Documentation/git.adoc | VERIFIED | - |
| 01 F22: git's parsing of GIT_DIFF_OPTS `""` / `"0"` UNVERIFIED (getenv site not found) | https://git.lorimer.id.au/gitweb.git/diff_plain/0da0e9268b4825cafb27bb0e07b43fae30bb33da (Jeff King, Jan 2019, "builtin_diff(): read $GIT_DIFF_OPTS closer to use") | VERIFIED with correction | fixed: new source. `builtin_diff` does `diffopts = getenv("GIT_DIFF_OPTS"); if (!diffopts) ; else if (skip_prefix(diffopts, "--unified=", &v)) xecfg.ctxlen = strtoul(...); else if (skip_prefix(diffopts, "-u", &v)) ...`. `""` and `"0"` match neither prefix, so git ignores them (as of that commit; the master raw fetch is truncated before `builtin_diff`, so current master is not re-read). This agrees with A1's 2.43.0 measurement. No docstring or code text uses it (map step 3) |
| 01 F23: git's Boolean env rule applies only to variables marked "Boolean"; neither variable is marked Boolean | https://raw.githubusercontent.com/git/git/master/Documentation/git.adoc | VERIFIED | - |
| 01 F24: `--no-ext-diff` "Disallow external diff drivers"; patch text customisable "via the `GIT_EXTERNAL_DIFF` and the `GIT_DIFF_OPTS` environment variables" | https://git-scm.com/docs/git-diff | VERIFIED | - |
| 01 Numbers: truth table shipped / D-nonempty / D-notx for `"x"`, `"0"`, `""` | F1, F13, F14; my derivation (Self-check row 4) | VERIFIED | - |
| 01 Numbers: variant `not in (None, "0")` passes `"0"`, refuses `""`, killed only by a zero id (R1: UNVERIFIED by a run) | my derivation (Self-check row 4) | VERIFIED | - (I2 runs the row, step 5) |
| 01 Numbers: kill path: through -> `_git_ok("branch", ...)` -> `_raise_git` -> AssertionError; `calls.txt` passes the L2226 check | scripts L2226, L2230, L1921-1931; tests L7705-7706 | VERIFIED | - |
| 01 Numbers: ids 2 vars x 2 values = 4, one var = 2; 4 also pin a var-specific mutant | arithmetic; Self-check row 5 | VERIFIED | - |
| 01 Numbers (a): filter selects 8; MNEW-untagged and MNEW-items selected and not tagged, so killed | scripts L2217-2248; Self-check row 2 | VERIFIED | - |
| 01 Numbers (a): `== 8` also catches a deleted guard or a lost `ADDED:` prefix; `>= 8` only catches lost tags; upkeep trade-off as 127's `len(func) == 1` | tests L7488, L7498; Self-check row 3 | VERIFIED | - |
| 01 Prior work: only 116, 117, 120, 121, 127 mention GIT_EXTERNAL_DIFF under work/ (besides 135), none adds a `""`/`0` fixture | Grep `GIT_EXTERNAL_DIFF` over work/ (R3, 2026-11-30): 116, 117, 120, 121, 127, 135 | VERIFIED | - |
| 01 Fit: test-only, no ccbot/, config/, broker, order or strategy path | request.md; map steps 1-5 | VERIFIED | - |
| 02 Past logs: F-1 (L99-100, L112-115), F-2 (L101, L116-119), mutant table L72-75, Tests 3 L77-80 | logs/audit/2026-11-30-127.md | VERIFIED | - |
| 02 Past logs: 07 point 2 (L84-88): new guard "would still need its own exact-output test" | logs/audit/2026-11-30-127.md L84-88 | VERIFIED | - |
| 02 Past logs: RI-012 status "still open in the 117 diff-env loop ... -> 135"; RI-015/RI-016 runner rules | logs/recurring-issues.md L142, L162-175; audit L104-105 | VERIFIED | - |
| 02 Past logs: 127 any_value shape; A1: both values needed (A-nonempty / A-notzero) | tests L7747-7758; audit L47-48, L68-69 | VERIFIED | - |
| 02 Past logs: no other work/13*/request.md mentions `added_report`, `test_added_docstrings` or `GIT_EXTERNAL_DIFF` | Grep over work/13*/request.md (R3, 2026-11-30): only work/135/request.md | VERIFIED | - |
| 02 Past logs: `_git_ok` has no try/except; check_pipeline.py has no broad `except` | scripts L1921-1931; Grep `except\b.*(Exception\|AssertionError)\|except\s*:` = 0 matches (R3) | VERIFIED | - |
| 02 FOR 1: all 9 `ADDED:` prints end in a tag (8 guards + L2251); a reworded `ADDED: cannot compute` guard and L2251 losing its tag pass both today's walk and the request's filter | scripts L2214-2264 (13 print calls, Self-check row 1); Self-check row 2 | VERIFIED | - |
| 02 FOR 2: Option 1 with 4 ids; `_no_env121` unsets both diff vars; var-specific mutant killed only with 4 ids | tests L7699-7702; Self-check row 5 | VERIFIED | - |
| 02 FOR 3: git treats a set-but-empty GIT_EXTERNAL_DIFF as set; neither var is Boolean; docstring must not copy "which git itself reads as off" | diff.c `external_diff()`; git.adoc; tests L7750 | VERIFIED | - |
| 02 AGAINST 1: both survivor pairs fail closed only; cost is agent time | logs/audit/2026-11-30-127.md L77-80, L87-88 | VERIFIED | - |
| 02 AGAINST 2: the AST pin cannot see `print(msg)`, t-strings, `sys.stdout.write`, `logging`, or a guard starting with a field | tests L7491-7496; ast docs | VERIFIED | - (residuals R-1 to R-4) |
| 02 AGAINST 3: refusing GIT_EXTERNAL_DIFF is over-refusal under `--no-ext-diff`; refusing GIT_DIFF_OPTS "is justified" while its `""`/`"0"` reading is UNVERIFIED | git-diff docs; git.adoc; F22 source | VERIFIED with correction | fixed: by the 2019 `builtin_diff` code, git ignores `""` and `"0"` (no `--unified=`/`-u` prefix), so refusing those two values is over-refusal for GIT_DIFF_OPTS too. Refusal is justified only for a value git reads (`-u<n>`/`--unified=<n>`). Named as the person's choice below |
| 02 Holes: L2219 joins to `ADDED: not computed ( set) (item 117)`, L2244 to `ADDED: not computed () (item 117)`; assert must be on `text`, not `items` | scripts L2219, L2244; tests L7496-7497 | VERIFIED | - |
| 02 Languages N/A: no new external claim enters the repo | map step 3 docstring cites only logs/audit/2026-11-30-127.md | VERIFIED | - |

**Totals:** 47 rows checked → **44 VERIFIED as-is**, **3 fixed**, **0 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)
## Removed claims
None.

## Decisions on 01/02 open questions
- (a) filter: **take 02 FOR 1, declared.** The new assert runs over every print whose joined text starts `ADDED:` (9 today). That set contains every print the request's filter (`ADDED:` + `not computed`) selects, so the request's assert is met and two more mutants die (reworded guard, L2251 tag lost).
- (a) count: **add `len(guards) == 8`** where guards = the `ADDED:` texts that contain `not computed`. Measured by I2 first (RI-001). A new guard then has to update the number next to the docstring's guard list, the same upkeep as 127's `len(func) == 1`.
- (a) blind spots (01 OQ3): **not built**, listed as residuals R-1 to R-4 below and in A1's checks.
- (b) shape: **Option 1**, a new no-git test, both variables x both values, one parametrize with explicit ids (4 ids).
- (b) docstring: repo evidence only, no git-parsing claim.
- **Alternative for the person (not built):** read the value the way git does. Refuse GIT_DIFF_OPTS only when it starts `--unified=` or `-u` (2019 `builtin_diff` code). Drop the GIT_EXTERNAL_DIFF guard, because `--no-ext-diff` is in `_ADDED_FLAGS`. That is a rule change and needs a new item. This item pins today's presence rule, which only over-refuses (exit 1 with a named line, never a wrong k).

## Implementation map
| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | Build base (RI-009): head of daily-fixes/2026-11-30. Test-only: change only tests/test_pipeline_check.py: `test_added_docstrings` (L7479-7499) in place, plus one new test right after `test_added_pathspec_env_any_value_not_computed` (L7758) under a `# Item 135` comment. No scripts/ edit. | branch head | 04 based on that head | `git diff <base>..<build> --stat` names only tests/test_pipeline_check.py. `test_git_call_census` unchanged | – |
| 2 | Test (a), in `test_added_docstrings`: inside the existing loop, also keep each joined `text` in a list `texts`. After the loop: `added = [t for t in texts if t.startswith("ADDED:")]`, `guards = [t for t in added if "not computed" in t]`, `assert len(guards) == 8, guards`, `assert all(t.endswith(("(item 117)", "(item 121)")) for t in added), added`. Keep the existing `items` asserts. Add to the docstring: "; every `ADDED:` line it prints ends in `(item 117)` or `(item 121)`, and 8 of them are `not computed` guards, tagged or not (item 135)." | the AST of scripts/check_pipeline.py | 2 new asserts, 0 new ids | First, I2 prints `added` and `guards` on the shipped code and pastes them: expect 9 and 8, with the L2227-2228 text ending `(item 121)` (fixes 01 F17 sub-claim). Then it writes the `8`. The test passes unmutated. Mutant rows (step 5): MNEW-untagged, MNEW-items, MNEW-reworded (`print("ADDED: cannot compute (nul path)")` guard before the branch read), M-2251 (L2251 tag removed), M-prefix (L2239 `"ADDED: "` removed). Each fails `test_added_docstrings`. M-2251 also fails `test_added_no_open_branches`, and M-prefix may also fail a shallow-clone exact-output test. I2 lists every failed id | `added`: 9 of 13 print calls in `added_report` (L2214, 2219, 2223, 2227, 2232, 2236, 2239, 2244, 2247, 2251, 2257, 2262, 2264). `guards`: 8 of 13. R3 read 2026-11-30. I2 re-measures with the test's own walk |
| 3 | Test (b): new `test_added_diff_env_any_value_not_computed`, `@pytest.mark.parametrize("var, value", [("GIT_EXTERNAL_DIFF", "0"), ("GIT_EXTERNAL_DIFF", ""), ("GIT_DIFF_OPTS", "0"), ("GIT_DIFF_OPTS", "")], ids=["ext-zero", "ext-empty", "opts-zero", "opts-empty"])`, no `@NO_GIT`. Body: `cp = _cp()`, `_no_env121(monkeypatch)`, `monkeypatch.setenv(var, value)`, `monkeypatch.setattr(cp, "_git", _raise_git)`, `assert cp.main(["--added", CALLS, "--", "calls.txt"]) == 1`, `assert capsys.readouterr().out == f"ADDED: not computed ({var} set) (item 117)\n"`. Docstring: "F-env 'any value' (item 135): a diff env variable set to `0` or the empty string gives the same named line, exit 1, before any git call. Over-refusal kept on purpose (A1 127 Tests 3: with --added's flags these values gave the same diff as unset on git 2.43.0); reading the value is a rule change for the person." It makes no claim about how git parses either variable. | env (var, value) | 4 ids | All 4 pass unmutated. Mutants: D-nonempty (`os.environ.get(var)`) fails `[ext-empty]`, `[opts-empty]`. D-notx (`os.environ.get(var) not in (None, "", "0")`) fails all 4. D-notzero (`os.environ.get(var) not in (None, "0")`) fails `[ext-zero]`, `[opts-zero]`. D-var (`(var in os.environ) if var == "GIT_EXTERNAL_DIFF" else os.environ.get(var)`) fails `[opts-empty]` only. The two `"x"` ids pass under all four. Live re-measure of the docstring's citation, by I2 on the runner's git: `git diff --no-color --no-ext-diff --no-textconv --no-renames --default-prefix -U0 HEAD~5 HEAD -- scripts tests \| sha256sum` with both vars unset, then each var set to `""` and `"0"` (5 runs): the same hash, and non-empty output | Fixtures: 4 of 4 pairs reach `var in os.environ` = True (Self-check row 4), so 4 of 4 refused. Runner env: I2 pastes `env \| grep -c -e GIT_EXTERNAL_DIFF -e GIT_DIFF_OPTS` (expect 0). Live git: 5 hashes measured by I2 |
| 4 | Ids: BASE selection count after the build = count before + 4 (step 2 adds 0) | pytest collect lines | 05 line | I2 takes both counts from pytest's own lines, never types 76 + 4 | – |
| 5 | Checks: full suite, pytest line as printed; `python3.11 -m py_compile tests/test_pipeline_check.py`; mutant table with `scripts/mutants.py` if on this branch (RI-016: sha256 vs build, BASE exit 0, same ids per row), selection `-k "test_added_ or census or research_handoff or repo_paths"`, env line `True <pyc dir>` per run with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX (RI-015). Rows: BASE, MNEW-untagged, MNEW-items, MNEW-reworded, M-2251, M-prefix, D-nonempty, D-notx, D-notzero, D-var, plus 127's MNEW-130 and A-nonempty re-run | build head | 05/06 rows | Each row's failed ids include exactly the ids named in steps 2-3 for it (extra exact-output ids listed by I2, never dropped). BASE exit 0 | – |

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| `GIT_EXTERNAL_DIFF` / `GIT_DIFF_OPTS` (`added_report` L2217) | unset: the loop goes on to the pathspec loop. Set to any value, `0` and `""` included: refused, never read as off | `ADDED: not computed (<var> set) (item 117)`, exit 1, no git run |
| literal text of a `print` first argument (step 2 walk) | a Name (`print(msg)`, e.g. L2214 `ADDED_USAGE`), a t-string, or an f-string starting with a field gives text that does not start `ADDED:`, so it is not selected | not a pass: listed as residuals R-1/R-2/R-4, A1 check 4. L2214 is the usage line on stderr, not a guard |
| `added_report` in the AST (step 2) | renamed or split: `len(func) == 1` fails | test fails, never passes |

No ticker screen: `ccbot/screen.TESTS` and `ccbot/missing.MISSING_POLICY` do not apply (no ticker, no PASS claimed).

Residuals (not fixed here): R-1 `print(msg)` guard; R-2 t-string guard (3.14); R-3 guard via `sys.stdout.write` or `logging`; R-4 guard whose f-string starts with a field; R-5 the docstring's guard list names no clause for L2244 (ls-tree failure), though the tag pin covers it; R-6 over-refusal of both diff variables (the person's choice, above).

## Recurring issues checked
- RI-001 (ESCALATED): every count in the map (9 / 8 of 13 prints, 4 of 4 pairs, +4 ids) is dated, and I2 re-measures it before writing it. No "always".
- RI-014 (OPEN): the new ids are pure (git stubbed), so they do not depend on clone depth. The step 3 live check runs git only to re-measure a citation, outside any test.
- RI-016 (OPEN): step 5 needs a BASE row, sha256 vs the build and the same ids per row.
- RI-012 (GUARDED, the item's link): both edges are now pinned. The diff loop gets `0`/`""` (negative edge of a value reading), and the walk selects untagged prints.
- RI-002 (GUARDED): nothing is defaulted. An unreadable print text is a named residual, never a pass.
- RI-004 / RI-005 (GUARDED): each mutant's failure set is re-derived in the Self-check.
- RI-006 (GUARDED): totals left to check_handoff. The id count comes from pytest.
- RI-015 (GUARDED): step 5 env line.
- RI-003, RI-007, RI-008, RI-009, RI-010, RI-011, RI-013: checked, not touched (no calendar; Scope FULL, test-only, built in 04-06; py_compile in step 5; build base in step 1; no hand list of conjuncts beyond the mutant rows derived below; no branch-diff logic; no realtest output).

## Self-check
Re-derive every numeric threshold in the map from that step's "How we check it" formula, and run every worked example against the trigger of the rule it shows. Show the arithmetic.
Rule text vs fixtures: for each clause of a rule text (template line, docstring, usage line), list every fixture outcome it speaks about and mark it holds, fails or silent; a clause that fails is fixed before READY, and a clause no fixture speaks about gets one (item 121).
| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| 1. Step 2 counts | joined text per print, then `startswith("ADDED:")` and `"not computed" in` | L2214 "" (Name); L2219 "ADDED: not computed ( set) (item 117)"; L2223 "... ( set) (item 121)"; L2227 "ADDED: not computed (path  is a glob ... directories) (item 121)"; L2232 "ADDED: open-branch check not computed () (item 117)"; L2236 "ADDED: not computed () (item 117)"; L2239 "ADDED: not computed (shallow clone; ...) (item 117)"; L2244 "ADDED: not computed () (item 117)"; L2247 "ADDED: not computed (path  matches no file in HEAD) (item 117)"; L2251 "ADDED: 0 open branches; diff not run (item 117)"; L2257 ": not computed ()"; L2262 ": k =  (bases )"; L2264 "  :: ". ADDED: 9 of 13; guards 8 of 13 (L2251 has no "not computed"); 9 of 9 end in 117/121 | `== 8` and `all(...)` hold on the shipped code (I2 measures) |
| 2. Step 2 mutants | added text ends in a tag? guard count == 8? | MNEW-untagged "ADDED: not computed (nul path)": no tag, guards 9. MNEW-items "...(items 117, 130)": ends ")" but not "(item 117)"/"(item 121)", guards 9. MNEW-reworded "ADDED: cannot compute (nul path)": selected, no tag, guards 8. M-2251 "ADDED: 0 open branches; diff not run": no tag. M-prefix L2239 "not computed (shallow...)": not selected, guards 7 | all 5 fail `test_added_docstrings` |
| 3. Old asserts vs the new mutants | `items` regex `\(item (\d+)\)$`, `>= 8`, set == {117,121} | today 9 items. MNEW-untagged / MNEW-items / MNEW-reworded: 9 items, set unchanged, pass. M-2251: 8 items, 8 >= 8, pass. M-prefix: 8 items, pass | the old asserts kill none of them, so the new asserts are needed |
| 4. Step 3 truth table | refuse iff condition is true for value v | shipped `var in os.environ`: "0" T, "" T. D-nonempty `bool(v)`: "0" T, "" F. D-notx `v not in (None,"","0")`: F, F. D-notzero `v not in (None,"0")`: "0" F, "" T. "x": T for all four | D-nonempty fails the 2 empty ids, D-notx all 4, D-notzero the 2 zero ids; "x" ids pass under all |
| 5. D-var | EXT by presence, OPTS by `get()` truthiness | ext-zero T, ext-empty T, opts-zero T ("0" truthy), opts-empty F | fails `[opts-empty]` only; 2 ids (one var) would miss it if that var were EXT, so 4 ids are kept |
| 6. Kill path of a "through" row | env loop false -> pathspec loop (all unset by `_no_env121`) -> L2226 on "calls.txt" (no ":" at 0, none of `*?[\`) -> L2230 `_git_ok` -> `_git` = `_raise_git` | AssertionError; no `except` in check_pipeline.py catches it (0 matches) | test fails; the exact-output assert would also fail if it were ever caught |
| 7. Id count | new ids | step 2: 0; step 3: 2 vars x 2 values = 4 | BASE after = before + 4 (I2 measures) |
| 8. Clause: `added_report` docstring "a diff env variable set" | fixtures that set one | "x" x 2 (L7345), "0" and "" x 2 (step 3): 6 of 6 exit 1 with the line | holds (was silent for `0`/`""` before 135) |
| 9. Clause: "Each guard that can't be met prints one `ADDED: ... not computed (...) (item 117 or 121)` line" | guards selected and tagged | 8 guards, 8 tagged (rule 1); untagged/plural/reworded/unprefixed guard caught (rule 2) | holds, now on both edges |
| 10. Clause: new test docstring "same named line, exit 1, before any git call" | 4 ids, `_raise_git` stub | exit 1 + exact line x 4; no git call or the stub raises | holds |
| 11. Clause: new test docstring citation "same diff as unset on git 2.43.0" | no pure fixture can speak (git stubbed) | step 3 live re-measure: 5 sha256 equal | covered by measurement, not a fixture |
| 12. Clause: `test_added_docstrings` new docstring "8 of them are `not computed` guards" | `len(guards) == 8` | rule 1: 8 | holds |

`check_handoff output (run by the orchestrator 2026-11-30 23:35 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 7
fact-check rows: 47
totals line: 47 rows -> 44 as-is, 3 fixed, 0 removed
PASS
```
