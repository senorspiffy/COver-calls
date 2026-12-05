# 02 Improvements - 117
## What past logs say
- logs/audit/2026-11-27-113.md L64-71 (07 point 1): `git merge-base origin/main HEAD` = 94a20a5. `94a20a5:scripts/check_pipeline.py:760` already holds `(waived, waived_line, who)`, and `git diff --stat 94a20a5 origin/main` lists only two log files. So "a rule that counts only hits added since the merge base gives k = 0". The same audit also says that after 917f522 only origin/claude/project-thread-f64g3k is unmerged, and it has no parse_request hit. So k = 0 today even under C1: the bug no longer has a live case on this branch.
- Same audit, F-2 (L94-99): the proposed guardrail is "count a ref's hit only if it is not in `git grep <merge-base(ref, HEAD)>` output (or appears in `git diff <merge-base>..<ref>` added lines)", plus a line in the I1 text or the build-plan template, plus the fixture "base with old text, ref = base + unrelated commit, HEAD = base + edit -> k = 0".
- logs/recurring-issues.md:
  - RI-011 (L132-138): `HEAD...ref` uses one merge base, and with two bases "git picks one, so the merged PR's changes are reported as the branch's own". 052's guardrail takes changed files from `git diff HEAD <merge-tree result>`. That code is live at scripts/check_pipeline.py L1745-1764 (re-read today). It falls back to `HEAD...ref` only when merge-tree gives no tree.
  - RI-014 (L152-158): results that depend on clone depth.
  - RI-002 (L24-26): a value that cannot be computed must not be filled in. Here that means a failed read is "not computed", never k = 0.
- work/113/02-improvements.md L73 and logs/research/2026-11-25.md: the R2s for 105 and 113 logged `languages: N/A` for in-repo process items whose only outside facts are git behaviour cited from git-scm.com. 113 then passed A1 (PASS verdict, L103-108).
- The template already has one open-branch line, T-RB (templates/build-plan.md L6, re-read today). It already uses a merge-base form (`origin/main...HEAD`). i1-reviewer.md has no shell (L4) and has nothing on how other branches are checked (re-read today).
- `_git_ok` (scripts/check_pipeline.py L1644-1654) returns (stdout, reason) and never turns a failed read into empty output. Any new helper must use it (item 081).

## 3 ways FOR
1. **Use 01's method (A), the added lines of `git diff B <ref>` for each merge base B, and pin the diff's output format with flags. I have now verified the flags 01 left UNVERIFIED.**
   - Reasoning chain: the request's "Done" asks for "rule text names the merge-base diff". Method (A) is that diff. It also catches a ref that copies an existing caller line to a new place, which method (B), the grep set, misses (01 finding 20). Both methods give k = 0 on the 113 data (01 finding 19).
   - Flags fetched today from https://git-scm.com/docs/git-diff:
     - `--no-ext-diff`: "Disallow external diff drivers."
     - `--no-textconv`: "Allow (or disallow) external text conversion filters to be run when comparing binary files ... enabled by default only for git-diff and git-log".
     - `--default-prefix`: "Use the default source and destination prefixes ("a/" and "b/"). This overrides configuration variables such as `diff.noprefix`, `diff.srcPrefix`, `diff.dstPrefix`, and `diff.mnemonicPrefix`".
   - These settle 01 findings 21-22. The full command is `git diff --no-color --no-ext-diff --no-textconv --no-renames --default-prefix -U0 B <ref> -- <paths>`.
   - Parse it by file section: a section starts at `diff --git a/<p> b/<p>` (same page: "The a/ and b/ filenames are the same unless rename/copy is involved", and with `--no-renames` they are the same). A hit is a line after the section's first `@@` line that starts with `+` and whose remainder matches the pattern. That way the `+++ b/<p>` header is never read as an added line, even if a real added line starts with `++`.
   - Caveat: `--default-prefix` is newer than the other flags. I did not find the git version that added it, so it is UNVERIFIED for this repo's git. I1 should check `git --version` on the runner, or use the per-path form from 01 finding 22.
