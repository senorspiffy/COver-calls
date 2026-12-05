# 04 Build plan - 119
Fit verdict: FIT WITH CHANGES

I1 has no shell, so it ran no test, PyYAML call or git command. Repo facts were read with Read/Grep on 2026-11-28 and are cited as path:line. Built on branch daily-fixes/2026-11-28, on top of PR #41 (RULES BRANCH). This is the first of 119, 120, 121, 122, 123.

Recurring issues checked (item 013; logs/recurring-issues.md read first):
- RI-001 (ESCALATED): the only selector is `KNOWN_RE` over CASES keys and the module docstring. Its count is 0 today (03 Self-check 7, Grep `\bk[pf]\d` in tests/, 0 hits; I1 Grep 2026-11-28 agrees, no CASES key at L501-L769 matches) and 3 + h after the build. The guard fails on 0 (`assert pinned`, mutant G5), so an empty set can never pass. The real-tree count (0 of 21 frontmatter lines, 03 F8) does not change, because there is no parser change.
- RI-002 (GUARDED; this item is a near miss, not counted): no verdict is assumed. H-1/H-2 are pinned only with a measured outcome (1). A missing docstring (-OO) or 0 ids fails closed. Change 2 below adds the measured -OO run.
- RI-014 (OPEN): no check_pipeline or git path is touched. Not applicable.
- RI-006 (GUARDED; occurrence 2 today was a mutant table, item 122): the kill table row count is the runner's printed `ROWS n` line, never typed by hand. This plan changes it from 5 to 9 (change 1), and 05 pastes the runner's line.
- RI-015 (GUARDED): every probe, mutant and -OO run uses PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, and 05 pastes the `True <pyc dir>` line. Extra research 2 shows why the fresh prefix matters here: pytest reads a cached rewritten pyc even when bytecode writing is off.
- RI-012 (GUARDED): ids are read with an anchored regex and `fullmatch` on CASES keys. Both mismatch directions have a mutant (G1, G4).
- RI-004/RI-005: every expected count and message below is re-derived from the 03 code (Tests and checks, Guardrail tests).
- RI-010 (GUARDED): the orchestrator writes every log line. This plan's last line holds the field text only.
- RI-003, 007, 008, 009, 011 and 013 were checked and do not apply: no calendar, scope, Python-version syntax, branch, merge-base or realtest path is involved. The new code is plain 3.10 syntax with no nested f-string quotes.

## Fit check
- Account and strategy: test and template only. There is no ccbot/ or config/ change, so no $3k limit or 001 rule applies. No rule the person follows (slack, tolerance, cap) changes.
- Existing code: no test in tests/test_agent_tools.py reads the module `__doc__` (I1 Grep `__doc__|Item 115`: only docstring lines L95 and L105 match). The new paragraph and the deleted sentence therefore break no existing test. `test_agent_tools_parser` (L772-L782) uses `sorted(CASES)`, so the new keys only add parametrized cases. `_fm` (L477-L478) keeps whitespace-only lines, which H-2 needs.
- Template: tests/test_pipeline_check.py L6059-L6064 (`test_rules_branch_template_line`) and L6822-L6828 (`test_added_rule_template_line`) pin the RB and T-117 lines under `## Files to create/change`, and require T-117 right after RB. Step 6 adds a line under `## Guardrail tests`, after the `- Compound checks:` line, so neither test is affected.
- Branch order: item 120 also adds a template line (work/120/request.md L12). 119 builds first. I2 finds the anchor by the text `- Compound checks:`, never by line number. 120's I1 places its own line once 119's line exists.
- Why "WITH CHANGES": the plan adds two things to 03's map. 03 fixes "5 rows (`ROWS 5`)" and "G1-G5" word for word. These additions are I1 plan changes made before the build, not measured contradictions (D-P):
  1. Mutants G6-G9, one per conjunct of the guard's kp and kf checks (the "Compound checks" line of templates/build-plan.md, item 114). G2 and G3 each flip both conjuncts at once, so they do not show that each conjunct is needed. The kill table becomes `ROWS 9`.
  2. A measured -OO run (C-OO) as the absent-case check for the module `__doc__` input (03 Missing inputs row 4; i1 step 1a). 03 states the result ("module docstring missing (run without -OO)") but plans no run that shows it.

