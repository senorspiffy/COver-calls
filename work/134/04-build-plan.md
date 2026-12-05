# 04 Build plan - 134
Fit verdict: FIT WITH CHANGES

Type EFFICIENCY, Scope FULL. Test-only. One file changes: tests/test_agent_tools.py. The module docstring, CASES, the parser, ccbot/, config/, scripts/, templates/ and .claude/agents do not change. There is no trading or account effect, so the ~$3k account and the 001 rules are not touched. Nothing conflicts with what is already built. The new names (`_doc_paragraph`, `OPEN_CLASS_PINS`, `DOC_PICK_REFUSED`, three test functions) occur nowhere in tests/*.py (I1 Grep, 2026-11-30). I1 has no shell, so I1 ran no test, mutant or conjunct listing. Every count below is an I1 hand trace on tests/test_agent_tools.py as read on 2026-11-30, and it stays a prediction until I2/I3 print it.

What changes from 03, and why (C1-C3):
- C1 (the one real change). In 03 the paragraph pick is written inline in the test. Its conjunct keys include `len(paras) == 1` -> `>=` and -> `<=` (scripts/conjuncts.py T1, L86-L88: `ast.Eq: ("ne", "le", "ge")`). The rule in templates/build-plan.md (items 114, 125) needs a mutant row that kills each key, or an `equivalent:` line. A row can kill `>=` only if the docstring has two "Item 096:" or two "Item 119:" paragraphs. But scripts/mutants.py applies one anchor per row (L412-L416), so a code mutant can never run with H2's doubled heading. The `>=` mutant is exactly the fail-open that 03's Missing inputs row 2 rules out ("never a pick of the first one"). In 03's design that rule is pinned only from the docstring side (H2). So: move the pick into a helper `_doc_paragraph(doc, prefix)` and pin it with synthetic docstrings (4 new ids). After that, every key has a killing fixture in the unmutated file.
- C2. A side effect of C1 is that the `<=` mutant no longer fails the same way as the original: on 0 matches it now raises IndexError, not the named AssertionError. `pytest.raises(AssertionError, match=...)` catches this, so RI-002's "fails with a named message" rule is now pinned by a test, not just stated in prose.
- C3. Nine code mutant rows (C-*) are added to 03's seven docstring rows. Every expected failed set is traced below. 03's seven rows, their anchors and their expected failed sets stay word for word.

## Recurring issues checked (item 013)
logs/recurring-issues.md read first. Open and ESCALATED entries:
- RI-001 (ESCALATED): every selector has a dated non-zero count. "Item 096:" starts 1 of 11 paragraphs (L36 after empty L35), and "Item 119:" starts 1 of 11 (L126 after empty L125). I1 Read L1-L166 on 2026-11-30 confirmed R3's 10 empty lines. The synthetic pick fixtures have counts 1, 0, 2 and 0 by construction. Each count is pinned by a test (Guardrail tests, Feasibility).
- RI-014 (OPEN): no git or clone path is touched. Not applicable.
- RI-016 (OPEN): every mutant row runs through scripts/mutants.py. Each anchor below occurs exactly once in the built file (trace T10). An anchor count other than 1 gives `ANCHOR MISSING`, which is a Deviation. The anchor is never edited to make it fit.
GUARDED entries also checked:
- RI-002: the item itself (126 near miss). -OO, a missing heading, a doubled heading and a heading that only appears mid-paragraph all fail with a named message (C2). None of them passes.
- RI-004/RI-005: each row's expected failed set below is re-derived from the code text, not copied.
- RI-006: no typed mutant total appears anywhere. `Mutant rows:` comes from the runner's `ROWS` line.
- RI-008: Python 3.10 syntax only. Nested f-string quotes are not the same quote type, and the `rf"..."` has no nested quotes. I3 runs `python3.11 -m py_compile`.
- RI-010: the log line is written by the orchestrator. Rule text vs fixtures (item 121) is traced for every new docstring (Guardrail tests).
- RI-012: the pick uses `startswith`, never "contains". The fixture `refuses[inside]` and the C-lstrip row pin it.
- RI-015: every mutant and probe run sets PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, and the `True <pyc dir>` line is pasted.
- Not applicable: RI-003, RI-007 (FULL, all steps run), RI-009 (own scratch dir only), RI-011, RI-013.

## Extra research (with sources)
1. `pytest.raises(match=...)` runs `re.search()` against "the string representation of the exception and its PEP 678 `__notes__`" (https://docs.pytest.org/en/stable/reference/reference.html, WebFetch 2026-11-30). The new refuses test anchors its pattern with `^`, so the count has to be the start of the message. A bare search would also match "10 module ..." for n = 0. The pattern escapes `(item 134)` as `\(item 134\)`.
2. Line endings: "Regardless of platform, each of these sequences is replaced by a single ASCII LF ... (This is done even inside string literals.)" (https://docs.python.org/3/reference/lexical_analysis.html §2.1.2, WebFetch 2026-11-30). So `__doc__.split("\n\n")` behaves the same on a CRLF checkout. mutants.py anchors are matched against the file text, so on a CRLF checkout the `\n` anchors would give STALE or ANCHOR MISSING. Both fail closed, and mutants.py's STALE_HINT already names core.autocrlf (L50).
3. Simpler method considered: replace the inline pick with an `equivalent:` line for `ge`. Rejected, because `ge` is not equivalent. It passes a doubled heading by reading the first copy (trace T5). The helper costs 4 ids and kills it.
4. The edge case R3 missed is C1 above (conjunct keys of the new code). Source: scripts/conjuncts.py L18-L28 and L86-L88, scripts/mutants.py L412-L416, templates/build-plan.md "Compound checks".

## Files to create/change
1. tests/test_agent_tools.py: insert the block below directly after `test_no_unprobed_label` (find it by the line `assert "not checked" not in text, ...`) and before `SIX = `. Keep two blank lines between top-level items, as the file does. No other line changes. This replaces 03's step 2 code block. The `OPEN_CLASS_PINS` dict and the pin test's id, docstring, first assert and messages are 03's text word for word. Only the pick moves into `_doc_paragraph`.

```python
def _doc_paragraph(doc, prefix):
    """Item 134: the one paragraph of doc (split at empty lines) that starts with prefix, line breaks made spaces; any other count fails with the count named (pinned for 0 and 2)."""
    paras = [p for p in doc.split("\n\n") if p.startswith(prefix)]
    assert len(paras) == 1, f"{len(paras)} module docstring paragraphs start with {prefix!r}, not 1 (item 134)"
    return " ".join(paras[0].split())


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
    assert phrase in _doc_paragraph(__doc__, prefix), f"open-class wording changed in the {prefix!r} paragraph, {phrase!r} is gone: keep it open or update this pin (item 134)"


def test_doc_paragraph_pick_one():
    """Item 134: the one paragraph starting with the prefix is returned, its line break made a space."""
    assert _doc_paragraph("Lead: x\n\nItem 9: a\nb\n\nItem 8: c", "Item 9:") == "Item 9: a b"


DOC_PICK_REFUSED = {
    "none": ("Lead: x\n\nItem 8: c", 0),
    "two": ("Item 9: a\n\nItem 9: b", 2),
    "inside": ("Lead: see Item 9: a\n\nItem 8: c", 0),
}


@pytest.mark.parametrize("case", sorted(DOC_PICK_REFUSED))
def test_doc_paragraph_pick_refuses(case):
    """Item 134: 0 or 2 paragraphs starting with the prefix fail with the count named; the prefix inside a paragraph is not a start."""
    doc, n = DOC_PICK_REFUSED[case]
    with pytest.raises(AssertionError, match=rf"^{n} module docstring paragraphs start with 'Item 9:', not 1 \(item 134\)"):
        _doc_paragraph(doc, "Item 9:")
```

New ids: 4 pins (`test_open_class_wording_pinned[096-at-least-one]`, `[096-not-all-named]`, `[119-loads-rejected]`, `[119-rejects-passes]`), `test_doc_paragraph_pick_one`, and `test_doc_paragraph_pick_refuses[inside]`, `[none]`, `[two]`. That is 8 ids.

## Tests and checks
Builds run on this branch, so the `RULES BRANCH:` note applies as written: on this checkout it normally reads `none`. If it names this branch, fetch and compare, and never switch the checkout to origin/main (item 113). No check of "another branch adds X" is needed here (no `--added`).

Steps (03's steps with C1-C3 applied; every run sets PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, and the env line is pasted):
1. Base, no edit: `python3 -B -m pytest tests/test_agent_tools.py -q` gives F0, and the full suite gives S0. Paste both lines whole. If F0 has a failure, stop and report.
2. Edit (Files 1). `pytest tests/test_agent_tools.py -q` gives `F0 + 8 passed`, 0 failed. `--collect-only -q -k "open_class_wording or doc_paragraph_pick"` lists exactly the 8 ids above.
3. -OO, no edit: `python3 -OO -B -m pytest tests/test_agent_tools.py -q -k open_class_wording` gives 4 failed, each with `module docstring missing (run without -OO)`. A pass is a Deviation. Info only, no prediction: the same command with `-k doc_paragraph_pick` is pasted as printed. 03 removed the reason pytest keeps asserts under -O (Removed claim 1), so no result is claimed for it.
4. Conjunct listing, no edit. Run each of the commands below once, and again with `--check work/134/05-build-report.md`. Paste every output whole and fenced:
   - `python3 scripts/conjuncts.py tests/test_agent_tools.py _doc_paragraph`
   - `python3 scripts/conjuncts.py tests/test_agent_tools.py test_open_class_wording_pinned`
   - `python3 scripts/conjuncts.py tests/test_agent_tools.py test_doc_paragraph_pick_one`

   `test_doc_paragraph_pick_refuses` has no key: it has no Compare, BoolOp, `not`, listed call or if/assert test. conjuncts.py would print `ERROR empty window` for it, so it is not run. Its outcomes are pinned by C-le, C-ge and C-lstrip. The 05 table has one row per printed key, with the key as the first cell, mapped as in "Compound checks" below. A printed key that is not predicted there is a Deviation (back to I1).
5. Mutants: `scripts/mutants.py --ref <build sha> --rows <scratch>/rows.json --paths tests/test_agent_tools.py --scratch <scratch>`, with rows.json exactly as below. BASE must exit 0 with F0 + 8 ids. Paste the whole output and copy `Mutant base:` and `Mutant rows:` from the BASE and ROWS lines. A failed set other than the expected one, `ANCHOR MISSING`, `IDS CHANGED` or `ERROR` is a Deviation. Paste it. Docstring rows (A1-r3-4 to F1) go back to R3, and C-* rows go back to I1.
6. Full suite gives `S0 + 8 passed`, with S0's skipped count and no new failure. `python3.11 -m py_compile tests/test_agent_tools.py` exits 0.

rows.json (exact; in JSON, `\n` is a newline and `\\n` is the two source characters backslash-n):
```json
[
  {"id": "A1-r3-4", "file": "tests/test_agent_tools.py", "anchor": "and not all of them are named", "replacement": "and all of them are named"},
  {"id": "W1", "file": "tests/test_agent_tools.py", "anchor": "paragraph, at least one measured shape for", "replacement": "paragraph, all of them, for"},
  {"id": "W2", "file": "tests/test_agent_tools.py", "anchor": " That does not show that no other file PyYAML loads is\nrejected.", "replacement": ""},
  {"id": "S1", "file": "tests/test_agent_tools.py", "anchor": "`kf5_text_after_flow_on_cont`). That does not show that no other file PyYAML\nrejects passes.", "replacement": "`kf5_text_after_flow_on_cont`)."},
  {"id": "H1", "file": "tests/test_agent_tools.py", "anchor": "Item 119: the frontmatter", "replacement": "Item 119 - the frontmatter"},
  {"id": "H2", "file": "tests/test_agent_tools.py", "anchor": "\n\nItem 104: a plain value", "replacement": "\n\nItem 096: duplicate heading.\n\nItem 104: a plain value"},
  {"id": "F1", "file": "tests/test_agent_tools.py", "anchor": "and not all of them are named: for", "replacement": "and not all of them\nare named: for"},
  {"id": "C-is", "file": "tests/test_agent_tools.py", "anchor": "assert __doc__ is not None, \"module docstring missing (run without -OO)\"\n    prefix, phrase", "replacement": "assert __doc__ is None, \"module docstring missing (run without -OO)\"\n    prefix, phrase"},
  {"id": "C-lstrip", "file": "tests/test_agent_tools.py", "anchor": "if p.startswith(prefix)]", "replacement": "if p.lstrip(prefix)]"},
  {"id": "C-ne", "file": "tests/test_agent_tools.py", "anchor": "assert len(paras) == 1,", "replacement": "assert len(paras) != 1,"},
  {"id": "C-le", "file": "tests/test_agent_tools.py", "anchor": "assert len(paras) == 1,", "replacement": "assert len(paras) <= 1,"},
  {"id": "C-ge", "file": "tests/test_agent_tools.py", "anchor": "assert len(paras) == 1,", "replacement": "assert len(paras) >= 1,"},
  {"id": "C-notin", "file": "tests/test_agent_tools.py", "anchor": "assert phrase in _doc_paragraph(", "replacement": "assert phrase not in _doc_paragraph("},
  {"id": "C-flat", "file": "tests/test_agent_tools.py", "anchor": "return \" \".join(paras[0].split())", "replacement": "return paras[0]"},
  {"id": "C-split", "file": "tests/test_agent_tools.py", "anchor": "doc.split(\"\\n\\n\")", "replacement": "doc.split(\"\\n\")"},
  {"id": "C-eq1", "file": "tests/test_agent_tools.py", "anchor": "== \"Item 9: a b\"", "replacement": "!= \"Item 9: a b\""}
]
```

Expected failed ids per row (I1/R3 traces; "pins" = the 4 `test_open_class_wording_pinned` ids; P1 = `test_doc_paragraph_pick_one`; R-x = `test_doc_paragraph_pick_refuses[x]`):

| Row | Expected | Trace |
|---|---|---|
| A1-r3-4 | KILLED: [096-not-all-named] | 03 Self-check 3 |
| W1 | KILLED: [096-at-least-one] | 03 Self-check 4 |
| W2 | KILLED: [119-loads-rejected] | 03 Self-check 5 |
| S1 | KILLED: [119-rejects-passes] | 03 Self-check 6 |
| H1 | KILLED: [119-loads-rejected], [119-rejects-passes] | 03 Self-check 7: 0 paragraphs match, the helper's assert fails |
| H2 | KILLED: [096-at-least-one], [096-not-all-named] | 03 Self-check 8: 2 match, the helper's assert fails |
| F1 | SURVIVED (0 failed) | 03 Self-check 9 |
| C-is | KILLED: pins (4) | T1 |
| C-lstrip | KILLED: pins (4), P1, R-inside, R-none | T2 |
| C-ne | KILLED: pins (4), P1, R-inside, R-none, R-two | T3 |
| C-le | KILLED: R-inside, R-none | T4 |
| C-ge | KILLED: R-two | T5 |
| C-notin | KILLED: pins (4) | T6 |
| C-flat | KILLED: [096-at-least-one], [119-loads-rejected], [119-rejects-passes], P1 | T7 |
| C-split | KILLED: pins (4), P1 | T8 |
| C-eq1 | KILLED: P1 | T9 |

I1 traces:
- T1 C-is: the docstring is present, so `__doc__ is None` is False and the first assert fails in all 4 pins. The synthetic tests do not read `__doc__`.
- T2 C-lstrip: `str.lstrip(prefix)` strips a set of characters, not a prefix. This is an I1 reading, and the docs page was cut off before str methods, so it is measured here. Real docstring: none of the 11 paragraphs is made only of characters from "Item 096:" or "Item 119:", so all 11 are truthy, 11 != 1, and all pins fail. The set for "Item 9:" is {I,t,e,m,space,9,:}. P1: "Lead: x", "a\nb" and "8: c" are truthy, so 3 match and it raises. R-none: 2 match, so the message starts "2 ...", not `^0`, and the test fails. R-inside: likewise 2, so it fails. R-two: 2 match and `^2` matches, so it passes.
- T3 C-ne: on 1 match the assert fails (pins, P1). On 0 matches (R-none, R-inside) `paras[0]` raises IndexError, which `pytest.raises(AssertionError)` does not catch, so the test fails. R-two: 2 != 1, the helper returns with no raise, and the test fails.
- T4 C-le: on 1 match it passes (pins, P1). R-two: 2 <= 1 is False, AssertionError "2 ..." is raised, and the test passes. R-none and R-inside raise IndexError, so they fail. This row pins C2 (a named message, not IndexError).
- T5 C-ge: on 1 match it passes. On 0 the assert fails with "0 ...", so R-none and R-inside pass. R-two: 2 >= 1, the helper returns "Item 9: a" with no raise, and the test fails. This is the fail-open "pick the first heading" that C1 is about.
- T6 C-notin: every phrase is present, so `not in` is False in all 4 pins.
- T7 C-flat: the raw paragraph keeps its "\n". [096-at-least-one] has a break at "for\neach" (L53-L54). Both 119 phrases span L163-L165. [096-not-all-named] lies wholly on L58 ("and not all of them are named:"), so it passes. P1 gets "Item 9: a\nb", which is not "Item 9: a b". The R-* tests raise before the return, so they pass.
- T8 C-split: lines, not paragraphs. Only L36 starts "Item 096:" and only L126 starts "Item 119:" (I1 Read), so 1 match each, but the text is that one line and none of the 4 phrases is on L36 or L126. All pins fail. P1: the 1 match is "Item 9: a", which is not equal, so it fails. R-none: 0 lines, it passes. R-two: 2 lines, it passes. R-inside: 0, it passes.
- T9 C-eq1: P1 only.
- T10 anchor uniqueness in the built file. Each C-* anchor is new text, found once. Grep 2026-11-30 found no `startswith(prefix)`, `len(paras)`, `paras[0]`, `phrase in`, `Item 9` or `"Lead` in the file. The C-is anchor's first line occurs 3 times (L865, L880, new), but only the new one is followed by `\n    prefix, phrase`. The C-split anchor `doc.split("\n\n")` does not occur inside `__doc__.lower().split()` (L881). The new docstrings hold none of 03's seven anchors: no "paragraph, at least", "and not all of them are named", "Item 119: the", "Item 104:" or "kf5_". 03's Self-check 10 still holds for its seven.
- T11 ids: no row changes the collected ids, because the parametrize ids are fixed dict keys. Every C-* replacement compiles.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| D1: pin 4 phrases | Files 1 `OPEN_CLASS_PINS` (03 text word for word) |
| D2: per-paragraph pick, `split("\n\n")`, `startswith`, exactly one | Files 1 `_doc_paragraph` (moved from inline, C1); pinned by H1, H2, P1, R-*, C-split, C-lstrip, C-ne/le/ge |
| D3: no lowercasing | Files 1 (no `.lower()`); P1 and the pins match case-sensitively |
| D4: parametrized over 4 named pins | Files 1; Tests step 2 lists the ids |
| D5: full phrases | Files 1 `OPEN_CLASS_PINS` |
| D6: 115 disclaimer, "says nothing" lines, 126 r2 W rows not pinned | Expected result "Limits" (05 restates) |
| Step 1 base F0, S0 | Tests step 1 |
| Step 2 code | Files 1 (03 code, pick moved into the helper, C1); count F0 + 4 becomes F0 + 8 |
| Step 3 -OO | Tests step 3 (4 failed with the message; `doc_paragraph_pick` info only) |
| Step 4 mutants, 7 rows | Tests step 5, the first 7 rows word for word, plus C-* (C3) |
| Step 5 full suite and py_compile | Tests step 6 (S0 + 8) |
| Limits 1-3 | Expected result "Limits" |
| Missing inputs 1: `__doc__` under -OO | Tests step 3 |
| Missing inputs 2: heading 0 or 2+ | H1, H2 (real docstring); R-none, R-inside, R-two (synthetic, C1/C2) |
| Missing inputs 3: phrase edited or removed | A1-r3-4, W1, W2, S1 |
| Missing inputs 4: F0, S0 | Tests step 1 |
| Missing inputs 5: anchor count not 1 | Tests step 5 (Deviation, never edited to fit) |
| Self-check rule text vs fixtures (03 test docstring) | Unchanged docstring; S1/H1/H2/F1 as 03 |
| Self-check rows 1-13 | Tests step 5 table (rows 3-9), steps 2/3/6 (rows 1, 2, 11, 12), T10 (row 10), Expected result (row 13) |
| Removed claim 1 (why pytest keeps asserts under -O) | DROPPED: removed by R3. Not used. Step 3's `doc_paragraph_pick` -OO run is info only, for this reason |
| Fact-check "fixed" rows (12) | Folded into 03's map, which this plan uses |
| Correction sections | None in 03 |
| Rule the person follows (001 slack, tolerance, cap) | None changed, so no rule text update or request is needed |

## Guardrail tests
- Feasibility: "Item 096:" starts 1 of 11 docstring paragraphs (L36, 2026-11-30) -> `test_open_class_wording_pinned[096-*]` (`len(paras) == 1` in the helper) and H2.
- Feasibility: "Item 119:" starts 1 of 11 (L126, 2026-11-30) -> `test_open_class_wording_pinned[119-*]` and H1.
- Feasibility: synthetic pick counts 1 / 0 / 2 / 0 by construction -> P1, R-none, R-two, R-inside.
- Missing inputs: module `__doc__` -> Tests step 3 (4 failed, named message).
- Missing inputs: heading absent -> H1, R-none. Mid-paragraph mention only -> R-inside. Heading doubled -> H2, R-two. Each fails with "<n> module docstring paragraphs start with ..., not 1 (item 134)", and R-* pin that message with `^` (C2).
- Missing inputs: phrase absent -> A1-r3-4, W1, W2, S1.
- Compound checks: tests/test_agent_tools.py::_doc_paragraph, ::test_open_class_wording_pinned and ::test_doc_paragraph_pick_one. I2 pastes, whole and fenced, the output of `python3 scripts/conjuncts.py tests/test_agent_tools.py <function>` and of the same command with `--check work/134/05-build-report.md`. There is one mutant row per printed key (first cell = the key), each with the fixture it fails. Predicted keys and their rows (key loc offsets are I2's to read off the output):
  - `_doc_paragraph` `call ... :lstrip` (the comprehension `if p.startswith(prefix)`) -> C-lstrip (pins, P1, R-none, R-inside).
  - `_doc_paragraph` `cmp ... :ne` / `:le` / `:ge` (`len(paras) == 1`) -> C-ne / C-le / C-ge.
  - `test_open_class_wording_pinned` `cmp ... :is` (`__doc__ is not None`) -> C-is. `cmp ... :not-in` (`phrase in ...`) -> C-notin.
  - `test_doc_paragraph_pick_one` `cmp ... :ne` (str constant, so ne only) -> C-eq1.
  - No `test` key is predicted: each assert test and the comprehension `if` are already keyed (rule c7).
  - NOT LISTED, other-call > 0 (split, join, len, the helper call) -> hand rows C-flat (join/split flatten) and C-split (`split("\n\n")`). `len` and the helper call: none, because changing them changes every match count, the same as C-ne.
  - NOT LISTED, subscript > 0: none. `OPEN_CLASS_PINS[pin]` and `DOC_PICK_REFUSED[case]` take the parametrize keys, so a wrong key raises KeyError in every id. `paras[0]` is the only element after the `len == 1` assert.
  - NOT LISTED, int-constant > 0 (`1`, `0`): the `1` is covered by C-ne/C-le/C-ge. The `0`: none, the same reason as `paras[0]`.
  - binop, augassign: predicted 0.
  - `test_doc_paragraph_pick_refuses`: no key (see Tests step 4).
  - Any other printed key is a Deviation.
- Info rows: Tests step 3 `-k doc_paragraph_pick` under -OO is info only. No 03 text depends on it.
- Guard flags: none (no flag tuple is added or changed).
- Rule text vs fixtures (item 121), new docstrings:
  - `_doc_paragraph`: "split at empty lines" -> P1, C-split. "starts with prefix" -> R-inside, C-lstrip. "line breaks made spaces" -> P1, C-flat. "any other count fails with the count named (pinned for 0 and 2)" -> R-none, R-two, C-le, C-ge.
  - `test_doc_paragraph_pick_one`: "the one paragraph ... is returned, its line break made a space" -> C-eq1, C-flat.
  - `test_doc_paragraph_pick_refuses`: "0 or 2 ... fail with the count named" -> R-none, R-two (`^{n}`). "the prefix inside a paragraph is not a start" -> R-inside.
  - `test_open_class_wording_pinned`: as 03 Self-check.
  - No clause is silent.
- Mutant ids: A1-r3-4, W1, W2, S1, H1, H2, F1, C-is, C-lstrip, C-ne, C-le, C-ge, C-notin, C-flat, C-split, C-eq1. I2/I3 copy the count from the runner's ROWS line.

## Expected result
- tests/test_agent_tools.py: `F0 + 8 passed`, 0 failed. Suite: `S0 + 8 passed`, with S0's skipped count.
- -OO: 4 failed with `module docstring missing (run without -OO)`.
- Mutants: BASE exit 0 with F0 + 8 ids. Every row's failed set is as in the table: F1 SURVIVED and every other row KILLED. Request "Done looks like" is met: W1, W2 and A1-r3-4 are KILLED.
- conjuncts.py `--check` exits 0 for each listed function (every key covered, none unknown).
- python3.11 py_compile exits 0. One file changes outside work/ and logs/: tests/test_agent_tools.py.
- Limits (05 must restate these in plain words):
  - The test checks that 4 phrases are present. An added sentence that closes the class again (for example "These are all of them.") still passes.
  - Not pinned: the 115 copy of "rejects passes." (L123), the 8 "This says nothing about what Claude Code does with such a file." lines, and the 126 round-2 W1-W3 widenings. Removing any of them still passes.
  - Honest rewording of a pinned phrase fails the test, and the pin then has to be updated too (the assert message says so).
  - The helper's count rule is pinned for 0 and 2 only.

Log fields: FIT WITH CHANGES | 1 files planned
