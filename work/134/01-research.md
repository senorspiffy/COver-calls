# 01 Research brief - 134
## Question
How should a test in tests/test_agent_tools.py pin the open-class wording of the module docstring, so that 126's surviving mutants are killed: A1-r3-4 ("and not all of them are named" -> "and all of them are named"), and 126/06 r3 W1 and W2? What must it check, and what would it miss?

Prior work read first: logs/recurring-issues.md (RI-002 entry, 2026-11-30 note: "126 r1 F-1 ... closed r3 by open-class wording, wording not pinned -> 134"; RI-015 for mutant runs; RI-016 for the runner), logs/audit/2026-11-30-126.md round 3 (L132-L195), work/126/05-build-report.md and work/126/06-verification.md mutant tables. Nothing has been written on this topic before; this item is A1's follow-up 1 (logs/audit/2026-11-30-126.md L185-L188).

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
Repo facts. Each comes from a repo file read today (2026-11-30, branch daily-fixes/2026-11-30); the path and line are given in place of a URL.
1. The 096 paragraph is tests/test_agent_tools.py L36-L61. It starts "Item 096:" and holds "Other shapes of the same roots can disagree too,\nand not all of them are named:" (L57-L58, line-wrapped). [repo: tests/test_agent_tools.py L57-L58]
2. The same paragraph holds the second open-class sentence, "at least one measured shape for\neach of these roots" (L53-L54). [repo: tests/test_agent_tools.py L53-L54]
3. The 119 paragraph is L126-L165 and starts "Item 119:". Both disclaimers are in it, wrapped across lines: "That does not show that no other file PyYAML\nrejects passes." and "That does not show that no other file PyYAML loads is\nrejected." (L163-L165). [repo: tests/test_agent_tools.py L163-L165]
4. "That does not show that no other file PyYAML rejects passes." also appears in the 115 paragraph (L123). So a check over the whole docstring would still pass if the 119 copy were deleted. The check must be limited to the 119 paragraph. [repo: tests/test_agent_tools.py L123]
5. The 096 and 104 paragraphs contain the phrase "Item 119 paragraph" (L47, L53, L83). So the 119 paragraph must be picked as the paragraph that starts with "Item 119:", not as one that contains "Item 119". [repo: tests/test_agent_tools.py L47, L53, L83]
6. Paragraphs are separated by one blank line, and the 096 and 119 paragraphs contain no blank line, so `__doc__.split("\n\n")` gives each paragraph whole. This is from reading the file; no test or code measured it. [repo: tests/test_agent_tools.py L35-L36, L62-L63, L125-L126, L165-L166]
7. The existing docstring tests set the pattern to follow. `test_no_unprobed_label` asserts `__doc__ is not None, "module docstring missing (run without -OO)"` first, then flattens with `" ".join(__doc__.lower().split())`. `test_known_disagreements_named` does the same None check. [repo: tests/test_agent_tools.py L863-L882]
8. A1 measured that under `python3 -OO` both existing docstring tests fail with "module docstring missing (run without -OO)", so they fail closed. [repo: logs/audit/2026-11-30-126.md L161]
9. 126/06 round 3 defines W1 as "`at least one measured shape for` -> `all of them, for`" and W2 as "` That does not show that no other file PyYAML loads is\nrejected.` -> (removed)". Both survived with 0 failed of 222 ids. [repo: work/126/06-verification.md L381-L382]
10. A1-r3-4 is "and not all of them are named" -> "and all of them are named": 222 passed, SURVIVED. [repo: logs/audit/2026-11-30-126.md L166]
11. Gap in the request: the three strings it names ("not all of them are named" plus the two 119 disclaimers) kill A1-r3-4 and W2. They do NOT kill W1, because W1 edits the L53-L54 sentence and leaves "not all of them are named" in place. To meet "Done looks like: W1, W2 and A1-r3-4 killed", the test must also pin "at least one measured shape for each of these roots" in the 096 paragraph. This is derived from Findings 1, 2 and 9; it has not been measured with a mutant run.
12. 126/06 round 1 has a different pair of rows also named W1 and W2: W1 removes " (also U+2028 or\nU+2029)" and W2 removes " (also a vertical tab, U+001C, U+001D or\nU+001E)". The request says "06 r3 W1, W2", so this brief uses the r3 rows. The r1 rows remove root lists, not open-class wording, and are out of scope unless R2 adds them. [repo: work/126/06-verification.md L226-L227]
13. A1's assessment: the open-class wording is true today on PyYAML 6.0.1 and 6.0.3 (SafeLoader and CSafeLoader). Pinning it adds no new claim. [repo: logs/audit/2026-11-30-126.md L172, L175]
14. The shared runner `scripts/mutants.py` (124) is the tool for re-running these rows. It checks sha256 against the build, runs BASE at exit 0, and requires the same ids in every row. [repo: logs/recurring-issues.md RI-016; work/126/06-verification.md L371-L393]