## Extra research (with sources)
1. PyYAML's own error fixture contains both H shapes, in dash form. I1 fetched tests/data/spec-09-21.data as base64 and decoded it by hand: `LSB8CiAgCiB0ZXh0Ci0gPgogIHRleHQKIHRleHQKLSB8MQogdGV4dAo=` = `"- |\n  \n text\n- >\n  text\n text\n- |1\n text\n"`. The paired .error file reads: "A leading all-space line must not have too many spaces." / "A following text line must not be less indented." / "The text is less indented than the indicated level." Item 1 has the H-2 form (a 2-space blank line, then content at column 1). Item 2 has the H-1 form (content at column 2, then at column 1). Limits: the file is one document, so it shows that loading raises an error, not that each listed error occurs. It also uses the dash form, not 03's key form. This is information only. Step 1's measurement alone decides outcome (1), (2) or (3). Sources: https://android.googlesource.com/platform/external/python/pyyaml/+/e8f3d677c6827505d6a69d540c55a88927e9fb1d/tests/data/spec-09-21.error and the `.data?format=TEXT` URL at the same path (WebFetch 2026-11-28).
2. pytest bytecode and docstrings under -OO. These lines from src/_pytest/assertion/rewrite.py (main) are quoted verbatim:
   - `PYC_EXT = ".py" + ((__debug__ and "c") or "o")`
   - In exec_module, `co = _read_pyc(fn, pyc, state.trace)` runs whatever the value of `write = not sys.dont_write_bytecode` ("even if we're in a read-only directory, I'm going to check for a cached pyc").
   - `get_cache_dir` uses `sys.pycache_prefix` when it is set.
   - `_rewrite_test` compiles with `compile(tree, strfn, "exec", dont_inherit=True)`, with no `optimize=` argument, so the interpreter's -OO level applies.

   Two consequences:
   - An -O run and an -OO run share the `.pyo` tail. A later -OO run would read a cached rewritten `.pyo` from an -O run (docstring kept), and the guard would pass with the docstring present. The -OO run therefore needs a fresh PYTHONPYCACHEPREFIX, not only PYTHONDONTWRITEBYTECODE (RI-015).
   - With the default optimize level, a fresh -OO compile drops the module docstring, so `__doc__` is None. Rewritten asserts run as explicit checks, so the guard fails with its own message. This is a prediction from the source, and check C-OO measures it.

   Source: https://raw.githubusercontent.com/pytest-dev/pytest/main/src/_pytest/assertion/rewrite.py (WebFetch 2026-11-28).
3. Edge case R3 missed: wrapping. `named` comes from `KNOWN_RE.findall(__doc__)` on the raw docstring, which is not flattened. If a wrap splits a backticked id across a newline, the guard reads a truncated id and fails. That fails closed, but the build would fail for no real reason. Rule for I2: no line break inside any kp/kf id. The longest one with its backticks and comma, `` `kp1_plain_then_key_on_open_item`, ``, is 35 characters and fits the docstring's lines of about 76 columns.

## Files to create/change
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <path>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines (k = 0 only when every base gives 0; with two or more bases a clean `git merge-tree` result decides); a `not computed` line means keep the old code; never compare a branch's text with HEAD's (item 117).
This plan needs neither command, because it compares no other branch's text.

Order: step 1 (probe, scratch only), then base counts F0 and S0, then steps 2, 3, 4, C-OO, 5 and 6. Stop rules are as in 03 D-P.

