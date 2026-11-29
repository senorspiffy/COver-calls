# 03 Research hand-off - 116
Status: READY

Inputs checked: work/116/01-research.md, work/116/02-improvements.md, against the repo working tree on 2026-11-27 (branch daily-fixes/2026-11-27, HEAD 715f848), the .git ref/reflog files, logs/audit/2026-11-27-113.md, work/113/02-05, work/105/02, work/117/request.md and 01, logs/research/2026-11-26.md, and the 3 external URLs (re-fetched today: git-scm.com git-merge-base and git-branch, docs.python.org simple_stmts; all three loaded).

Build order (orchestrator, 2026-11-27): 114, 115, 117, 116, 118. 116 is built after 117 and its step 0 uses 117's merge-base rule as merged on this branch. 116 never restates or falls back to 113's C1.

## Recurring issues checked (item 013)
I read logs/recurring-issues.md first. Open or ESCALATED entries: RI-001 (ESCALATED) and RI-014 (OPEN). I checked this file against both, and against the GUARDED entries this item touches.
- RI-001 (ESCALATED): every count in the map is either measured here with its source (unpack sites 4, `[0]`-only callers 4, `who` lines 9, D-110 phrase count 1) or assigned to I2 with a defined empty result (step 0: n = 0 gives "0 open branches; rule not run", k = 0). No "every"/"always" without a count. The last dated measurement is A1's at 917f522: n = 1, 0 parse_request hits (audit L69-70).
- RI-014 (OPEN): step 0a (shallow, refspec, fetch) runs before any branch read. A shallow or single-branch clone gives "not computed", never n = 0.
- RI-002 (GUARDED): an uncomputable ref list, merge base or per-ref result is "not computed" and keeps `who`; never read as k = 0. Missing inputs table below.
- RI-010 (GUARDED, this item's link): every new or reworded text gets a named pin and a mutant (D-110 dating clause, new parse_request docstring, `_build_waived` reword).
- RI-011 (GUARDED): more than one merge base is handled by 117's rule as merged; if that rule says "not computed" for a ref, `who` is kept.
- RI-012 (GUARDED): pins are exact substrings of the whitespace-normalised docstring, with negative asserts on the removed text.
- RI-009 / RI-015 (GUARDED): mutants run in a scratch worktree with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX; no checkout switch, no stash.
- RI-004 / RI-005 / RI-006 (GUARDED): Self-check re-derives every number; totals are left to check_handoff.
- RI-003, RI-007, RI-008, RI-013: not touched (no calendar, Scope FULL, no new syntax beyond 3.10, no realtest change).

## Fact check
| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| R1-1: 113 step 0 counted k = 1; the one "new caller" was origin/main:scripts/check_pipeline.py:760 `(waived, waived_line, who)`; I2 called it "main's pre-105 text of the same L781 site" | work/113/05-build-report.md L21, L24, L26, L126 | WRONG (quote only) | Facts hold (L21 hit, L24 k = 1). The quoted phrase is not verbatim: L26 says "main's older text of the same L781 site", L126 says "main's pre-105 text of the site that HEAD has at L781". Cite those two |
| R1-2: merge base 94a20a5 holds the L760 text; `diff --stat 94a20a5 origin/main` lists only logs/audit and logs/efficiency; after 917f522 the only `--no-merged` ref is origin/claude/project-thread-f64g3k, grep exit 1; 2-alt reason names a merged ref | logs/audit/2026-11-27-113.md L64-71, L91-93 | VERIFIED | - |
| R1-3: merge base = "best common ancestor"; "there can be more than one merge base for a pair of commits" | https://git-scm.com/docs/git-merge-base (fetched 2026-11-27) | VERIFIED | - |
| R1-4: `--is-ancestor` exits 0 if true, 1 if not; "Errors are signaled by a non-zero status that is not 1" | https://git-scm.com/docs/git-merge-base (fetched 2026-11-27) | VERIFIED | - |
| R1-5: `--no-merged [<commit>]`: "Only list branches whose tips are not reachable from <commit> (HEAD if not specified)" | https://git-scm.com/docs/git-branch (fetched 2026-11-27) | VERIFIED | - |
| R1-6a: HEAD = refs/heads/daily-fixes/2026-11-27 = 7a71853 = origin/daily-fixes/2026-11-27; reflog "Created from origin/daily-fixes/2026-11-26" (2e44da2) then "merge origin/main" in the same second | .git/HEAD, .git/refs/heads/daily-fixes/2026-11-27, .git/refs/remotes/origin/daily-fixes/2026-11-27, .git/logs/refs/heads/daily-fixes/2026-11-27 L1-2 | WRONG (stale) | True when R1 wrote it. Today the local branch is 715f848 (reflog L3-6: commit_step R1 116, R1 117, R1 118, R2 116), while origin/daily-fixes/2026-11-27 is still 7a71853, so origin is no longer = HEAD. Reflog L1-2 (both 1795821743) verified. Step 0 reads refs live |
| R1-6b: origin/main 0b12f19 ("update by push", 1795821732) is most likely merged into HEAD, 11 s before the merge (1795821743); UNVERIFIED until `--is-ancestor` exits 0 | .git/logs/refs/remotes/origin/main L3; branch reflog L2 | UNSUPPORTED (inference) | Arithmetic 1795821743 − 1795821732 = 11 s holds, but timestamps do not show ancestry. Not used as a fact: step 0b records the `--is-ancestor origin/main HEAD` exit; exit 1 means origin/main is a listed ref and gets 117's rule |
| R1-6c: origin/claude/project-thread-f64g3k = bc1b797 with one reflog entry (unshallow fetch); same tip A1 grepped UNVERIFIED | .git/refs/remotes/origin/claude/project-thread-f64g3k; .git/logs/refs/remotes/origin/claude/project-thread-f64g3k L1 | UNSUPPORTED (second half) | bc1b797 and the single entry (fetch --unshallow, 1795821232) verified. Whether A1 used that tip is not shown; not relied on. Step 0 re-measures every listed ref after `git fetch origin` |
| R1-7: `parse_request` outside logs/ and work/ is only in scripts/check_pipeline.py and tests/test_pipeline_check.py; `*.py` over the whole repo finds no other | Grep `parse_request` (glob `!{logs,work}/**` and `*.py`), 2026-11-27 | VERIFIED | - |
| R1-8: parse_request L634-646; docstring L635-638 text; `who` regex L642; return L643-646 with `(steps, line, who)` or `([], "", "")` | scripts/check_pipeline.py L634-646 | VERIFIED | - |
| R1-9: 3-target unpacks L668 (`_build_waived`), L680 (`_person_waived_before_i2`), L789 (`classify`), tests L1974 with L1976 assert | scripts/check_pipeline.py L668, L680, L789; tests/test_pipeline_check.py L1974-1976 | VERIFIED | - |
| R1-10: `[0]`-only callers L768, L776, L1331, L2088 | scripts/check_pipeline.py L768, L776, L1331, L2088 | VERIFIED | - |
| R1-11: `_build_waived` docstring L665-666 says "The anchor implies who == "person""; 113 step 2 rewords it to "The anchor requires `(person, `." | scripts/check_pipeline.py L665-666; work/113/03-handoff.md L93 | VERIFIED | - |
| R1-12: module docstring L15-20 `<who>` is the request.md field and stays (113 R1-17 VERIFIED) | scripts/check_pipeline.py L15-21; work/113/03-handoff.md L35 | VERIFIED | - |
| R1-13: `test_parse_request_docstring_defers_who_removal` (L6037-6042) pins "removal deferred (item 113" and the test name; must go with the 2-alt lines | tests/test_pipeline_check.py L6037-6042 | VERIFIED | - |
| R1-14: 113 step 2 fully specified (docstring, 2-tuple, 3 unpacks + test, new test, re-grep, M-b1/M-b2, C3 fallback); unpack lines shifted +8 | work/113/03-handoff.md L93; work/113/04-build-plan.md L26, L38, L41, L51, L56, L59-60 | VERIFIED | 660→668, 672→680, 781→789 (+8 each). The docstring/regex lines moved +6/+8 (629→635, 634→642); the map names sites by function, not line |
| R1-15: Python target list without star: "The object must be an iterable with the same number of items as there are targets"; page names no exception, so "ValueError" UNVERIFIED | https://docs.python.org/3/reference/simple_stmts.html (fetched 2026-11-27) | VERIFIED | - |
| R1-16: other tests matching `\bwho\b`: only L1276 (a comment) | Grep `\bwho\b` tests/ | WRONG (incomplete) | 4 lines match: L1276 (comment), L1974, L1976 (the edited site) and L6039 (docstring of the 2-alt test, deleted in step 2). After step 2, only L1276 plus the new test's string literals remain |
| R1-17: D-110 at L232-234 with the quoted text; the dating phrase sits on physical line L232 | scripts/check_pipeline.py L232-234 | VERIFIED | - |
| R1-18: "4404a28" also at L226 ("measured at 4404a28"); "as of 4404a28" only in D-110 | Grep `4404a28` over scripts/, tests/, templates/, .claude/: L226, L232 only | VERIFIED | - |
| R1-19: `test_check_pipeline_docstring_records_110_no_go` (L5991-6005) normalises with `" ".join(__doc__.split())`; its 113 asserts cover "re-run the fenced script ..." and "don't copy these (item 113)", not the dating clause | tests/test_pipeline_check.py L5991-6005 | VERIFIED | - |
| R1-20: A1 mutant M-4b ("These figures ... grows; for" → "For") gave 548 passed | logs/audit/2026-11-27-113.md L57, L100-101 | VERIFIED | - |
| R1-21: 117 (BUG) changes the new-caller rule to lines added since `git merge-base`, with a fixture; both items likely edit tests/test_pipeline_check.py | work/117/request.md L7, L12, L16; work/117/01-research.md L60 | VERIFIED | - |
| R1 Numbers: unpack sites 3 + 1 = 4; shifts 668 − 660 = 680 − 672 = 789 − 781 = 8 | as R1-9, R1-14 | VERIFIED | - |
| R1 Numbers: `[0]`-only callers = 4 | as R1-10 | VERIFIED | - |
| R1 Numbers: tests to delete 1, add 1, edit 1, extend 1 (the 110 test) | this hand-off, step 3 | WRONG (changed by R3's pin choice) | R3 picks a separate pin test (R2 FOR 2). Counts: delete 1 (`test_parse_request_docstring_defers_who_removal`), add 2 (`test_parse_request_inner_is_steps_and_line`, `test_d110_dating_clause_pinned`), edit 1 (`test_inbox_quoted_scope_and_waiver_are_not_read`), extend 0 |
| R1 Numbers: "as of 4404a28" occurs once; M-4b makes it 0, so a full-phrase pin fails | scripts/check_pipeline.py L232; R3 re-count | VERIFIED | - |
| R1 Numbers: 113 measured k = 1 under C1; A1 found 0 under a merge-base rule and 0 under C1 after 917f522; today's k not measured | work/113/05-build-report.md L24; logs/audit/2026-11-27-113.md L66-71 | VERIFIED | - |
| R1 Fit: process tooling only; scripts/check_pipeline.py is a RULE_PATHS file, so docstring text needs the person's OK (113 R1-11) | scripts/check_pipeline.py L545; work/113/03-handoff.md L29 | VERIFIED | - |
| R1 Open Q1: step 0 could wait for 117's rule or state the merge-base rule inline | orchestrator build order 2026-11-27; 02 AGAINST 1 | UNSUPPORTED (open choice) | Decided: step 0 uses 117's rule as merged on HEAD, named by 117's 05 (helper command or rule line). If it is not on HEAD, I2 stops and reports; no inline restatement and no C1 fallback |
| R1 Open Q3: a pin on "as of 4404a28" alone lets a mutant dropping " and go stale as work/ grows" survive | R3 string check on L232 | VERIFIED | - |
| R1 Open Q4: the new parse_request docstring should cite item 116 | request.md (116 builds the removal) | VERIFIED | - |
| R2 logs: M-4b is "a test-strength gap, not a missing duty" and "can be folded into F-1" | logs/audit/2026-11-27-113.md L60-61, L101 | VERIFIED | - |
| R2 logs: build order 114, 115, 117, 116, 118; 116's step 0 uses 117's merge-base rule | orchestrator task message for 116 R3, 2026-11-27 | VERIFIED | - |
| R2 logs: 113's R2 FOR 2 said "A missed site fails loudly at unpack time"; AGAINST 2's guardrail was the `--no-merged` grep | work/113/02-improvements.md L27, L44-47, L68 | VERIFIED | - |
| R2 logs: 105's R2 hole: a dead field invites a later edit to read it again as if it were the rule | work/105/02-improvements.md L55 | VERIFIED | - |
| R2 logs: logs/research/2026-11-26.md L4 has 113's R2 `languages: N/A`; 111 and 112 used French, Turkish, Hindi and Russian | logs/research/2026-11-26.md L4, L8-9 | VERIFIED | - |
| R2 logs: R1's line numbers hold on the branch working tree | Read of scripts/check_pipeline.py and tests/test_pipeline_check.py, 2026-11-27 | VERIFIED | - |
| R2 FOR 1: do 113's step 2 as written, gated by a step 0 that uses 117's rule | work/113/03-handoff.md L91-93; work/113/04-build-plan.md L24-26 | VERIFIED | - |
| R2 FOR 2: pin the full phrase on the normalised docstring; separate test gives a distinct failure name; M-4b and M-4c | scripts/check_pipeline.py L232; tests L5994 | VERIFIED | Adopted: `test_d110_dating_clause_pinned` |
| R2 FOR 3: delete the 2-alt docstring and its test together; reword `_build_waived`; cite 116; pin the new text | scripts/check_pipeline.py L635-638, L665-666; tests L6037-6042 | VERIFIED | Pin extended to the `_build_waived` reword too (RI-010) |
| R2 AGAINST 1: 117's method is still open (A diff vs B grep set; union/intersection/not computed for >1 base) | work/117/01-research.md L72-73 | VERIFIED | - |
| R2 AGAINST 2: "117 edits scripts/check_pipeline.py and tests/test_pipeline_check.py (117/01 findings 28-31)" | work/117/01-research.md L55, L75 | UNSUPPORTED | 117/01 leaves the helper's home open ("a function in scripts/check_pipeline.py or a new script", open Q4). Corrected to "117 may edit them". The mitigation (re-grep HEAD, name sites by function, full suite green) stands either way |
| R2 AGAINST 3: hash churn by design; each mutant run of the test file is about 548 tests | logs/audit/2026-11-27-113.md L57 (1 + 547 = 548); full suite 1081 passed, 1 skipped (L44) | VERIFIED | - |
| R2 holes: after removal `\bwho\b` prose stays at module docstring L15, L16, L20, and "proof of who wrote it" at L653, L665 | scripts/check_pipeline.py L15-20, L653, L665 | VERIFIED | - |
| R2 languages: N/A; the external facts are the git-scm.com and docs.python.org pages | 01 findings 3-5, 15; re-fetched 2026-11-27 | VERIFIED | - |
| R2 holes: "if `--is-ancestor origin/main HEAD` does not exit 0, origin/main is a listed ref" | https://git-scm.com/docs/git-merge-base; https://git-scm.com/docs/git-branch | WRONG (partly) | Exit 1 (not an ancestor) means the tip is not reachable from HEAD, so `--no-merged HEAD` lists it. An error exit (non-zero, not 1) proves nothing: "origin/main ancestry not computed", keep `who` |
**Totals:** 47 rows checked → **38 VERIFIED as-is**, **9 fixed**, **0 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

## Removed claims
None. Every WRONG or UNSUPPORTED row is kept with a correction or replaced by a measurement in step 0 (fixed).

## Implementation map
Sites are named by function, not line. Line numbers below are today's (working tree at 715f848) and will shift after 114, 115 and 117; I2 re-reads them in step 1.

New texts (word for word):
- P-DOC (parse_request docstring, whole): "(scope, date, (waived steps, first Waived: line)) from request.md text. `who` removed: no gate read it since 105 (item 116)."
- BW-DOC (`_build_waived`, replaces the sentence "The anchor implies who == "person"." which wraps over two physical lines): "The anchor requires `(person, `."
- P-ALT (only on the keep path, replaces "removal deferred (item 113: origin/main unpacks 3)."): "removal deferred (item 116: <reason>)." where <reason> is `<ref>:<path>:<line> adds a 3-target unpack` or `open-branch check not computed (<why>)`.

| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 0 (I2, before any edit) | Pre-build check, no file change. 0-pre: confirm 117's rule is on HEAD (its helper or rule line, as named in work/117/05-build-report.md) and record which form is used. If absent: stop, 05 says "117's rule not on HEAD; 116 not built", orchestrator decides. 0a (RI-014): `git rev-parse --is-shallow-repository` prints false; `git config --get-all remote.origin.fetch` includes `refs/heads/*`; `git fetch origin` exit 0. 0b: `git merge-base --is-ancestor origin/main HEAD`, record exit (0 merged; 1 origin/main must appear in 0c; other = not computed). 0c: `git branch -r --no-merged HEAD --format='%(refname:short)'`, drop `*/HEAD`, gives n refs. 0d: only if n ≥ 1, apply 117's rule to each ref (lines the ref added since its merge base(s) with HEAD) with pattern `parse_request` over scripts/ and tests/; k = added lines that unpack `[2]` into 3 targets or index `[2][2]`. If n = 0, run nothing (never a bare `git grep`) | full clone; 117's rule on HEAD | 05 "Pre-build check (item 116)": 117 rule form, 0a outputs, 0b exit, ref list and n, per-ref result (added hits or not-computed reason), k | Decision: remove (step 2) iff 0-pre found, 0a/0b/0c/0d all computed and k = 0. k ≥ 1 or anything not computed: keep (step 2-alt). 0b exit 1 with origin/main missing from 0c's list is a contradiction: stop and report | I2 measures n and k on the build day (R3 has no shell). Last dated count: n = 1 (origin/claude/project-thread-f64g3k), 0 parse_request hits, at 917f522, 2026-11-27 (logs/audit/2026-11-27-113.md L69-70). Empty result defined: n = 0 gives "0 open branches; rule not run", k = 0 |
| 1 (I2, HEAD re-grep) | No file change. `git grep -n parse_request HEAD -- scripts tests`; list every 3-target site by function and current line | HEAD | 05 site list | Expected 4 sites: `_build_waived`, `_person_waived_before_i2`, `classify`, `test_inbox_quoted_scope_and_waiver_are_not_read`. Any extra site on HEAD (from 114/115/117) is listed and edited in step 2 too | 4 of 4 found today (Grep, working tree: check_pipeline.py L668, L680, L789; tests L1974) |
| 2 (remove `who`, only if step 0 says remove) | scripts/check_pipeline.py: parse_request docstring becomes P-DOC; drop the `who = re.match(...)` line; inner value `(re.findall(r"\d\d", waived.group(1)), waived.group(0).strip()) if waived else ([], "")`. Unpacks: `_build_waived` `_, _, (steps, _)`; `_person_waived_before_i2` `scope, _, (waived, _)`; `classify` `scope, opened, (waived, waived_line)`. `_build_waived` docstring: BW-DOC. Module docstring L15-20 unchanged. tests: in `test_inbox_quoted_scope_and_waiver_are_not_read`, `scope, _, (waived, line) = cp.parse_request(text)` and `assert waived == [] and line == ""`; delete `test_parse_request_docstring_defers_who_removal`; add `test_parse_request_inner_is_steps_and_line` | step 0 = remove; step 1 site list | 2-tuple inner value; 2 docstrings; tests | New test: `cp.parse_request("Scope: FULL\nWaived: 03 06 (person, 2026-11-26: x)\n")[2] == (["03", "06"], "Waived: 03 06 (person, 2026-11-26: x)")`; `cp.parse_request("Scope: FULL\n")[2] == ([], "")`; normalised `parse_request.__doc__` contains "`who` removed: no gate read it since 105 (item 116)." and not "removal deferred"; normalised `_build_waived.__doc__` contains "The anchor requires `(person, `." and not 'who == "person"'. Re-grep: no 3-target parse_request unpack in scripts/ or tests/; `\bwho\b` in check_pipeline.py on no code line. Mutants (scratch worktree, bytecode guard), each must fail the suite, I2 records counts: M-b1 `_person_waived_before_i2` left at 3 targets; M-b2 `_build_waived` left at 3 (if it survives, add a direct `_build_waived` call to the new test, 113 04 C3); M-b3 `classify` left at 3; M-d1 P-DOC's "`who` removed ..." sentence deleted (new test fails); M-d2 BW-DOC reverted (new test fails). Full suite green | – |
| 2-alt (keep `who`, only if step 0 says keep) | parse_request docstring: the line "removal deferred (item 113: origin/main unpacks 3)." becomes P-ALT with step 0's reason. `test_parse_request_docstring_defers_who_removal`: assert "removal deferred (item 116" (was item 113). Inner value, unpacks and L1974/L1976 unchanged | step 0 result | docstring line, test edit | Normalised docstring contains "removal deferred (item 116" and "test_inbox_quoted_scope_and_waiver_are_not_read"; mutant M-2alt' (P-ALT line removed) fails that test. Full suite green | – |
| 3 (b) D-110 pin (built on both paths) | tests: add `test_d110_dating_clause_pinned`: `doc = " ".join(_cp().__doc__.split())`; `assert "These figures are as of 4404a28 and go stale as work/ grows" in doc`. Its docstring says: "Item 116 (RI-010): D-110's dating clause. If the 110 figures are re-measured, change the hash here with them; that edit is by design." No change to check_pipeline.py's text; the existing 110 test is unchanged | module docstring | 1 new test | Mutants: M-4b ("These figures are as of 4404a28 and go stale as work/ grows; for" → "For") and M-4c (drop " and go stale as work/ grows"); each must fail exactly `test_d110_dating_clause_pinned` (1 failed) | – |
| 4 whole-output check | none | base script (`git show HEAD:scripts/check_pipeline.py`) and head script, same full clone, one after the other | diff in 05 | Output identical except lines naming item 116's own progress; exit codes equal. 05 pastes the full-suite last line as `Suite:` | – |
| 5 PR text | PR body section "Rule text for your review (item 116)": P-DOC and BW-DOC word for word (or P-ALT on the keep path), the D-110 pin (no text change), and step 0's result: 117 rule form, 0a outputs, 0b exit, refs listed, k per ref | 05 | PR body | A1 reads the PR body: texts word for word and the step 0 numbers present | – |

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| 117's rule on HEAD (step 0-pre) | 117 not merged on this branch, or its helper/rule line not found | 05: "117's rule not on HEAD; 116 not built". I2 stops; no C1 fallback, no inline rule |
| Clone state (step 0a) | shallow, single-branch refspec, or `git fetch origin` non-zero | 05: "open-branch check not computed (<shallow / single-branch / fetch exit n>)". Keep `who` (2-alt). Never "0 branches" |
| origin/main ancestry (step 0b) | `--is-ancestor` exit not 0 or 1, or ref missing | 05: "origin/main ancestry not computed (<exit, stderr>)". Keep `who` |
| Remote branch list (step 0c) | command fails | 05: "open-branch check not computed (<error>)". Keep `who` |
| Remote branch list is empty (step 0c) | n = 0 | 05: "0 open branches; rule not run". k = 0, step 2 proceeds. No bare `git grep` |
| Per-ref result of 117's rule (step 0d) | merge base not computable (no common history, error, or 117's rule says not computed for more than one base), or diff/grep error or stderr | 05: "<ref>: not computed (<reason from 117's rule>)". Keep `who` |
| Waived line in request.md (parse_request, step 2) | no Waived line | inner value `([], "")`, pinned by the second assert of the new test. Same as today apart from dropping the third "" |

## Self-check
Re-derive every numeric threshold in the map from that step's "How we check it" formula, and run every worked example against the trigger of the rule it shows. Show the arithmetic.
| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| Step 1 site count | Grep `parse_request` 3-target unpacks, working tree | scripts L668, L680, L789 = 3; tests L1974 = 1; 3 + 1 = 4. `[0]`-only L768, L776, L1331, L2088 = 4, unaffected; plus def L634, comment L559, docstrings L675 | 4 sites, matches R1/R2 |
| Step 2 `who` lines in check_pipeline.py | Grep `\bwho\b`, today | L15, L16, L20, L636, L642, L646, L653, L665, L666 = 9 lines. Removed or rewritten: L636 (docstring), L642 (regex), L646 (return) = 3; L666 `who == "person"` reworded = 1. Kept prose: L15, L16, L20, L653, L665 = 5. New P-DOC adds 1 prose line | after: 5 + 1 = 6 prose lines, 0 code lines. Check is "no code line", not a total |
| Step 2 `who` lines in tests | Grep `\bwho\b` tests/, today | L1276, L1974, L1976, L6039 = 4. L1974/L1976 lose `who`; L6039 is deleted with its test. Left: L1276 + the new test's two string literals ("`who` removed ...", 'who == "person"') | no `who` variable or tuple field in tests |
| Step 2 new test, worked example | WAIVED_LINE `^Waived:\s*([0-9 ,]+)(.*)$`; inner = (findall `\d\d` on group 1, group 0 stripped) | "Waived: 03 06 (person, 2026-11-26: x)": group 1 = "03 06 " → ["03", "06"]; group 0 stripped = "Waived: 03 06 (person, 2026-11-26: x)". "Scope: FULL\n": no match → ([], "") | both asserts hold on the step 2 code |
| Step 0 decision | remove iff 117 rule present and 0a-0d computed and k = 0 | n = 0 → k = 0 → remove. n ≥ 1, all refs computed, k = 0 → remove. k ≥ 1 → keep. Any not computed → keep. 117 rule absent → stop | every case has a named result |
| Step 0b vs 0c | `--no-merged HEAD` lists tips not reachable from HEAD | exit 1 (origin/main not an ancestor of HEAD) ⇒ tip not reachable ⇒ listed in 0c. Exit 0 ⇒ not listed. Other exit ⇒ not computed | consistent; a listed-vs-exit mismatch stops the build |
| Step 3 pin vs M-4b | count of "These figures are as of 4404a28 and go stale as work/ grows" in normalised doc | today 1 (L232, one physical line, so normalisation does not split it). M-4b replaces the whole phrase + "; for" with "For": 1 → 0, assert fails. "re-run the fenced script in work/110/01-research.md" and "don't copy these (item 113)" stay, so the 110 test passes | exactly 1 test fails |
| Step 3 pin vs M-4c | same count | M-4c drops " and go stale as work/ grows": full phrase 1 → 0, fails. A shorter pin "as of 4404a28" would stay at 1 and survive | full-phrase pin needed; holds |
| Step 3 pin vs L226 | "4404a28" occurrences | L226 "measured at 4404a28" + L232 "as of 4404a28" = 2; the pin matches only L232's phrase | L226 cannot keep the pin alive |
| Timestamps in R1-6b | 1795821743 − 1795821732 | = 11 s | arithmetic holds; ancestry still measured in 0b |
| Line shift | 113 line → today | 668 − 660 = 8; 680 − 672 = 8; 789 − 781 = 8 | +8, sites named by function |
| Tests count | delete + add + edit + extend | 1 + 2 + 1 + 0 (step 2 path); 2-alt path: 0 + 1 + 1 (defers test edited) + 0 | matches the map |
| Totals | 38 + 9 + 0 | = 47 = table rows | holds (the orchestrator runs check_handoff) |

`check_handoff output (run by the orchestrator 2026-11-27 23:32 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 3
fact-check rows: 47
totals line: 47 rows -> 38 as-is, 9 fixed, 0 removed
PASS
```
