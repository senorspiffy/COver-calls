# 03 Research hand-off - 134
Status: READY

Type EFFICIENCY, Scope FULL (request.md). Test-only: one constant and one parametrized test are added to tests/test_agent_tools.py. The module docstring, CASES, the parser, ccbot/, config/, scripts/, templates/ and .claude/agents do not change. R3 has no shell, so R3 ran no test, mutant or git command. Repo facts come from Read/Grep on branch daily-fixes/2026-11-30 (2026-11-30) and are cited as path:line. Every test or mutant result below is an R3 hand trace (Self-check) and stays a prediction until I2/I3 print it.

Decisions (R3, from R1 open questions and R2):
- D1: pin 4 phrases, not 3 (R1 F11, R2 FOR 1). With only the request's 3, W1 survives and "Done looks like" fails.
- D2: each phrase is checked only inside its own paragraph. Paragraphs come from `__doc__.split("\n\n")` and are picked by `startswith("Item 096:")` / `startswith("Item 119:")`, with exactly one match required (R1 OQ2, R2 FOR 2).
- D3: no lowercasing. The prefixes and phrases are matched case-sensitively, so nothing has to be lowercased on both sides (R2 FOR 2 caveat).
- D4: parametrized over 4 named pins (R1 OQ3). Each kill names its phrase.
- D5: full phrases, not the shorter "at least one measured shape" (R2 AGAINST 2). The full phrase also catches an edit to "for each of these roots".
- D6: the 115 disclaimer, the "This says nothing about what Claude Code does" lines and the 126 round-2 W rows are NOT pinned (outside the request). 05 must state this limit in plain words (Limits below).

Recurring issues checked (item 013; logs/recurring-issues.md read first). Open and ESCALATED entries:
- RI-001 (ESCALATED): every selector has a computed count in the Feasibility column: 11 docstring paragraphs (10 empty lines in L1-L166, R3 Grep `^$`), 1 starts with "Item 096:" (L36), 1 starts with "Item 119:" (L126), and "rejects passes." occurs in 2 paragraphs (L123, L164). Nowhere does this file say "every" or "always" without a count.
- RI-014 (OPEN): no git or clone path is touched. Not applicable.
- RI-016 (OPEN): step 4 runs through scripts/mutants.py (sha256 file check, BASE exit 0, the same ids in every row, a kill only by an id that passed in BASE). Each anchor is checked here to occur exactly once in the built file, because mutants.py reports `ANCHOR MISSING (count n)` otherwise (scripts/mutants.py L412-L414). R1/R2's W1 anchor would occur twice after the build, so it is replaced.
- GUARDED entries also checked:
  - RI-002: this item is the 126 near miss (not counted). A missing `__doc__` (-OO) or a missing heading fails with a named message. It never passes (Missing inputs).
  - RI-004/RI-005: each mutant's expected failed ids, and the F0 + 4 count, are re-derived in the Self-check.
  - RI-006: totals come from check_handoff (orchestrator). I2/I3 paste `Mutant rows:` from the runner's `ROWS 7` line, never a hand count.
  - RI-008: the code uses only Python 3.10 syntax (no same-quote nesting in f-strings). I3 runs python3.11 py_compile.
  - RI-010: the orchestrator writes the log line. Rule text vs fixtures (item 121) covers the new test's docstring.
  - RI-012: the paragraph pick uses `startswith(prefix)`, never "contains", because 3 places in other paragraphs hold "Item 119 paragraph" (L46-L47, L53, L83). Row F1 (rewrap) is the negative that must SURVIVE.
  - RI-015: every mutant/probe run sets PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, and the `True <pyc dir>` line is pasted.
- Not applicable: RI-003 (calendar), RI-007 (Scope FULL, all steps run), RI-009 (build on this branch; own scratch dir only), RI-011 (no branch diff), RI-013 (no realtest change).