1. **Scratch only (no repo file): probe.** Exactly as 03 map step 1: five texts and two runs, (i) `python3 -I -B -X pycache_prefix=<scratch>/iso` (system 6.0.1) and (ii) the user site (6.0.3) with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX. Output: a probe table in 05, and h. The D3/D5 expectations and the H outcome table are 03 D-P's, unchanged.
2. **tests/test_agent_tools.py** (planned file 1 of 2)
   - CASES. Anchor: the line that starts `"kk2_plain_on_open_item": (` (now L768), just before the closing `}`. Add the 03 step 2 comment line and the entries `kf1_block_item_one_col`, `kp1_plain_then_key_on_open_item` and `kp2_plain_at_block_header_col`. Add `kp3_block_dedent_inside` and `kp4_block_blank_wider` only for outcome (1). The text is exactly 03 step 2's, with each `\|` written as `|`. No parser function changes.
   - Module docstring:
     - (a) Delete from "Not checked (YAML's reading not checked):" (L108) to the end of the Item 115 paragraph ("…`    t` / `  m`).", L112), so the paragraph ends "…This says nothing about what Claude Code does with such a file."
     - (b) Append 03's "Item 119" paragraph as the last paragraph, before the closing `"""`. Fill `<versions>` from the step 1 printout. Fill `<H1>`/`<H2>` only for outcome (1). Wrap to the existing width, with no break inside an id (Extra research 3).
   - Test. Anchor: the last line of `test_agent_tools_parser`, `assert "Bash" in tools` (now L782). After it, add `KNOWN_RE` and `test_known_disagreements_named`, exactly as in 03's step 3 (c) code block.
3. **templates/build-plan.md** (planned file 2 of 2). Under `## Guardrail tests`, directly after the line that starts `- Compound checks:`, add 03 step 6's line verbatim:
   `- Info rows: <probe info row> → the 03 text or fixture it supports; a measured result that contradicts text 03 fixed word for word (a docstring, a label, a count) is a Deviation that sends 03 back to R3, the same as a fixture mismatch (item 119)`
   This is rule text, so it needs the person's OK in PR review. 05 and the PR description say so. Nothing else in the file changes.

## Tests and checks
Every run uses PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX. 05 pastes the `True <pyc dir>` line.
- Base: before step 2, I2 runs `pytest tests/test_agent_tools.py` and `pytest`. Those pytest lines give F0 and S0, because 116-118 share the branch.
- After step 2: `pytest tests/test_agent_tools.py` → `F0 + 3 + h passed`, 0 failed.
- After step 3: `F0 + 4 + h passed`. Using `ast.get_docstring`, flattened with `" ".join(s.split())` on both sides, 05 shows three things:
  - the Item 119 paragraph equals the filled 03 text;
  - "YAML's reading not checked" occurs 2 times;
  - each kp/kf id occurs once.
