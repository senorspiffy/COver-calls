# 04 Build plan - 120
Fit verdict: FIT WITH CHANGES

Fit check. 120 is test-and-template tooling for 117's `--added` check (scripts/check_pipeline.py L1835 `_ADDED_FLAGS`, L1839-1856 `_added_lines`). It does not touch the strategy, the ~$3k account rules, ccbot/, config/ or 001's rule text. 03 Status is READY, and its check_handoff run passed (86 rows, 56/30/0). I checked every symbol 03 names on the working tree of daily-fixes/2026-11-28 (Read, 2026-11-28). `_ADDED_FLAGS` is at L1835 with 6 entries. `_git` in cp is at L1625-1638 with no `env=`. In tests/test_pipeline_check.py: the test `_git` at L287-290 (GIT_CONFIG_GLOBAL devnull, NOSYSTEM), `NO_GIT` L71, `_pins` L6277, `_unresolved` L6340, `_collected_ids` L6348, `CALLS`/`T117`/`NEW117` L6502-6504, `_calls_repo` L6509, `_commit117` L6523, `_sha` L6537, `_at117` L6542, `_f_ii` L6549, `test_added_rename_counts_with_no_renames` L6631, and the end of the 117 block at L6836. `STRAY_RUN_HEADING` is at check_pipeline.py L515. All match.

There are two conflicts with this branch's other items, so the verdict is "with changes":
- **C1 (item 119, builds before 120).** 119/03 step 6 adds `- Info rows: ...` to templates/build-plan.md "after the Compound checks line", which is the exact slot 03 step 4 gives T-120. Its pin test also asserts "the line before it starts with `- Compound checks:`". After 119 is built, inserting T-120 there would push 119's line down, and any adjacency pin 119's 04 adds would break. **Change:** insert T-120 as the last bullet of `## Guardrail tests`, on the line just before `## Expected result`. The pin test asserts section membership and order (after the Compound checks line), not adjacency. This works whether or not 119's line is there. The text of T-120 is unchanged.
- **C2 (isolation edge R3 missed).** `git -c k=v` passes its settings to child processes in `GIT_CONFIG_PARAMETERS`, and those settings beat every config file, including the repo-local hostile setting each fixture depends on. `_at120` deletes `GIT_CONFIG_COUNT` but not this variable. Global and system gitattributes files are read even with GIT_CONFIG_GLOBAL=/dev/null, because core.attributesFile defaults to an XDG path. **Change:** `_at120` also deletes `GIT_CONFIG_PARAMETERS`, sets `XDG_CONFIG_HOME` to a non-existent dir, and sets `GIT_ATTR_NOSYSTEM=1` (see research 2-3). Each of these hazards already fails loud through a sanity leg, so this removes flakiness, not a vacuous pass.
- **C3 (sanity leg, step 3e).** 03's `-U0` sanity leg says "a line after `@@` that starts with " " or is empty". `out.split("\n")` always ends in `""` because of the final newline, so the "is empty" clause would pass with no context line at all. **Change:** assert the exact line list after the first `@@`, taken from `out.rstrip("\n").split("\n")`: `[" x", "", "+(d, e, g) = f(y)"]`. This is Self-check S5's derivation. It also proves that `diff.suppressBlankEmpty` took effect (without it the second entry is `" "`). I2's measurement M-U0 confirms or contradicts it. A contradiction is a Deviation (stop and write it up), never a silent edit.

Recurring issues checked (item 013): RI-001 (ESCALATED), RI-014 (OPEN), and the GUARDED entries this item touches: RI-002, 004, 005, 006, 007, 009, 010, 012, 015. Results are in "Recurring issues check" at the end.

