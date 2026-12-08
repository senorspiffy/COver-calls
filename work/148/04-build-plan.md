# 04 Build plan - 148
Fit verdict: FIT WITH CHANGES

I1 has no shell. I read repo facts with Read/Grep in this checkout (branch daily-fixes/2026-12-07) and cite them as path:line. Web sources were opened on 2026-12-07. The changes below are additions to 03's map and change none of its clauses. They are: (1) c4 is computed from `_walk`'s units, not from a path-limited `git log`; (2) the git grep failure case is defined and gets a fixture; (3) the CLAUDE.md `Code paths:` line format is fixed so the drift test can parse it; (4) the step 6 assert goes before the exit-code assert, otherwise it can never run while 122 fails; (5) the ADOPTS entry order and the BAD_LINE entry form are defined.

Constraints from the orchestrator, all kept: nothing under ccbot/ or config/ changes. The build is the check_pipeline Adopts rule and its tests, a root CLAUDE.md and its test, the Adopts line in work/148/request.md, and the plan30k findings reported in 05/06. No templates/, .claude/ or recurring-issues.md edit.

## Fit check
- ~$3k account / strategy rules: no effect. No ccbot/ or config/ file changes, and no rule the bot or the person trades by changes. The plan30k part is a report (map step 7). Any config change goes to the person (request.md L7).
- Existing code: the reader reuses `_walk` (scripts/check_pipeline.py L2320-2363), `_md_lines` (L743), `_open_at` (L2268), `_a1_results` (L766) and the injectable `walked` argument of `untracked_changes` (L2378). `main()` already ORs `untracked[1]` into the exit code (L2857). ADOPTS adds one more term there. No probe in scripts/probe_guardrails.py anchors on `untracked_changes` (grep: no hits), so no probe anchor moves.
- Conflicts: none found. Grep for `ADOPT` in scripts/, tests/, .claude/, templates/ finds nothing. Grep for `CLAUDE.md`/`AGENTS.md` outside work/ and logs/ finds nothing. No test lists every printed line prefix, so a new `ADOPTS:` line breaks no existing assert.
- Known red test (122): `test_repo_pipeline_has_no_skipped_items` asserts `code == 0` at tests/test_pipeline_check.py L247, before the line asserts. See step 6 for the risk and the placement fix.
- Why not FIT as-is: the five changes listed at the top. Without them, c4 can miss the merge unit, a git grep failure is undefined, and the drift test cannot parse the 03 wording, because ``and any `.py` under `work/<ID>/` `` gives a backticked token ending in `/`, which would break tuple equality.