- Mutants (step 4). Each runs on a scratch copy as an exact before → after string. The runner asserts each before-string matches once, restores the file with a sha256 check, and takes the failed ids from junit XML. G1-G5 are exactly as in 03 map step 4. I1 adds G6-G9, one per conjunct (each `->` is one exact replacement):
  - G6 isolates the kf conjunct `tools is None`.
    - Before: `"kf1_block_item_one_col": (_fm("hooks:", "- |", " x", TOOLS), None,`
    - After: `"kf1_block_item_one_col": (_fm("hooks:", "- |", " x", TOOLS), {"Read", "Write"},`
    - Expected: 1 failed (the guard), message `kf entry expects a pass: kf1_block_item_one_col`. The parser case passes: its want_error is INDENT(4), so tools are not compared (L776-L778).
  - G7 isolates the kf conjunct `error is not None`.
    - Before: `"kf1_block_item_one_col": (_fm("hooks:", "- |", " x", TOOLS), None, INDENT.format(4)),`
    - After: `"kf1_block_item_one_col": (_fm("hooks:", "- |", " x", TOOLS), None, None),`
    - Expected: 2 failed. The guard fails (`kf entry expects a pass: kf1_block_item_one_col`), and so does `test_agent_tools_parser[kf1_block_item_one_col]` (INDENT(4) != None).
  - G8 isolates the kp conjunct tools == {Read, Write}.
    - Before: `"kp1_plain_then_key_on_open_item": (_fm("hooks:", "-", " b", " c: d", TOOLS), {"Read", "Write"}, None),`
    - After: `"kp1_plain_then_key_on_open_item": (_fm("hooks:", "-", " b", " c: d", TOOLS), {"Read"}, None),`
    - Expected: 2 failed. The guard fails (`kp entry expects an error: kp1_plain_then_key_on_open_item`), and so does `test_agent_tools_parser[kp1_plain_then_key_on_open_item]` ({Read, Write} != {Read}).
  - G9 isolates the kp conjunct error is None.
    - Before: the same line as G8.
    - After: `"kp1_plain_then_key_on_open_item": (_fm("hooks:", "-", " b", " c: d", TOOLS), {"Read", "Write"}, NO_KEY.format(4)),`
    - Expected: 2 failed. The guard fails (`kp entry expects an error: kp1_plain_then_key_on_open_item`), and so does `test_agent_tools_parser[kp1_plain_then_key_on_open_item]` (None != NO_KEY(4)).

  Each row's passed count is `F0 + 4 + h − <failed>`. The runner prints the total as `ROWS 9`. A different failed set or message is a Deviation, reported with the run output. 0 failed on any row means stop: G6-G9 go back to I1, G1-G5 go back to R3.
- C-OO, the measured absent-case check for the module `__doc__`. Run `python3 -OO -m pytest -p no:cacheprovider "tests/test_agent_tools.py::test_known_disagreements_named"` with a fresh PYTHONPYCACHEPREFIX that no -O run has used. Expected: 1 failed, message `module docstring missing (run without -OO)` (03 Missing inputs row 4). Any other result contradicts text 03 fixed, so it is a Deviation, and 03 goes back to R3 (D-P). 05 pastes the full pytest line.
- Step 5: `pytest` → `S0 + 4 + h passed, 1 skipped`, and `test_no_shell_agents_leave_commands_to_orchestrator` passes.
- Step 6: 05 shows `git diff templates/build-plan.md` with one `+` line and no `-` lines. `test_rules_branch_template_line[templates/build-plan.md]` and `test_added_rule_template_line` pass.
- Where python3.11 is available, `python3.11 -m py_compile tests/test_agent_tools.py` runs clean (RI-008).

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Map step 1: probe, 5 texts, 2 runs, env-check line | Files 1; Tests "Base" runs after it |
| Map step 2: 3 + h CASES entries, comment line, no parser change | Files 2, CASES bullet; Tests "After step 2" |
| Map step 3 (a): delete the stale "Not checked" sentence | Files 2, docstring (a); Tests "After step 3" (label count 2) |
| Map step 3 (b): Item 119 paragraph with fills | Files 2, docstring (b); Tests "After step 3" (flattened equality); Extra research 3 (no break inside an id) |
| Map step 3 (c): KNOWN_RE + test_known_disagreements_named | Files 2, Test bullet; Tests G1-G9, C-OO |
| Map step 4: G1-G5, `ROWS 5` | Tests, mutants: G1-G5 unchanged; I1 changes ROWS to 9 (Fit check, change 1) |
| Map step 5: full suite S0 + 4 + h, 1 skipped | Tests "Step 5" |
| Map step 6: template line, person's OK | Files 3; Tests "Step 6" |
| Step 3 (b) `<versions>`, `<H1>`, `<H2>` fills | Files 2, docstring (b) |
| D1 (option A, no parser change) | Files 2 ("No parser function changes"); Fit check |
| D2 (fixed ids kf1, kp1, kp2, kp3, kp4; gaps allowed) | Files 2, CASES bullet |
| D3 (H-1, H-2 measured; outcome table) | Files 1; Files 2 (kp3/kp4 only for outcome (1)) |
| D4 (labels at L46-L49 and L63-L67 not touched) | DROPPED: out of scope (request L7, L16). Tests "After step 3" checks that both stay (count 2). Left to A1 as a follow-up |
| D-P bullet 1 (probe runs first; inputs never edited) | Files, "Order" line; Files 1 |
| D-P bullet 2 (D3/D5 must equal F1-F3, else back to R3) | Files 1 |
| D-P bullet 3 (H outcome table (1)/(2)/(3)) | Files 1; Files 2 |
| D-P bullet 4 (a contradiction of 03-fixed text → back to R3) | Tests: C-OO and mutant rows; Files 3 (made a template rule) |
| Prevention guardrail bullets 1-3 (pins named; info rows have expectations; no completeness claim) | Files 2 (the 03 text keeps the disclaimer sentences); Files 3; G1-G9 |
| Missing inputs: H verdicts | Files 1 (outcome (3) or no output → stop) |
| Missing inputs: CSafeLoader absent in run (i) | Files 1 ("not measured (CSafeLoader absent, 6.0.1)") |
| Missing inputs: `<versions>` not printed | Files 2, docstring (b): stop; a version is never guessed |
| Missing inputs: module `__doc__` under -OO | Tests C-OO (I1 addition) |
| Missing inputs: 0 kp/kf ids | Tests G5 |
| Missing inputs: base counts F0/S0 | Tests "Base" |
| Missing inputs: Claude Code's YAML reader | Files 2: the disclaimer stays |
| Removed claims 1-6 | DROPPED: removed by R3. None appears in this plan as a rule or a YAML fact |
| Correction sections | None in 03 (the fact-check "fixed" rows are folded into the map) |

