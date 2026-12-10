# 02 Improvements - 143
## What past logs say
- The request comes from two A1 follow-ups. logs/audit/2026-12-01-138.md:145-147 and :163-165 (138 Deviation 1) propose "lines present identically at the S0 commit, none naming this item, are expected; anything else stops". logs/audit/2026-12-01-133.md:146 gives the template clause "each round's run section repeats the full mutant table and any `equivalent:` lines; --check reads only the latest run section (item 133)". logs/efficiency/2026-11-30.md:6 records 143 being opened. The person OK'd it on 2026-12-08 (logs/audit/2026-12-08.md:21; work/143/request.md:20).
- The item-071 exception is used far beyond its letter. Many A1 reports call a non-`I3 FAIL` / `A1 FAIL` state "item 071", for example logs/audit/2026-11-29-123.md:29, 2026-11-30-126.md:19, 2026-11-30-127.md:26, 2026-11-30-129.md:22 and 2026-11-22-090.md:43-48. The last one was an `INCOMPLETE: 087 (06 Verdict says PASS, last I3 log line says FAIL (item 071))` line, which is not an `I3 FAIL:` line. 141/05 and 148/05 apply it to `LOOP LIMIT: 122` (01 B6). Practice is already wider than the text, and nobody has written down where it stops.
- RI-018 (GUARDED, logs/recurring-issues.md:195-200): the same test (`test_repo_pipeline_has_no_skipped_items`) failing for a known reason already blinded the probes once. 146 fixed that with BASELINE_EXCLUDE. The A1 146 follow-up "BASELINE_EXCLUDE review when 122 closes" is still parked (logs/efficiency/2026-12-09.md:9). The root cause of the repeated deviations is that 122 stays parked.
- RI-010 root cause (logs/recurring-issues.md:131): "some step duties ... exist only in the agent text; the template has no field for them and no script checks them, so files written outside run-item skip them first." Both parts of 143 are agent or template text only.
- RI-006 / item 122 and item 124: every `Mutant rows:` / `Mutant base:` marker pairs with its own fenced `ROWS` / `BASE` line (01 D5). A table repeated by copying would break that pairing.
- logs/audit/2026-12-06-146.md:161, :191: 05 round 2 kept four superseded `equivalent:` lines. A1 had to work out by hand that 06's round 2 replaced them. This is the confusion Part B is meant to remove.
- No earlier item tried to widen the exception. No R2 for this topic exists in logs/research/.

## 3 ways FOR
1. **Compare per entry against a named, recorded base, not per line against "the parent commit".** Write the rule as: "each entry (item ID or sha, with its reason text) on a non-`none` check_pipeline line that appears with the same text in I2's S0 output is expected. An entry that is new, changed, or names this item stops the build." Also require 05 to paste the S0 check_pipeline output whole and name its commit, so I3 and A1 can check "identical" instead of taking it on trust. Reasoning chain:
   - A line-level match misreads `I3 FAIL: 122, 148` (01 C1).
   - "Parent commit" is a different commit from S0 when another item's commit lands mid-build (138: df2bab4 vs 4a5ff0e, 01 C4), and it has two meanings on a merge commit (01 C3, git docs).
   - A duty with no pasted evidence gets skipped (RI-010 root cause, logs/recurring-issues.md:131).
   - The wording of 138's own I3 and A1 already names the S0 commit (work/138/06-verification.md:188; logs/audit/2026-12-01-138.md:164).
2. **Put the widened text in i2-builder.md L20 and add a run-item.md I2 pointer, keeping the pinned substring.** Rewrite i2-builder.md L20 so that it keeps "not a defect of this build (item 071)", which test_agent_texts_name_item_071 pins (tests/test_pipeline_check.py:2452-2459, 01 A3). Add a short run-item.md sentence that points at it (01 A2: run-item.md has no 071 text today). Extend the pin test to the new key phrases, for example "S0" and "naming this item", in both files. Why it fits:
   - It writes down what 141/05, 148/05 and many A1 reports already do (see past logs).
   - Each of the 9 builds on 2026-11-30 had to log a deviation for the same known lines (01 B5).
   - Spelling out the edge cases ends the per-agent reinterpretation.
   - It also closes the gap 138 I2 flagged: "If I3 reads the stop rule strictly, this is the point to send back" (work/138/05-build-report.md:200).
3. **For Part B, say "re-run", reuse the conjuncts.py wording, and place the line where the pins allow.** The template sentence should say that each round's run section re-runs and pastes the full mutant table and its `equivalent:` lines, with that round's own fenced BASE/ROWS lines, and that a copied table does not count. That keeps items 122/124's pairing (01 D5). Reuse the rule-h sentence from scripts/conjuncts.py:53-57 so the template and the checker say the same thing. Placement:
   - Option 1: append the clause to the item-122 line (build-report.md L12, verification.md L10). Neither E1 nor E2 pins that line (01 E1, E2).
   - Option 2: put a new line just after the round-heading line (L10 / L9).
   - Either way, the new line must not go between `Mutant base:` and `Mutant rows:`, and it must add no `<!--` (RI-017, 01 E3).
   Why it fits: `conjuncts.py --check` already enforces this mechanically (01 D1, D3). The template only warns the writer before the check fails. It also removes the "superseded `equivalent:` lines" confusion A1 had to sort out on 146 (logs/audit/2026-12-06-146.md:191).

