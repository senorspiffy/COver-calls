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