## Guardrail tests
- Feasibility: KNOWN_RE selector (0 ids on 2026-11-28 by Grep; 3 + h after the build) → `test_known_disagreements_named` `assert pinned`, plus G5 (1 failed, "no kp/kf ids").
- Feasibility: real-tree frontmatter shapes, 0 of 21 lines (03 F8, dated 2026-11-28). Information only: there is no parser change, so no rule filters on it.
- Missing inputs: module `__doc__` → C-OO (1 failed, "module docstring missing (run without -OO)").
- Missing inputs: kp/kf ids absent → G5.
- Missing inputs: H verdicts or `<versions>` absent → the stop rules in Files 1 and 2 (no test; probe output).
- Compound checks, tests/test_agent_tools.py `test_known_disagreements_named` (new; line numbers come from the build):
  - `__doc__ is not None`: C-OO.
  - `pinned` non-empty: G5.
  - `named == pinned`: G1 (docstring → CASES) and G4 (CASES → docstring).
  - kp `(tools, error) == ({Read, Write}, None)`: G8 (tools) and G9 (error); G2 changes both parts.
  - kf `tools is None and error is not None`: G6 (tools) and G7 (error); G3 changes both parts.
  - The `c.startswith("kp")` branch is covered by G2 and G3, since each moves a case to the other branch.
  - No conjunct is equivalent.

## Expected result
- tests/test_agent_tools.py: `F0 + 4 + h passed` (for example, F0 = 200 and h = 0 give 204). The docstring names kf1, kp1 and kp2 (plus kp3/kp4 for outcome (1)) with the measured versions. The stale sentence is gone. "YAML's reading not checked" occurs 2 times.
- The kill table has `ROWS 9`. G1-G5 each give 1 failed with 03's messages; G6 gives 1 failed; G7-G9 each give 2 failed, as listed above. C-OO gives 1 failed with the -OO message.
- Suite: `S0 + 4 + h passed, 1 skipped`. The real tree does not change.
- templates/build-plan.md gains one line (Info rows), pending the person's OK in PR review. Item 120 then anchors on its text.

Log fields: FIT WITH CHANGES | 2 files planned