2. **With more than one merge base, take the union and name every base. Offer merge-tree as the confirming read, since 052 already uses it.**
   - Reasoning chain: git-merge-base says there "can be more than one merge base", and without `--all` "it is unspecified which best one is output" (01 finding 8).
     - The union counts a line if it is added against any base. It can only over-count, so it can only keep old code. That is the safe side, and it is the side 113 failed on harmlessly.
     - The intersection can under-count, which would let a removal go ahead. A wrong removal fails loudly at unpack time on the other branch after merge, but it fails on someone else's branch. So the intersection should not be the rule.
   - Cost of the union: in the RI-011 criss-cross case it can count a merged PR's lines as the ref's, which is the 113 false positive again. Mitigation: when the bases number more than 1 and k > 0, I2 records the bases and may confirm with `git merge-tree --write-tree HEAD <ref>` and then the same added-lines diff, `HEAD` against that tree.
   - Why merge-tree fits as the confirming read (fetched today, https://git-scm.com/docs/git-merge-tree):
     - It handles several bases by "recursive ancestor consolidation (i.e. when there is more than one merge base, creating a virtual merge base by merging the merge bases)".
     - Exit 0 is a clean merge and 1 means conflicts. Any other exit means "the output is unspecified".
     - On conflict, "files within this tree may have embedded conflict markers".
     - So exit 1 or worse means "not computed, keep", never a count.
   - This is the same read as `open_branches` L1745-1751, so the repo keeps one answer to RI-011, not two.
   - Fixture: add a criss-cross case built like the 052 test (tests L855-889, `len(bases) == 2`). It asserts that the union counts a line added against either base, and that a third base-less ref (exit 1) gives "not computed".
3. **Make the check one small helper with a synthetic fixture and a one-line rule. Then 116 and later items can run it instead of hand-labelling hits.**
   - Reasoning chain: a fixture needs code to call (01 finding 28). 113's step 0 was done by hand, and the hand labelling is where it went wrong (05 L18-24).
   - Proposed helper in scripts/check_pipeline.py: `added_hits(ref, pattern, paths)`. It returns `(hits, None)` or `(None, reason)`, built on `_git_ok`, and the reasons cover shallow, no common history, merge-base or diff failure, and conflict.
   - Optional CLI: `--added <ref> <regex> -- <paths>` (01 open question 6). It prints one line per ref and `<ref>: not computed (<reason>)`.
   - The fixture must be synthetic (orchestrator note: 116 removes `who` after 117 lands). Use its own file, for example `calls.py`, and its own pattern, for example `^\s*\(\w+, \w+, \w+\) = f\(`. Cases, each on a throwaway repo built with `_commit_all` and skipped without git (tests L623-631):
     - (i) The base has caller text T, HEAD edits T to T', and the ref is the base plus an unrelated commit. Expect 0.
     - (ii) As (i), and the ref also adds one new caller line. Expect 1.
     - (iii) The ref copies T unchanged to a new line. Expect 1. This kills method (B).
     - (iv) The ref deletes T. Expect 0.
   - Mutants:
     - The base replaced by HEAD (C1's bug): (i) gives 1.
     - The `+` filter dropped: (i) or (iv) changes.
     - The section/`@@` rule dropped: a fixture file whose added line starts with `++` is counted twice or the header is read.
   - Rule line, one line under `## Tests and checks` in templates/build-plan.md next to T-RB, with a pin that it occurs exactly once (113's `splitlines().count(line) == 1` pattern). Proposed: "A check that another branch adds X (a caller, a key, a rule) counts only lines that branch added since its merge base with HEAD (`git diff <merge-base>..<ref>` `+` lines, each `merge-base --all` base, union), via `check_pipeline.py --added`; never compare the branch's text with HEAD's (item 117)."
   - I1 writes 04 from this template (i1-reviewer.md step 4), so the line reaches every plan without editing the agent file. That is one RULE_PATHS file fewer for the person to review.

## 3 ways AGAINST
1. **It is new rule-path code and rule text for a near miss that failed safe and has no live case today.**
   - Reasoning chain: the request rates it a near miss on the safe side. The 113 audit says k = 0 now even under C1 (L69-71). The only planned consumer is 116, and 116's own check could be done by hand with the corrected rule.
   - Adding a helper, a CLI flag and a template line means more code in scripts/check_pipeline.py. That file is in RULE_PATHS and is being edited by 116 too (01 findings 27, 31). It also means more for the person to review in the PR, and one more template duty (the RI-010 pattern: each template line tends to turn into an unchecked duty).
   - Mitigation:
     - Keep the CLI optional. I1 can drop it and plan only the helper and its tests.
     - Put the rule text in the PR body's "Rule text for your review (item 117)" section.
     - Pin the template line so it cannot silently drift.
2. **Parsing diff text is fragile in ways the flags do not fully close.**
   - Reasoning chain: the patch format changes with config and options (01 findings 12-14, and FOR 1).
     - git-diff says `+`, `-` and ' ' are the defaults and that `--output-indicator-*` options change them. I did not find a config key that changes the indicators, so "no config can change them" is UNVERIFIED.
     - `GIT_EXTERNAL_DIFF` and `GIT_DIFF_OPTS` are named on the git-diff page as ways to "customize the creation of patch text". `--no-ext-diff` covers the first. The effect of `GIT_DIFF_OPTS` on `-U0` is UNVERIFIED.
   - The check is also line-based, as 113's grep was. A call written over two lines (the targets on one line, `= f(` on the next) is invisible to both methods. Tests should not imply full coverage.
   - Mitigation:
     - Run the diff with an empty environment override for `GIT_EXTERNAL_DIFF` and `GIT_DIFF_OPTS` (or assert they are unset and return "not computed" otherwise).
     - State the one-line limit in the helper's docstring.
     - Test the `++` content case (FOR 3 mutants).
3. **The stale-view problem moves rather than goes away: the merge-base answer is only as fresh as the refs and the clone.**
   - Reasoning chain: the request's class is RI-002, "a stale view read as a fact". A merge base computed from an un-fetched `origin/<ref>` describes the old tip. A shallow clone may have no merge base or a grafted one (RI-014). A single-branch clone lists no other refs, so n = 0 looks like "no callers" (094's SINGLE_TEXT).
   - So the helper must not run on its own. It has to inherit `open_branches`' guards: `fetch_coverage()`, `_is_shallow()`, `merge-base --all` exit 1 meaning no common history (L1708-1744). Otherwise a fresh-looking 0 is the RI-002 failure in a new place.
   - Second cost: with n = 0 the rule must still print "0 open branches; diff not run" (113 rule, 01 finding 24). It must never run a bare `git grep`, which reads the working tree.
   - Mitigation: build the helper as a step inside, or right after, `open_branches()` and reuse its ref list and guards. Then test one shallow and one unrelated-history ref that each give "not computed", never 0.

## Findings by language
Random languages this cycle: none (N/A)
Languages: N/A (no new external claims). 117 is a BUG item that changes how a repo-internal process check counts lines: one helper, its tests and one template line. It adds or changes no fee, market rule or market statistic. Its only outside facts are git command behaviour (git-diff, git-merge-base, git-merge-tree, git-grep). Those are cited word for word from the primary docs on git-scm.com in 01 findings 6-16 and in FOR 1-2 above (fetched 2026-11-27), as in items 105 and 113.

| Language | For / against / holes found | Source (original URL) | Original quote | English translation |
|---|---|---|---|---|
| All 7 | N/A (no new external claims) | - | - | - |

## Holes to watch out for (summary)
- **Synthetic fixture only.** Use its own file and pattern, never parse_request or `who`. 116 lands after 117 and removes `who`. Put the new tests in their own block, so that 114/115/116/118's edits to tests/test_pipeline_check.py merge cleanly. 117 builds on top of 114 and 115.
- **Old text counts 0 and added text counts 1.** Also include the copy case (iii, counts 1) and the delete case (iv, counts 0). The C1 mutant (HEAD set instead of the base) must turn (i) into 1.
- **Header vs added line.** Count `+` lines only after a section's `@@`. Never count `+++`. Test an added line whose content starts with `++`.
- **Flags.** Use `--no-color --no-ext-diff --no-textconv --no-renames -U0`, plus `--default-prefix` if the runner's git has it (version UNVERIFIED). Otherwise use the per-path form. Also neutralise `GIT_EXTERNAL_DIFF` and `GIT_DIFF_OPTS`.
- **More than one merge base.** Take the union, list every base, and name `merge-tree --write-tree` as the confirming read. Merge-tree exit 1 (conflict) or any other non-zero exit means not computed, keep. Never read a count from a tree that may hold conflict markers.
- **No silent zeros.** Shallow clone, single-branch clone, no common history (exit 1), any git failure: "<ref>: not computed (<reason>)", keep. With n = 0, print "0 open branches; diff not run", never a bare `git grep`.
- **Fetch first.** The answer describes the refs as last fetched. The rule line or CLI output should say "after `git fetch origin`", as the existing rule files do (fetch_coverage docstring L1672-1673).
- **Line-based limit.** Multi-line call sites are not seen. Say so in the docstring and do not claim more.
- **Rule text once.** One template line, pinned to occur exactly once. Do not also add it to i1-reviewer.md unless R3 wants it there. List it word for word in the PR body for the person.
- **Line numbers.** Never compare line numbers between refs. They shift on both sides (01 finding 20).

Log fields: 3 for / 3 against | languages: N/A
