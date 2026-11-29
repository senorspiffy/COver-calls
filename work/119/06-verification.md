# 06 Verification - 119
Verdict: PASS (round 1)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts

Inside it are three detached worktrees: `wt` at the head 7c96792 (unmutated suite, probe), `wtmut` at 7c96792 (mutants, -OO, named tests) and `wtbase` at the base 44a092f (base suite, probe on the unedited file). Each run has its own pyc dir (`pyc-*`, `iso-*`), and the probe/mutant scripts are in `scripts/`. Only check_handoff, check_pipeline and commit_step ran in the main checkout, because item 120's I2 is building there. No `git stash`. 7c96792 holds only 119's code (`git diff --stat 44a092f 7c96792 -- . ':!work' ':!logs'`: templates/build-plan.md 1 +, tests/test_agent_tools.py 50 lines, 46 insertions, 5 deletions).

## I1 audit (plan vs research)
04 follows 03's map step by step. Its Rule trace covers map steps 1-6, the step 3 (b) fills, D1-D4, the four D-P bullets, the guardrail bullets, all 7 Missing-inputs rows and the Removed claims. D4 is DROPPED with a reason (out of scope, request L7/L16). The texts, ids, comment line, code block and template line are copied from 03 unchanged. 04 makes two additions, both sourced and both declared as "WITH CHANGES":
- G6-G9: one mutant per conjunct. Source: templates/build-plan.md "Compound checks" line (item 114). This changes 03's `ROWS 5` to `ROWS 9`. It is a plan change made before the build, not a measured contradiction, so D-P does not send it back.
- C-OO: a measured -OO run for 03's Missing-inputs row 4 (i1 step 1a).

04's Extra research items 1-3 are information only: PyYAML spec-09-21 fixture, pytest's rewrite.py `.pyo` sharing, and no line break inside an id. None of them adds a rule or a YAML fact. None of 03's Removed claims 1-6 appears in 04 (I checked by reading: Option B, B2, B3, bn1, bn2 and Rule P are absent). Fit check: test and template only, no ccbot/config change, no $3k or 001 rule involved. Nothing unsourced.

## I2 audit (build vs plan)
I compared `git diff 44a092f 7c96792` with 04 line by line:
- CASES: 03's comment line, then `kf1_block_item_one_col`, `kp1_plain_then_key_on_open_item` and `kp2_plain_at_block_header_col`. With h = 2, `kp3_block_dedent_inside` and `kp4_block_blank_wider` follow. All are inserted after `kk2_plain_on_open_item` and match 03 step 2 character for character (`\|` → `|`). No parser function changed: the diff has hunks only at the docstring, CASES and the new test.
- Docstring (a): the "Not checked (YAML's reading not checked): ..." sentence is deleted, and the 115 paragraph now ends "...what Claude Code does with such a file."
- Docstring (b): my own flattened check (`ast.get_docstring`, `" ".join(s.split())`, comparing 03's quoted paragraph after filling `<versions>`, `<H1>` and `<H2>` with 03's own strings) gives `Item 119 paragraph (flattened) in docstring: True | docstring ends with it: True`, `YAML's reading not checked count: 2`, and the KNOWN_RE ids in the raw docstring are exactly the 5 CASES ids. No id is broken across a line (04 Extra research 3). `<versions>` = "PyYAML 6.0.1 (SafeLoader) and 6.0.3 (SafeLoader and CSafeLoader)" matches the probe header lines (6.0.1 with_libyaml False; 6.0.3 with_libyaml True).
- `KNOWN_RE` and `test_known_disagreements_named` match 03 step 3 (c) word for word and sit right after `assert "Bash" in tools`.
- templates/build-plan.md: one `+` line right after `- Compound checks:`, nothing removed, matching 03 step 6 verbatim. This is rule text and needs the person's OK in PR review.
- 05's counts and messages match my re-runs below: probe table, F0 = 200, 206, ROWS 9 failed sets and messages, C-OO, and S0 1170 → 1176.