## Extra research (with sources)
1. **The attribute route (M-attr) has an upstream test.** git's own t4020-diff-external.sh sets `git config diff.parrot.command echo` and `file diff=parrot`, then runs `test_expect_success 'diff attribute and --no-ext-diff'` with `git diff --no-ext-diff >out && test_grep "^diff --git a/file b/file" out`. That is, `--no-ext-diff` turns off the `diff.<drv>.command` route and gives the internal diff. Source: https://code.googlesource.com/git/+/HEAD/t/t4020-diff-external.sh (fetched 2026-11-28). So M-attr outcome (a) is expected, and step 3b gets its `[attr]` id. It is still measured by I2 (step 0) on the runner's git, not assumed. Outcome (b) stays a LIVE HOLE stop. An attempt to read `run_diff_cmd` in diff.c (raw.githubusercontent.com/git/git/master/diff.c) was cut off at 75,943 characters before the function, so the code path is not quoted.
2. **`GIT_CONFIG_PARAMETERS` (C2).** The git commit "pass "git -c foo=bar" params through environment" says these values are put "in an environment variable ... which we consult when looking at config (both internally and via calls "git config")". The patch defines `#define CONFIG_DATA_ENVIRONMENT "GIT_CONFIG_PARAMETERS"`. Sources: https://googlers.googlesource.com/jrn/git/+/2b64fc894dada0916558fd0bfd19c50631f978cb and https://github.molgen.mpg.de/git-mirror/git/commit/2b64fc894dada0916558fd0bfd19c50631f978cb.patch (fetched 2026-11-28). A pytest started under a `git -c ...` wrapper (an alias, a hook) passes them to cp._git.
3. **Attribute files outside config (C2).** gitattributes(5): core.attributesFile's "default value is $XDG_CONFIG_HOME/git/attributes. If $XDG_CONFIG_HOME is either not set or empty, $HOME/.config/git/attributes is used instead", and system-wide attributes go in "$(prefix)/etc/gitattributes". Source: https://www.man7.org/linux/man-pages/man5/gitattributes.5.html (fetched 2026-11-28). With GIT_CONFIG_GLOBAL=/dev/null, core.attributesFile is unset, so the XDG default is still read. Setting `XDG_CONFIG_HOME` to a non-existent directory skips it. `GIT_ATTR_NOSYSTEM` is not on that page. I know it as git's switch for skipping the system attributes file, but that is UNVERIFIED here. I2 runs `git help git | grep -c GIT_ATTR_NOSYSTEM` (or greps the installed git.txt) and pastes the count. An unknown variable is ignored by git, so setting it cannot do harm. If the count is 0, 05 says so and the line stays as harmless.
4. **Textconv on text files (M-tc)** stays a measurement. gitattributes(5) discusses textconv only for binary files ("Sometimes it is desirable to see the diff of a text-converted version of some binary files"), and no sentence there limits it to binary (same man7 page, fetched 2026-11-28). Both outcomes are defined in 03 step 3d, and I keep them.
5. **Out of scope, noted for A1 (no item needed now).** Config that changes *which* lines are `+` (`diff.algorithm`, `diff.indentHeuristic`) can only re-pair moved lines. That adds both `+` and `-` copies, so it over-counts k (the safe side). `diff.srcPrefix`/`diff.dstPrefix` are covered by `--default-prefix` on current git (03 R1-32), and the fixture uses only `diff.noprefix`.