## Extra research (with sources)
1. **Project threads read CLAUDE.md but not hooks.** PR #46 came from a project thread (branch `claude/project-thread-gjf3ih`, request.md L13). Claude Code Projects docs: "A cloud thread starts with each repository's `CLAUDE.md` instructions, but not the repositories' `.mcp.json` servers or `.claude/settings.json` hooks, permission rules, and `env`". The loaded files are "`CLAUDE.md`, `.claude/CLAUDE.md`, and `.claude/rules/` at the repository root ... Path-specific rules don't load at the start" (https://code.claude.com/docs/en/claude-projects.md, "What threads pick up from your repositories"). Consequences: (a) a root CLAUDE.md is the channel that reaches the thread type that caused occurrence 7. A PreToolUse hook (02 AGAINST 1) would not reach it, so no hook is planned. (b) The rule goes in an unconditional root CLAUDE.md, not a path-scoped `.claude/rules/` file. (c) A thread clones the repo's branch, so the guardrail only works once it is on main. (d) The same page offers "Project instructions" (text sent to each new thread, up to 16,000 characters), set in Project settings > Memory. That is a person-only setting outside the repo. 05/06 offer it to the person as an extra layer. Nothing is built for it.
2. **c4 must not use `git log --first-parent -- <path>`.** git-log docs, History Simplification, default mode: "Commits are included if they are not TREESAME to any parent ... If the commit was a merge, and it was TREESAME to one parent, follow only that parent." The docs do not say how `--first-parent` interacts with this when a pathspec is given (https://git-scm.com/docs/git-log). A PR merge M whose request.md equals the PR side's copy is TREESAME to its second parent, so a path-limited log could leave M out. That is the T14 / S-A3 self-cover case. Simpler and certain: `_walk` already lists, for every first-parent unit, the files it changes against `c^1` (L2361). The unit that changed `work/<ID>/request.md` is a unit whose file list holds that path. The plan uses that list, with no extra rev-list.
3. **Line reader edge cases.** (a) A `git grep` exit of 1 means no match. Exit 2 or more is an error, and an error is never read as "none" (RI-002, item 081 pattern). (b) `git grep` cannot see fences or HTML comments. So `git grep -l` only finds candidate files at HEAD, and each candidate is read in full with `git show HEAD:<path>` and passed through `_md_lines`. One grep call is made, plus one show per candidate file (1 today). (c) Pathspec env (`GIT_LITERAL_PATHSPECS` etc.) can only make the glob match fewer files. Fewer matches means fewer adoptions, so this fails closed. No handling is needed, and none is planned.
4. **Mutant BASE with the known red test.** scripts/mutants.py takes `--deselect <nodeid>` (L4, L289). Item 146's BASELINE_EXCLUDE deselects the same test for probes (scripts/probe_guardrails.py L110). Every mutant run in this item passes `--deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`, so BASE can exit 0 (RI-016).

## Files to create/change
4 files. 05/06 are step files and are not counted.

1. **scripts/check_pipeline.py** (change)
   - Constant `ADOPT_LINE = re.compile(r"Adopts: ([0-9a-f]{40})[ \t]*")`, used only with `.fullmatch` (RI-012). Place it next to `UNTRACKED_FROM` (L604). Lowercase hex only (git's form). Uppercase hex, short SHAs and 64-hex SHAs give BAD_LINE (fails closed; SHA-256 repos are a named limit in the docstring).
   - New `adopts(units)` takes `_walk` units that are known good (no error, no `below`). It returns `({sha: [(ID, state)]}, entries, failed)` or `("not checked (<why>)", True)` on a git grep or show error. Steps:
     1. `git grep -l -e '^Adopts:' HEAD -- 'work/*/request.md'`. Exit 1 means no candidates. Exit 2 or more means `ADOPTS: not checked (git grep failed (exit <n>))`: exit 1, nothing cleared, entries unchanged. Each output path `HEAD:work/<ID>/request.md` is taken only if it fullmatches `HEAD:work/(\d{3})/request\.md`.
     2. For each candidate, run `git show HEAD:work/<ID>/request.md` (a failure is handled like a grep failure) and pass the text through `_md_lines`. Rows with state `out` that start with `Adopts:` at column 0 are Adopts lines. `ADOPT_LINE.fullmatch` gives the SHA, or else `REFUSED BAD_LINE`. Duplicate SHAs in one item count once.
     3. c2: the SHA must be in `{c for c, _ in units}`, else NOT_A_UNIT. This covers the cutoff commit itself (`cutoff..HEAD` excludes it), a merge's second-parent commit, and unknown SHAs.
     4. c3: the unit's files must be known (not None) and must be an UNTRACKED entry under the existing rule: code files present and no open item's step file (same test as L2392-2396). Otherwise NOT_UNTRACKED.
     5. c4: among units whose file list contains `work/<ID>/request.md`, take the last one `c` where the SHA is in the valid-Adopts set of `git show c:...` and not in that of `git show c^1:...`. A show failure there means an empty set. `_open_at(f"{c}^1", ID)` must be True, else ADDED_AFTER_CLOSE. If no such unit exists (the line came in at or before the cutoff), the result is also ADDED_AFTER_CLOSE.
     6. c5: a valid adoption is CLEARED when `_a1_results` of `git show HEAD:work/<ID>/07-audit-task.md` is non-empty and its last value is PASS (case-insensitive, as `_open_at`). Otherwise it is ADOPTED. A SHA clears if any valid adopter is CLEARED.
   - Change `untracked_changes`: when there is no error and no `below`, call `adopts(units)`. Drop CLEARED entries. Append ` ADOPTED (<ID>[, <ID>])` to an entry that has only ADOPTED adopters. Keep the 053 suffix and the note. All entries cleared gives `"none" + note, False`. Return the ADOPTS text and its failed flag as a third tuple element. Keep the 2-element access paths working: `untracked[0]`, `untracked[1]` (L2824, L2857).
   - ADOPTS text (c6): `none`, or entries joined by `; ` in the form `<ID> <sha7> ADOPTED|CLEARED|REFUSED <CODE>`. BAD_LINE uses `<ID> line <n> REFUSED BAD_LINE`, where n is the 1-based line number in request.md. Order: item ID ascending, then line number. Any REFUSED, or a grep/show error, sets failed True. A `_walk` error gives `not checked (<error text>)`, and `below` gives `not checked (<_below_text>)`. Neither is ever CLEARED, and the exit code is unchanged by ADOPTS. In both cases entries are not adopted (UNTRACKED keeps its own text). With no git the text is `not checked (no git)`. The ADOPTS line carries no cutoff note (UNTRACKED CHANGE has it).
   - `main()`: print `ADOPTS: <text>` right after the `UNTRACKED CHANGE:` line (L2824). Add the ADOPTS failed flag to the return expression (L2857).
   - Module docstring: under UNTRACKED CHANGE, add an `ADOPTS` paragraph holding 03's c1-c6 rule text, the `ADOPT_LINE` pattern text verbatim, the BAD_LINE entry form, the order rule, and the limits: 40-hex only; squash/rebase still drops self-cover (gap c).
   - Python 3.10-compatible syntax: no nested same-quote f-strings (RI-008).
2. **tests/test_pipeline_check.py** (change)
   - Helper `_adopts(repo, cutoff)` gives `(code, untracked_line, adopts_line)`, built on `_run` like `_untracked` (L1084).
   - Fixtures T0-T16 plus T3b, T6b, T7b, T13b, all using `_history`, `_write`, `_commit`, `_item`. Request lines are written into `work/<ID>/request.md` after `_item`.
     - T0: no Adopts line anywhere gives `ADOPTS: none`, UNTRACKED unchanged.
     - T1: X open (no 07). The line is added in X's commit with 01. Expect `<sha7> config/x.json ADOPTED (X)`, `ADOPTS: X <sha7> ADOPTED`, exit 1.
     - T2: X's 07 last A1 PASS gives `UNTRACKED CHANGE: none (cutoff ...)`, `ADOPTS: X <sha7> CLEARED`, exit 0.
     - T3: PASS then FAIL gives ADOPTED again, exit 1.
     - T3b: 07 with no A1 line gives ADOPTED.
     - T4: `Adopts: <7 hex>` and `Adopts: <40 UPPERCASE hex>` each give `X line <n> REFUSED BAD_LINE`, exit 1, entry unchanged.
     - T5: unknown 40-hex gives NOT_A_UNIT.
     - T6: the second-parent commit of a `--no-ff` merge gives NOT_A_UNIT.
     - T6b: the cutoff SHA gives NOT_A_UNIT.
     - T7: a covered unit gives NOT_UNTRACKED.
     - T7b: in-process, `cp.untracked_changes(cutoff, walked=([(sha, None)], None, None))` with an Adopts line for sha gives NOT_UNTRACKED and the `(git diff-tree failed)` entry stays.
     - T8: a unit touching only README.md gives NOT_UNTRACKED.
     - T9: the line is added after X's A1 PASS. Expect ADDED_AFTER_CLOSE and the entry stays. Second leg: the line is added while open, removed, then re-added after PASS. Also ADDED_AFTER_CLOSE, which pins "last".
     - T10: item 005 (LEGACY) gives ADDED_AFTER_CLOSE.
     - T11: an uncommitted line gives `ADOPTS: none` and the entry is unchanged.
     - T12: fenced, indented and `adopts:` lines are ignored (`ADOPTS: none`). `Adopts: <40hex> extra` gives BAD_LINE.
     - T13: a shallow boundary inside the walk (079 grafted shape) gives `ADOPTS: not checked (shallow boundary ...)` and no CLEARED. A second, in-process leg uses `walked=(units, None, below)`.
     - T13b: no git gives `ADOPTS: not checked (no git)`. Follow the existing no-git pattern in the file (PATH without git, as the `UNCOMMITTED STEP: not checked (no git)` test at L1060-1062).
     - T14: a fix branch with X's request (Adopts line), 01 and 07 PASS is merged `--no-ff` into main. Expect `UNTRACKED CHANGE: none`, `ADOPTS: X <sha7> CLEARED`.
     - T15: two adopters, one open and one PASS, give CLEARED.
     - T16: in-process, monkeypatch `cp._git` so `grep` returns exit 2. Expect `not checked (git grep failed (exit 2))`, failed True, and no entry dropped.
   - `test_adopt_rule_in_docstring`: `cp.ADOPT_LINE.pattern in cp.__doc__` (as the LOOP_FORM test, L8227).
   - `test_claude_md_names_code_paths` (map step 5): reads REPO/CLAUDE.md and runs `_md_lines`. Exactly one `out` line starting `Code paths:`, which fullmatches ``Code paths: `[^`]+`(, `[^`]+`)*`` with no trailing text. The backticked tokens as a tuple equal `cp.CODE_PATHS`. Also: under 200 lines, and `"<!--" not in text` (RI-017: comments are stripped before Claude sees them).
   - Step 6: in `test_repo_pipeline_has_no_skipped_items`, insert `assert "UNTRACKED CHANGE: none" in out.splitlines(), out` right after `code, out = _run_head(...)` (L241), before the stash/exit-code branch. See the risk note below.
3. **CLAUDE.md** (new, repo root, under 40 lines, no HTML comment, no fenced block around the rule):
   - Title, then one line: "This repo runs every code change through a work-item pipeline."
   - Column-0 line, exactly: ``Code paths: `ccbot/`, `config/`, `scripts/`, `tests/`, `.claude/`, `templates/` ``
   - Next line, on its own: "Also any `.py` file under a work item's folder (work/NNN/)." Written so that it has no backticked token ending in `/`.
   - Rule: before changing any of them, open a work item: `python3 scripts/check_pipeline.py --next-id` for the ID, `work/<ID>/request.md` from `templates/request.md`, then run `.claude/commands/run-item.md`. If `--next-id` refuses, or the thread cannot run the pipeline, stop and tell the person. Do not commit the change.
   - A change merged with no item prints `UNTRACKED CHANGE:` on every daily check until an item adopts it: a column-0 `Adopts: <40-hex sha>` line in that item's request.md, committed while the item is open. The entry clears only at that item's A1 PASS.
   - PRs merge with "Create a merge commit", never squash or rebase.
   - Paper trading only: no live keys, no live orders.
4. **work/148/request.md** (change, map step 3): I2 adds the column-0 line `Adopts: f98d552fbceadb60d6fad169ced2dceee01f8e06` (40 hex, S-A1) outside any fence, in the same commit as its 05 and the code (148 has no 07 at that commit's parent, S-A2).

05 and 06 (map step 7, report only): the section "plan30k check result (for the person; no config/ or ccbot/ change)" with 03's corrected findings and Self-check row numbers (Tier 1: X1 as corrected, X3/S-F3, S-F2, X6, X8. Tier 2: X2, X4, X5, X7, X9, T2, T3, D1, F3/S-F4). Add three things:
- (i) A note for A1: RI-001's guardrail text (logs/recurring-issues.md L20, "Mon/Tue weekly → None") holds only for the holiday-free `business_days`. With config/holidays.json, 9 Tuesdays in 2026-2028 get a 5-9 DTE weekly (S-F4). A1 copies this on main, since fix branches do not edit that file (item 036).
- (ii) The Project instructions option from research 1, offered to the person.
- (iii) Adoption clears the process line only. It is not approval of plan30k.

PR body (map step 8): merge with "Create a merge commit". After the merge, A1's daily run must show both `UNTRACKED CHANGE: none` and `ADOPTS: 148 f98d552 CLEARED`.

**Step 6 risk (asked by the orchestrator).** As 03 wrote it (an assert added after the existing ones), it is dead code. `assert code == 0` at L247 fails first while 122 is parked, so the new line never runs, and that is RI-018 again in a smaller form. Placed before the exit-code branch, the risk is low:
- The test already fails, so the pass/fail count does not change.
- Its first failing assert changes while 148 is open (before 148's A1 PASS). It fails on the `ADOPTED (148)` line instead of `code == 0`. The `out` dump still shows `I3 FAIL: 122` and `LOOP LIMIT: 122`, so A1 reports that name 122 stay true. 05/06 must state both states.
- probe_guardrails already deselects this test (BASELINE_EXCLUDE, L110). Its reason text names 122 and stays accurate.
- After the merge with A1 PASS, the assert holds and the test fails only on 122, as before.
- One real risk: if 148's A1 is FAIL when merged, the test stays red on this line until an A1 PASS. That is the intended behaviour.

If the orchestrator wants zero change to the known-red test's failure text, drop step 6. A1's literal check in the PR body (step 8) then carries the done-test alone. I recommend keeping it, placed before the exit-code branch.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

Checks for I2/I3:
- New tests pass. Full suite: only the known `test_repo_pipeline_has_no_skipped_items` fails. Before 148's A1 PASS it fails on the new UNTRACKED assert. After, it fails on 122.
- `python3.11 -m py_compile scripts/check_pipeline.py tests/test_pipeline_check.py`, with the item-107 env (RI-008, RI-015).
- Mutants through scripts/mutants.py with `--deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`. Paste the `Mutant base:` line (BASE exit 0, sha256 vs build, same ids; RI-016) and the item-107 env-check line `True <pyc dir>`.
- Branch HEAD after the step 3 commit (I3 pastes the lines): `UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py ADOPTED (148) (item 053: ...)`, `ADOPTS: 148 f98d552 ADOPTED`, exit 1. I3 also checks that `git show <step-3 commit>^1:work/148/07-audit-task.md` fails (S-A2).
- Full clone only. A shallow clone must show `ADOPTS: not checked (...)` (RI-014). Run-item's unshallow rule applies.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| c1 HEAD-only, column-0, outside fences/comments, fullmatch 40 hex, several lines per item | Files 1 `adopts` steps 1-2; T4, T11, T12, T15 |
| c2 SHA must be a `_walk` unit (unknown, second parent, at/before cutoff) | Files 1 step 3; T5, T6, T6b |
| c3 unit must be an UNTRACKED entry (incl. diff-tree failed) | Files 1 step 4; T7, T7b, T8 |
| c4 last change unit's `c^1` must have the item open; LEGACY/PRE_A1 refused | Files 1 step 5 (from walk units, research 2); T9 (both legs), T10, T1, T14 |
| c5 clear only on last A1 PASS; ADOPTED keeps exit 1; any adopter | Files 1 step 6 + `untracked_changes` change; T1, T2, T3, T3b, T15 |
| c6 ADOPTS line forms; REFUSED exit 1; not checked (walk error/below/no git) never CLEARED | Files 1 ADOPTS text + `main()`; T0, T4, T5, T9, T13, T13b, T16 |
| Map step 1 docstring gets the rule text | Files 1 docstring; `test_adopt_rule_in_docstring` |
| Map step 1 one git call for lines | Changed: one `git grep -l` plus one `git show` per candidate file, because fences and comments need the full text (research 3b) |
| Map step 2 fixtures T0-T15 + b-fixtures | Files 2; T16 added |
| Map step 3 Adopts line in work/148/request.md with the 05 commit | Files 4 |
| Map step 4 root CLAUDE.md contents | Files 3; `Code paths:` line format fixed, work/ clause on its own line |
| Map step 5 drift test, C1-C5 | Files 2 `test_claude_md_names_code_paths` (+ no `<!--`) |
| Map step 6 named done-test assert | Files 2, placed before the exit-code branch (risk note) |
| Map step 7 plan30k report in 05/06 | 05/06 section (I2 writes, I3 checks numbers vs S1-S8, S-F1-S-F4) |
| Map step 8 PR body merge-commit + A1 lines | PR body text |
| Missing inputs table (11 rows) | Guardrail tests, Missing inputs below |
| Correction P1-X1 (rotation to first passing bench, untested) | 05/06 Tier 1 report; no test (no ccbot/ change, item scope) |
| Correction P1-X6 (3 lots at or below $23.50) | 05/06 Tier 1 report (S3) |
| Correction P1-F3 / S-F4 (9 Tuesdays with holidays) | 05/06 Tier 2 report + note (i) for A1 on RI-001 L20 text |
| Correction P3-7 (rule is run-item.md L19, not L12) | CLAUDE.md wording sources run-item.md L19; no file edit |
| Correction 02 FOR 3 (Saxo framing) and Rankia gloss | 05/06 report wording only |
| A1 (c) CI workflow | DROPPED: left to the person (03 open question 7; orchestrator constraint keeps the build small) |
| Adopts field in templates/request.md; A1 text naming the ADOPTS line | DROPPED: not in 03's map; orchestrator constraint (no templates/ or .claude/ change). REFUSED lines already give exit 1, so A1 sees them. Offered as a follow-up item in 05/06 |
| Person rules (001: slack, tolerance, cap) | None changed by this item; no rule-text update needed |

## Guardrail tests
- Feasibility: Adopts selector, 1 eligible SHA (f98d552) of 1 UNTRACKED CHANGE entry on main f98d552, 2026-12-07 (03 step 1 row, request.md L11-12). Pinned by T1/T2 for the semantics, and by I3's branch-HEAD line `ADOPTS: 148 f98d552 ADOPTED` (count 1). The plan30k S-F counts (monthly 0 of 8 every scan from 2026-12-07; weekly OXY 9 entry days Dec 9-23; 9 Tuesdays) are report-only. This item ships no filter rule, so nothing pins them in code.
- Missing inputs:
  - no Adopts line → T0
  - malformed line → T4, T12
  - 07 absent / no A1 line / last FAIL → T1, T3b, T3
  - request.md absent at `c^1` → T14 (and T1, where the line arrives with the item's first commit)
  - no git → T13b
  - shallow → T13 (both legs)
  - diff-tree failed → T7b
  - git grep or show failed → T16
  - CLAUDE.md absent / no or duplicate `Code paths:` line → C5 / C4 on `test_claude_md_names_code_paths`
  - plan30k report inputs (bench prices, test prices, next_earnings, snapshot quotes, plan date) → none: report-only text with 03's UNVERIFIED / n/a labels; I3 checks the wording
- Compound checks: scripts/check_pipeline.py::adopts and scripts/check_pipeline.py::untracked_changes → I2 pastes, whole and fenced, the output of python3 scripts/conjuncts.py scripts/check_pipeline.py adopts and python3 scripts/conjuncts.py scripts/check_pipeline.py untracked_changes, and of the same commands with --check 05. One mutant row per printed key (first cell = the key), each with the fixture it fails (assert or crash), or a column-0 equivalent: <key> <reason>. Each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125). The two `main()` edits (ADOPTS print, exit term) are pinned by M7/M11.
- Info rows: none planned. If a measured run contradicts 03's fixed text (for example the expected branch-HEAD UNTRACKED line), that is a Deviation and goes back to R3 (item 119).
- Guard flags: none (no tuple of override flags added).
- Mutant ids: M1 (no fullmatch, `.match`), M2 (no unit check), M3 (no untracked check), M4 (no forgery check), M5 (clear on `not _open_at` instead of last PASS), M6 (read the working tree instead of HEAD), M7 (ADOPTED drops exit 1), M8 (shallow/below gives CLEARED), M9 (c4 takes the first change unit, not the last; T9 leg 2), M10 (grep exit 2 read as no candidates; T16), M11 (REFUSED not in exit code; T4/T5), M12 (clear needs every adopter PASS; T15), M13 (fence/comment filter removed; T12), C1, C2, C3, C4, C5. I2/I3 copy the count from the runner's ROWS line (item 122).

## Expected result
- Branch HEAD after I2's step-3 commit: `UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py ADOPTED (148) (item 053: ...)`, `ADOPTS: 148 f98d552 ADOPTED`, exit 1 (also from 122's lines). After 148's A1 PASS is committed to 07 on the branch: `UNTRACKED CHANGE: none`, `ADOPTS: 148 f98d552 CLEARED`.
- On main after a merge-commit merge with 148 A1 PASS: `UNTRACKED CHANGE: none` and `ADOPTS: 148 f98d552 CLEARED`. Exit stays 1 only because of `I3 FAIL: 122` / `LOOP LIMIT: 122` (person-parked). RI-007's GUARDED condition (request.md L21; recurring-issues L95) is met for A1 to record on main.
- Suite: every new test passes. The only failure is the known `test_repo_pipeline_has_no_skipped_items`. Every mutant id above is KILLED by a named test, or recorded as EQUIVALENT with a measured reason.
- Root CLAUDE.md (under 40 lines) is loaded by every Claude Code session and project cloud thread on main (research 1). No file under ccbot/ or config/ changes.

Recurring issues checked (item 013): RI-001 (ESCALATED): the Adopts count is dated 1 of 1, and S-F counts are report-only, with no unmeasured filter rule. RI-007 (ESCALATED): this item; both guardrails planned, done-test literal. RI-014 (OPEN): T13 two legs, never CLEARED in a shallow clone. RI-016 (OPEN): mutants.py with --deselect for the known red test, BASE exit 0, `Mutant base:` line. RI-017 (OPEN): CLAUDE.md has no HTML comment, and the drift test asserts it. GUARDED entries that touch this plan: RI-002 (git grep/show failure never "none", T16; absent 07 never PASS), RI-008 (py_compile 3.11), RI-010 (log line via the orchestrator), RI-012 (fullmatch, negative fixtures T4/T12), RI-015 (item-107 env), RI-018 (step 6 placed before the exit-code assert so the known failure does not blind it).

Log fields: FIT WITH CHANGES | 4 files planned

## Round 2 (2026-12-08, I1, after I3 FAIL round 1)
Input: work/148/06-verification.md (Verdict FAIL r1, sent back to I1 then I2: plan gaps G1-G5, the crash-only rows a08, a46, a28, a29 need a decision, equivalents must be column-0 `equivalent: <key> <reason>` lines). I re-read 03's map through this 04's round 1 above, 05 (table L1276-L1382, survivor bullets L1416-L1429, Deviations 7 L1574-L1580), scripts/check_pipeline.py `_git` L1941-L1954, `_a1_results` L802-L805, `_open_at` L2304-L2314, `_not_checked`/`_adopt_rows`/`_adopt_set`/`adopts`/`untracked_changes` L2414-L2547 (the build, 649a9ed), tests/test_pipeline_check.py `_item` L45, `ALL` L101, `_commit`/`_history` L917-L929, `test_cutoff_missing_in_full_repo_fails` L1159-L1170, `_patched_git` L1695-L1698, the T fixtures L8263-L8642, scripts/conjuncts.py `EQUIV_RE` L81 and `coverage`/`_last_run_rows` L429-L455, `RUN_HEADING` (check_pipeline.py L600), work/146/04 round 2 (R2-C3, the same ruling) and logs/recurring-issues.md. No shell. Scratch dir (given by the orchestrator, mkdtemp): /home/claude/scratchpad/i1-148-r2-fhavmwhi (not used; no files written there).

Fit verdict (round 2): FIT WITH CHANGES. The scope is the same as round 1, and round 2 is test-only. **scripts/check_pipeline.py, CLAUDE.md and work/148/request.md do not change.** I3 found no code error (06: "Code, CLAUDE.md and request.md need no change beyond the tests"). Only tests/test_pipeline_check.py changes. Nothing under ccbot/ or config/ changes, and no rule the person follows (001 slack, tolerance, cap) changes, so no rule text needs an update. The code file is byte-equal to 649a9ed, so every conjunct key, anchor and line offset in round 1's rows stays valid.

**Base for round 2.** I2 builds on HEAD of daily-fixes/2026-12-07 (3aed559 or later; it contains 649a9ed and I3's 06). 05 gets a round 2 run section in the form 146/05 used (`## Test output (round 2, pasted)` with `### Round 2 build` under it, item 098) and names that HEAD sha.

### Extra research (round 2)
5. **A git exit code can be negative, so three of I2's nine equivalents do not hold for every input.** Python's subprocess docs say of `returncode`: "A negative value `-N` indicates that the child was terminated by signal `N` (POSIX only)" (https://docs.python.org/3/library/subprocess.html, CompletedProcess.returncode, read 2026-12-08). `_git` returns `r.returncode` as it is (check_pipeline.py L1954). So a `git show` killed by a signal (OOM killer, timeout) reaches `adopts` with exit -9. Then a13 (`show[1] != 0` → `> 0`) and a50 (`audit[1] == 0` → `<= 0`) differ from the build: they read a partial stdout as a good file. I2's reason, "a git exit code is never negative" (05 L1419), is wrong for these. a48, a45 and a51 do not use the sign, but they read stdout when the exit code says the read failed. The build's rule is that the exit code decides and stdout is never read on a failure (04 round 1 step 2, "a failure is handled like a grep failure", and step 6, RI-002). Fixtures can pin that rule directly, so these keys are KILLED, not argued as equivalent (R2-C5). The same holds for a05 under 04 step 1 ("Exit 1 means no candidates", whatever stdout holds).
6. **a31 and a34 hold only when git reads are deterministic.** I3 agreed with both reasons (06 L17). Both assume that two `git show` reads of the same blob give the same answer. Under a transient failure of one read (research 5), each mutant can name a later unit as the adding unit. If the item is closed at that unit, the mutant refuses an adoption the build accepts. Each conjunct is stated text in round 1 step 5 ("among units whose file list contains `work/<ID>/request.md`" for a31; "in the valid-Adopts set of `git show c:...` and not in that of `git show c^1:...`" for a34). So a fixture pins each one (k-N4) instead of an equivalence claim that holds only on deterministic reads. 146 R2-C3 sets the same bar: "The reason must hold for every input the code can get at that line".
7. **Only a04 is truly equivalent.** Line +10 (`grep[1] == 0`) runs only when `grep[1]` is 0 or 1, because L2451 returns for every other value, None and negative codes included. On {0, 1}, `<= 0` is `== 0`. No input reaches a difference.
8. **The crash-only rows get fixtures, not named gaps.** Each crash happens on an input that has a defined build result: `_git` returning None is the documented no-git value (L1942-L1943), and a unit whose diff-tree failed is 05 Deviations 6's limit. A fixture that reaches that input costs one in-process call (the T7b/T16 pattern), and a TypeError there is a failed id that passed in BASE, so the runner counts it KILLED (04 round 1: "the fixture it fails (assert or crash)"). With fixtures, I3 does not have to judge "fails loud" by hand. a28/a29 → k-G2, a08 → k-N1, a46 → k-N2.

### R2-C1: fixtures for I3's G1-G5 (06 problem 1)
All new tests go in tests/test_pipeline_check.py after `test_adopt_t16_git_grep_or_show_failure_not_checked` (L8622), carry `@NO_GIT`, and are named `test_adopt_k_*`, so 06's mutant `-k` selection (it contains `adopt`) picks them up. They use only the existing helpers (`_adopt_repo`, `_item`, `_adopt_line`, `_commit`, `_pass07`, `_adopts`, `_entry148`, `_note148`, `_cp`, `_patched_git`, `WHY_053`, `ALL`). `u` is the untracked commit from `_adopt_repo`, and `note` is `_note148(cutoff)`. Each expected text is either I3's, measured on the unmutated build in 06 probe Q, or derived by hand from L2443-L2547 in the trace under the table (item 119). I2 reports any measured difference as a Deviation and does not adjust the expectation.

| Id | Test | Build | Expected (unmutated) | Kills |
|---|---|---|---|---|
| k-G1 | `test_adopt_k_g1_request_edit_after_close_keeps_cleared` | `_adopt_repo`; `_item(repo, "151", ALL[:6], date="2026-11-11")`; `_adopt_line(repo, "151", f"Adopts: {u}")`; commit k; `_pass07(repo, "151")`; `_adopt_line(repo, "151", "Waived: none (later edit)")`; commit B | `_adopts`: `UNTRACKED CHANGE: none{note}`, `ADOPTS: 151 {u[:7]} CLEARED`, code 0 (06 probe Q, measured) | a33, a36, ao2 (I3 G1a, G1b) |
| k-G2 | `test_adopt_k_g2_no_adding_unit_refused` (in-process, T7b shape) | `_adopt_repo`; `_item(repo, "151", ["01-research.md"], ...)`; Adopts line for u; commit k; `monkeypatch.chdir(repo)`; `cp.untracked_changes(cutoff, walked=([(u, ["config/x.json"]), (k, None)], None, None))` | text `f"{u[:7]} config/x.json; {k[:7]} (git diff-tree failed){WHY_053}{note}"`, failed True, ADOPTS `(f"151 {u[:7]} REFUSED ADDED_AFTER_CLOSE", True)` | a39 (I3 G2); a28, a29 (crash) |
| k-G3 | `test_adopt_k_g3_last_a1_word_not_pass` | leg 1: as k-G1 up to commit k, then `_pass07(repo, "151", "x\nA1 result: BLOCKED (x)\n")`. Leg 2: then `_pass07(repo, "151", "x\nA1 result: pass (x)\n")` | leg 1: `UNTRACKED CHANGE: ` + entry with ` ADOPTED (151)` (`_entry148(u, cutoff, " ADOPTED (151)")`), `ADOPTS: 151 {u[:7]} ADOPTED`, code 1 (06 probe Q, measured). Leg 2: `UNTRACKED CHANGE: none{note}`, `ADOPTS: 151 {u[:7]} CLEARED`. The exit code is not asserted in leg 2: how classify treats a lowercase A1 word is outside 148, and the two lines pin c5's case rule | M5 (I3 G3), M14 (I3 X3) |
| k-G4 | `test_adopt_k_g4_unit_closing_its_item_is_covered` | `_adopt_repo(tmp_path, untracked=False)`; `_item(repo, "151", ALL, date="2026-11-11")` (07 gets `A1 result: PASS (test)` from `_item`'s default a1) plus `_write(repo, "config/x.json", '{"a": 1}\n')`; one commit s; then `_item(repo, "152", ["01-research.md"], date="2026-11-11")`, `_adopt_line(repo, "152", f"Adopts: {s}")`, commit | `UNTRACKED CHANGE: none{note}`, `ADOPTS: 152 {s[:7]} REFUSED NOT_UNTRACKED`, code 1 | ao4 (I3 G4) |
| G5 | add to `test_cutoff_missing_in_full_repo_fails` (L1159), after its first `_untracked` leg: `code, _, adopt = _adopts(repo, "0" * 40)` | (existing repo) | `assert adopt.startswith("ADOPTS: not checked (cutoff 0000000 not in HEAD's history")` (06 probe Q, measured) | uo2 |

Traces (unmutated vs mutant):
- k-G1: the units that touch work/151/request.md are k (set {u} at k, {} at k^1, so k adds the line) and B (set {u} at both B and B^1, so B does not add it). added = k, 151 is open at k^1, and the last A1 is PASS, so CLEARED. a33 (`or`) and a36 (drop `not in before`) make B an adding unit, and so does ao2 (`before = set()`). B is last, B^1 is the PASS commit, 151 is closed there, so the mutants give ADDED_AFTER_CLOSE. This is I3's P2 path on the real repo (a request.md edit after A1 PASS), which the build keeps CLEARED (06 L89-L91).
- k-G2: c2 passes (u is in walked) and so does c3 (code file, no step file). c4 keeps only units whose files are not None and contain the path. u's files do not contain it and k's files are None, so changes = [] and added = None, which gives ADDED_AFTER_CLOSE. Entries come in unit order: u's entry, then k's `(git diff-tree failed)` entry. a39 (drop `added is None`) calls `_open_at("None^1", "151")`. The git show fails, `_open_at` returns open, and the adoption becomes ADOPTED. a29 (drop `files is not None`) evaluates `path in None` for k, a TypeError. a28 (`or`) takes u through the first operand, then for k evaluates `path in None`, the same TypeError. This is the data-window "before the first value" edge 06 names (L40).
- k-G3: `_a1_results` returns the raw word (`\w+`, L805). Leg 1: the last word is BLOCKED, not PASS, so ADOPTED. M5 clears on `not _open_at("HEAD", ...)`, and `_open_at` reads BLOCKED as closed (only FAIL or no word is open, L2314), so M5 gives CLEARED. Leg 2: `"pass".upper() == "PASS"`, so CLEARED. M14 (drop `.upper()`) gives ADOPTED.
- k-G4: s adds config/x.json and all of 151's step files, 07 PASS included. At s^1, 151 does not exist, so `_open_at(s^1, "151")` is open, s is covered, there is no entry, and c3 gives NOT_UNTRACKED. ao4 reads `_open_at(s, "151")`, which is closed (07 PASS), so s counts as untracked. Then c4 finds 152's commit as the adding unit, 152 is open at its parent, there is no 07 for 152, and the result is `ADOPTS: 152 {s[:7]} ADOPTED`. The UNTRACKED line is none either way under ao4 (the 053 line is unchanged). A mutant of the same shape on the 053 line (L2525) would also be killed by this test's UNTRACKED assert. That is not required here.
- G5: under the build, ADOPTS is `_not_checked(error[0])` and the error text starts `cutoff ...`, so the line is wrapped as `not checked (cutoff ...`. uo2 prints `ADOPTS: cutoff 0000000 ...`. The test name has no `adopt` in it, so the mutant `-k` must contain `cutoff` (R2-C4 check 4).

### R2-C2: fixtures for the crash-only rows and the non-equivalent keys (research 5-8)
All four tests are in-process. They follow T16's setup (L8626-L8631): `_adopt_repo`, then `_item(repo, "151", ALL[:6], date="2026-11-11")`, the Adopts line for u, a commit, `_pass07(repo, "151")`, and `monkeypatch.chdir(repo)`. Each first asserts the control `cp.untracked_changes(cutoff) == (f"none{note}", False, (f"151 {u[:7]} CLEARED", False))`. Between legs they use `monkeypatch.undo()` and then `monkeypatch.chdir(repo)` again, as T16 does at L8637-L8638. `entry` is `f"{u[:7]} config/x.json{WHY_053}{note}"`, and `adopted` is `f"{u[:7]} config/x.json ADOPTED (151){WHY_053}{note}"`.

| Id | Test | Patch (`_patched_git` table) | Expected `cp.untracked_changes(cutoff)` | Kills |
|---|---|---|---|---|
| k-N1 | `test_adopt_k_n1_head_request_read_failed_not_checked` | leg a: `{("show", "HEAD:work/151/request.md"): None}`; leg b: `{("show", "HEAD:work/151/request.md"): ("", -9)}` | a: `(entry, True, ("not checked (git show HEAD:work/151/request.md failed (exit none))", True))`; b: the same with `(exit -9)` | a08 (crash, leg a), a13 (leg b) |
| k-N2 | `test_adopt_k_n2_unreadable_07_never_clears` | leg a: `{("show", "HEAD:work/151/07-audit-task.md"): None}`; leg b: the same key → `("x\nA1 result: PASS (test)\n", -9)`; leg c: → `("x\nA1 result: PASS (test)\n", 128)` | each leg: `(adopted, True, (f"151 {u[:7]} ADOPTED", False))` | a46 (crash, a), a45 (crash a, assert b), a50 (b), a48 (b, c), a51 (c) |
| k-N3 | `test_adopt_k_n3_grep_exit_1_output_ignored` | `{("grep", "-l", "-e", "^Adopts:", "HEAD", "--", "work/*/request.md"): ("HEAD:work/151/request.md\n", 1)}` (T16's tuple, L8634) | `(entry, True, ("none", False))` | a05 |
| k-N4 | `test_adopt_k_n4_c4_reads_only_request_md_units` | extra commits after `_pass07` (P): B = `_adopt_line(repo, "151", "Waived: none (later edit)")` + commit; Q = `_write(repo, "README.md")` + commit. First assert `B in dict(units)` and `Q in dict(units)` for `units = cp._walk(cutoff)[0]`, so the patch keys are the strings `adopts` will ask for (full 40-hex, as `_commit` returns, L919). Leg a: `{("show", f"{Q}^1:work/151/request.md"): ("", -9)}`. Leg b: `{("show", f"{B}:work/151/request.md"): ("", -9), ("show", f"{B}^1:work/151/request.md"): ("", -9)}` | each leg: the control value `(f"none{note}", False, (f"151 {u[:7]} CLEARED", False))` | a31 (leg a), a34 (leg b) |

Traces:
- k-N1: L2460 returns not checked for `show is None or show[1] != 0`, and the exit text is `'none' if show is None else show[1]` (L2461). Neither the none branch nor a negative code had a fixture before. a08 (drop `show is None`) evaluates `None[1]`, a TypeError. a13 (`> 0`) lets -9 through, reads `""`, finds no rows, and gives `("none", False)`.
- k-N2: the patch hits only c5's read (L2496). `_open_at` and `_adopt_set` read `<sha>^1:` and `<sha>:` paths, never `HEAD:`. Build: leg a has audit None, and legs b and c have a non-zero exit, so every leg gets verdicts [] and ADOPTED. a46 (drop `audit is not None`) on leg a evaluates `None[1]`, a TypeError. a45 (`or`) on leg a evaluates `None[1]` too; on leg b it reads the PASS text, so CLEARED. a50 (`<= 0`) on leg b gives CLEARED. a51 (`>= 0`) on leg c gives CLEARED. a48 (drop `audit[1] == 0`) on legs b and c gives CLEARED. A CLEARED result drops the entry, so the first tuple element becomes `none{note}` and each mutant fails the assert.
- k-N3: L2453 reads candidates only when `grep[1] == 0`. Build: exit 1, so found = [] and ADOPTS is none, and the entry stays without a suffix. a05 (`>= 0`) reads the line, adopts with 151's real HEAD file, CLEARs, and the entry is dropped. a04 (`<= 0`) gives False for 1, the same as the build (research 7).
- k-N4: the units are cutoff..HEAD = u, k, P, B, Q. Build: changes = [k, B], because only those touch work/151/request.md (Q is README only, P is 07 only). Leg a never reads Q^1, so the result is CLEARED. Leg b: B's two reads both fail, so now = before = {}, and B is not adding. added = k, so CLEARED. a31 (drop `path in files`): all five units enter changes. On leg a, Q's before is {} (patched) and its now is {u} (real), so Q adds the line. Q is last, Q^1 = B, and at B 151 has 07 PASS, so ADDED_AFTER_CLOSE. a34 (drop `sha in now`): on leg b, B has `sha not in before`, so B adds the line. B is last among [k, B], B^1 = P is closed, so ADDED_AFTER_CLOSE. The refused result keeps the entry, so the assert fails.

### R2-C3: the crash-only rows (06 problem 2 asks I1 to decide)
Decision: **fixture, not named gap.** a28 and a29 go to k-G2, a08 to k-N1, a46 to k-N2 (research 8). If any of the four still SURVIVES at the round 2 build, that is a finding. I2 stops and writes it back, and does not turn it into a bullet.

### R2-C4: 05 form for round 2 (I2), including the column-0 equivalents
- 05 gets a new run section after round 1's: `## Test output (round 2, pasted)` with `### Round 2 build` under it (146/05 L857-L859 form; items 098, 133). `conjuncts.py --check` reads only the rows of the **last** run section (`_last_run_rows`, conjuncts.py L429-L436; RUN_HEADING `## Test output\b`, check_pipeline.py L600). So this section must hold the full round 2 mutant table, one row per printed key for all 56 + 21 keys, **and** the `equivalent:` lines. Lines left in round 1's section do not count.
- Each row keeps the Outcome the runner printed, and the table is copied from the runner output.
- The one equivalent at this build, on a line of its own at column 0, outside any fence, in the EQUIV_RE form (conjuncts.py L81). I2 may reword it but must keep the key and a reason that holds for every input:
  `equivalent: adopts/cmp@+10.1:le the line runs only when grep[1] is 0 or 1 (L2451 returns for every other exit, None and negative codes included), and on {0, 1} grep[1] <= 0 is the same test as grep[1] == 0`
- No other key gets an `equivalent:` line. a05, a13, a31, a34, a45, a48, a50 and a51, which I2 called equivalent in round 1, are expected KILLED (R2-C1/R2-C2). If one survives, it is a finding, written back. It does not become an `equivalent:` line unless I2 shows a reason that holds for every input, research 5 included.
- NOT LISTED: round 1's "none" reason for `adopts` other-call listed `.upper` as covered by whole-line asserts. X3 showed it was not, so `.upper` gets hand row M14 and leaves the none list. The rest of round 1's NOT LISTED reasons stand. If I2 keeps them, they are copied into the round 2 section, because the last section is the one read.
- `Mutant base:` and `Mutant rows:` are copied from the runner's BASE and ROWS lines (RI-006), not typed.

### Tests and checks (round 2; I2 runs each with the item-107 env line, RI-015)
1. `git diff --stat 649a9ed <r2 build sha> -- scripts/check_pipeline.py CLAUDE.md work/148/request.md` prints nothing (paste). This shows the code is unchanged.
2. `python3.11 -m py_compile tests/test_pipeline_check.py` exits 0 (RI-008).
3. `python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "adopt or claude_md or cutoff_missing_in_full"`: all pass. Expected 31 passed: round 1's 22, the 8 new `test_adopt_k_*` tests and test_cutoff_missing_in_full_repo_fails.
4. Mutants: re-run the whole row set at the round 2 build sha with scripts/mutants.py, using 06's selection, which already contains `adopt`, `cutoff`, `loud` and `walk`, so us1 and uo2 run in one pass: `--paths tests/test_pipeline_check.py -k "adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk" --deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`. Rows: the 77 conjunct key rows (a01-a56, u01-u21), M1-M14, C1-C5 and the 12 hand rows (ao1-ao4, as1-as3, ai1, uo1, uo2, ub1, us1), with round 1's anchors unchanged. M14's anchor is `verdicts[-1].upper() == "PASS"` → `verdicts[-1] == "PASS"`; it occurs once, because `_open_at` compares with `"FAIL"`. Each anchor must occur once. BASE must exit 0, with the same ids on every row (RI-016). Expected BASE ids: 06's 144 plus the 8 new tests = 152. I2 copies the real figure.
5. Compound checks: paste, whole and fenced, `conjuncts.py scripts/check_pipeline.py adopts` and `... untracked_changes`, each also with `--check work/148/05-build-report.md`. Both must exit 0 with the round 2 section in place.
6. Full suite: `python3 -m pytest -q -p no:cacheprovider`. Expected: parent passed + 8, and the only failure is test_repo_pipeline_has_no_skipped_items, still on 148's step-6 line (`ADOPTED (148)`) until 148's A1 PASS, with `I3 FAIL: 122` / `LOOP LIMIT: 122` in its dump. Paste the pytest line as printed.
7. Branch HEAD check: not re-run if check 1 prints nothing (06 L76-L79 measured it at 7928683). If check 1 prints anything, re-run round 1's branch-HEAD check on a full clone and paste it.
8. `python3 scripts/check_pipeline.py`: paste the line for 148.

### Rule trace (round 2 additions)
| 03 rule or 06 finding | Plan line, or DROPPED: <reason> |
|---|---|
| c4 "last unit that added it" when request.md changes after the adding unit (06 G1; data-window edge "after the last value") | k-G1; mutants a33, a36, ao2 |
| c4 "no such unit → ADDED_AFTER_CLOSE" (06 G2; edge "before the first value") | k-G2; mutant a39 |
| c4 "among units whose file list contains request.md" and "in set at c, not at c^1" (both conjuncts) | k-N4; mutants a31, a34 (research 6) |
| c5 last A1 word PASS only, case-insensitive (06 G3, X3) | k-G3 legs 1 and 2; M5, M14 |
| c5 / RI-002 an unreadable 07 never clears; the exit code decides, not stdout | k-N2 (None, -9, 128); a45, a46, a48, a50, a51 |
| c3 the same test as the entry rule, read at `sha^1` (06 G4) | k-G4; ao4 |
| c6 ADOPTS line for a full-clone walk error (06 G5) | G5 assert in test_cutoff_missing_in_full_repo_fails; uo2 |
| Step 1 "exit 1 means no candidates" | k-N3; a05 |
| Step 2 a HEAD show failure, None and negative exit included | k-N1; a08, a13 |
| 06 problem 2: crash-only rows a08, a46, a28, a29 | R2-C3: fixtures (k-N1, k-N2, k-G2), no named gap |
| 06 problem 2: column-0 equivalents | R2-C4: one `equivalent:` line (adopts/cmp@+10.1:le) in the round 2 run section; the other eight round 1 claims are expected KILLED |
| Gap: a data-window "gap" edge (line removed, then re-added) | already pinned: T9 leg 2 (unchanged) |
| Rule the person follows (001) | none changed; no rule text update |

### Guardrail tests (round 2; replaces the round 1 block where they differ)
- Feasibility: the Adopts selector is unchanged at 1 eligible SHA of 1 entry (06 L76-L79, measured at 7928683). Round 2 adds no filter. The real-data path behind k-G1 (148's own request.md edited after its A1 PASS) is I3's probe P2 on this repo (06 L89-L91), and the build keeps it CLEARED.
- Missing inputs, added to round 1's list:
  - `_git` returns None in the middle of a run → k-N1 leg a (HEAD request.md), k-N2 leg a (07)
  - git killed by a signal (negative exit) → k-N1 leg b, k-N2 leg b, k-N4
  - a failed read that still has stdout → k-N2 leg c, k-N3
  - adding unit's diff-tree failed (no adding unit found) → k-G2
  - last A1 word neither PASS nor FAIL → k-G3 leg 1
- Compound checks: as round 1, with R2-C4 (the round 2 run section holds every key row and the single `equivalent:` line).
- Info rows: none. Guard flags: none.
- Mutant ids: M1-M13 as round 1, plus M14 (c5 `.upper()` dropped; k-G3 leg 2), C1-C5, the 77 key rows and the 12 hand rows. I2/I3 copy the count from the runner's ROWS line (expected 108 = 77 + 14 + 5 + 12).

### Expected result (round 2)
- tests/test_pipeline_check.py gains 8 tests (k-G1, k-G2, k-G3, k-G4, k-N1, k-N2, k-N3, k-N4) and one assert in test_cutoff_missing_in_full_repo_fails. All pass on the unmutated build.
- Mutants: BASE exit 0. Every key row is KILLED except adopts/cmp@+10.1:le (a04), which has its column-0 `equivalent:` line. M1-M14, C1-C5 and all 12 hand rows are KILLED, uo2 and us1 included in the one selection. Newly KILLED compared with round 1: a05, a08, a13, a28, a29, a31, a33, a34, a36, a39, a45, a46, a48, a50, a51, ao2, ao4, uo2, M5, M14.
- `conjuncts.py --check work/148/05-build-report.md` exits 0 for `adopts` and `untracked_changes`.
- scripts/check_pipeline.py, CLAUDE.md and work/148/request.md are byte-equal to 649a9ed. The branch-HEAD and on-main expectations of round 1 are unchanged.
- Full suite: parent passed + 8. The only failure is the known test_repo_pipeline_has_no_skipped_items.

### Recurring issues checked (round 2)
Re-read logs/recurring-issues.md on 2026-12-08 and checked each OPEN or ESCALATED entry:
- RI-001 (ESCALATED): no new filter. The Adopts count stays 1 of 1 (measured). Every fixture count above is derived by hand in a trace, and three expected texts come from I3's measured probe Q.
- RI-007 (ESCALATED, this item): round 2 closes the unpinned c4/c5 paths I3 named as the blocker. The guardrails are unchanged.
- RI-014 (OPEN): unchanged. T13 is untouched, and check 7 runs on a full clone if it is needed.
- RI-016 (OPEN): mutants run through scripts/mutants.py at the round 2 build sha, with BASE exit 0, the same ids on every row, the 122 deselect, and `Mutant base:` copied from the runner.
- RI-017 (OPEN): this section adds no HTML comment. Nothing under logs/recurring-issues.md, templates/ or .claude/ is edited.

Also checked (GUARDED): RI-002 (k-N1 and k-N2 pin "a failed or None read is never none or PASS", negative exits included). RI-006 (ROWS and BASE copied). RI-010 (log line via the orchestrator). RI-012 (k-G3 leg 2 is a negative on the case of the verdict word, and k-N3 has a candidate path inside a failing exit's output). RI-015 (env line on every run). RI-018 (the step-6 assert is untouched; the mutant runs deselect the 122 test).

Sources (round 2): https://docs.python.org/3/library/subprocess.html (CompletedProcess.returncode, read 2026-12-08); work/148/06-verification.md probe Q and P2 (I3 measurements); work/146/04-build-plan.md R2-C3 (the column-0 ruling).

Log fields: FIT WITH CHANGES | 1 files planned