## Fact check
| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 01 F1: 096 paragraph is L36-L61, starts "Item 096:", holds "and not all of them are named:" at L57-L58 | tests/test_agent_tools.py L36, L57-L58, L61 (Read) | VERIFIED | – |
| 01 F2: "at least one measured shape for / each of these roots" at L53-L54 | tests/test_agent_tools.py L53-L54 | VERIFIED | – |
| 01 F3: 119 paragraph L126-L165 starts "Item 119:"; both disclaimers wrapped at L163-L165 | tests/test_agent_tools.py L126, L163-L165 | VERIFIED | – |
| 01 F4: "That does not show that no other file PyYAML rejects passes." also in the 115 paragraph (L123), so a whole-docstring check misses deletion of the 119 copy | tests/test_agent_tools.py L123; R3 Grep `PyYAML rejects` (L123, L164; L132 is a different sentence) | VERIFIED | – |
| 01 F5: "Item 119 paragraph" occurs at L47, L53, L83 | R3 Grep `Item 119`: L46 ("...the Item 119" with "paragraph)" on L47), L53, L83 | WRONG | Fixed: the first one is wrapped across L46-L47. The conclusion (pick by startswith "Item 119:") stands |
| 01 F6: paragraphs are split by one blank line (L35-L36, L62-L63, L125-L126, L165-L166); 096 and 119 hold no blank line; not measured | R3 Grep `^$` on tests/test_agent_tools.py: L2, L8, L14, L22, L35, L62, L84, L99, L110, L125 inside the docstring (L1-L166); Grep `^\s+$`: 0 lines | WRONG | Fixed: there is no blank line after the 119 paragraph. It is the last paragraph and ends at the closing quotes (L166). Measured by Grep: 10 empty lines, 0 whitespace-only lines, so `split("\n\n")` gives 11 whole paragraphs |
| 01 F7: existing docstring tests assert `__doc__ is not None, "module docstring missing (run without -OO)"`, then flatten with `" ".join(__doc__.lower().split())` | tests/test_agent_tools.py L863-L882 | VERIFIED | – |
| 01 F8: A1 measured both existing docstring tests fail under -OO with that message | logs/audit/2026-11-30-126.md L161 | VERIFIED | – |
| 01 F9: 126/06 r3 W1 and W2 texts; both SURVIVED, 0 failed of 222 ids | work/126/06-verification.md L381-L382, L403-L405 | VERIFIED | – |
| 01 F10: A1-r3-4 "and not all of them are named" -> "and all of them are named", 222 passed, SURVIVED | logs/audit/2026-11-30-126.md L166 | VERIFIED | – |
| 01 F11: the request's 3 strings kill A1-r3-4 and W2 but not W1; a 4th pin is needed | R3 trace (Self-check 3-5); work/126/06-verification.md L381 | VERIFIED | Taken (D1). Still a prediction until step 4 prints it |
| 01 F12: 126/06 round 1 has a different W1/W2 pair (L226-L227) | work/126/06-verification.md L159 ("## Tests re-run (round 2)"), L219-L228; work/126/05-build-report.md L435 | WRONG | Fixed: those rows are round 2, not round 1, and round 2 also has W3 (kf2 clause). They are out of scope (D6) |
| 01 F13: A1 found the open-class wording true on 6.0.1 and 6.0.3 (Safe and CSafe); pinning adds no new claim | logs/audit/2026-11-30-126.md L158-L159, L172, L175 | VERIFIED | – |
| 01 F14: scripts/mutants.py checks sha256, runs BASE at exit 0, requires the same ids per row | scripts/mutants.py L9-L18; logs/recurring-issues.md RI-016; work/126/06-verification.md L371-L407 | VERIFIED | Also: each anchor must occur exactly once (L412-L414), see OQ4 row |
| 01 F15: -OO does "-O and also discard docstrings" | https://docs.python.org/3/using/cmdline.html (WebFetch 2026-11-30: "Do -O and also discard docstrings.") | VERIFIED | – |
| 01 F16a: -O "Remove[s] assert statements" | https://docs.python.org/3/using/cmdline.html (WebFetch 2026-11-30: "Remove assert statements and any code conditional on the value of __debug__.") | VERIFIED | – |
| 01 F16b: why pytest keeps the assert under -O (UNVERIFIED in 01) | no source fetched by R1 or R3 | UNSUPPORTED | Removed. The map rests on A1's measurement (F8) and on I2's own -OO run (step 3), not on a reason |
| 01 F17: `" ".join(s.split())` joins line-wrapped sentences with single spaces (doc wording UNVERIFIED) | R3 WebFetch of https://docs.python.org/3/library/stdtypes.html 2026-11-30 was cut off before str.split again; repo measurement logs/audit/2026-11-30-126.md L163 (A1-r3-1: a label wrapped across lines is KILLED by the flattened check) | WRONG | Fixed: the source is now A1's measured kill A1-r3-1, not the docs page. No doc wording is quoted. Step 4 row F1 measures it again for this test |
| 01 Numbers: 3 strings in the request + 1 = 4 (2 in 096, 2 in 119) | request L7; F11 | VERIFIED | – |
| 01 Numbers: 3 strings give 2 killed, 1 surviving (W1); 4 strings give 3 of 3 | R3 trace (Self-check 3-5) | VERIFIED | Prediction until step 4 |
| 01 Numbers: base 222, so 223 (one test) or 226 (parametrized over 4) | logs/audit/2026-11-30-126.md L160 (222 at 126's build 8aee35f) | WRONG | Fixed: 222 is 126's build count. Other items share this branch, so the map uses F0 (I2's own count before the edit) + 4. 226 holds only if F0 = 222 |
| 01 OQ2: assert exactly one paragraph per prefix, so a renamed or duplicated heading fails closed | Self-check 7-8 (rows H1, H2) | VERIFIED | Taken (D2) |
| 01 OQ4: extra rows: delete only the 119 copy of "rejects passes." (expect KILLED); change the "Item 119:" prefix (expect fail closed) | scripts/mutants.py L412-L414 (anchor count must be 1); Self-check 6-7 | WRONG | Fixed: rows S1 and H1 get anchors that occur exactly once in the built file, and their expected failed ids are traced (S1: 1, H1: 2). R1/R2's W1 anchor `at least one measured shape for` would occur twice after the build (docstring + pin literal), so W1 uses `paragraph, at least one measured shape for` |
| 01 OQ5: 126 r1 W1/W2 (root lists) as a possible follow-up | work/126/06-verification.md L219-L228 | WRONG | Fixed: they are round 2 rows (see F12 row). Out of scope, listed under Limits |
| 01 Fit: not a trading change; no $3k account effect | request; Scope of this file | VERIFIED | – |
| 02 Past logs: RI-002 2026-11-30 note names 126 r1 F-1 closed by open-class wording, wording not pinned -> 134 | logs/recurring-issues.md L25 | VERIFIED | – |
| 02 Past logs: A1-r3-4 SURVIVED (L166), follow-up 1 (L185-L188) names 3 strings, -OO fails closed (L161) | logs/audit/2026-11-30-126.md L161, L166, L185-L188 | VERIFIED | – |
| 02 Past logs: 06 r3 W1/W2 SURVIVED (L381-L382); I3 r2 (L149) and r3 (L464) said no test pins clause wording | work/126/06-verification.md L149, L381-L382, L464 | VERIFIED | – |
| 02 Past logs: "r1/r2 W rows (L226-L227: removing the kf3 and kp5 widenings)" | work/126/06-verification.md L159, L219-L228 | WRONG | Fixed: round 2 rows only (W1 kf3, W2 kp5, plus W3 kf2) |
| 02 Past logs: RI-016 and RI-015 apply to I2/I3 | logs/recurring-issues.md RI-015, RI-016 | VERIFIED | – |
| 02 Past logs: no earlier wording pin; the two docstring tests are L863 and L878 | R3 Grep `__doc__` on tests/test_agent_tools.py: L865, L868, L880, L881 only | VERIFIED | – |
| 02 FOR 1: the 4 phrases, compared after whitespace flattening | tests/test_agent_tools.py L53-L54, L57-L58, L163-L165; Self-check 1 | VERIFIED | Taken (D1, D5) |
| 02 FOR 2: split on "\n\n", pick by startswith, exactly one per prefix, then flatten; keep the -OO guard first (L865/L880) | tests/test_agent_tools.py L865, L880; F4-F6 rows | VERIFIED | Taken (D2) |
| 02 FOR 2: if the test lowercases, prefixes and phrases must be lowercased too (L881) | tests/test_agent_tools.py L881 | VERIFIED | Decision D3: no lowercasing |
| 02 FOR 2: parametrized ids; suite 222 -> 226 | logs/audit/2026-11-30-126.md L160 | WRONG | Fixed: F0 + 4 (as the 01 Numbers row). Ids are the 4 keys of OPEN_CLASS_PINS (step 2) |
| 02 FOR 3: A1 probed the pinned sentences true on 6.0.1 and 6.0.3, Safe and CSafe | logs/audit/2026-11-30-126.md L158-L159, L172 | VERIFIED | – |
| 02 FOR 3: "Review missed this class twice: A1 r1 F-1 and I3 F-r2-2" | request Evidence; work/126/06-verification.md L149, L152; logs/audit/2026-11-30-126.md L141 | WRONG | Fixed: review caught both (A1 r1 F-1, I3 F-r2-2). The build let the class in twice, and only review caught it. The test moves that catch to a test |
| 02 FOR 3: extra rows (a) delete 119 copy -> KILLED, (b) "Item 119:" -> "Item 119 -" -> fails, (c) rewrap -> PASS | scripts/mutants.py L412-L414; Self-check 6, 7, 9 | WRONG | Fixed: unique anchors (rows S1, H1, F1 in step 4), with traced counts: S1 1 failed, H1 2 failed, F1 0 failed (SURVIVED). H2 (duplicated heading) added |
| 02 AGAINST 1: a presence pin cannot catch an added sentence that closes the class again | test logic: `phrase in text` stays true when text is added | VERIFIED | Stated under Limits |
| 02 AGAINST 2: change-detector cost; 119 entries are removed when fixed (L128-L130) | tests/test_agent_tools.py L128-L130 | VERIFIED | The assert message tells the editor what to do (step 2) |
| 02 AGAINST 2: "at least one measured shape" alone kills W1 | work/126/06-verification.md L381 | VERIFIED | Not taken (D5) |
| 02 AGAINST 3: "This says nothing about what Claude Code does" is in the 096, 104, 106, 111, 115, 119 paragraphs (L44, L72-L73, L94-L95, L108-L109, L123-L124, L165) | R3 Read of tests/test_agent_tools.py L1-L166 | WRONG | Fixed: it is also in the 080 (L19-L20) and 087 (L28-L29) paragraphs, and the 104 copy is on L73 only. 8 copies, none pinned (Limits) |
| 02 AGAINST 3: pinning the 115 disclaimer would add one id (F0 + 5) | arithmetic: 4 + 1 = 5 | VERIFIED | Not taken (D6) |
| 02 Languages: N/A, no new external claim | this map adds no fee, rule or market fact | VERIFIED | – |
**Totals:** 44 rows checked → **31 VERIFIED as-is**, **12 fixed**, **1 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

## Removed claims
1. 01 F16b: the reason pytest keeps asserts under -O. No source was fetched. The map uses the measured result only (A1 L161; step 3).

None of these may appear in 04/05/06 as a reason or a fact.

## Implementation map
F0 = I2's own collected-and-passed count for tests/test_agent_tools.py before step 2, and S0 = I2's own full-suite count (other items share the branch).

| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | No edit. Measure the base: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<fresh> python3 -B -m pytest tests/test_agent_tools.py -q`, and the full suite | unedited branch | F0, S0, the env line | Both pytest lines are pasted whole in 05. F0 has 0 failed (else stop and report) | – |
| 2 | tests/test_agent_tools.py: insert the code block below directly after `test_no_unprobed_label` (found by text: the line `assert "not checked" not in text, ...`) and before `SIX = `. No other line changes | file after step 1 | 1 constant, 1 test (4 ids) | `pytest tests/test_agent_tools.py` gives `F0 + 4 passed`, 0 failed. `--collect-only -q` lists the 4 ids `test_open_class_wording_pinned[096-at-least-one]`, `[096-not-all-named]`, `[119-loads-rejected]`, `[119-rejects-passes]` | Paragraph pick: 11 paragraphs in `__doc__` (10 empty lines in L1-L166, 0 whitespace-only lines, R3 Grep 2026-11-30); "Item 096:" starts 1 of 11 (L36); "Item 119:" starts 1 of 11 (L126; L829 and L864 are outside the module docstring). Phrases: each found once in its flattened paragraph (Self-check 1). "rejects passes." sentence: 2 paragraphs (115, 119) hold it; the pick keeps 1 |
| 3 | No edit. -OO check: `python3 -OO -B -m pytest tests/test_agent_tools.py -q -k open_class_wording` | file after step 2 | pytest line | 4 failed, each with `module docstring missing (run without -OO)`. Any pass is a defect (back to R3) | 4 of 4 ids expected to fail (prediction from A1 L161; measured here) |
| 4 | No edit to the repo. Mutants with `scripts/mutants.py --ref <build sha> --rows <scratch>/rows.json --paths tests/test_agent_tools.py --scratch <scratch>` (rows.json below, 7 rows) | committed build | runner output pasted whole; `Mutant base:` and `Mutant rows: 7` from its BASE and `ROWS 7` lines | BASE exit 0 with F0 + 4 ids. Expected (Self-check 3-9): A1-r3-4 KILLED by `[096-not-all-named]` only; W1 by `[096-at-least-one]` only; W2 by `[119-loads-rejected]` only; S1 by `[119-rejects-passes]` only; H1 by both 119 ids; H2 by both 096 ids; F1 SURVIVED (0 failed). Any other failed set, or `ANCHOR MISSING`, is a Deviation (paste it, back to R3) | 7 rows: 6 predicted KILLED, 1 predicted SURVIVED (F1, the false-kill check). Each anchor occurs once in the built file (Self-check 10) |
| 5 | No edit. Full suite and compile | repo | pytest line; py_compile exit | `pytest` gives S0 + 4 passed, the same skipped count as S0, no new failure. `python3.11 -m py_compile tests/test_agent_tools.py` exit 0 (RI-008) | – |

Step 2 code (exact text; Python 3.10):
```python
OPEN_CLASS_PINS = {
    "096-at-least-one": ("Item 096:", "at least one measured shape for each of these roots"),
    "096-not-all-named": ("Item 096:", "not all of them are named"),
    "119-rejects-passes": ("Item 119:", "That does not show that no other file PyYAML rejects passes."),
    "119-loads-rejected": ("Item 119:", "That does not show that no other file PyYAML loads is rejected."),
}


@pytest.mark.parametrize("pin", sorted(OPEN_CLASS_PINS))
def test_open_class_wording_pinned(pin):
    """Item 134: each open-class sentence stays in its own docstring paragraph (096 or 119); a rewrap is not a change."""
    assert __doc__ is not None, "module docstring missing (run without -OO)"
    prefix, phrase = OPEN_CLASS_PINS[pin]
    paras = [p for p in __doc__.split("\n\n") if p.startswith(prefix)]
    assert len(paras) == 1, f"{len(paras)} module docstring paragraphs start with {prefix!r}, not 1 (item 134)"
    text = " ".join(paras[0].split())
    assert phrase in text, f"open-class wording changed in the {prefix!r} paragraph, {phrase!r} is gone: keep it open or update this pin (item 134)"
```
(Two blank lines before `OPEN_CLASS_PINS` and after the test, as in the file. `__doc__` inside the function is the module global, as the two existing docstring tests rely on.)

Step 4 rows.json (exact; JSON `\n` is a newline):
```json
[
  {"id": "A1-r3-4", "file": "tests/test_agent_tools.py", "anchor": "and not all of them are named", "replacement": "and all of them are named"},
  {"id": "W1", "file": "tests/test_agent_tools.py", "anchor": "paragraph, at least one measured shape for", "replacement": "paragraph, all of them, for"},
  {"id": "W2", "file": "tests/test_agent_tools.py", "anchor": " That does not show that no other file PyYAML loads is\nrejected.", "replacement": ""},
  {"id": "S1", "file": "tests/test_agent_tools.py", "anchor": "`kf5_text_after_flow_on_cont`). That does not show that no other file PyYAML\nrejects passes.", "replacement": "`kf5_text_after_flow_on_cont`)."},
  {"id": "H1", "file": "tests/test_agent_tools.py", "anchor": "Item 119: the frontmatter", "replacement": "Item 119 - the frontmatter"},
  {"id": "H2", "file": "tests/test_agent_tools.py", "anchor": "\n\nItem 104: a plain value", "replacement": "\n\nItem 096: duplicate heading.\n\nItem 104: a plain value"},
  {"id": "F1", "file": "tests/test_agent_tools.py", "anchor": "and not all of them are named: for", "replacement": "and not all of them\nare named: for"}
]
```

Limits (05 must restate these in plain words; R2 AGAINST 1 and 3):
- The test checks that 4 phrases are present. A new sentence that closes the class again (for example "These are all of them." added to the 119 paragraph) keeps all 4 phrases and passes.
- Not pinned: the 115 copy of "That does not show that no other file PyYAML rejects passes." (L123); the 8 "This says nothing about what Claude Code does with such a file." lines (L19-L20, L28-L29, L44, L73, L94-L95, L108-L109, L123-L124, L165); the 126 round-2 W1-W3 widenings (work/126/06 L226-L228). Removing any of them still passes.
- Honest rewording of a pinned phrase fails the test. The edit then has to update the pin as well (the assert message says so).

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| Module `__doc__` (step 2 test) | run with `-OO` | Each of the 4 ids fails with "module docstring missing (run without -OO)". Never a pass (step 3) |
| A paragraph starting with the prefix (step 2 test) | heading renamed (0 matches) or duplicated (2 or more) | Fails with "<n> module docstring paragraphs start with '<prefix>', not 1 (item 134)". Never a pass, never a pick of the first one (H1, H2) |
| A pinned phrase in its paragraph (step 2 test) | edited or removed | Fails with "open-class wording changed in the '<prefix>' paragraph, '<phrase>' is gone: ..." |
| Base counts F0, S0 (steps 2, 5) | other items share the branch | I2 measures them in step 1. 03 gives only F0/S0-relative counts. If F0 has a failure, stop and report |
| A mutant anchor (step 4) | count is not 1 in the built file | mutants.py `ANCHOR MISSING (count n)`, exit 1. A Deviation, back to R3. Never edited to fit |

## Self-check
R3 traced these by hand (no shell) on tests/test_agent_tools.py as read on 2026-11-30. "Flat(P)" = `" ".join(P.split())`.

Rule text vs fixtures (item 121), for the new test docstring "each open-class sentence stays in its own docstring paragraph (096 or 119); a rewrap is not a change":
- "stays in its own docstring paragraph": S1 (the 119 copy is removed, the 115 copy stays) gives 1 failed. Holds. H1/H2 (heading lost or doubled) give 2 failed each. Holds.
- "(096 or 119)": the 4 pins, 2 per paragraph (A1-r3-4, W1, W2, S1). Holds.
- "a rewrap is not a change": F1 gives 0 failed (SURVIVED). Holds.
- No clause is silent.

| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| 1. Base: each phrase in its flattened paragraph | `phrase in Flat(the one paragraph starting with prefix)` | 096: L53 "...paragraph, at least one measured shape for" + L54 "each of these roots: ..." gives "at least one measured shape for each of these roots:"; L57-L58 "...disagree too, / and not all of them are named: for" gives "not all of them are named". 119: L163 "...on_cont`). That does not show that no other file PyYAML" + L164 "rejects passes. That does not show that no other file PyYAML loads is" + L165 "rejected. This says..." gives both sentences with single spaces | 4 of 4 pass, so F0 + 4 passed |
| 2. Paragraph pick | `split("\n\n")`, `startswith(prefix)`, `len == 1` | Empty lines in L1-L166: L2, 8, 14, 22, 35, 62, 84, 99, 110, 125 = 10, so 11 paragraphs. L36 follows empty L35, so a paragraph starts "Item 096:"; L126 follows empty L125, so one starts "Item 119:". No other docstring line starts with either (Grep). The 119 paragraph ends "file.\n" (no blank line before `"""`); startswith is unaffected | 1 and 1 |
| 3. A1-r3-4 | pin `not all of them are named` | After the edit L58 reads "and all of them are named:", which no longer holds "not all of them are named". L53-L54 unchanged | 1 failed: [096-not-all-named]. KILLED |
| 4. W1 | pin `at least one measured shape for each of these roots` | "paragraph, all of them, for / each of these roots" does not hold the phrase. L58 unchanged, so [096-not-all-named] passes. With only the request's 3 strings, nothing fails (R1 F11) | 1 failed: [096-at-least-one]. KILLED |
| 5. W2 | pin `... PyYAML loads is rejected.` | The sentence is removed. "rejects passes." stays before it, so Flat(119) = "...PyYAML rejects passes. This says..." | 1 failed: [119-loads-rejected]. KILLED |
| 6. S1 | pin `... PyYAML rejects passes.` scoped to 119 | The 119 copy is removed and Flat(119) = "...on_cont`). That does not show that no other file PyYAML loads is rejected. This says...". The 115 copy (L123) is in another paragraph and is not read. A whole-docstring check would still find it (R1 F4) | 1 failed: [119-rejects-passes]. KILLED |
| 7. H1 | `len(paras) == 1` for "Item 119:" | "Item 119 - the frontmatter" does not start with "Item 119:", so 0 paragraphs match and the assert fails for both 119 ids. `test_known_disagreements_named` reads ids only (KNOWN_RE), so it passes | 2 failed: [119-loads-rejected], [119-rejects-passes]. KILLED |
| 8. H2 | `len(paras) == 1` for "Item 096:" | A new paragraph "Item 096: duplicate heading." comes before 104, so 2 paragraphs match and both 096 ids fail. It holds no k[pf] id, so the other tests pass | 2 failed: [096-at-least-one], [096-not-all-named]. KILLED |
| 9. F1 (false-kill check) | flattening | "and not all of them\nare named: for" flattens to "and not all of them are named: for" | 0 failed. SURVIVED (expected) |
| 10. Anchor uniqueness in the built file | mutants.py `text.count(anchor) == 1` | "and not all of them are named": docstring L58 only (the pin literal is `"not all ...`, with no "and "; the test docstring and messages do not hold it). "paragraph, at least one measured shape for": L53 only (the pin literal starts `"at least`). W2 anchor holds `is\nrejected`: the pin literal has a space there. S1 anchor starts with a backtick before `kf5_`: CASES has `"kf5_...": (`. "Item 119: the frontmatter": L126 only (L829 "# Item 119: measured", L864 "Item 119: every"). "\n\nItem 104: a plain value": L62-L63 only. "and not all of them are named: for": L58 only | 7 of 7 once |
| 11. Counts | F0 + new ids | 4 pins give 4 ids, so F0 + 4 (for example F0 = 222 gives 226). Suite S0 + 4. Mutant rows A1-r3-4, W1, W2, S1, H1, H2, F1 = 7, so `ROWS 7`. Expected failed per row 1, 1, 1, 1, 2, 2, 0. No row changes the collected ids (parametrize ids are fixed dict keys), so no IDS CHANGED | as in steps 2, 4, 5 |
| 12. -OO | `__doc__ is not None` first | Under -OO `__doc__` is None (F15), and the first assert fails before `.split`. A1 measured that this message survives -OO under pytest (L161) | 4 failed with the named message |
| 13. Done looks like | request: W1, W2, A1-r3-4 killed | rows 3, 4, 5 | 3 of 3 predicted KILLED |

`check_handoff output (run by the orchestrator 2026-11-30 23:33 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 2
fact-check rows: 44
totals line: 44 rows -> 31 as-is, 12 fixed, 1 removed
PASS
```