## Files to create/change
1. **tests/test_pipeline_check.py**: a new block `# Item 120 (RI-002 near miss): one fixture per _ADDED_FLAGS entry.` Placement: after `test_added_docstrings` (the last 117 test, L6831-6835 today). Find it by name at build time, because 123 and 119 build first and may shift lines. 121's block goes after this one. Contents:
   - `T120_TEMPLATE_LINE`: T-120 from 03's Implementation map, word for word (one physical line, with the `→` character).
   - `_at120(repo, monkeypatch)`: calls `_at117(repo, monkeypatch)`, then `setenv GIT_CONFIG_GLOBAL os.devnull`, `setenv GIT_CONFIG_NOSYSTEM "1"`, `delenv GIT_CONFIG_COUNT` and **`delenv GIT_CONFIG_PARAMETERS`** (both with `raising=False`), and **`setenv XDG_CONFIG_HOME str(repo.parent / "no-xdg")`** and **`setenv GIT_ATTR_NOSYSTEM "1"`** (C2). `_at117` is unchanged.
   - `_silent_script(tmp_path) -> str`: as in 03 step 1.
   - `_diff_without(repo, flag, a, b, path) -> (stdout, exit)`: as in 03 step 2. It is test-side subprocess only and inherits os.environ after `_at120`.
   - Tests (all `@NO_GIT`; each fixture is built on `_f_ii(tmp_path)` unless stated, with repo-local `_git(repo, "config", ...)` before `_at120`):
     - `test_added_flag_color[color.ui]`, `[color.diff]`: 03 step 3a.
     - `test_added_flag_ext_diff[external]`, plus `[attr]` if M-attr gives (a): 03 step 3b. `[attr]` writes `calls.txt diff=xd` to `repo/.git/info/attributes` (after `mkdir(parents=True, exist_ok=True)`) and sets `diff.xd.command`.
     - `test_added_flag_noprefix`: 03 step 3c.
     - `test_added_flag_textconv`: 03 step 3d, written in the one form M-tc decides. The docstring pastes the M-tc command and output.
     - `test_added_flag_U0_context_config`: 03 step 3e, with the C3 sanity assert (an exact line list after `@@`).
     - `ADDED_FLAG_ROWS` plus `test_added_flag_table_matches_tuple`: 03 step 3f. Values are `test_pipeline_check.py::<test id>` strings, the form `_unresolved` prefixes with `tests/`, or `EQUIVALENT (pinned by test_pipeline_check.py::<id>): <reason>` parsed by `_pins`. The asserts: set equality with `cp._ADDED_FLAGS`; no duplicates in the tuple; every EQUIVALENT value has `_pins(...)` not None; `_unresolved(all ids, _collected_ids()[0]) == []`.
     - `test_added_flag_rule_template_line` (C1): `lines.count(T120_TEMPLATE_LINE) == 1`. With `g = lines.index("## Guardrail tests")`, `e = lines.index("## Expected result")`, `c` = the index of the one line starting `- Compound checks:`, and `t = lines.index(T120_TEMPLATE_LINE)`, it asserts `g < c < t < e`, and that no line between `g` and `t` starts with `## `. Also `cp.STRAY_RUN_HEADING.match(T120_TEMPLATE_LINE) is None`, and the line does not start with `Suite:` or `Scratch dir:`.
2. **templates/build-plan.md**: T-120 inserted once, as the last `- ` bullet under `## Guardrail tests`, on the line before `## Expected result` (C1). This is a RULE_PATHS change, so the person's OK is needed in PR review. The PR body gets a section "Rule text for your review (item 120)" with T-120 word for word, the M-attr and M-tc results, the `-U0` and (if any) textconv EQUIVALENT reasons, and the C1 placement.

No file under scripts/, ccbot/, config/ or .claude/ changes. `test_git_call_census` stays at 56 (S9).

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <path>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines (k = 0 only when every base gives 0; with two or more bases a clean `git merge-tree` result decides); a `not computed` line means keep the old code; never compare a branch's text with HEAD's (item 117).

