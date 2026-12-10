# 01 Research brief - 143
## Question
Request 143 (EFFICIENCY, FULL; person OK recorded at work/143/request.md:20) asks for two rule-text changes:
(A) widen the item-071 expected-failure exception so that any check_pipeline line identical at the parent commit is expected, not only `I3 FAIL:` / `A1 FAIL:` lines (request.md:7, :15);
(B) templates/build-report.md and templates/verification.md ask each round to repeat the full mutant table and `equivalent:` lines (request.md:7, :15; follow-up C3 of 133).
Both pinned by tests (request.md:15). What does the text say today, where is it pinned, what has gone wrong, and what limits must the new wording respect?

This is a process item. No ticker, trade or option is involved, so no screen (step 3a) applies. Evidence is repo files (path:line, read 2026-12-09). The one web source is git's own documentation.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)

### A. The item-071 exception today
A1. The exception exists only in `.claude/agents/i2-builder.md` L20 (step 3): "if the only failing lines are `I3 FAIL:` / `A1 FAIL:` naming items sent back, record that in 05 as expected, not a defect of this build (item 071)". [repo: .claude/agents/i2-builder.md:20]
A2. `.claude/commands/run-item.md` has no item-071 exception text today. A search for `071` in that file found nothing. "run-item.md/i2" in request.md:15 therefore means adding new text to run-item.md, not widening existing text there. [repo: .claude/commands/run-item.md (0 matches for `071`, Grep 2026-12-09)]
A3. The exception sentence is pinned by `test_agent_texts_name_item_071`, which requires the substring "not a defect of this build (item 071)" in i2-builder.md. Any rewrite must keep that substring or update the test in the same build. [repo: tests/test_pipeline_check.py:2452-2459]
A4. "item 071" in templates/verification.md L4 is a different rule (06's Verdict / Sent back lines). It is not the expected-failure exception. [repo: templates/verification.md:4]
A5. The test that turns red is `test_repo_pipeline_has_no_skipped_items`. It runs check_pipeline on a detached worktree of HEAD and asserts, among other things, `UNTRACKED CHANGE: none`, exit 0 (no stash), `I3 FAIL: none`, `INCOMPLETE: none` and `LOOP LIMIT: none`. Any repo-state line from another item therefore fails the full suite for every build on the same branch. [repo: tests/test_pipeline_check.py:230-260]
A6. The "If S0 has a failure, stop and report" stop rule is plan text written per item, not template or agent text: it is in 138/03 L203 and 138/04 L42. There are 0 matches for `S0` or "stop and report" in templates/ and .claude/. [repo: work/138/03-handoff.md:203; work/138/04-build-plan.md:42; Grep templates/, .claude/ 2026-12-09]

### B. Evidence that the exception is too narrow
B1. 138 S0 (df2bab4) failed only `test_repo_pipeline_has_no_skipped_items`. The failing lines were `I3 FAIL: 122`, `LOOP LIMIT: 122 (...)` and `UNTRACKED CHANGE: ab4effa ...`, all already present before 138 started. [repo: work/138/05-build-report.md:91-98]
B2. 138 I2 went ahead under item 071 and said so in Deviation 1: "`LOOP LIMIT: 122` and `UNTRACKED CHANGE: ab4effa` are not literally `I3 FAIL:`/`A1 FAIL:` lines ... If I3 reads the stop rule strictly, this is the point to send back." [repo: work/138/05-build-report.md:200]
B3. 138 I3 made the same point: the exception "covers only `I3 FAIL:` / `A1 FAIL:` lines naming items sent back; `LOOP LIMIT:` and `UNTRACKED CHANGE:` lines that already show at the base commit are not covered". I3 suggested the wording "lines present identically at the S0 commit, none naming this item" as expected. [repo: work/138/06-verification.md:45, :188]
B4. 138 A1 follow-up 1 proposed: "Say: lines present identically at the S0 commit, none naming this item, are expected; anything else stops." [repo: logs/audit/2026-12-01-138.md:145-147, :163-165]
B5. All 9 items dated 2026-11-30 (131-139) have `LOOP LIMIT: 122` in their 05. The match counts per 05 are 131:3, 132:3, 133:4, 134:3, 135:1, 136:2, 137:2, 138:3, 139:3. This supports "all 9 builds" in request.md:9. Whether each one is worded as a deviation was not read item by item. [repo: Grep `LOOP LIMIT: 122` in work/*/05-build-report.md; work/13[1-9]/request.md:5]
B6. The gap is still live after 2026-11-30. 141/05 says "The 122 lines are the known parked item (item 071)", which applies the exception to `LOOP LIMIT: 122` even though that is not an `I3 FAIL:` line. 148/05 lists `I3 FAIL: 122, 148`, `LOOP LIMIT: 122` and `UNTRACKED CHANGE: f98d552 ... ADOPTED (148)` as the known failure "(item 071)". [repo: work/141/05-build-report.md:1351-1357; work/148/05-build-report.md:3597-3619]
B7. `UNTRACKED CHANGE: ab4effa` has since cleared (141/05 shows `UNTRACKED CHANGE: none`). RI-007 records ab4effa as a near miss that clears on main with a merge commit. `LOOP LIMIT: 122` was still present in 141 and 148. Whether it is present on today's branch was not measured (no shell). [repo: work/141/05-build-report.md:1352-1354; logs/recurring-issues.md:95] UNVERIFIED for today's HEAD.

### C. Points the widened wording must handle (from the evidence)
C1. "Line-identical" can mislabel a line that merges items. When this item is itself sent back, the line becomes `I3 FAIL: 122, 148`. That line is not identical to the base's `I3 FAIL: 122`, but the 122 part is pre-existing. 148/05 shows exactly this. A line-level comparison would wrongly call the 122 part new. An entry-level comparison (per item ID or sha within a line) would not. [repo: work/148/05-build-report.md:3597]
C2. A build's own transient entries never appear at the parent: `INCOMPLETE: 138 (no log line for I2; ...)` from its own 05 draft (138/05 L124) and `INCOMPLETE: 148 (05 has no 'Suite:' line)` (148/05 L3619). Under a pure "identical at parent" rule these are new lines, so the rule must say how an item's own pending-step entries are treated. Otherwise every build deviates again. [repo: work/138/05-build-report.md:124; work/148/05-build-report.md:3619]
C3. "Parent commit" is ambiguous on merge commits. git defines `<rev>^` as the first parent, and a merge commit has more than one parent. [https://git-scm.com/docs/gitrevisions]
C4. The build's parent and the HEAD where I2 started can differ. In 138, HEAD at start was df2bab4 but the build commit's parent was 4a5ff0e, because another item's A1 commit landed in between. So "S0 commit" (138 I3/A1 wording) and "parent commit" (request.md:15) name different commits in practice. [repo: work/138/05-build-report.md:4]
C5. A line that names this item, or a new sha (for example an `UNTRACKED CHANGE:` for this build's own code-only commit), must stay a stop. Both 138 I3 and A1 wording keep "none naming this item". [repo: work/138/06-verification.md:188; logs/audit/2026-12-01-138.md:164]

### D. The mutant-table repetition (Part B)
D1. 133's plan adopted check b1 (`conjuncts.py --check` reads only the last run section of each md). It accepted 02 AGAINST 1, "each round's last run section must hold a row (or a section-local `equivalent:`) for every printed key, so I2 re-runs the full table each round". [repo: work/133/03-handoff.md:66; work/133/04-build-plan.md:84]
D2. The template clause was left as a follow-up for the orchestrator (RULE_PATHS, person's OK). Its text: "each round's run section repeats the full mutant table and any `equivalent:` lines; --check reads only the latest run section (item 133)". [repo: work/133/04-build-plan.md:118; work/133/05-build-report.md:3594; work/133/06-verification.md:3270; work/133/07-audit-task.md:6]
D3. The rule is already in the conjuncts.py docstring (rule h): only rows after the last `## Test output` / `## Tests re-run` opener are read, "so each round's run section must repeat the full mutant table and any `equivalent:` lines". [repo: scripts/conjuncts.py:53-57, :430]
D4. The run-section openers are `RUN_HEADING = {"05": r"## Test output\b", "06": r"## Tests re-run\b"}`. [repo: scripts/check_pipeline.py:599]
D5. Constraint: "repeat" has to mean re-run, not copy. From item 122, each `Mutant rows: <n>` count marker must pair in file order with a fenced runner `ROWS <n>` line and a table of n body rows with distinct first cells. From item 124, each needs a `Mutant base:` line paired with a fenced `BASE exit 0 | <n> ids | <sha12>` line. A table copied from an earlier round without its own runner fence breaks the pairing (INCOMPLETE). 06 may not fence 05's ROWS/BASE lines. 133's own decision (D1) already says "re-runs the full table". [repo: scripts/check_pipeline.py:153-166, :1210-1235; templates/verification.md:10-11]
D6. Cost recorded for a full re-run: 125 round 3, 172 rows in 5m4.693s. [repo: work/133/03-handoff.md:52, :66]
D7. The template's current round lines are L10 (05) and L9 (06): "Each later round's runs go under their own level-2 heading ... (item 091)". The mutant lines are L12-L15 (05) and L10-L13 (06). [repo: templates/build-report.md:10-15; templates/verification.md:9-13]

### E. Existing pins the new template text must not break
E1. `test_mutant_base_template_lines` requires the line directly above the `Mutant base:` placeholder to start with MB_SENTENCE, the placeholder to sit directly above the `Mutant rows:` placeholder, and only one `Mutant base:` line in each template. A new clause line cannot go between L13 and L14 (05) or L11 and L12 (06), and it cannot start with `Mutant base:` or `Mutant rows:`. [repo: tests/test_pipeline_check.py:6465-6475, :6048, :6278-6281]
E2. `test_round_heading_template_lines` requires the item-091 round-heading sentence exactly once per template, and it must not match STRAY_RUN_HEADING. Appending to that line changes its exact text and breaks `count(line) == 1` unless the test constant changes with it. [repo: tests/test_pipeline_check.py:5403-5420; scripts/check_pipeline.py:600]
E3. RI-017 (OPEN) scans templates/*.md for `<!--`/`-->` balance (139/142). New template text should add no HTML comment marker. [repo: logs/recurring-issues.md:186-190]

### F. Recurring issues touched
F1. RI-010 (GUARDED): the follow-up was text-only in an agent sentence. This item turns it into template text plus pins. [repo: logs/recurring-issues.md:129-135]
F2. RI-006 (GUARDED): mutant-table counts (item 122). Repetition must keep marker = rows = ROWS (D5). [repo: logs/recurring-issues.md:86-92]
F3. RI-007 (GUARDED): `UNTRACKED CHANGE:` is one of the lines in question. Widening the exception must not excuse a new sha (C5). [repo: logs/recurring-issues.md:95]
F4. RI-018 (GUARDED): the same live-repo test blinded probes. 146 handled that with BASELINE_EXCLUDE, a separate mechanism. This item changes agent text only. [repo: logs/recurring-issues.md:195-200]

## Numbers used (show the math)
- 2026-11-30 items carrying `LOOP LIMIT: 122` in 05: 131, 132, 133, 134, 135, 136, 137, 138, 139 = 9 items (Grep counts in B5; dates from work/13[1-9]/request.md:5). Request.md:9 says "all 9 builds": consistent.
- 138 suite: S0 1566 passed, build 1574 passed; 1574 - 1566 = 8 new ids, same 1 failed test (work/138/05-build-report.md:96, :119, :124).
- Full mutant re-run cost (125 r3): 172 rows in 5m4.693s = 304.693 s; 304.693 / 172 ≈ 1.77 s per row (work/133/03-handoff.md:52).

## Fit for a ~$3k account
Not applicable to trading. The item changes only rule text and tests, not ccbot/ or config/. No order, ticker, dividend, assignment, tax or liquidity effect. Paper-only rules are unchanged.

## Open questions
1. Which base: "parent commit" (request.md:15) or "S0 commit" (138 I3/A1 wording)? They differ when another item commits during the build (C4). For a merge commit, first parent (C3)?
2. Comparison granularity: whole line or per entry (item ID / sha inside a line)? Line-level misreads `I3 FAIL: 122, 148` (C1).
3. How is the item's own pending-step entry (`INCOMPLETE: <this ID> (no log line for I2 ...)`, a send-back `I3 FAIL: <this ID>`) classed? It must not be excused as "identical at parent", and it should not count as a defect while the step is in progress (C2, C5).
4. Where does the exception go in run-item.md (new text, A2)? Does it also reach i3-verifier.md, given that I3 judged 138's deviation (B3)? And does the S0 stop rule written into R3/I1 plans (A6) need a template line pointing at the exception?
5. Template wording for Part B: say "re-run" (D5) so that items 122/124's pairing holds. Place it where E1/E2 pins allow, or update those pins in the same build.
6. Whether `LOOP LIMIT: 122` is still on today's branch HEAD is UNVERIFIED (B7). I2 should measure it at S0.