## 3 ways AGAINST
1. **The widened exception can hide a real regression, because the failing test stops at its first failed assert.**
   - test_repo_pipeline_has_no_skipped_items checks `UNTRACKED CHANGE: none` first, then `code == 0`, and only after those `I3 FAIL: none`, `INCOMPLETE: none` and `LOOP LIMIT: none` (tests/test_pipeline_check.py:242-260).
   - While a known line such as `LOOP LIMIT: 122` makes exit 1, the test fails at L248, and no later assertion is ever evaluated.
   - So "the only failing test is the known one" says nothing about a new `INCOMPLETE:` entry this build may have caused.
   - The exception must therefore be judged by an entry-by-entry comparison of the full check_pipeline output (FOR 1), never by the pytest failure message.
   - It must also compare reason text, not just the ID. Example: a build that changes how 122 is classified, so `LOOP LIMIT: 122 (...)` gets a different reason, would pass an ID-only comparison.
   - A build's own pending entries (`INCOMPLETE: <this ID> (no log line for I2 ...)`, 01 C2) need an explicit carve-out. Without it every build deviates again. Done loosely, the carve-out could excuse a real defect in this item's own files.
2. **The full re-run each round costs time and file size, and invites copying.**
   - Measured cost: 172 rows in 304.693 s, about 1.77 s per row (work/133/03-handoff.md:52; 01 Numbers). That is paid by I2 and again by I3 on every round. 125 needed 3 rounds.
   - 05/06 files already run to thousands of lines (133/05 cited at L3594, 148/05 at L3597-3619). A full table per round adds to every round.
   - The cheap shortcut is to paste the earlier table under the new heading. Without its own runner fence, that breaks the item-122/124 pairing and gives INCOMPLETE (01 D5). The template wording has to forbid copying outright, not only say "repeat".
   - This is a cost the rule accepts on purpose (133 already decided it, 01 D1). It is not a reason to drop Part B. But "repeat" with no "re-run" would make things worse.
3. **The approval scope and the root cause both argue for a narrow, faithful change.**
   - The person OK'd "any check_pipeline line identical at the parent commit" (request.md:15, :20).
   - The safer wording from FOR 1 (per entry, S0 commit, own-pending-entry carve-out, reason text included) is a different rule from the approved one. If I1 adopts it, 04/05 must say so as a deviation, and the decision card should be worded to cover it. Otherwise A1 may find rule text the person did not approve.
   - The lines that forced the deviations come mostly from 122 staying parked (`LOOP LIMIT: 122`, `I3 FAIL: 122`; 01 B5-B7). `UNTRACKED CHANGE: ab4effa` has already cleared (01 B7).
   - A permanent widening fixes a symptom of one parked item. Once 122 closes, the exception's main use is gone, and it remains as a standing way to excuse failures.
   - The rule text should say this out loud (for example "review when 122 closes", like BASELINE_EXCLUDE, logs/efficiency/2026-12-09.md:9). This is reasoning, not a measured fact. Whether `LOOP LIMIT: 122` is on today's HEAD is UNVERIFIED (01 B7).

## Findings by language
Languages: N/A (no new external claims)
Why: 143 is an EFFICIENCY item that changes only agent text, run-item text, two templates and their test pins inside this repo. It adds or changes no fee, market rule or statistic. The one outside reference (git's `<rev>^` = first parent) was already sourced by R1 (01 C3), and no proposal here relies on a new outside fact.
Random languages this cycle: none (N/A)
| Language | For / against / holes found | Source (original URL) | Original quote | English translation |
|---|---|---|---|---|
| English | N/A | - | - | - |
| Mandarin Chinese | N/A | - | - | - |
| Spanish | N/A | - | - | - |
| Japanese | N/A | - | - | - |
| - | N/A | - | - | - |
| - | N/A | - | - | - |
| - | N/A | - | - | - |

## Holes to watch out for (summary)
- Pick one base and name it in the rule. The S0 commit is recommended, with its sha recorded in 05. "Parent commit" is a different commit when another item commits mid-build, and it is ambiguous for a merge (01 C3, C4).
- Compare per entry, including the reason text, not per line (01 C1; AGAINST 1).
- Give this item's own in-progress entries an explicit carve-out. Any entry that names this item in a finished step, or any new sha, still stops the build (01 C2, C5; RI-007).
- Judge the exception on the full check_pipeline output, never on the pytest failure. The live-repo test stops at its first failed assert (tests/test_pipeline_check.py:242-260).
- Keep the pinned substring "not a defect of this build (item 071)" or update test_agent_texts_name_item_071 in the same build (01 A3).
- Part B must say "re-run", with each round's own fenced BASE/ROWS lines, and copying must be forbidden (01 D5).
- Do not insert the new template line between `Mutant base:` and `Mutant rows:`. Do not edit the item-091 round-heading line unless its exact-text pin changes with it. Add no `<!--` (01 E1-E3; RI-017).
- If the final wording differs from "any line identical at the parent commit", record it as a deviation and make sure the person's OK covers it (AGAINST 3).
- I2 should measure at S0 whether `LOOP LIMIT: 122` is still present (UNVERIFIED, 01 B7). Consider tying a review of the exception to 122 closing.

Log fields: 3 for / 3 against | languages: N/A