Build order for I2:
1. **Step 0 measurements** (03 step 0: M-col, M-ext, M-attr, M-tc, M-pfx, M-U0) in I2's scratch dir, with `git --version` pasted. Before any test is written, also run two C2 checks: (i) the `GIT_ATTR_NOSYSTEM` doc count; (ii) one M-col run with `GIT_CONFIG_PARAMETERS="'color.ui'='never'"` exported, to show it masks the repo-local `always`. That proves why the delenv is needed. If it does not mask, 05 notes it and the delenv stays as harmless. All are pasted in 05 under "Step 0 measurements (item 120)". An M-U0 line list other than `[" x", "", "+(d, e, g) = f(y)"]`, or an M-attr outcome (b), is a stop, as 03 defines.
2. Write the block. Re-read templates/build-plan.md as it is after 119's build, and insert T-120 per C1.
3. `pytest tests/test_pipeline_check.py -k "test_added_ or census"`: before, I2's own count, expected 37 (03 S7). After, +9 (expected M-attr (a), per research 1), all passing. Outcome (b) stops the build, so +8 is never shipped. Paste pytest's own line (RI-006). Then the full suite as `Suite:`.
4. **Mutants**: the 8 from 03 step 5 (A-nocolor, A-noext, A-notextconv, A-noprefix, A-U0, M4, A-add, M-T120), plus 3 new ones. M-T120b (C1) moves T-120 to just above `## Guardrail tests`, with expected failed set {flag_rule_template_line}. M-pin and M-id are table-text mutants (see Guardrail tests), each with expected set {table}. That makes 11 mutants. Run each in a scratch worktree with PYTHONDONTWRITEBYTECODE=1, a fresh PYTHONPYCACHEPREFIX per mutant, and the `True <pyc dir>` env line pasted (RI-015). Then restore the file and confirm by sha256. Expected failed sets are as in 03 step 5 (A-noext includes `[attr]` on outcome (a)). Any extra or missing id is explained in 05 before FIT.
5. **No-code check** (03 step 6): `git diff --stat <build base> HEAD` shows only tests/test_pipeline_check.py, templates/build-plan.md, work/120/ and log files. `-- scripts/ ccbot/` is empty.
6. `python3 scripts/check_pipeline.py` on the branch: exit as before the build, with no new INCOMPLETE for 120 beyond its pending steps.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Step 0 measure (M-col, M-ext, M-attr, M-tc, M-pfx, M-U0) | Tests and checks 1; outcomes as 03, M-attr expected (a) per research 1 |
| Step 1 `_at120` isolation helper | Files 1 `_at120`, extended by C2 (GIT_CONFIG_PARAMETERS, XDG_CONFIG_HOME, GIT_ATTR_NOSYSTEM) |
| Step 1 `_silent_script` | Files 1 `_silent_script` |
| Step 2 `_diff_without` (test-side, census 56) | Files 1 `_diff_without`; Files "census stays 56" |
| Step 3a colour, two ids | Files 1 `test_added_flag_color[color.ui]` and `[color.diff]` |
| Step 3b ext-diff `[external]` (+ `[attr]` on M-attr (a)) | Files 1 `test_added_flag_ext_diff` |
| Step 3c noprefix (path is the kill) | Files 1 `test_added_flag_noprefix` |
| Step 3d textconv, kill or EQUIVALENT pin per M-tc | Files 1 `test_added_flag_textconv` |
| Step 3e -U0 EQUIVALENT pin, context config | Files 1 `test_added_flag_U0_context_config`, sanity tightened by C3 |
| Step 3f `ADDED_FLAG_ROWS` + table test (set equality, no dup, pins, collected) | Files 1 `test_added_flag_table_matches_tuple` |
| Step 4 T-120 template line + pin test | Files 2 and Files 1 `test_added_flag_rule_template_line`; placement changed by C1 (last bullet of the section, order not adjacency) |
| Step 5 mutants (8) | Tests and checks 4 (the 8, plus M-T120b, M-pin, M-id = 11) |
| Step 6 no-code check | Tests and checks 5 |
| Step 7 PR text "Rule text for your review (item 120)" | Files 2 (PR body), incl. C1 placement |
| Missing inputs: git on PATH | `@NO_GIT` on every new git test |
| Missing inputs: runner global/system config hostile | `_at120` (extended by C2); sanity legs |
| Missing inputs: hostile config not taking effect | every fixture's sanity leg asserts with git output in the message |
| Missing inputs: silent.sh not executable / whitespace path | `_silent_script` asserts; `why is None` main assert |
| Missing inputs: M-attr not measured | no `[attr]` id; I3 cannot FIT (03) |
| Missing inputs: M-tc not measured | no textconv id, so the table test fails |
| Missing inputs: M-U0 not measured / differs | no EQUIVALENT row; a kill fixture instead, or a Deviation stop (C3) |
| Missing inputs: `.git/info` absent | `mkdir(parents=True, exist_ok=True)` in `[attr]` and textconv |
| 001 strategy rule text (slack, tolerance, cap) | DROPPED: 120 changes no rule the person trades by; the only rule text is T-120, for the person's OK in PR review |

