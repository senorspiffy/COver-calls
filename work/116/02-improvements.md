# 02 Improvements - 116
## What past logs say
- logs/audit/2026-11-27-113.md L64-71 (07 point 1) and F-1 L91-93: merge base 94a20a5 already holds origin/main's L760 `(waived, waived_line, who)` text, and `git diff --stat 94a20a5 origin/main` lists only two log files. So k = 0 under a merge-base rule. After 917f522 the only `--no-merged` ref (origin/claude/project-thread-f64g3k) has no parse_request hit (grep exit 1), so k = 0 under C1 too. The 2-alt reason "origin/main unpacks 3" names a ref that is now merged. This is part (a).
- Same audit, mutant table L57 and F-3 L100-101: M-4b ("These figures are as of 4404a28 and go stale as work/ grows; for" -> "For") gave 548 passed. A1 called it "a test-strength gap, not a missing duty" and said it "can be folded into F-1". This is part (b).
- Same audit, F-2 L94-99: the C1 rule compared two tips. It became item 117. The orchestrator's decision for this item: build order is 114, 115, 117, 116, 118, so 116's step 0 uses 117's merge-base rule.
- work/113/02-improvements.md (113's R2), FOR 2 and AGAINST 2: removal was proposed then, with the guardrail "grep the `--no-merged` remote branches for 3-target unpacks before removing". That guardrail is what produced the false k = 1, because 113's C1 compared tips. 113's R2 also said "A missed site fails loudly at unpack time". That rests on the Python reference's "same number of items" sentence. That page names no exception, so 01 finding 15 marks the ValueError wording UNVERIFIED. This item relies on mutants, not on that claim.
- work/105/02-improvements.md L55 (105's R2 hole): a dead field invites a later edit to "read it again as if it were the rule". That is still the reason to remove `who`, not just document it.
- logs/recurring-issues.md:
  - RI-010 (GUARDED): every new text gets a pin. D-110's dating clause is the one 113 text left unpinned.
  - RI-001 (ESCALATED): k is measured, not asserted.
  - RI-014: the shallow/refspec check comes first.
  - RI-002 (via 117): an uncomputable list is never read as 0.
- logs/research/2026-11-26.md L4: 113's R2 logged `languages: N/A` for the same kind of change. 111 and 112 used French, Turkish, Hindi and Russian. Not relevant here, because this item is N/A (see below).
- I re-read the code today (branch head working tree). R1's line numbers hold:
  - check_pipeline.py: parse_request L634-646, `who` regex L642, unpacks L668, L680 and L789, D-110 L232-234, "measured at 4404a28" L226.
  - tests: L1974/L1976, `test_check_pipeline_docstring_records_110_no_go` L5991, `test_parse_request_docstring_defers_who_removal` L6037.

## 3 ways FOR
1. **Do 113's step 2 as already written, gated by a step 0 that uses 117's rule. Don't redesign it.**
   - Reasoning chain: 113's 03 step 2 and 04 already give the full removal:
     - the 2-tuple inner value and the regex drop;
     - the 3 script unpacks plus the test unpack and assert;
     - the new `test_parse_request_inner_is_steps_and_line`;
     - mutants M-b1/M-b2, with C3's fallback (a direct `_build_waived` call if M-b2 survives).
     I3 checked all of it and A1 re-checked it (01 finding 14; audit F-1). The only thing that went wrong in 113 was the k count. Since 117 is built first, step 0 should call or quote 117's rule (added lines since each merge base) and must not restate C1.
   - Step 0 order:
     - shallow/refspec check (RI-014), then `git fetch origin`;
     - `git merge-base --is-ancestor origin/main HEAD` (exit 0 expected, 01 finding 6, still UNVERIFIED);
     - `git branch -r --no-merged HEAD`;
     - for each listed ref, apply the 117 rule to the `parse_request` 3-target pattern under scripts/ and tests/.
   - Decision: remove `who` only if k = 0 and every ref was computed. Otherwise keep it with a current reason that names the ref and the line. The request allows "kept with a current reason".
2. **Pin D-110's whole dating clause, not a fragment, so M-4b fails a test by name.**
   - Reasoning chain: "as of 4404a28" occurs once in the docstring. L226 says "measured at 4404a28", so a pin on "4404a28" alone would survive M-4b (01 finding 18). A pin on "as of 4404a28" alone would let a mutant that drops "and go stale as work/ grows" survive (01 open question 3).
   - So pin the full phrase "These figures are as of 4404a28 and go stale as work/ grows" on the whitespace-normalised docstring, the same normalisation as the existing 110 test (01 finding 19).
   - Lean: a separate one-assert test, e.g. `test_d110_dating_clause_pinned`. The request's "fails a named pin" is then met by a name that says what broke. An extra assert inside `test_check_pipeline_docstring_records_110_no_go` would also kill M-4b, but the failure name would match M-4's. R3 picks.
   - Mutants for I2: M-4b (A1's exact replacement) and M-4c (drop only " and go stale as work/ grows"). Each must fail the new pin.
3. **Retire every trace of the deferral in the same change, and cite 116.**
   - Reasoning chain: the parse_request docstring L635-638 (the 2-alt text) and its pin `test_parse_request_docstring_defers_who_removal` (L6037) exist only to justify keeping `who`. If one goes without the other, the suite fails or a false reason survives (01 finding 13). The `_build_waived` docstring L665-666 ("The anchor implies who == "person"") reads `who` as if it were still a value, which is exactly 105's R2 hole.
   - Steps:
     - Delete the 2-alt docstring lines and their test together.
     - Reword L665-666 to 113's text: "The anchor requires `(person, `."
     - Give the new parse_request docstring the shape "(scope, date, (waived steps, first Waived: line)) ...; `who` removed: no gate read it since 105 (item 116)". It cites 116, not 113, because 116 builds it (01 open question 4).
     - Add a pin on the new docstring's "(item 116)" text, so RI-010 does not reopen on the replacement text.
   - The PR body gets "Rule text for your review (item 116)" with the new parse_request and `_build_waived` docstrings, the new D-110 pin (no text change there), and step 0's n and k (01 open question 5).

## 3 ways AGAINST
1. **116 now depends on 117's rule being built as planned. If 117 changes or slips, step 0 has no agreed method.**
   - Reasoning chain: 117 is a BUG item whose method is still open: (A) the added-lines diff or (B) the grep set, and union, intersection or "not computed" for more than one merge base (117/01 open questions 1-2). If 116's 03/04 copy a method word for word and 117's R3/I1 pick the other one, the two items disagree in the same PR. If 117 is sent back, 116 is blocked or falls back to C1, which is the known-wrong rule.
   - Mitigation:
     - 116's 03 should refer to "117's rule as merged on this branch" (the helper or the rule line, whichever 117 ships) and not restate it.
     - If 117 has not landed when 116 is built, I2 stops and reports. I2 must not apply C1.
     - Any ref that is "not computed" means keep `who` with a reason naming that ref (RI-002: never read as k = 0).
2. **The branch itself moves before 116 is built, so 01's counts and line numbers go stale. Step 0 does not see callers added on this branch.**
   - Reasoning chain: 114, 115 and 117 all land on daily-fixes/2026-11-27 first. 117 edits scripts/check_pipeline.py and tests/test_pipeline_check.py (117/01 findings 28-31), so every line number in 01 (L634-646, L668, L680, L789, L1974, L5991, L6037) will likely shift again, as they shifted by +8 after 113.
   - A new 3-target unpack added on HEAD by 114/115/117 is not a "new caller" on another ref, so step 0 does not count it. Only the suite and a fresh grep catch it. 117/01 finding 31 says 117's fixture should be synthetic, but that is a plan, not a measurement.
   - Mitigation:
     - I2 re-greps `parse_request` over scripts/ and tests/ on HEAD right before editing, and lists every 3-target site by its current line.
     - The plan names sites by function (`_build_waived`, `_person_waived_before_i2`, `classify`, `test_inbox_quoted_scope_and_waiver_are_not_read`), not by line number.
     - The full suite must be green after the edit.
3. **Every edit here is review cost on a RULE_PATHS file, and the new pin freezes a hash that is meant to go stale.**
   - Reasoning chain: scripts/check_pipeline.py is in RULE_PATHS (01 Fit). The person reviews docstring wording for a cleanup whose behaviour does not change: `who` had no reader.
   - The (b) pin hard-codes "4404a28" into a test. D-110 says the figures "go stale", so a later re-measure that updates the hash also has to edit the test. That churn is by design (the pin forces whoever changes the figures to change the date with them), but it is a cost, and it should be said in the test's docstring so the next editor doesn't read it as a bug.
   - Mutant cost: 113 found M-b2 might survive and kept a fallback (04 C3). That may add one more test. Mutants run in a scratch worktree with the bytecode guard (RI-009, RI-015), and each run is a full test-file run (about 548 tests, audit L57).

## Findings by language
Random languages this cycle: none (N/A)
Languages: N/A (no new external claims). 116 is an EFFICIENCY item that removes one dead return value, rewords docstrings and adds a test pin inside this repo. It adds or changes no fee, market rule or statistic. The only outside facts (git merge-base/branch behaviour and Python unpacking) are already cited from git-scm.com and docs.python.org in 01 findings 3-5 and 15, and they were VERIFIED in 113's chain.

| Language | For / against / holes found | Source (original URL) | Original quote | English translation |
|---|---|---|---|---|
| All 7 | N/A (no new external claims) | - | - | - |

## Holes to watch out for (summary)
- **No C1 fallback.** Step 0 uses 117's merge-base rule as merged. If 117 has not landed, or any ref is not computed, keep `who` with a current reason that names the ref. Never compare the ref's tips with HEAD's text (audit F-2). For n = 0, don't run a bare `git grep`, which reads the working tree.
- **Order inside step 0.** Do the shallow/refspec check and fetch first (RI-014). Then `--is-ancestor origin/main HEAD`: if it does not exit 0, origin/main is a listed ref and gets the 117 rule, like any other.
- **Re-read the line numbers.** 114, 115 and 117 land first. Name the sites by function, and re-grep `parse_request` on HEAD before editing.
- **The `\bwho\b` re-grep has English hits.** After removal, these lines still contain the word: module docstring L15, L16 (`<who>`, the request.md field) and L20, plus "not proof of who wrote it" at L653 and L665. Leave them. The pass condition is "no code line or tuple-field mention of `who`", not "zero hits". tests L1276 ("another who's text") is a comment.
- **Delete the pair together.** The 2-alt docstring lines and `test_parse_request_docstring_defers_who_removal` go in the same edit.
- **Pin the full dating phrase** "These figures are as of 4404a28 and go stale as work/ grows", whitespace-normalised. Mutants M-4b and M-4c must each fail it. Keep the existing M-4 asserts ("re-run the fenced script in work/110/01-research.md", "don't copy these (item 113)") unchanged.
- **Pin the replacement text** in the new parse_request docstring (the "(item 116)" clause), so RI-010 doesn't reopen.
- **Mutants M-b1/M-b2.** Each leaves a single site at 3 targets and must fail the suite. If M-b2 (`_build_waived`) survives, add a direct `_build_waived` call to `test_parse_request_inner_is_steps_and_line` (113 04 C3). Use a scratch worktree, the bytecode guard, and no checkout switch (RI-009, RI-015).
- **Don't rely on "ValueError".** The Python page doesn't name the exception (01 finding 15, UNVERIFIED). The mutant results are the evidence.
- **PR body.** Add "Rule text for your review (item 116)" with the new docstrings and step 0's n and k (refs listed, k per ref, exit codes).

Log fields: 3 for / 3 against | languages: N/A
