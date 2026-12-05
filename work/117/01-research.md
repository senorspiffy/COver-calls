# 01 Research brief - 117
## Question
Item 113's step 0 (as amended by 04 C1) decided whether another branch adds a new `parse_request` caller. It compared each ref's `git grep` hit text with HEAD's own hits. A ref that is only behind HEAD still holds the merge base's old text of a site HEAD changed, so that text was counted as a new caller (k = 1 instead of 0) and forced step 2-alt. What rule should replace it, and what fixture shows that old text counts 0 and an added line counts 1?

Recurring issues read first: RI-002 (the request's class: a stale view read as a fact), RI-011 (one merge base picked from several), RI-014 (shallow or single-branch clone), RI-001 (counts measured, not asserted), RI-010 (a duty in text only needs a check). No new occurrence is counted here: the request calls it a near miss on the safe side.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
### What happened in 113
1. 04 C1 rule as written: "a hit counts toward k only if it unpacks `[2]` into 3 targets ... and its path plus line text is not in HEAD's set". [repo: work/113/04-build-plan.md L24]
2. I2 applied it: `git branch -r --no-merged HEAD` gave n = 2 (origin/claude/project-thread-f64g3k, origin/main edfa114). origin/main's 4 three-target hits were 637, 650, 760 and tests 1920. L760 `scope, opened, (waived, waived_line, who) = parse_request(req_text)` was labelled "new caller", because HEAD's line reads `waived_line, _)`. So k = 1 and I2 took step 2-alt (kept `who`). [repo: work/113/05-build-report.md L9-26]
3. I3 and A1 each found that `git merge-base origin/main HEAD` = 94a20a5, that `94a20a5:scripts/check_pipeline.py:760` already holds the `(waived, waived_line, who)` text, and that `git diff --stat 94a20a5 origin/main` lists only logs/audit/2026-11-26.md and logs/efficiency/2026-11-26.md. So origin/main added no caller, and the true k was 0. [repo: work/113/06-verification.md L13; logs/audit/2026-11-27-113.md L64-67]
4. A1's proposed guardrail (F-2): count a ref's hit only if it is not in `git grep <merge-base(ref, HEAD)>` output, or only if it is among the added lines of `git diff <merge-base>..<ref>`. A1 also proposed a rule line in the I1 instructions or the build-plan template, plus a fixture: base with old text, ref = base + unrelated commit, HEAD = base + edit, giving k = 0. [repo: logs/audit/2026-11-27-113.md L94-99]
5. Why C1 failed: HEAD's set is HEAD's current text. A ref behind HEAD carries the base's old text of every line HEAD edited, so a tip-to-tip text comparison counts HEAD's own edits as the ref's additions. The question "what did the ref add" has to be asked against the common ancestor. [derived from findings 2-3 and the git-diff three-dot definition, finding 6]

### Git behaviour the new rule rests on
6. git-diff: the `<commit>...<commit>` form views "the changes on the branch containing and up to the second <commit>, starting at a common ancestor of both"; "`git diff A...B` is equivalent to `git diff $(git merge-base A B) B`". [https://git-scm.com/docs/git-diff]
7. git-diff: `--merge-base` with two commits is "equivalent to `git diff $(git merge-base A B) B`". The page does not say what happens when there is more than one merge base. [https://git-scm.com/docs/git-diff]
8. git-merge-base: "there can be more than one merge base for a pair of commits". `--all` will "Output all merge bases for the commits, instead of just one". With criss-cross merges and no `--all`, "it is unspecified which best one is output". [https://git-scm.com/docs/git-merge-base]
9. So `A...B` and `--merge-base` each use one merge base. With two bases the base used is unspecified. This is the RI-011 case (052 replaced `HEAD...ref` with a merge-tree diff for file lists for this reason). [https://git-scm.com/docs/git-merge-base; repo: scripts/check_pipeline.py L1749-1759, logs/recurring-issues.md RI-011]
10. git-merge-base `--is-ancestor`: exit 0 if true, 1 if not, "Errors are signaled by a non-zero status that is not 1". The page has no note on the exit status of plain `merge-base` when the commits share no ancestor. [https://git-scm.com/docs/git-merge-base]
11. The repo already treats `merge-base --all` exit 1 as "no common history" (a real answer), per item 081 r2. [repo: scripts/check_pipeline.py L1730-1731] That reading of exit 1 rests on the repo's own tests, not on the doc (finding 10). UNVERIFIED on git-scm.com.
12. git-diff patch output marks new, old and context lines with "`+`, `-` and ' ' respectively" by default, and `--output-indicator-*` can change them. [https://git-scm.com/docs/git-diff]
13. `-U<n>` / `--unified=<n>` sets the number of context lines, default `diff.context` or 3. `--no-color` turns colour off and overrides config. [https://git-scm.com/docs/git-diff]
14. Rename detection: `-M` / `--find-renames` has a default similarity index of 50%, and `--no-renames` turns it off "even when the configuration file gives the default to do so". A renamed file whose lines did not change shows few or no `+` lines when renames are detected, and all its lines as `+` when they are not. [https://git-scm.com/docs/git-diff]
15. git-grep `<tree>...`: "Instead of searching tracked files in the working tree, search blobs in the given trees." The page gives exit status only for `-q` and `-m 0`, and does not document the `<rev>:<path>:<line>` prefix. [https://git-scm.com/docs/git-grep]
16. `git branch --no-merged [<commit>]` lists only branches whose tips are not reachable from the commit (HEAD by default). [https://git-scm.com/docs/git-branch] (113 R1-1, VERIFIED by R3 in work/113/03-handoff.md; not re-fetched today.)

### Two ways to ask "what did the ref add"
17. (A) Diff method: for each merge base B of (HEAD, ref), run `git diff --no-color --no-renames -U0 B ref -- <paths>`. Take the `+` lines (not the `+++` header) that match the pattern. Built on finding 6 with an explicit base instead of `...`, so every base from `--all` can be used (finding 8). [derived from https://git-scm.com/docs/git-diff and https://git-scm.com/docs/git-merge-base]
18. (B) Grep-set method (A1's first option): a ref's hit counts only if its path plus line text is not in `git grep -n <pattern> B -- <paths>` for the merge base B. It reuses 113's commands, with HEAD's set replaced by the base's set. [logs/audit/2026-11-27-113.md L96-97; https://git-scm.com/docs/git-grep]
19. On the 113 data both give k = 0: origin/main changed only two log files after 94a20a5 (finding 3), so (A) shows no `+` line under scripts/ or tests/, and (B) finds all 4 origin/main three-target hits, L760 included, in 94a20a5's grep. [derived from findings 2-3; I could not run git (no shell), so I2 should re-run both on 94a20a5..edfa114]
20. Where (A) and (B) differ:
    - A ref that copies an existing caller line into a new place in the same file: (A) counts it (a `+` line), (B) does not (same path plus text already in the base). (A) is right here, because a second copy is a new caller.
    - A ref that changes an existing caller line: both count it.
    - A ref that deletes a caller: neither counts it.
    - A ref that renames a file holding a caller: (A) with `--no-renames` counts every line of the new path as added, and (B) counts it too (new path, same text). Both are on the safe side (they over-count, so 2-alt is kept).
    - Line numbers shift on both sides, so neither may compare line numbers (113's C1 already dropped them).
    [derived from findings 12, 14, 15]
21. (A) output depends on diff config: `diff.context` (fixed by `-U0`), colour (fixed by `--no-color`), renames (fixed by `--no-renames`) and output indicators (findings 12-14). A config-set external diff driver or textconv could also change the output. UNVERIFIED: I did not fetch the `--no-ext-diff` / `--no-textconv` text, so I1 should check those flags on the git-diff page before relying on them.
22. The `+++ b/<path>` header form is not described on the pages I fetched (the patch-format section was cut off), and `diff.noprefix` style config could change it. UNVERIFIED. A builder can avoid parsing the header by running the diff once per path given by `git diff --name-only B ref -- <paths>`.

### Multiple merge bases and missing inputs
23. With two or more merge bases (finding 8), "added since the base" has one answer per base. Taking the union of added lines over every base over-counts (safe: keep the old code). Taking the intersection counts only lines added against every base, which matches 052's aim (a branch is not credited with work already in HEAD). Neither is stated by git's docs. This is a design choice for R2/R3: union, intersection, or "not computed, keep" for more than one base. [https://git-scm.com/docs/git-merge-base; repo: scripts/check_pipeline.py L1749-1751]
24. Inputs that can be missing, with the safe result already used in 113 (03 Missing inputs, 04 C2):
    - shallow or single-branch clone: "open-branch check not computed", keep (RI-014; `fetch_coverage`, `_is_shallow`);
    - `merge-base --all` exit 1 (no common history): not computed, keep;
    - any other non-zero merge-base or diff exit, or any stderr: "<ref>: not computed (<exit>)", keep;
    - n = 0: "0 open branches; diff not run" (113 rule: never a bare `git grep`, which reads the working tree).
    [repo: work/113/03-handoff.md L103-106, work/113/04-build-plan.md L25, scripts/check_pipeline.py L1657-1674, L1730-1731; https://git-scm.com/docs/git-grep]

### Where the rule lives today
25. No agent file, template or script states how a "does another branch add X" check is done. The only open-branch text is T-RB (item 113), which is about `RULES BRANCH:`, in templates/build-plan.md L6 and templates/build-report.md L15. T-RB's own command, `git diff --stat origin/main...HEAD`, is already a merge-base diff (finding 6). [repo: Grep for `no-merged|git grep` over .claude/, templates/ and *.md; templates/build-plan.md L6]
26. i1-reviewer.md has no shell (item 072). I1 writes the rule into 04 and I2 runs the git commands. So a guardrail as text belongs in i1-reviewer.md step 2 or 3 and/or templates/build-plan.md `## Tests and checks`, and it is run by I2. [repo: .claude/agents/i1-reviewer.md L4, L14-18]
27. RULE_PATHS = `.claude/`, `templates/`, `scripts/check_pipeline.py`, `scripts/check_handoff.py`. Editing i1-reviewer.md or the template is a rule change that the person approves in PR review (as in 113 step 6). [repo: scripts/check_pipeline.py L538-539; work/113/03-handoff.md L72]
28. A fixture needs code to call. Today step 0 is a manual check with "no code test" (04 Missing inputs row 2), so "fixture shows old text counts 0" needs a small helper, for example a function in scripts/check_pipeline.py or a new script, returning the ref's added hits or a not-computed reason. [repo: work/113/04-build-plan.md L95]
29. Fixture pattern in this repo: tests build throwaway repos with `git init` plus commits (`_commit_all` L623-628, `_repo_with_open_branch`), push to a local origin, and are skipped when git is not on PATH (`skipif(shutil.which("git") is None)`). The criss-cross test (052) also builds two merge bases and asserts `len(bases) == 2`. [repo: tests/test_pipeline_check.py L623-632, L855-889]
30. Any new helper should read git through `_git` / `_git_ok`, which never return a failed read as empty (item 081, RI-014). [repo: scripts/check_pipeline.py L1628-1654]

### Parallel items on this branch
31. Item 116 removes `who` from parse_request and edits scripts/check_pipeline.py and tests/test_pipeline_check.py. Once that is done, `parse_request` is no longer a live example, so 117's fixture should be synthetic (its own pattern and file), not depend on parse_request. [repo: work/116/request.md L7]
32. Items 114/115 (frontmatter parser) and 118 (SITE_ROWS, I2 log field) may also edit tests/test_pipeline_check.py or agent files. Of these, only 116's request names check_pipeline.py's parse_request. The others' exact files are not known yet (their 01-04 are not written). UNVERIFIED. [repo: work/114/request.md, work/115/request.md, work/118/request.md]

## Numbers used (show the math)
- 113 under C1: n = 2 refs; origin/main three-target hits = 4 (637, 650, 760, tests 1920); "new caller" labels = 1 (L760), so k = 1 (05 L18-24).
- 113 under a merge-base rule: lines origin/main changed under scripts/ or tests/ since 94a20a5 = 0 (diff --stat lists only 2 log files), so k = 0 (findings 3, 19). k drops by 1, and the decision flips from 2-alt (keep) to step 2 (remove).
- Fixture expectations the request asks for: (i) base has caller text T; HEAD = base + an edit of T to T'; ref = base + an unrelated commit. Merge-base hits added by ref = 0 (C1 would give 1, because T is not in HEAD's set). (ii) As (i), plus the ref adds one new caller line. Added = 1. Both counts come from the request's "Done looks like", not from a run.

## Fit for a ~$3k account
Process tooling only. It changes how I2 counts other branches' code before a build. It touches no trading rule, price, screen, order path or 001 rule, and has no effect on capital, assignment, dividends, taxes, commissions or liquidity. No brokerage connection.

## Open questions
1. Which method: (A) the added-lines diff from each merge base (catches copied callers, finding 20) or (B) the grep set from the merge base (closer to 113's commands)? I lean to (A), because it matches the request's wording ("`git diff <merge-base>..<branch>` added lines only") and finding 20. R2/R3 to decide.
2. More than one merge base: union (over-count, safe), intersection (052-consistent), or "not computed, keep"? Should the fixture include a criss-cross case, like the 052 test?
3. Rule text placement: i1-reviewer.md (step 2 or 3), templates/build-plan.md `## Tests and checks` next to T-RB, or both? Either one is a RULE_PATHS change for the person's review. Proposed wording for R3 to refine: "A check that another branch adds X (a caller, a key, a rule) counts only lines that branch added since its merge base with HEAD: for each `git merge-base --all HEAD <ref>` base B, the `+` lines of `git diff --no-color --no-renames -U0 B <ref> -- <paths>`; never compare the ref's text with HEAD's (item 117)."
4. Helper home: a function in scripts/check_pipeline.py (RULE_PATHS; same file 116 edits) or a new script? It needs a pin test plus mutants: base set swapped for HEAD's set gives fixture (i) 1 instead of 0; dropping the `+` filter gives the wrong count.
5. Flags whose text I did not verify (`--no-ext-diff`, `--no-textconv`, header prefix, findings 21-22): I1 should fetch them or use the per-path form.
6. Should `scripts/check_pipeline.py --added <ref> <regex> -- <paths>` exist as a CLI, so I2's step-0-style checks become one recorded command instead of hand-labelled hits?
