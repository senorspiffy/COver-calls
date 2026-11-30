# 02 Improvements - 134
## What past logs say
- logs/recurring-issues.md RI-002 (2026-11-30 note): 126 r1 F-1 was a closed "are named" sentence over unnamed measured shapes. Round 3 closed it with open-class wording, but the wording is not pinned. That gap is this item. A1 recorded it as a near miss, not counted (logs/audit/2026-11-30-126.md L195).
- logs/audit/2026-11-30-126.md round 3: A1-r3-4 ("and not all of them are named" -> "and all of them are named") gives 222 passed, SURVIVED (L166). Follow-up 1 (L185-L188) is the request text, and it names only 3 strings. A1 also measured that the existing docstring tests fail closed under `python3 -OO` (L161).
- work/126/06-verification.md r3 rows W1 (`at least one measured shape for` -> `all of them, for`) and W2 (the "PyYAML loads is rejected." disclaimer removed) both SURVIVED, 0 failed of 222 ids (L381-L382). I3 r2 (L149) and r3 (L464) already said that no test pins clause wording. r1/r2 W rows (L226-L227: removing the kf3 and kp5 widenings) also survive. They are a different pair with the same names (R1 Finding 12).
- RI-016: mutant rows must go through scripts/mutants.py (sha256 check, BASE exit 0, same ids in every row). RI-015: paste the `True <pyc dir>` env-check line. Both apply to I2/I3 for this item.
- No earlier item has tried a wording pin on this docstring. The two existing docstring tests (`test_known_disagreements_named` L863, `test_no_unprobed_label` L878) pin ids and a banned label, not open-class sentences.

## 3 ways FOR
1. Pin 4 phrases, not 3. Without the 4th, the request's own "Done looks like" fails. W1 edits "at least one measured shape for each of these roots" (tests/test_agent_tools.py L53-L54) and leaves "not all of them are named" (L58) alone. So the 3 strings in the request kill A1-r3-4 and W2, but W1 survives. Reasoning chain: R1 Findings 1, 2, 9 and 11, and the W1 row text at work/126/06-verification.md L381. This has not been measured; I2/I3 must run it. The four phrases are: 096 paragraph, "not all of them are named" and "at least one measured shape for each of these roots"; 119 paragraph, "That does not show that no other file PyYAML rejects passes." and "That does not show that no other file PyYAML loads is rejected." All four are compared after whitespace flattening.
2. Scope each phrase to its own paragraph, and fail closed on the paragraph pick. Steps:
   - Split the raw `__doc__` on "\n\n".
   - Pick paragraphs by `startswith("Item 096:")` / `startswith("Item 119:")`, not by "contains". The 096 and 104 paragraphs contain "Item 119 paragraph" (L47, L53, L83).
   - Assert exactly one paragraph matches each prefix.
   - Then flatten with `" ".join(p.split())`.
   Why each step matters:
   - The "rejects passes." sentence is also in the 115 paragraph (L123). A whole-docstring check would let a mutant that deletes the 119 copy survive (R1 Finding 4).
   - The exactly-one assert makes a renamed or duplicated heading fail instead of silently matching nothing.
   - Keep `assert __doc__ is not None, "module docstring missing (run without -OO)"` first, copied from L865/L880, so -OO fails closed the same way A1 measured (logs/audit L161).
   - Case: `test_no_unprobed_label` lowercases (L881). If the new test also lowercases, the prefixes become "item 096:" / "item 119:" and every phrase must be lowercased too. Pick one form and use it for both sides. A mismatch would make the test fail on the unmutated file. That is caught at BASE, but it costs a round.
   - Parametrize over the 4 (prefix, phrase) pairs (e.g. ids "096-not-all-named", "096-at-least-one", "119-rejects-passes", "119-loads-rejected"). Each kill then names its phrase, and the suite goes from 222 to 226 ids (R1 Numbers; not measured).
3. Why it fits: the cost is low and it adds no new claim.
   - A1 probed every pinned sentence and found it true on PyYAML 6.0.1 and 6.0.3, SafeLoader and CSafeLoader (logs/audit L158-L159, L172). Pinning it adds no new claim.
   - It follows the pattern of the two existing docstring tests, so a reader needs no new idea.
   - It turns a gap that only review could catch into one a test catches. Review missed this class twice: A1 r1 F-1 and I3 F-r2-2 (request Evidence; I3 r2 note at work/126/06 L149).
   - Suggested extra mutant rows for I2/I3 (expected results UNVERIFIED until run): (a) delete only the 119 copy of "rejects passes." while the 115 copy stays. This should be KILLED, and it shows the paragraph scoping works. (b) Change "Item 119:" to "Item 119 -". This should fail on the exactly-one assert. (c) Rewrap a pinned phrase across a different line break. This should still PASS, which shows the flattening works (a false-kill check).

