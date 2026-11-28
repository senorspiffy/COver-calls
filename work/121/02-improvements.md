# 02 Improvements - 121
## What past logs say
- logs/audit/2026-11-28-117.md:
  - F-2 (L104-108): T-117's clause "k = 0 only when every base gives 0" is false for `test_added_criss_cross_merge_tree_decides[cc]`, where the per-base counts are {0, 1}, merge-tree is clean, and k = 0. A1 says "The code and tests are right; the text claims a stronger safety property than the code has", and proposes the guardrail "R3's text-vs-rule self-check (S15) runs each clause against every fixture outcome".
  - F-3 (L109-112): `-- '*.txt'` gives `ADDED: not computed (path *.txt matches no file in HEAD) (item 117)`, exit 1 (live check, L74-75). A1 rates this "safe side". A1 offered `git ls-files --with-tree=HEAD` as a candidate, marked "to be verified". 01 finding 23 rejects it because it reads the index, not HEAD.
- logs/recurring-issues.md:
  - RI-002 (GUARDED, L25) lists 117 `--added` as a guarded occurrence, with "117 guard flags untested (120)" as a near miss, not counted. 121 is not counted either: both F-2 and F-3 err on the safe side or are text only.
  - RI-011 (L133-139) is the multiple-merge-base root cause that T-117's merge-tree clause answers.
  - RI-009 (L110-117) covers work on unmerged or shared branches. 120 and 121 both edit `added_report`'s neighbourhood and tests/test_pipeline_check.py on this branch.
  - RI-001 (measure, don't assert): a rule clause is an assertion, so 01's per-fixture table is the measurement.
- work/117/02-improvements.md L76 and logs/research/2026-11-25.md, 2026-11-27.md: the R2s for 105, 113 and 117 logged `languages: N/A` for in-repo process items whose only outside facts are git behaviour cited from git's primary docs. 117 then passed A1 (PASS).
- Code re-read today, scripts/check_pipeline.py:
  - L1836 `ADDED_USAGE` says `-- <path>...` and names no limit.
  - L1933-1936 already refuses `GIT_EXTERNAL_DIFF` / `GIT_DIFF_OPTS` with `not computed (<var> set)`.
  - L1948-1955 is the ls-tree guard, one call per path.
- work/120/01-research.md: 120 edits `_ADDED_FLAGS` fixtures and may change `_at117` (env isolation, its OQ5). 121 edits T-117, `T117_TEMPLATE_LINE`, `ADDED_USAGE`/`USAGE117` and the guard at L1948-1955. The sets of lines are disjoint, but the test module and the function are shared.

## 3 ways FOR
1. **(a) Adopt 01 finding 7's wording as the new T-117, check it clause by clause, and close OQ3 with one short clause about the `confirm not computed` line.**
   - Reasoning chain: the request's "Done" is "rule text matches the code's tested behaviour".
   - 01's "Numbers used" table checks the proposed text against all 9 fixture outcomes:
     - F-i 0
     - F-ii 1
     - cc 0
     - cc2 1
     - confirm-not-computed x5, each 1
   - The table shows why each clause is needed. "otherwise the largest base count" must stay, because cc2 gives 1 and the largest base count is 2. The proposed text holds on 9 of 9 outcomes. The old text fails on 1 of 9 (cc).
   - That leaves one gap. T-117 also says "a `not computed` line means keep the old code". A ref line `<ref>: k = <k_max> (...; confirm not computed (<reason>))` exits 0 (01 finding 10).
     - Suggested addition: "a ref line whose confirm was not computed still counts with k = the largest base count".
     - With that, every printed `not computed` form has a defined reading, and k_max is the over-counting (keep) side (117/02 AGAINST 2's union argument).
   - D-117: add "per base" ("a 0 for a base means no added line in that base's diff matches"). That is one word-level change, true of `added_hits` as written (01 finding 8). It is optional, but it removes the misreading that F-2 found. `D117` would then need its pin updated too.
   - Old copies in work/115/04, work/116/04 and work/118/04 stay as history (01 finding 9). Only templates/build-plan.md and the constant are pinned.
2. **(b) Choose option A (document, don't widen), and give a glob or magic path its own reason before the ls-tree call, so the message says why it stopped.**
   - Reasoning chain: the current stop is safe (01 finding 21), but its reason "matches no file in HEAD" is misleading for `*.txt`, which matches files under `git diff`'s reading.
   - gitglossary defines `*` and `?` as wildcards matched by fnmatch(3), and magic as a leading `:` (01 findings 12-13). Option A can therefore check each path for `*`, `?`, `[` or a leading `:` in pure Python and print `ADDED: not computed (path <p> is a glob or pathspec magic; give literal paths or directories) (item 117)`, exit 1.
     - This adds no git call, so `test_git_call_census` stays at 56 (01 finding 26). Option B adds 1-2 calls.
     - It also avoids depending on ls-tree's internal mask behaviour (01 findings 14-16), which is master-branch source, not a documented contract.
   - The `[` choice is my reasoning from fnmatch(3) bracket syntax. The glossary text quoted in 01 names only `*` and `?`, so the claim that `[` is a pathspec wildcard is UNVERIFIED. Including it only makes the check stop more often, which is the safe side.
   - A literal filename that contains one of these characters is also refused. No path in this repo has one (UNVERIFIED, not grepped here; I2 should check `git ls-files | grep '[][*?]'` → 0). The refusal fails closed.
   - Text: `ADDED_USAGE` and U-117 say `-- <literal path or directory>...` (no globs or pathspec magic). `USAGE117` changes with them. Fixtures:
     - `-- '*.txt'` gives the new reason, exit 1.
     - `-- ':(glob)*.txt'` gives the new reason, exit 1.
     - A literal directory `-- sub/` still counts. This pins 01 finding 21's "directory prefix read the same by both".
   - A mutant that drops the pre-check must fail the two glob fixtures. Under the mutant, the old ls-tree message comes back, so the fixtures must assert the full new reason text, not just "not computed".
3. **Add the guardrail where it would have caught F-2, and sequence 121 after 120 on the same branch.**
   - Reasoning chain: work/117/03 S15 checked "k_max = 0 iff every base is 0", a true statement about a different variable, against the sentence as a whole (01 finding 6).
   - A Self-check line in templates/research-handoff.md fits:
     - Proposed line: "Rule text vs fixtures: for each clause of a rule text, list every fixture outcome it speaks about and mark holds / fails / silent (item 121)."
     - It uses the shape of 01's "Numbers used" table. It would have shown "cc: FAILS".
     - It targets the step that wrote the error (R3), and RI-005's guardrail already lives in that Self-check. That file is in RULE_PATHS, so it goes to the person in the PR body (01 OQ6).
   - Sequencing (RI-009):
     - 120 changes `_ADDED_FLAGS` fixtures and possibly `_at117`.
     - 121 changes L1836, L1948-1955, the T-117 template line and the three pinned constants.
     - Building 121 after 120 on daily-fixes/2026-11-28, with 121's new tests in their own block after 120's, keeps the diffs line-disjoint. Each item's mutant table can then be re-run on the combined head.

## 3 ways AGAINST
1. **Option B (match paths the way `git diff` does) costs more than it gives, and its semantics have edge cases the request did not ask for.**
   - Reasoning chain:
     - B needs an empty-tree OID. The git-hash-object page (fetched today) documents `-t <type>`, `-w` and `--stdin`, but says nothing about the empty tree. Its `--literally` text ("hash any garbage into a loose object which might not otherwise pass standard object parsing or git-fsck checks") only implies that normal `-t tree` input is checked. So whether `/dev/null` gives a valid empty tree on SHA-1 and SHA-256 repos stays UNVERIFIED (01 finding 25).
     - gitglossary (fetched today): "When there is no non-exclude pathspec, the exclusion is applied to the result set as if invoked without any pathspec". So under B, `-- ':!x'` matches every file in HEAD, the guard always passes, and the count runs over the whole tree. "Matches no file" stops meaning anything for excludes (01 OQ5).
     - `*.txt` would also match `sub/a.txt` (01 finding 22). That is an over-count, so safe, but it may surprise a user.
     - B adds 1-2 git calls and changes the census (01 finding 26).
   - Demand: 117's rule and I2's uses pass literal file paths (01 finding 9 copies; logs/audit L64-72 probe), and no logged use needs a glob.
   - Net: A meets "documented ... pinned by a test" from the request's "Done" at lower cost. B stays open as a later item if a glob use appears.
2. **Rewording a person-reviewed rule weakens what it promises and splits the record.**
   - Reasoning chain: the old clause stated a simple safety property ("0 only if every base is 0"). The new text describes a procedure that depends on understanding `git merge-tree`.
     - A reader can no longer tell from the rule alone that k = 0 is possible while one base shows a hit (cc). That is correct behaviour, because merge-tree's virtual base ("recursive ancestor consolidation", 117/02 FOR 2) decides, but it is less obvious.
     - The person has to approve changed rule text in the PR body again, a second review of a rule merged one PR ago.
   - Three historical copies of the old sentence stay in work/115, 116 and 118 (01 finding 9). A grep for T-117 will then find two versions.
   - Mitigation:
     - In the PR body, quote the old text, the new text and the 9-row table side by side.
     - Add one clause such as "k can be 0 when one base shows a hit, if the clean merge-tree diff has none", so the cc case is stated and not just implied.
     - Leave the history files alone, but say in 05 that they predate 121.
3. **"Literal paths or directories" is only true while git's global pathspec switches are unset. Those switches are a hole neither option closes today.**
   - git.adoc (fetched today, raw.githubusercontent.com/git/git/master/Documentation/git.adoc):
     - `--literal-pathspecs`: "Treat pathspecs literally (i.e. no globbing, no pathspec magic)."
     - `GIT_GLOB_PATHSPECS`: "treat all pathspecs as glob patterns".
     - `GIT_NOGLOB_PATHSPECS`: "treat all pathspecs as literal (aka "literal" magic)".
     - `GIT_ICASE_PATHSPECS`: "treat all pathspecs as case-insensitive".
     - `GIT_LITERAL_PATHSPECS`: "treat all pathspecs literally".
   - Reasoning chain:
     - These change how both `git ls-tree` and `git diff` read the same argument. Under `GIT_ICASE_PATHSPECS`, `git diff -- calls.txt` may also count `CALLS.TXT`.
     - How ls-tree's magic mask (01 findings 14-16) reacts to a globally set GLOB or ICASE is UNVERIFIED: it might die, which is safe, or it might differ from diff.
     - The `--added` code already refuses two diff env variables (L1933-1936) for the same reason.
   - Cost: extending that refusal to these 4 variables adds scope (one parametrized fixture, 4 ids, no git call), and 120 may also touch env isolation in `_at117` (120/01 OQ5).
   - The risk is not live: no repo script sets them (UNVERIFIED, not grepped). The usage text should still not claim more than it checks.
   - Suggested handling: R3 decides whether to include the 4-variable refusal in 121 or open it as a follow-up EFFICIENCY item. Either way, the usage or docstring says "with git's pathspec environment variables unset".

## Findings by language
Random languages this cycle: none (N/A)
Languages: N/A (no new external claims). 121 is an EFFICIENCY item that rewords one pinned rule line and the `--added` usage text, and maybe adds a pure-Python path pre-check, all inside this repo's process tooling. It adds or changes no fee, market rule or market statistic. Its only outside facts are git's documented pathspec and hash-object behaviour. Those are cited word for word from git's primary docs:
- in 01, git-scm.com and git/git sources;
- in AGAINST 1 and 3 above, git-scm.com/docs/gitglossary, git-scm.com/docs/git-hash-object and raw.githubusercontent.com/git/git/master/Documentation/git.adoc, fetched 2026-11-28.

This follows the 105, 113 and 117 precedent.

| Language | For / against / holes found | Source (original URL) | Original quote | English translation |
|---|---|---|---|---|
| All 7 | N/A (no new external claims) | - | - | - |

## Holes to watch out for (summary)
- **Rule clauses vs fixtures.** The new T-117 must hold on all 9 outcomes (F-i 0, F-ii 1, cc 0, cc2 1, confirm failures x5 at 1). Keep "otherwise the largest base count" (cc2). Update `T117_TEMPLATE_LINE` in the same commit, and `D117` if "per base" is added. Leave the work/115, 116 and 118 history copies alone.
- **`confirm not computed` line.** It exits 0 and has a k. Say in T-117 how it reads (k = largest base count, keep side), or the "a `not computed` line means keep" clause is ambiguous (01 finding 10).
- **Glob message.** Under option A, a glob or magic path should get its own reason, not "matches no file in HEAD". Assert the full reason text, so that a mutant dropping the pre-check fails. Include a `:(glob)` case and a literal directory case that still counts.
- **Census.** Option A adds no git call (56 stays). Any design that adds hash-object or diff-tree calls must update `test_git_call_census` with the measured number.
- **Exclude pathspecs.** If option B is ever built, an exclude-only pathspec matches the whole tree (gitglossary). The "matches no file" guard is meaningless for it, so refuse excludes.
- **Pathspec env.** `GIT_LITERAL_PATHSPECS`, `GIT_GLOB_PATHSPECS`, `GIT_NOGLOB_PATHSPECS` and `GIT_ICASE_PATHSPECS` change both commands' reading. Either refuse them as L1933 does for the diff variables, or state the limit. Their effect on ls-tree's mask is UNVERIFIED.
- **cwd.** The path reading is cwd-relative for ls-tree. For `git diff <commit> <commit>` it is UNVERIFIED (01 finding 27). Keep "run from the repo root" in the usage text.
- **120 overlap.** Build after 120 on the same branch, with 121's tests in their own block. Re-run both items' mutants on the combined head. Don't edit `_ADDED_FLAGS` or `_at117` in 121.
- **Guardrail placement.** The per-clause Self-check line goes in templates/research-handoff.md (RULE_PATHS). It needs the person's OK in the PR body. Do not also add it to the r3 agent text unless R3 decides to.

Log fields: 3 for / 3 against | languages: N/A
