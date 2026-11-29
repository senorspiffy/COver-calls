# 01 Research brief - 116
## Question
Two follow-ups from the 113 audit (logs/audit/2026-11-27-113.md F-1, F-3; PR #40), on branch daily-fixes/2026-11-27 (stacked on daily-fixes/2026-11-26):
(a) Remove `who` from `parse_request` now. 113 kept it (step 2-alt) because its "new caller" count k was 1, but A1 showed that the one hit was the merge base's old text, so the real k was 0. What does removal touch on today's code, and what must be re-measured first?
(b) Pin D-110's dating clause ("These figures are as of 4404a28 and go stale as work/ grows"), so that A1's mutant M-4b fails a named test.

Recurring issues read first:
- RI-010 (this item's link, GUARDED): (b) closes an unpinned new text.
- RI-001 (ESCALATED): k is measured by I2, not asserted here.
- RI-002 (GUARDED): an uncomputable branch list is never read as k = 0.
- RI-009 (GUARDED): no checkout switch; mutants run in a scratch worktree.
- RI-014 (OPEN): shallow/refspec check comes first.
- RI-015 (GUARDED): the mutant runs use the bytecode guard.
No RI occurrence is counted here: this is an EFFICIENCY follow-up. 117's merge-base rule is a near miss, counted under its own item.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
### (a) `who` removal: why 113's reason is stale
1. 113 step 0 (C1) counted k = 1. The single "new caller" was `origin/main:scripts/check_pipeline.py:760 scope, opened, (waived, waived_line, who) = parse_request(req_text)`. I2 noted it is "main's pre-105 text of the same L781 site". [repo: work/113/05-build-report.md L18-26, Deviations 1 L126]
2. A1: `git merge-base origin/main HEAD` = 94a20a5, which already holds that L760 text. `git diff --stat 94a20a5 origin/main` lists only logs/audit and logs/efficiency, so origin/main added no caller and k = 0 under a merge-base rule. After merge 917f522, `git branch -r --no-merged 917f522` lists only origin/claude/project-thread-f64g3k, and its `git grep -n parse_request ... -- scripts tests` exits 1 with empty output. So k = 0 even under C1 as written, and the 2-alt reason "origin/main unpacks 3" names a ref that is now merged. [repo: logs/audit/2026-11-27-113.md L64-71, F-1 L91-93]
3. A merge base is "a best common ancestor" of two commits, and "there can be more than one merge base for a pair of commits". [https://git-scm.com/docs/git-merge-base]
4. `--is-ancestor` exits "with status 0 if true, or with status 1 if not. Errors are signaled by a non-zero status that is not 1." [https://git-scm.com/docs/git-merge-base]
5. `git branch --no-merged [<commit>]`: "Only list branches whose tips are not reachable from <commit> (HEAD if not specified)." [https://git-scm.com/docs/git-branch]
6. State of this checkout, read from .git files (no shell; I2 must confirm with git):
   - HEAD = refs/heads/daily-fixes/2026-11-27 = 7a71853. Its reflog shows "Created from origin/daily-fixes/2026-11-26" (2e44da2) and then "merge origin/main", in the same second.
   - origin/main's reflog shows "update by push" to 0b12f19 eleven seconds before that merge (1795821732 vs 1795821743). So origin/main 0b12f19 is most likely merged into HEAD, but this is an inference from timestamps: UNVERIFIED until `git merge-base --is-ancestor origin/main HEAD` exits 0.
   - origin/claude/project-thread-f64g3k = bc1b797, with one reflog entry (the unshallow fetch). This suggests it is the same tip A1 grepped. UNVERIFIED whether that is the tip A1 used.
   - origin/daily-fixes/2026-11-27 = 7a71853 = HEAD.
   [repo: .git/HEAD, .git/refs/heads/daily-fixes/2026-11-27, .git/logs/refs/heads/daily-fixes/2026-11-27, .git/logs/refs/remotes/origin/main, .git/refs/remotes/origin/claude/project-thread-f64g3k, .git/logs/refs/remotes/origin/claude/project-thread-f64g3k]
7. Whole-repo grep for `parse_request` outside logs/ and work/ finds only scripts/check_pipeline.py and tests/test_pipeline_check.py. The `*.py` grep over the whole repo (work/ included) finds no other caller. [repo: Grep `parse_request`, 2026-11-27]

### (a) what removal touches (today's line numbers, branch head 7a71853 working tree)
8. `parse_request` is at L634-646.
   - Docstring L635-638: "(scope, date, (waived steps, first Waived: line, who)) ... who: kept for the tuple shape; no gate reads it since 105. tests/test_pipeline_check.py::test_inbox_quoted_scope_and_waiver_are_not_read unpacks it; removal deferred (item 113: origin/main unpacks 3)."
   - `who` regex at L642.
   - Return L643-646, with inner value `(steps, line, who)` or `([], "", "")`.
   [repo: scripts/check_pipeline.py L634-646]
9. 3-target inner unpacks:
   - L668 `_, _, (steps, _, _)` (`_build_waived`)
   - L680 `scope, _, (waived, _, _)` (`_person_waived_before_i2`)
   - L789 `scope, opened, (waived, waived_line, _)` (`classify`)
   - tests L1974 `scope, _, (waived, line, who) = cp.parse_request(text)`, with L1976 `assert waived == [] and line == "" and who == ""`
   [repo: scripts/check_pipeline.py L668, L680, L789; tests/test_pipeline_check.py L1974-1976]
10. `[0]`-only callers that removal does not affect: L768, L776, L1331, L2088. [repo: scripts/check_pipeline.py]
11. The `_build_waived` docstring L665-666 says "The anchor implies who == "person"". 113's step 2 rewords it to "The anchor requires `(person, `.". [repo: scripts/check_pipeline.py L665-666; work/113/03-handoff.md step 2]
12. The module docstring L15-20 uses `<who>` for the request.md field, not the variable, so it stays (113 R1-17, VERIFIED by R3). [repo: work/113/03-handoff.md R1-17 row; scripts/check_pipeline.py L15-20]
13. `test_parse_request_docstring_defers_who_removal` (tests L6037-6042) pins the 2-alt text "removal deferred (item 113" and the test name. It must be deleted together with the 2-alt docstring lines, or it fails. [repo: tests/test_pipeline_check.py L6037-6042]
14. 113's step 2 is already fully specified, with these parts:
    - the new docstring
    - the 2-tuple return
    - the 3 unpack edits plus the test edit
    - new `test_parse_request_inner_is_steps_and_line`
    - the re-grep (no `\bwho\b` code line)
    - mutants M-b1 (L672, now L680, left at 3 targets) and M-b2 (L660, now L668, left at 3 targets), each of which must fail the suite. If M-b2 survives, add a direct `_build_waived` call to the new test (04 C3).
    These line numbers have shifted by +8 since 113 (L672 -> L680, L660 -> L668, L781 -> L789), because the 2-alt docstring and other items added lines. [repo: work/113/03-handoff.md step 2 row; work/113/04-build-plan.md L26, L59-60]
15. Python: for a target list without a starred target, "The object must be an iterable with the same number of items as there are targets in the target list". The page names no exception for a mismatch, so "a missed site raises ValueError" is UNVERIFIED on this page. The check is mutants M-b1/M-b2 (measured), not this claim. [https://docs.python.org/3/reference/simple_stmts.html]
16. Other tests that grep `\bwho\b`: only L1276, a comment ("another who's text"). It is not a parse_request read. [repo: Grep tests/]

### (b) D-110 dating clause
17. D-110 is at L232-234: "These figures are as of 4404a28 and go stale as work/ grows; for current numbers re-run the fenced script in work/110/01-research.md from the repo root (drop the `cd /home/claude/cover-calls &&` on its first line), don't copy these (item 113)." The phrase "These figures are as of 4404a28 and go stale as work/ grows" sits on the single physical line L232. [repo: scripts/check_pipeline.py L232-234]
18. "4404a28" also appears at L226 as "measured at 4404a28". The substring "as of 4404a28" appears only in D-110. [repo: Grep `4404a28` in scripts/check_pipeline.py: L226, L232]
19. `test_check_pipeline_docstring_records_110_no_go` (L5991-6005) normalises with `" ".join(_cp().__doc__.split())`. Its 113 asserts are "re-run the fenced script in work/110/01-research.md" and "don't copy these (item 113)". Neither covers the dating clause. [repo: tests/test_pipeline_check.py L5991-6005]
20. A1 mutant M-4b, "These figures are as of 4404a28 and go stale as work/ grows; for" -> "For", gave 548 passed (survived). [repo: logs/audit/2026-11-27-113.md L57, F-3 L100-101]

### Overlap with item 117
21. 117 (BUG, parallel) changes the "new caller" rule to count only lines a ref added since `git merge-base` with HEAD, with a fixture. 116's step 0 is the same check, and both items will likely edit tests/test_pipeline_check.py. [repo: work/117/request.md]

## Numbers used (show the math)
- Unpack sites to edit: 3 in scripts (L668, L680, L789) + 1 in tests (L1974) = 4, the same count as 113. Line shift since 113: 668 - 660 = 8, 680 - 672 = 8, 789 - 781 = 8.
- `[0]`-only callers that removal does not affect: L768, L776, L1331, L2088 = 4.
- Tests to delete: 1 (`test_parse_request_docstring_defers_who_removal`). Tests to add: 1 (`test_parse_request_inner_is_steps_and_line`). Tests to edit: 1 (L1974/L1976). Tests to extend: 1 (the 110 test, for (b)).
- (b) pin: the substring "as of 4404a28" occurs 1 time in the docstring (L232). L226 says "measured at 4404a28", so it does not match. With M-4b the count is 1 -> 0, so a pin on the full phrase fails.
- k: 113 measured 1 under C1 (work/113/05 L24). A1 found 0 under a merge-base rule and 0 under C1 after 917f522 (audit L66-71). Today's k at 7a71853 has not been measured (no shell): I2 measures it.

## Fit for a ~$3k account
This is process tooling only (scripts/check_pipeline.py and its test). It changes no trading rule, screen, order path, capital, assignment, dividend, tax, commission or liquidity handling, and has no broker connection. scripts/check_pipeline.py is a RULE_PATHS file, so the docstring text needs the person's OK in PR review (113 precedent, R1-11).

## Open questions
1. Re-measure k before removing `who`. Proposed I2 step 0, the same structure as 113's step 0:
   - shallow/refspec check, then `git fetch origin`;
   - `git merge-base --is-ancestor origin/main HEAD` (finding 6);
   - `git branch -r --no-merged HEAD`.
   For each listed ref, count only `parse_request` 3-target hits that are not already in `git grep <merge-base(ref, HEAD)>` (the 117 rule). For n = 0, do not run a bare `git grep`. If anything cannot be computed, keep `who` with a current reason (the request allows that). Should 116 wait for 117's rule text, or state the merge-base rule inline? Decision for R2/R3 and the orchestrator.
2. 116 and 117 run in the same checkout and both likely touch tests/test_pipeline_check.py. The orchestrator should order the two builds or tell I2 which one lands first.
3. (b) Pin choice. One option is to add to `test_check_pipeline_docstring_records_110_no_go`: `assert "These figures are as of 4404a28 and go stale as work/ grows" in doc`. That is the named pin, and M-4b kills it. A separate one-assert test would give a more specific failure name. R3 to choose. A shorter pin ("as of 4404a28") would let a mutant that drops only "and go stale as work/ grows" survive.
4. After removal, should 113's step 2 docstring text ("`who` removed: no gate read it since 105 (item 113)") cite 116 instead of 113? The removal is built under 116. Suggested text: "(item 116)".
5. The PR body needs a "Rule text for your review (item 116)" section with the new parse_request and `_build_waived` docstring text and the step 0 result (n, k).