External facts.
15. `-OO` does "-O and also discard docstrings", so `__doc__` is None under -OO and the new test needs the same `is not None` guard as Finding 7. [https://docs.python.org/3/using/cmdline.html]
16. `-O` "Remove[s] assert statements". The guard in Finding 7 is a plain assert. A1 measured that under pytest it still fails closed with -OO (Finding 8). Why pytest keeps the assert under -O is UNVERIFIED (no pytest doc fetched). [https://docs.python.org/3/using/cmdline.html]
17. `str.split()` with no separator treats runs of consecutive whitespace as one separator, so `" ".join(s.split())` joins line-wrapped sentences with single spaces. Exact doc wording UNVERIFIED: the page fetch was cut off before the str.split entry. The behaviour is the one `test_no_unprobed_label` already relies on. [https://docs.python.org/3/library/stdtypes.html]

## Numbers used (show the math)
- Strings to pin: the request names 3. Finding 11 adds 1, for 4 in total: 2 in the 096 paragraph ("not all of them are named", "at least one measured shape for each of these roots") and 2 in the 119 paragraph (the two disclaimers).
- Target mutants: 3 (A1-r3-4, r3 W1, r3 W2). With only the request's 3 strings, the expected result is 2 killed and 1 surviving (W1), derived from Findings 9-11, not measured. With all 4 strings, all 3 should be killed. This is not measured either; I2/I3 must run it.
- Base suite for this file was 222 passed (logs/audit/2026-11-30-126.md L160). One new test function gives 223 ids if it is not parametrized. Parametrizing over the 4 strings gives 226. Not measured.

## Fit for a ~$3k account
Not applicable to trading. This is a test-only change to the frontmatter-parser tests that guard the agent tool lists (item 072/075). It does not affect screening, pricing, assignment, dividend, tax, commission or liquidity logic, and it has no cost to the account.

## Open questions
1. Should the test pin "at least one measured shape for each of these roots" (Finding 11)? Without it, W1 survives and the request's "Done looks like" is not met. R2/R3 should decide this, not R1.
2. How should the test pick paragraphs: `split("\n\n")` plus `startswith("Item 096:")` / `startswith("Item 119:")`? It should also assert that exactly one paragraph matches each prefix, so that a renamed or duplicated heading fails closed instead of matching nothing.
3. One test with a list of (paragraph, phrase) pairs, or a parametrized test? A parametrized test makes each kill name its phrase.
4. Mutant rows to add for I2/I3 beyond the 3 targets: removing the 119-paragraph copy of "rejects passes." while the 115 copy stays (Finding 4; a whole-docstring check would let it survive); and changing the "Item 119:" prefix (should fail closed). Expected results are UNVERIFIED until they are run.
5. Should 126 r1's W1/W2 (root lists, Finding 12) also be pinned? They are out of scope as worded; I left them as a possible follow-up.