Connectivity (re-done):
- The new test is collected and runs (206 in the file).
- `KNOWN_RE` is read by the test (G5 kills it).
- The 5 new CASES run through `test_agent_tools_parser` (`sorted(CASES)`), and the guard reads them (G4, G6-G9).
- The template line has a consumer: I1 reads it in later plans, and item 120 anchors on it.
- Every branch of the guard ends in its own failure message (C-OO, G5, G1/G4, G2/G8/G9, G3/G6/G7).
- No TODO.

05's grep reasons: the missing-data grep covers ccbot/ only and the diff touches no ccbot/ file, so that grep is correct. `tools is None and error is not None` is a guard conjunction that G6 and G7 each kill, not a default. No dataclass field and no new `>`/`<` comparison was added. Data-hole edges: not applicable (no data window). Rule the person follows (001): unchanged. Simulator/picker rule (item 062): not applicable.

## Tests re-run (output)
Step 1 probe, my own script (`scripts/probe.py`), loading tests/test_agent_tools.py from `wtbase` (unedited) and then from `wt` (head). Each run uses (i) `python3 -I -B -X pycache_prefix=<fresh>` and (ii) the user site with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX. The base and head outputs are identical apart from the pyc path and set ordering. Base output as printed:
```
run isolated yaml 6.0.1 with_libyaml False file /usr/lib/python3/dist-packages/yaml/__init__.py
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/iso-LAvZ
D3 | fm-in-_fm True | test (set(), 'indent matches no open level on frontmatter line 4 (item 106)') | SafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
D5a | fm-in-_fm True | test ({'Write', 'Read'}, None) | SafeLoader: ScannerError (mapping values are not allowed here) | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
D5b | fm-in-_fm True | test ({'Write', 'Read'}, None) | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
H1 | fm-in-_fm True | test ({'Write', 'Read'}, None) | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
H2 | fm-in-_fm True | test ({'Write', 'Read'}, None) | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
exit 0
run usersite yaml 6.0.3 with_libyaml True file /root/.local/lib/python3.13/site-packages/yaml/__init__.py
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-probe-cbNA
D3 | fm-in-_fm True | test (set(), 'indent matches no open level on frontmatter line 4 (item 106)') | SafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'}
D5a | fm-in-_fm True | test ({'Write', 'Read'}, None) | SafeLoader: ScannerError (mapping values are not allowed here) | CSafeLoader: ScannerError (mapping values are not allowed in this context)
D5b | fm-in-_fm True | test ({'Write', 'Read'}, None) | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
H1 | fm-in-_fm True | test ({'Write', 'Read'}, None) | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
H2 | fm-in-_fm True | test ({'Write', 'Read'}, None) | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
exit 0
```
This equals 05's probe table cell for cell. D3, D5 (a) and D5 (b) equal F1-F3. H-1 and H-2: every measured loader in both builds raises and the test gives {Read, Write}, which is outcome (1), so h = 2 is correct.