## Guardrail tests
- Feasibility: "every flag has a kill or a measured EQUIVALENT" → counts dated 2026-11-28. Behaviour kills already measured: colour, ext-diff and prefix by A1 (logs/audit/2026-11-28-117.md L64-72), renames by 117 I2 (M4). The table test kills 6 of 6 single drops (S6). All are pinned by `test_added_flag_table_matches_tuple` plus the per-flag fixtures. The `-k` count is 37 → 46 expected (S7).
- Feasibility: T-120 slot → `test_added_flag_rule_template_line` (count == 1, in-section order), M-T120 and M-T120b.
- Missing inputs: git absent → `@NO_GIT` skip (pytest shows it skipped, never passed).
- Missing inputs: M-tc absent → `test_added_flag_table_matches_tuple` fails, because the textconv row has no collected id.
- Missing inputs: a hostile setting that does not take effect → each fixture's sanity leg (colour `\x1b`, ext-diff no `@@`, noprefix header, textconv per M-tc, U0 exact line list).
- Compound checks: `test_added_flag_table_matches_tuple` (4 asserts) → A-add kills set equality; a duplicated entry kills the no-dup assert (S6); an EQUIVALENT value without `(pinned by ...)` kills the `_pins` assert; an id that is not collected kills `_unresolved`. I2 runs the last two as table-text mutants (M-pin: drop `(pinned by ...)` from the -U0 row; M-id: misspell the noprefix id), each with expected set {table}.
- Guard flags: `_ADDED_FLAGS`, scripts/check_pipeline.py:1835 → one mutant per entry (A-nocolor, A-noext, A-notextconv, M4, A-noprefix, A-U0), each with a fixture that sets the overridden config and a sanity leg showing it takes effect without the flag. `-U0` (and `--no-textconv` on M-tc (b)) is EQUIVALENT (pinned by the step 3e/3d test), with the reason from the measured run. `test_added_flag_table_matches_tuple` asserts the table equals the tuple (item 120, T-120 applied to itself).

## Expected result
- tests/test_pipeline_check.py: 9 new collected ids (expected M-attr (a)), all passing. `-k "test_added_ or census"` goes from 37 to 46 passed. The full suite is pasted from pytest's own line.
- templates/build-plan.md: one `+` line (T-120), the last bullet under `## Guardrail tests`. `test_added_rule_template_line` and `test_rules_branch_template_line`, plus whatever 119 pins, still pass.
- Mutants: 11 (6 flag drops, A-add, M-T120, M-T120b, M-pin, M-id), each failing exactly its named set. "Done looks like" is met: dropping any one flag fails a named test (the table test for all 6, plus the behaviour fixture for 5 of 6, or 4 of 6 if M-tc gives (b)).
- scripts/, ccbot/, config/, .claude/ unchanged. Census 56.
- For 121 (builds next on the same tests): `_at117` and `_ADDED_FLAGS` are untouched, and 121's block goes after `test_added_flag_rule_template_line`. For 122: 120 changes no scripts/check_pipeline.py line, which corrects 122/03 row 74's statement for 120, so 122's I1 should re-read it.

## Recurring issues check
- RI-001 (ESCALATED): checked. No count is asserted without a source. The behaviour kills come from A1 or 117 I2 measurements, or are I2 step 0 measurements with both outcomes defined. M-attr's expected outcome now has an upstream test (research 1) and is still measured.
- RI-014 (OPEN): checked. Full throwaway clones only. No shallow or single-branch path changes.
- RI-002 (GUARDED, this item's class): checked. Every hostile config has either a k = 1 vs k = 0 (or wrong path) fixture, or a measured EQUIVALENT pin. C3 removes a sanity leg that could pass on nothing. C2 removes config sources that could mask a fixture.
- RI-004/005: checked. The C3 line list is re-derived from S5. The new count of 9 ids is re-derived from S7 for M-attr (a): 2 + 2 + 1 + 1 + 1 + 1 + 1 = 9, and 37 + 9 = 46.
- RI-006: checked. Counts come from pytest's own line. Mutant expected sets are listed by id: 6 + A-add + M-T120 + M-T120b + M-pin + M-id = 11.
- RI-007, RI-009, RI-010, RI-012, RI-015: checked. Scope is FULL. Build order 123, 119, 120, 121, 122 is respected (C1 handles 119's line). The pin test is code, not agent text. Exact set/list equality is used. The mutant env lines are in Tests and checks 4.
- RI-008, RI-011, RI-013, RI-003: not touched.

Log fields: FIT WITH CHANGES | 2 files planned