## 3 ways AGAINST
1. A presence pin does not stop a contradiction elsewhere in the docstring. The test checks that the four phrases are still there. It cannot see a new sentence that closes the class again, such as "Every other shape agrees with every loader." added after the 096 paragraph, or "These are all of them." added to the 119 paragraph. Such a mutant keeps all four phrases and survives. This is the same failure class as 126 F-1 (a closed claim over an open class), so the guard is partial by design. Reasoning chain: the test asserts `phrase in paragraph`, and adding text never removes a substring. A banned-phrase list (like "not checked" in `test_no_unprobed_label`) could catch some closing wordings. But it is open-ended, so it is not proposed here. UNVERIFIED as to how likely such an edit is.
2. Change-detector cost. The test fails on any honest rewording, not just a wrong one. Examples: "not every one of them is named", or a 119 rewrite once kp/kf entries are fixed and removed under the 119 rule (L128-L130). Each such edit then needs a matching test edit, and the test's history will show red runs that were not defects. Line-wrap changes are free because of the flattening, but word changes are not. Mitigations:
   - Make the assert message say what to do: "open-class wording changed in the Item 096 paragraph; keep it open or update this pin (item 134)".
   - Pin the shortest phrase that still kills each target mutant. Example: for W1, "at least one measured shape" is enough, because W1 replaces "at least one measured shape for" (work/126/06 L381). Still, the shorter pin is a judgement R3/I1 should confirm.
3. Partial coverage can read as full coverage. The docstring has other open-class or limiting sentences that this item leaves unpinned:
   - the 115 paragraph's own "That does not show that no other file PyYAML rejects passes." (L123);
   - "This says nothing about what Claude Code does with such a file." in the 096, 104, 106, 111, 115 and 119 paragraphs (L44, L72-L73, L94-L95, L108-L109, L123-L124, L165);
   - the 126 r1 W1/W2 widenings (work/126/06 L226-L227).
   Removing any of these still gives 222/226 passed. A reader who sees a "wording pinned" test could assume they are covered too. The 115 disclaimer is the closest case, because it is the same sentence the item pins in 119. Pinning it would add one parametrized id (227). That is beyond the request's wording, so it is left to R3/I1 to decide. If it is not added, the 03/05 reports should state the limit in plain words.

## Findings by language
Languages: N/A (no new external claims)
Why: this is an EFFICIENCY item. Its fix adds a repo-internal test that pins wording already in the repo, and that wording was already probed true by A1 (logs/audit/2026-11-30-126.md L172). No fee, rule, market statistic or other outside fact is added or changed. The only external references, Python's -OO and str.split behaviour (R1 Findings 15-17), describe how the existing tests already run. They are not claims the fix makes.
Random languages this cycle: none (N/A).

## Holes to watch out for (summary)
- W1 survives unless "at least one measured shape (for each of these roots)" is pinned (FOR 1). Expect 2 of 3 killed with the request's 3 strings, 3 of 3 with 4 strings. This is not measured.
- Scope to the paragraph that starts with "Item 119:". The 115 paragraph has a duplicate "rejects passes." sentence (L123), and three lines contain "Item 119 paragraph" (L47, L53, L83). Assert exactly one paragraph per prefix.
- Lowercasing must be the same on both sides. The prefixes change case if the text is lowercased the way L881 does it.
- Keep the `__doc__ is not None` guard first, so -OO fails closed.
- A presence pin does not catch an added contradicting sentence (AGAINST 1), and it does not cover the 115 disclaimer or the "says nothing about Claude Code" lines (AGAINST 3). State this limit in 03/05.
- I2/I3: run the target rows (A1-r3-4, r3 W1, r3 W2), plus extra rows (a)-(c) from FOR 3, through scripts/mutants.py with BASE exit 0 and the same ids (RI-016), and paste the pyc env-check line (RI-015). The id count should be 226 if parametrized over 4 (227 if the 115 disclaimer is added).

Log fields: 3 for / 3 against | languages: N/A