Mutants, my own runner (`scripts/mutants.py`, run in `wtmut`). Each before-string is asserted to match once, pytest runs with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX per row, failed ids come from junit XML, and the file is restored with a sha256 check. G1-G9 are 04's exact strings. X1-X3 are my extra probes (RI-012), not in 04:
```
G1 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-G1-3g48qnr9 | 1 failed, 205 passed in 0.22s | failed: test_known_disagreements_named [AssertionError: docstring ids != CASES ids: ['kp1_plain_then_key_on_open_item']]
G2 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-G2-3gg3p7i7 | 1 failed, 205 passed in 0.24s | failed: test_known_disagreements_named [AssertionError: kp entry expects an error: kp5_block_item_one_col]
G3 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-G3-07vgl0yv | 1 failed, 205 passed in 0.31s | failed: test_known_disagreements_named [AssertionError: kf entry expects a pass: kf5_plain_at_block_header_col]
G4 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-G4-qn5rcnha | 1 failed, 205 passed in 0.22s | failed: test_known_disagreements_named [AssertionError: docstring ids != CASES ids: ['kf1_block_item_one_col']]
G5 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-G5-ui823c2g | 1 failed, 205 passed in 0.24s | failed: test_known_disagreements_named [AssertionError: no kp/kf ids in CASES (item 119 pins kf1, kp1, kp2 until fixed)]
G6 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-G6-qyx1xa0g | 1 failed, 205 passed in 0.22s | failed: test_known_disagreements_named [AssertionError: kf entry expects a pass: kf1_block_item_one_col]
G7 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-G7-j5i2bl8a | 2 failed, 204 passed in 0.23s | failed: test_agent_tools_parser[kf1_block_item_one_col] [AssertionError: assert 'indent matches no open level on frontmatter line 4 (item 106)' == None]; test_known_disagreements_named [AssertionError: kf entry expects a pass: kf1_block_item_one_col]
G8 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-G8-oq35h_af | 2 failed, 204 passed in 0.22s | failed: test_agent_tools_parser[kp1_plain_then_key_on_open_item] [AssertionError: assert {'Read', 'Write'} == {'Read'}]; test_known_disagreements_named [AssertionError: kp entry expects an error: kp1_plain_then_key_on_open_item]
G9 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-G9-si0c9kur | 2 failed, 204 passed in 0.23s | failed: test_agent_tools_parser[kp1_plain_then_key_on_open_item] [AssertionError: assert None == 'no key on frontmatter line 4 (item 096)']; test_known_disagreements_named [AssertionError: kp entry expects an error: kp1_plain_then_key_on_open_item]
X1_no_wordbound | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-X1_no_wordbound-vxghympj | 206 passed in 0.19s | failed: NONE
X2_search | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-X2_search-j3n3j0_i | 206 passed in 0.19s | failed: NONE
X3_doc_embedded | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-X3_doc_embedded-uyqk6ryo | 206 passed in 0.18s | failed: NONE
restored sha256 5f7928db9f0aa59f7404111953e3decb9dde55b6152c56a49a811152fc09b065
ROWS 12
```
G1-G9 equal 05's kill table row for row: the same failed sets, messages and counts. That is 9 of 9 killed. The `ROWS 12` count includes my 3 extra probes, so 04's `ROWS 9` plus X1-X3.

X1 + X3 combined (word boundary removed, and `` `xkp9_embedded` `` added to the docstring): `E       AssertionError: docstring ids != CASES ids: ['kp9_embedded']`. File restored, sha256 5f7928db....

C-OO in `wtmut`, with a fresh prefix that no -O run had used:
```
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-119-r1-idhb6fts/pyc-OO-VOXf 2
E       AssertionError: module docstring missing (run without -OO)
E       assert None is not None
tests/test_agent_tools.py:812: AssertionError
========================= 1 failed, 1 warning in 0.10s =========================
```

Full suite, base and head run in parallel in their own worktrees, each with a fresh pyc dir:
```
wtbase 44a092f: True .../pyc-base-v0K2
1170 passed, 1 skipped in 262.40s (0:04:22)
wt 7c96792: True .../pyc-suite-e2fk
1176 passed, 1 skipped in 268.77s (0:04:28)
```
1170 + 6 (3 + h + 1 with h = 2) = 1176, which equals 05's S0 and step 5 lines.

Named tests in `wtmut`:
```
PASSED tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator
PASSED tests/test_pipeline_check.py::test_rules_branch_template_line[templates/build-plan.md]
PASSED tests/test_pipeline_check.py::test_rules_branch_template_line[templates/build-report.md]
PASSED tests/test_pipeline_check.py::test_added_rule_template_line
4 passed in 1.33s
```
Oldest Python: `tests/test_safety.py::test_every_py_compiles_on_oldest_python` → `1 passed in 0.22s` (python3.11 at /usr/bin; no python3.10 on PATH). `python3.11 -m py_compile tests/test_agent_tools.py` → ok.

check_handoff (`python3 scripts/check_handoff.py 119`, in both the main checkout and `wt`, exit 0):
```
sources count (unique URLs in 01-research.md): 3
fact-check rows: 62
totals line: 62 rows -> 52 as-is, 4 fixed, 6 removed
PASS
```

BUG guardrail (step 3):
- The fix is in place: all 5 measured disagreements are CASES pins and are named in the docstring, and the stale "Not checked" sentence is gone.
- The prevention guardrail is in place: `test_known_disagreements_named` checks it, and the template's "Info rows" line covers the process side.
- It would have caught the original error. I put the base's (115-era) module docstring back into the head file in `wtmut` (`scripts/orig.py`), restored by sha256. That docstring calls D5 (a)/(b) "Not checked" and names no ids. The guard fails:
```
E       AssertionError: docstring ids != CASES ids: ['kf1_block_item_one_col', 'kp1_plain_then_key_on_open_item', 'kp2_plain_at_block_header_col', 'kp3_block_dedent_inside', 'kp4_block_blank_wider']
1 failed, 205 passed in 0.23s
restored 5f7928db9f0aa59f7404111953e3decb9dde55b6152c56a49a811152fc09b065
```
- Limit: the guard checks that pinned shapes are documented. It cannot find a shape nobody probed. That part is the template rule, which needs the person's OK.

RI-001 feasibility re-run:
- Selector: `grep -cE '\bk[pf][0-9]'` over wtbase/tests/*.py gives 0 hits in every file. After the build there are 5 ids, both in CASES and in the docstring. The guard fails on 0 (G5).
- Real tree: the 7 agent files have `---` on L1 and L5. Their 21 L2-L4 lines give 0 matches for `grep -P '^([ \t-]|[A-Za-z]+: *[|>])'`. This equals 03 F8 and 04's "0 of 21".

RI-002 restore-a-default mutation: not applicable. This item removes no default; its diff touches no ccbot/ value path.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 44a092f 7c96792`: templates/build-plan.md, tests/test_agent_tools.py; no ccbot/, config/ or data/ file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-002, RI-006, RI-008, RI-009, RI-010, RI-012, RI-014, RI-015
- RI-001 (ESCALATED): I re-measured the selector count (0 before, 5 after) and the real tree (0 of 21). The guard fails on an empty set (G5 killed).
- RI-002 (GUARDED; 119 is a near miss): no verdict is assumed. H-1/H-2 are pinned only after outcome (1), which I re-measured in both builds. A missing docstring fails closed (C-OO) and 0 ids fails closed (G5). No default was removed, so there is no restore mutation.
- RI-006 (GUARDED): the kill-table row count is printed by the runner (`ROWS 12` = 9 + 3 extra, printed); 05's `ROWS 9` row set equals my G1-G9.
- RI-008 (GUARDED): the python3.11 compile test passed; python3.10 is not on PATH.
- RI-009 (GUARDED): my own mkdtemp dir; worktrees are inside it; no stash; the main checkout was not switched or tested in.
- RI-010 (GUARDED): this file has the two fields, and the log line is written with `--log`.
- RI-012 (GUARDED): this is not an error/reply classifier. The guard compares two id lists. Still, X1 (no `\b`) and X2 (`search` for `fullmatch`) survive, because no repo text holds an embedded id. X1 + X3 shows that the one failure the anchors prevent is fail-closed: the guard errors with `['kp9_embedded']` and never gives a false pass. Not a FAIL; flagged for A1 (07 item 3), with the same precedent as 118/07 item 3.
- RI-014 (OPEN): no check_pipeline or git path changed.
- RI-015 (GUARDED): every probe, mutant, -OO and suite run had PYTHONDONTWRITEBYTECODE=1 and a fresh prefix. The `True <pyc dir>` lines are pasted above, and the -OO prefix was new.
- RI-003, RI-004/005, RI-007, RI-011 and RI-013 do not apply: no calendar, worked example, scope, merge base or realtest path. 03's expected counts were confirmed by running them.

## Pipeline line (step 2)
check_pipeline line: `119: awaiting A1 (FULL)`

## Sent back / sent to Audit
Sent to Audit: work/119/07-audit-task.md. Not sent back.
