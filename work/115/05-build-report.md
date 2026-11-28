# 05 Build report - 115
Scratch dir: /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-115-r1-cbpvl959

Base: c863bf0 (daily-fixes/2026-11-27, stacked on PR #40, a RULES BRANCH; 114 9849015, 117 and 116 c863bf0 on HEAD). During the build HEAD moved to 155dd9a (I1 118, work/118 only); `git diff --stat c863bf0 HEAD -- . ':!work' ':!logs'` is empty, so B still holds. Mutants ran only in the worktree `wt` (`git worktree add --detach`, at c863bf0) inside the scratch dir above, with the post-T4 tests/test_agent_tools.py copied in. No `git stash`; the main checkout was not switched; no other item's file was touched. No brokerage connection (test-only item).

## Changes made (file: what changed)
- tests/test_agent_tools.py (the only repo file):
  - `NO_CONT = "line indented under a quoted, flow or comment-ended value on frontmatter line {} (item 115)"` added after `MAP_ITEM`.
  - 19 CASES added after `sc8_item_then_one_col`, word for word from 03 step 1 / 04 Files 1: nc1-nc8, oc1-oc3, pp1-pp6, kk1, kk2 (ids, `_fm(...)` texts and expectations as given). Every CASES line is at most 113 columns.
  - `_frontmatter_error`: docstring item list now ends `111, 115)`; `cont = True` after `last_open = {}`; the body from `ind = len(line) - ...` to the `prev_open = ...` line replaced by 03's "Step 3 code" block, word for word (the replacement script asserted each anchor matched exactly once), with `elif t:` / `cont = False` paired with `if t and not t.startswith("#"):`. `_node`, `_field`, the 096 check, tab/quote/flow checks and the block skip unchanged. No `.get(`, `setdefault` or default added.
  - Module docstring: in the "Item 111" paragraph, "Known passes of files PyYAML rejects ... after a flow scalar item." deleted, so it ends "...This says nothing about what Claude Code does with such a file."; new "Item 115" paragraph after it (blank line between, as the other paragraphs), 03's text word for word with I1's one-word change "That is a closed quoted or flow value" and `<versions>` = "PyYAML 6.0.1 and 6.0.3" (T2 printed 6.0.1 and 6.0.3). Wrapped at 77 columns without splitting any backtick span.

File counts:
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
1
```
`git diff --stat`: `tests/test_agent_tools.py | 74 ++++++++++++++++++++++++++++++++++++++++++-----`, `1 file changed, 66 insertions(+), 8 deletions(-)`.

## Connectivity check
- [x] every new function/rule is used: no new function. `NO_CONT` is returned by the new continuation check and read by nc1-nc6. The 19 CASES run through `test_agent_tools_parser` (`sorted(CASES)`; T3 200 passed). `cont`, `parent` and the C clear are each read in the same loop and each pinned by a mutant (N1-N8, P1-P7, C1-C4, K1-K5; T5).
- [x] every input has a source, every output has a consumer: each CASE's input is its `_fm(...)` text; its expected error or tool set is asserted. The probe and kill tables below are for I3 (re-run, must match) and A1.
- [x] every branch ends in a defined result: the continuation branch returns VALUE, NO_CONT or goes on; the structure branch returns SEQ_LEVEL/NO_KEY/MAP_ITEM/INDENT or sets `prev`/`cont`; `elif t:` clears `cont`; blank lines fall through (nc8). An empty stack skips C/P (`elif stack:`; C4 crash shows the guard is load-bearing). The mutant runner exits 2 on a before-string count other than 1, and asserts on a failed restore; neither happened.
- [x] no leftover TODOs or unused files: `git diff -U0 | grep -c TODO` → 0. Probe, runner and plugin are in the scratch dir only.
- Missing-data grep (`grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/`): 38 hits, all existing; the diff touches no ccbot/ file, so none is new or changed. On the diff itself, `git diff -U0 tests/test_agent_tools.py | grep -E '^\+' | grep -cE "\.get\(|setdefault|fillna|or 0|else 0|is not None and|: float = "` → 0. The two patterns the grep can't see (014): no dataclass field added; no new `>`/`<` comparison (the only `>` in the changed block, `ind > prev[0]` and `stack[-1] > ind`, are existing lines on ints). `parent is not None` is used because the parent can be 0 (P7 pins it), not to default a value. `kind[...]`, `last_open[...]`, `stack[-2]` are read with `[]`: P6 (IndexError) and K5 (KeyError) show they fail loudly.
- Feasibility numbers (04 Guardrail tests), measured: 19 new CASES, 11 error + 8 pass; BASE with step 1 only `11 failed, 189 passed` on exactly nc1-nc6, oc1, pp1-pp3, kk1 (T1); file total 200 (T3); 0 of the 181 earlier tests change (all inside `200 passed`); real tree `test_no_shell_agents_leave_commands_to_orchestrator` → `1 passed in 0.02s` (T6).

## Test output (pasted, not summarized)
T0 base, before any edit, at c863bf0. `python3 -m pytest -q`, last line:
```
1141 passed, 1 skipped in 110.72s (0:01:50)
```
B = 1141 passed, 1 skipped (no red line at base). `python3 -m pytest -q tests/test_agent_tools.py` → `181 passed in 0.12s`, equal to 04 (no Deviation).

T1, after step 1 only (`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-T1-... PYTHONPATH=<scratch>/tools python3 -m pytest -q -p no:cacheprovider -p killplug tests/test_agent_tools.py`):
```
11 failed, 189 passed in 0.23s
```
Failed ids from the hook (`item.nodeid`, `call.excinfo.type.__name__`), as printed:
```
kk1_plain_on_map_level AssertionError
nc1_quoted_item_then_plain AssertionError
nc2_comment_item_then_plain AssertionError
nc3_flow_item_then_plain AssertionError
nc4_quoted_key_then_plain AssertionError
nc5_comment_continuation_then_plain AssertionError
nc6_comment_line_then_plain AssertionError
oc1_item_after_indented_value AssertionError
pp1_key_on_plain_level AssertionError
pp2_nested_key_on_plain_level AssertionError
pp3_key_on_plain_under_open_item AssertionError
```
Exactly nc1-nc6, oc1, pp1, pp2, pp3, kk1, as 04 T1.

T2, PyYAML probe (after T1, before step 3; information only). The probe (`<scratch>/tools/probe.py`) loads the post-T1 file, takes each fixture's lines between the `---` lines (TOOLS included) and the five info rows, and loads them with SafeLoader, and CSafeLoader when `yaml.__with_libyaml__`. Runs: (i) `python3 -I -B -X pycache_prefix=<scratch>/iso-vh3suoon probe.py isolated <file>`; (ii) `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-probe-ba6b9met python3 probe.py usersite <file>`.

| Fixture | Test (post-T1 parser) | Expected YAML | 6.0.1 SafeLoader (pure, `-I`) | 6.0.1 CSafeLoader | 6.0.3 SafeLoader | 6.0.3 CSafeLoader (libyaml) | Match |
|---|---|---|---|---|---|---|---|
| nc1 | {Read, Write} | raise | ParserError (expected <block end>, but found '<scalar>') | not measured (CSafeLoader absent, 6.0.1) | ParserError (same) | ParserError (did not find expected key) | yes |
| nc2 | {Read, Write} | raise | ParserError (expected <block end>, but found '<scalar>') | not measured (CSafeLoader absent, 6.0.1) | ParserError (same) | ParserError (did not find expected key) | yes |
| nc3 | {Read, Write} | raise | ParserError (expected <block end>, but found '<scalar>') | not measured (CSafeLoader absent, 6.0.1) | ParserError (same) | ParserError (did not find expected key) | yes |
| nc4 | {Read, Write} | raise | ParserError (expected <block end>, but found '<scalar>') | not measured (CSafeLoader absent, 6.0.1) | ParserError (same) | ParserError (did not find expected key) | yes |
| nc5 | {Read, Write} | raise | ParserError (expected <block end>, but found '<scalar>') | not measured (CSafeLoader absent, 6.0.1) | ParserError (same) | ParserError (did not find expected key) | yes |
| nc6 | {Read, Write} | raise | ParserError (expected <block end>, but found '<scalar>') | not measured (CSafeLoader absent, 6.0.1) | ParserError (same) | ParserError (did not find expected key) | yes |
| nc7 | {Read, Write} | load | loads {'hooks': ['a#c b'], ...} | not measured (CSafeLoader absent, 6.0.1) | same | same | yes |
| nc8 | {Read, Write} | load | loads {'description': 'x\ny', ...} | not measured (CSafeLoader absent, 6.0.1) | same | same | yes |
| oc1 | {Read, Write} | raise | ParserError (expected <block end>, but found '-') | not measured (CSafeLoader absent, 6.0.1) | ParserError (same) | ParserError (did not find expected key) | yes |
| oc2 | {Read, Write} | load | loads {'hooks': {'a': [{'x': {'y': 'z'}}, 'w']}, ...} | not measured (CSafeLoader absent, 6.0.1) | same | same | yes |
| oc3 | {Read, Write} | load | loads {'hooks': {'a': ['b', 'y']}, ...} | not measured (CSafeLoader absent, 6.0.1) | same | same | yes |
| pp1 | {Read, Write} | raise | ScannerError (mapping values are not allowed here) | not measured (CSafeLoader absent, 6.0.1) | ScannerError (same) | ScannerError (mapping values are not allowed in this context) | yes |
| pp2 | {Read, Write} | raise | ScannerError (mapping values are not allowed here) | not measured (CSafeLoader absent, 6.0.1) | ScannerError (same) | ScannerError (mapping values are not allowed in this context) | yes |
| pp3 | {Read, Write} | raise | ScannerError (mapping values are not allowed here) | not measured (CSafeLoader absent, 6.0.1) | ScannerError (same) | ScannerError (mapping values are not allowed in this context) | yes |
| pp4 | {Read, Write} | load | loads {'a': 'b c', ...} | not measured (CSafeLoader absent, 6.0.1) | same | same | yes |
| pp5 | {Read, Write} | load | loads {'hooks': {'a': 'b', 'c': 'd'}, ...} | not measured (CSafeLoader absent, 6.0.1) | same | same | yes |
| pp6 | {Read, Write} | load | loads {'hooks': [{'b': 'c'}], ...} | not measured (CSafeLoader absent, 6.0.1) | same | same | yes |
| kk1 | {Read, Write} | raise | ScannerError (could not find expected ':') | not measured (CSafeLoader absent, 6.0.1) | ScannerError (same) | ScannerError (could not find expected ':') | yes |
| kk2 | {Read, Write} | load | loads {'hooks': ['b'], ...} | not measured (CSafeLoader absent, 6.0.1) | same | same | yes |
| info D5 (a) | {Read, Write} | info | ScannerError (mapping values are not allowed here) | not measured (CSafeLoader absent, 6.0.1) | ScannerError (same) | ScannerError (mapping values are not allowed in this context) | info |
| info D5 (b) | {Read, Write} | info | ParserError (expected <block end>, but found '<scalar>') | not measured (CSafeLoader absent, 6.0.1) | ParserError (same) | ParserError (did not find expected key) | info |
| info `  m: x` | {Read, Write} | info | ParserError (expected <block end>, but found '<block mapping start>') | not measured (CSafeLoader absent, 6.0.1) | ParserError (same) | ParserError (did not find expected key) | info |
| info D3 `- \|` / ` x` | INDENT(4) | info | loads {'hooks': ['x\n'], ...} | not measured (CSafeLoader absent, 6.0.1) | same | same | info |
| info_kk_hash | {Read, Write} | info | ScannerError (could not find expected ':') | not measured (CSafeLoader absent, 6.0.1) | ScannerError (same) | ScannerError (could not find expected ':') | info |

Rule D-P: 11 raise (nc1-nc6, oc1, pp1-pp3, kk1) and 8 load (nc7, nc8, oc2, oc3, pp4-pp6, kk2) in every loader of both interpreters; 6.0.1 and 6.0.3 agree on every fixture. No mismatch with 03, so no stop and no send-back to R3. Probe inputs, loaders and versions were not edited. Info rows: D5 (a) and (b) are rejected by both builds, so the docstring's "Not checked" holes are files PyYAML rejects that the test passes (A1 follow-up candidate, 03 D5). info_kk_hash raises in both, matching I1's prediction (Extra research 2).

Output (i), as printed:
```
run isolated yaml 6.0.1 with_libyaml False file /usr/lib/python3/dist-packages/yaml/__init__.py dont_write_bytecode True pycache_prefix /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-115-r1-cbpvl959/iso-vh3suoon
nc1_quoted_item_then_plain | fm 'hooks:\n- "a"\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
nc2_comment_item_then_plain | fm 'hooks:\n- a # c\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
nc3_flow_item_then_plain | fm 'hooks:\n- [a]\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
nc4_quoted_key_then_plain | fm 'description: "x"\n  y\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
nc5_comment_continuation_then_plain | fm 'description: x\n  more # c\n  again\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
nc6_comment_line_then_plain | fm 'description: x\n  # c\n  y\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
nc7_hash_in_word_item | fm 'hooks:\n- a#c\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': ['a#c b'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
nc8_blank_inside_plain | fm 'description: x\n\n  y\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'description': 'x\ny', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
oc1_item_after_indented_value | fm 'hooks:\n  a:\n    b: c\n  - x\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '-') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
oc2_item_after_nested_item_value | fm 'hooks:\n  a:\n  - x:\n      y: z\n  - w\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': {'a': [{'x': {'y': 'z'}}, 'w']}, 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
oc3_item_after_landed_item_value | fm 'hooks:\n  a:\n  -\n   b\n  - y\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': {'a': ['b', 'y']}, 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
pp1_key_on_plain_level | fm 'a:\n  b\n  c: d\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (mapping values are not allowed here) | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
pp2_nested_key_on_plain_level | fm 'hooks:\n  a:\n    b\n    c: d\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (mapping values are not allowed here) | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
pp3_key_on_plain_under_open_item | fm 'hooks:\n  -\n    b\n   c: d\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (mapping values are not allowed here) | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
pp4_plain_continued | fm 'a:\n  b\n  c\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'a': 'b c', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
pp5_sibling_key_after_plain | fm 'hooks:\n  a:\n    b\n  c: d\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': {'a': 'b', 'c': 'd'}, 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
pp6_open_item_then_key | fm 'hooks:\n  -\n    b: c\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': [{'b': 'c'}], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
kk1_plain_on_map_level | fm 'hooks:\n  a: x\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (could not find expected ':') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
kk2_plain_on_open_item | fm 'hooks:\n-\n b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': ['b'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
info_D5a | fm 'hooks:\n-\n b\n c: d\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (mapping values are not allowed here) | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
info_D5b | fm 'a:\n  |\n    t\n  m\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
info_D5b_mx | fm 'a:\n  |\n    t\n  m: x\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<block mapping start>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
info_D3 | fm 'hooks:\n- |\n x\ntools: Read, Write\n' | test [] indent matches no open level on frontmatter line 4 (item 106) | SafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
info_kk_hash | fm 'hooks:\n  x: y\n  a #b: c\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (could not find expected ':') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
```
Output (ii), as printed:
```
run usersite yaml 6.0.3 with_libyaml True file /root/.local/lib/python3.13/site-packages/yaml/__init__.py dont_write_bytecode True pycache_prefix /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-115-r1-cbpvl959/pyc-probe-ba6b9met
nc1_quoted_item_then_plain | fm 'hooks:\n- "a"\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
nc2_comment_item_then_plain | fm 'hooks:\n- a # c\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
nc3_flow_item_then_plain | fm 'hooks:\n- [a]\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
nc4_quoted_key_then_plain | fm 'description: "x"\n  y\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
nc5_comment_continuation_then_plain | fm 'description: x\n  more # c\n  again\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
nc6_comment_line_then_plain | fm 'description: x\n  # c\n  y\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
nc7_hash_in_word_item | fm 'hooks:\n- a#c\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': ['a#c b'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['a#c b'], 'tools': 'Read, Write'}
nc8_blank_inside_plain | fm 'description: x\n\n  y\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'description': 'x\ny', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'x\ny', 'tools': 'Read, Write'}
oc1_item_after_indented_value | fm 'hooks:\n  a:\n    b: c\n  - x\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '-') | CSafeLoader: ParserError (did not find expected key)
oc2_item_after_nested_item_value | fm 'hooks:\n  a:\n  - x:\n      y: z\n  - w\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': {'a': [{'x': {'y': 'z'}}, 'w']}, 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': {'a': [{'x': {'y': 'z'}}, 'w']}, 'tools': 'Read, Write'}
oc3_item_after_landed_item_value | fm 'hooks:\n  a:\n  -\n   b\n  - y\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': {'a': ['b', 'y']}, 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': {'a': ['b', 'y']}, 'tools': 'Read, Write'}
pp1_key_on_plain_level | fm 'a:\n  b\n  c: d\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (mapping values are not allowed here) | CSafeLoader: ScannerError (mapping values are not allowed in this context)
pp2_nested_key_on_plain_level | fm 'hooks:\n  a:\n    b\n    c: d\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (mapping values are not allowed here) | CSafeLoader: ScannerError (mapping values are not allowed in this context)
pp3_key_on_plain_under_open_item | fm 'hooks:\n  -\n    b\n   c: d\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (mapping values are not allowed here) | CSafeLoader: ScannerError (mapping values are not allowed in this context)
pp4_plain_continued | fm 'a:\n  b\n  c\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'a': 'b c', 'tools': 'Read, Write'} | CSafeLoader: loads {'a': 'b c', 'tools': 'Read, Write'}
pp5_sibling_key_after_plain | fm 'hooks:\n  a:\n    b\n  c: d\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': {'a': 'b', 'c': 'd'}, 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': {'a': 'b', 'c': 'd'}, 'tools': 'Read, Write'}
pp6_open_item_then_key | fm 'hooks:\n  -\n    b: c\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': [{'b': 'c'}], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': [{'b': 'c'}], 'tools': 'Read, Write'}
kk1_plain_on_map_level | fm 'hooks:\n  a: x\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (could not find expected ':') | CSafeLoader: ScannerError (could not find expected ':')
kk2_plain_on_open_item | fm 'hooks:\n-\n b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': ['b'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['b'], 'tools': 'Read, Write'}
info_D5a | fm 'hooks:\n-\n b\n c: d\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (mapping values are not allowed here) | CSafeLoader: ScannerError (mapping values are not allowed in this context)
info_D5b | fm 'a:\n  |\n    t\n  m\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
info_D5b_mx | fm 'a:\n  |\n    t\n  m: x\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<block mapping start>') | CSafeLoader: ParserError (did not find expected key)
info_D3 | fm 'hooks:\n- |\n x\ntools: Read, Write\n' | test [] indent matches no open level on frontmatter line 4 (item 106) | SafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'}
info_kk_hash | fm 'hooks:\n  x: y\n  a #b: c\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (could not find expected ':') | CSafeLoader: ScannerError (could not find expected ':')
```

T3, after step 3 (`python3 -m pytest -q tests/test_agent_tools.py`):
```
200 passed in 0.11s
```
Info rows through `agent_tools` after the build (probe re-run, test column, as printed):
```
info_D5a | fm 'hooks:\n-\n b\n c: d\ntools: Read, Write\n' | test ['Read', 'Write'] None
info_D5b | fm 'a:\n  |\n    t\n  m\ntools: Read, Write\n' | test ['Read', 'Write'] None
info_D5b_mx | fm 'a:\n  |\n    t\n  m: x\ntools: Read, Write\n' | test [] colon in unquoted value on frontmatter line 5 (item 104; quote the value)
info_D3 | fm 'hooks:\n- |\n x\ntools: Read, Write\n' | test [] indent matches no open level on frontmatter line 4 (item 106)
info_kk_hash | fm 'hooks:\n  x: y\n  a #b: c\ntools: Read, Write\n' | test [] no key on frontmatter line 4 (item 096)
```
All five as 04 expected: D5 (a) and (b) {Read, Write} (so the "Not checked" sentence is true), `  m: x` VALUE(5), D3 INDENT(4) unchanged, info_kk_hash NO_KEY(4).

T4, docstring. `git diff -U0 tests/test_agent_tools.py`, module-docstring hunk:
```
@@ -93,7 +93,20 @@ or another item at that level. This says nothing about what Claude Code does
-with such a file. Known passes of files PyYAML rejects (both loaders raise,
-measured on PyYAML 6.0.1 and 6.0.3, item 111): a line with no `: ` indented
-past the dash of a quoted or ` #`-ended scalar item (`- "a"` / `  b`,
-`- a # c` / `  b`); a `- ` item at a key's indent after that key's indented
-value (`  a:` / `    b: c` / `  - x`); a key at the indent of a plain line
-under an empty-valued key (`a:` / `  b` / `  c: d`). Not checked (YAML's
-reading not checked): the same no-colon line after a flow scalar item.
+with such a file.
+
+Item 115: a continuation line is an error when the value before it cannot
+continue in YAML. That is a closed quoted or flow value, a value cut by a
+` #` comment on its own line or on an earlier continuation line, or a plain
+value followed by a comment-only line (blank lines do not end it). A
+structure line with no key and no `- ` that opens a deeper level is a value
+of the level above it. A later line indented past that level, or past the
+dash of the open `- ` item it sits under, is its continuation. A structure
+line that opens a deeper level ends the open state of the line it sits under,
+so a `- ` item at that line's indent must again follow an empty-valued key or
+another item there. A line with no key and no `- ` that lands on an open
+level first opened by a key is an error. Item 115's fixtures were checked
+against PyYAML 6.0.1 and 6.0.3 (SafeLoader, and CSafeLoader where present).
+That does not show that no other file PyYAML rejects passes. This says
+nothing about what Claude Code does with such a file. Not checked (YAML's
+reading not checked): a key or plain line at the content column of an open
+`- ` item after a plain line there (`-` / ` b` / ` c: d`); a line with no
+`: ` at a bare block header's column after its content (`a:` / `  |` /
+`    t` / `  m`).
```
Check (`ast.get_docstring`, whitespace-flattened): the text from "Item 115:" to the end equals 03 step 4's paragraph with "closed" inserted and `<versions>` = "PyYAML 6.0.1 and 6.0.3" → `True`; "Known passes" in the docstring → `False`; the Item 111 paragraph now ends "...This says nothing about what Claude Code does with such a file."

T5, kill table, on the scratch worktree `wt` only, from the post-T4 file (sha256 9861f30d...c09c3d). The runner (`<scratch>/tools/mut.py`), per row:
- asserts the before string matches exactly once (exit 2 otherwise);
- writes the after string into a fresh copy of the post-T4 bytes (rows never stacked);
- runs `python3 -m pytest -q -p no:cacheprovider -p killplug tests/test_agent_tools.py` with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX made by mkdtemp for that row, and asserts the child's `sys.dont_write_bytecode, sys.pycache_prefix` line equals `True <that dir>` before pytest runs;
- restores the bytes and asserts the sha256.

Failed ids and exception classes come from the pytest hook (`pytest_runtest_makereport`: `item.nodeid`, `call.excinfo.type.__name__`), not from output text (RI-012). Expected short names map to exactly one CASES key (`k == p or k.startswith(p + "_")`, asserted unique); each expected id carries its expected class (AssertionError unless the row says crash). "lost vs 114/05" lists ids that failed in 114/05's runner output for that row but not now.

Env check (RI-015), as printed:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-115-r1-cbpvl959/pyc-envcheck-czr21qt5 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-115-r1-cbpvl959/pyc-envcheck-czr21qt5
```

New rows, exact strings (04 table; ⏎ = line break plus the next line's spaces):

| Id | Before → After | Must fail (03/04) | Outcome |
|---|---|---|---|
| N1 | `if not cont:⏎(20)return NO_CONT.format(n)` → `if not cont:⏎(20)pass` | nc1-nc6 | assert |
| N2 | `cont = not cut and not COMMENT_CUT_RE.search(line[col:])` → `cont = not cut` | nc2 | assert |
| N3 | same before → `cont = not COMMENT_CUT_RE.search(line[col:])` | nc1, nc3, nc4 | assert |
| N4 | `if COMMENT_CUT_RE.search(t):` → `if False:` | nc5 | assert |
| N5 | `if not in_flow and _plain_colon(t):⏎(20)return VALUE.format(n)⏎(16)if not cont:⏎(20)return NO_CONT.format(n)` → the two checks swapped | g4 | assert |
| N6 | `not COMMENT_CUT_RE.search(line[col:])` → `not COMMENT_CUT_RE.search(line)` | none (equivalent) | - |
| N7 | `elif t:⏎(12)cont = False` → `elif t:⏎(12)pass` | nc6 | assert |
| N8 | `elif t:` → `else:` | nc8 | assert |
| C1 | `last_open[stack[-1]] = False` → `pass` | oc1 | assert |
| C2 | same before → `last_open.update(dict.fromkeys(stack, False))` | oc2 | assert |
| C3 | `last_open[ind] = True if dash else op` → itself `⏎(20)if stack:⏎(24)last_open[stack[-1]] = False` | oc3 | assert |
| C4 | `elif stack:` → `else:` | b_no_tools_line (+ most) | crash (IndexError) |
| P1 | `elif parent is not None:` → `elif False:` | pp1, pp2, pp3 | assert |
| P2 | `parent = stack[-1] if kind[stack[-1]] is not None else stack[-2]` → `parent = stack[0]` | pp5 | assert |
| P3 | same before → `parent = stack[-1]` | pp3 | assert |
| P4 | `if not dash and not is_key:` → `if not is_key:` | pp6 | assert |
| P5 | same before → `if not dash:` | s1, s6, oc1 | assert |
| P6 | P2's before → `parent = stack[-2]` | pp1 (IndexError), pp5 (assert) | crash + assert |
| P7 | `elif parent is not None:` → `elif parent:` | pp1 | assert |
| K1 | `if landed and not dash and not is_key and kind[ind] == "map":⏎(20)return NO_KEY.format(n)` → `...⏎(20)pass` | kk1 | assert |
| K2 | `if landed and not dash and not is_key and kind[ind] == "map":` → `if landed and not dash and not is_key:` | kk2, oc3, sc1, sc2 | assert |
| K3 | same before → `if landed and not dash and kind[ind] == "map":` | s6, k4, g3 | assert |
| K4 | same before → `if landed and not is_key and kind[ind] == "map":` | s6, nk6, nk7, v19 | assert |
| K5 | same before → `if not dash and not is_key and kind[ind] == "map":` | v8, pp1, sc6 | crash (KeyError) |

114's rows use 114's runner strings word for word (114/05 table and its `mut.py`); survivors use 03 Self-check 28 lists (I3b {sc1}, I3c/B5 {sc3, sc5}, I3e {sc1, sc2, kk2, oc3, pp3}, B1 {sc7, pp6}, B2 {sc8}); B3, S1-S16 and M82-M88, M73-M75 use their 114/05 "Must fail" lists.

Measured (from the runner output below; "OK" = every must-fail id failed with its expected class, and a row with no must-fail id failed nothing):

| Row | n failed | Failed ids by class | Classes | lost vs 114/05 | Result | pytest line |
|---|---|---|---|---|---|---|
| N1 | 6 | AssertionError: nc1_quoted_item_then_plain nc2_comment_item_then_plain nc3_flow_item_then_plain nc4_quoted_key_then_plain nc5_comment_continuation_then_plain nc6_comment_line_then_plain | ['AssertionError'] | n/a | OK | 6 failed, 194 passed in 0.18s |
| N2 | 1 | AssertionError: nc2_comment_item_then_plain | ['AssertionError'] | n/a | OK | 1 failed, 199 passed in 0.14s |
| N3 | 3 | AssertionError: nc1_quoted_item_then_plain nc3_flow_item_then_plain nc4_quoted_key_then_plain | ['AssertionError'] | n/a | OK | 3 failed, 197 passed in 0.14s |
| N4 | 1 | AssertionError: nc5_comment_continuation_then_plain | ['AssertionError'] | n/a | OK | 1 failed, 199 passed in 0.13s |
| N5 | 1 | AssertionError: g4_quoted_item_then_key | ['AssertionError'] | n/a | OK | 1 failed, 199 passed in 0.12s |
| N6 | 0 | none | [] | n/a | OK | 200 passed in 0.10s |
| N7 | 1 | AssertionError: nc6_comment_line_then_plain | ['AssertionError'] | n/a | OK | 1 failed, 199 passed in 0.13s |
| N8 | 1 | AssertionError: nc8_blank_inside_plain | ['AssertionError'] | n/a | OK | 1 failed, 199 passed in 0.17s |
| C1 | 1 | AssertionError: oc1_item_after_indented_value | ['AssertionError'] | n/a | OK | 1 failed, 199 passed in 0.13s |
| C2 | 1 | AssertionError: oc2_item_after_nested_item_value | ['AssertionError'] | n/a | OK | 1 failed, 199 passed in 0.13s |
| C3 | 1 | AssertionError: oc3_item_after_landed_item_value | ['AssertionError'] | n/a | OK | 1 failed, 199 passed in 0.13s |
| C4 | 157 | IndexError: 157 ids (whole list in runner output) | ['IndexError'] | n/a | OK | 157 failed, 43 passed in 3.65s |
| P1 | 3 | AssertionError: pp1_key_on_plain_level pp2_nested_key_on_plain_level pp3_key_on_plain_under_open_item | ['AssertionError'] | n/a | OK | 3 failed, 197 passed in 0.15s |
| P2 | 1 | AssertionError: pp5_sibling_key_after_plain | ['AssertionError'] | n/a | OK | 1 failed, 199 passed in 0.13s |
| P3 | 1 | AssertionError: pp3_key_on_plain_under_open_item | ['AssertionError'] | n/a | OK | 1 failed, 199 passed in 0.13s |
| P4 | 1 | AssertionError: pp6_open_item_then_key | ['AssertionError'] | n/a | OK | 1 failed, 199 passed in 0.13s |
| P5 | 11 | AssertionError: d3_item_after_scalar_key k2_item_after_reset_key k4_reopened_level_map kk1_plain_on_map_level oc1_item_after_indented_value oc2_item_after_nested_item_value p13_doc_hooks_example pp5_sibling_key_after_plain q23_doc_mcp_example s1_map_dedent_between s6_list_at_key_indent | ['AssertionError'] | n/a | OK | 11 failed, 189 passed in 0.24s |
| P6 | 5 | AssertionError: pp5_sibling_key_after_plain; IndexError: pp1_key_on_plain_level pp4_plain_continued sc6_plain_under_key_then_dash v8_open_parent_plain | ['AssertionError', 'IndexError'] | n/a | OK | 5 failed, 195 passed in 0.22s |
| P7 | 1 | AssertionError: pp1_key_on_plain_level | ['AssertionError'] | n/a | OK | 1 failed, 199 passed in 0.13s |
| K1 | 1 | AssertionError: kk1_plain_on_map_level | ['AssertionError'] | n/a | OK | 1 failed, 199 passed in 0.13s |
| K2 | 4 | AssertionError: kk2_plain_on_open_item oc3_item_after_landed_item_value sc1_block_item_dedent sc2_block_item_content_col | ['AssertionError'] | n/a | OK | 4 failed, 196 passed in 0.16s |
| K3 | 64 | AssertionError: 64 ids (whole list in runner output) | ['AssertionError'] | n/a | OK | 64 failed, 136 passed in 0.79s |
| K4 | 29 | AssertionError: 29 ids (whole list in runner output) | ['AssertionError'] | n/a | OK | 29 failed, 171 passed in 0.38s |
| K5 | 8 | KeyError: pp1_key_on_plain_level pp2_nested_key_on_plain_level pp3_key_on_plain_under_open_item pp4_plain_continued pp5_sibling_key_after_plain s_no_space sc6_plain_under_key_then_dash v8_open_parent_plain | ['KeyError'] | n/a | OK | 8 failed, 192 passed in 0.26s |
| I3b | 1 | AssertionError: sc1_block_item_dedent | ['AssertionError'] | - | OK | 1 failed, 199 passed in 0.13s |
| I3c | 2 | AssertionError: sc3_nested_item_then_plain sc5_stale_kind_relanded | ['AssertionError'] | - | OK | 2 failed, 198 passed in 0.13s |
| B5 | 2 | AssertionError: sc3_nested_item_then_plain sc5_stale_kind_relanded | ['AssertionError'] | - | OK | 2 failed, 198 passed in 0.13s |
| I3e | 5 | AssertionError: kk2_plain_on_open_item oc3_item_after_landed_item_value pp3_key_on_plain_under_open_item sc1_block_item_dedent sc2_block_item_content_col | ['AssertionError'] | ['sc6_plain_under_key_then_dash'] | OK | 5 failed, 195 passed in 0.17s |
| B1 | 2 | AssertionError: pp6_open_item_then_key sc7_empty_item_then_key | ['AssertionError'] | - | OK | 2 failed, 198 passed in 0.14s |
| B2 | 1 | AssertionError: sc8_item_then_one_col | ['AssertionError'] | - | OK | 1 failed, 199 passed in 0.13s |
| B3 | 7 | AssertionError: d_yaml_list q23_doc_mcp_example s3_compact_map_in_list s7_nested_dash_levels sc4_nested_item_then_item y2_blank_in_list y7_disallowed_blank | ['AssertionError'] | - | OK | 7 failed, 193 passed in 0.20s |
| S1 | 157 | IndexError: 157 ids (whole list in runner output) | ['IndexError'] | - | OK | 157 failed, 43 passed in 3.55s |
| S2 | 157 | KeyError: 157 ids (whole list in runner output) | ['KeyError'] | - | OK | 157 failed, 43 passed in 3.39s |
| S3 | 66 | AssertionError: 66 ids (whole list in runner output) | ['AssertionError'] | - | OK | 66 failed, 134 passed in 0.87s |
| S4 | 20 | KeyError: 20 ids (whole list in runner output) | ['KeyError'] | - | OK | 20 failed, 180 passed in 0.53s |
| S5 | 6 | AssertionError: d_yaml_list s3_compact_map_in_list s7_nested_dash_levels sc4_nested_item_then_item y2_blank_in_list y7_disallowed_blank | ['AssertionError'] | ['sc6_plain_under_key_then_dash'] | OK | 6 failed, 194 passed in 0.18s |
| S6 | 1 | AssertionError: k2_item_after_reset_key | ['AssertionError'] | - | OK | 1 failed, 199 passed in 0.12s |
| S7 | 0 | none | [] | - | OK | 200 passed in 0.11s |
| S8 | 81 | KeyError: 81 ids (whole list in runner output) | ['KeyError'] | - | OK | 81 failed, 119 passed in 1.80s |
| S9 | 7 | AssertionError: sc5_stale_kind_relanded; KeyError: kk2_plain_on_open_item oc3_item_after_landed_item_value sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item | ['AssertionError', 'KeyError'] | - | OK | 7 failed, 193 passed in 0.24s |
| S10 | 3 | AssertionError: er1_key_at_item_dash sc3_nested_item_then_plain sc5_stale_kind_relanded | ['AssertionError'] | - | OK | 3 failed, 197 passed in 0.14s |
| S11 | 0 | none | [] | - | OK | 200 passed in 0.17s |
| S12 | 1 | AssertionError: d3_item_after_scalar_key | ['AssertionError'] | - | OK | 1 failed, 199 passed in 0.12s |
| S13 | 25 | AssertionError: 25 ids (whole list in runner output) | ['AssertionError'] | - | OK | 25 failed, 175 passed in 0.35s |
| S14 | 12 | IndexError: kk2_plain_on_open_item oc3_item_after_landed_item_value pp1_key_on_plain_level pp2_nested_key_on_plain_level pp3_key_on_plain_under_open_item pp4_plain_continued pp5_sibling_key_after_plain s_no_space sc1_block_item_dedent sc2_block_item_content_col sc6_plain_under_key_then_dash v8_open_parent_plain | ['IndexError'] | - | OK | 12 failed, 188 passed in 0.39s |
| S15 | 0 | none | [] | - | OK | 200 passed in 0.11s |
| S16 | 7 | AssertionError: g1_item_scalar_then_key g2_indented_item_scalar_then_key g4_quoted_item_then_key nc1_quoted_item_then_plain nc2_comment_item_then_plain nc3_flow_item_then_plain sc8_item_then_one_col | ['AssertionError'] | - | OK | 7 failed, 193 passed in 0.20s |
| M82 | 7 | AssertionError: g1_item_scalar_then_key g2_indented_item_scalar_then_key g4_quoted_item_then_key nc1_quoted_item_then_plain nc2_comment_item_then_plain nc3_flow_item_then_plain sc8_item_then_one_col | ['AssertionError'] | - | OK | 7 failed, 193 passed in 0.20s |
| M83 | 3 | AssertionError: er1_key_at_item_dash sc3_nested_item_then_plain sc5_stale_kind_relanded | ['AssertionError'] | - | OK | 3 failed, 197 passed in 0.15s |
| M84 | 3 | AssertionError: d3_item_after_scalar_key k2_item_after_reset_key oc1_item_after_indented_value | ['AssertionError'] | - | OK | 3 failed, 197 passed in 0.15s |
| M85 | 3 | AssertionError: k2_item_after_reset_key nk6_tools_col0_list sc5_stale_kind_relanded | ['AssertionError'] | - | OK | 3 failed, 197 passed in 0.15s |
| M86 | 2 | AssertionError: nk6_tools_col0_list v19_spec_two_comments | ['AssertionError'] | - | OK | 2 failed, 198 passed in 0.14s |
| M87 | 2 | AssertionError: k4_reopened_level_map sc5_stale_kind_relanded | ['AssertionError'] | - | OK | 2 failed, 198 passed in 0.13s |
| M88 | 13 | AssertionError: 13 ids (whole list in runner output) | ['AssertionError'] | - | OK | 13 failed, 187 passed in 0.23s |
| M73 | 5 | AssertionError: s1_map_dedent_between s2_tools_list_dedent s4_dedent_off_level s5_indented_first_line sc1_block_item_dedent | ['AssertionError'] | - | OK | 5 failed, 195 passed in 0.17s |
| M74 | 4 | AssertionError: s7_nested_dash_levels sc3_nested_item_then_plain sc4_nested_item_then_item sc5_stale_kind_relanded | ['AssertionError'] | - | OK | 4 failed, 196 passed in 0.16s |
| M75 | 4 | AssertionError: s1_map_dedent_between s2_tools_list_dedent s4_dedent_off_level sc1_block_item_dedent | ['AssertionError'] | - | OK | 4 failed, 196 passed in 0.16s |

Result against 03 step 5 / 04 T5:
- New rows: 23 of 24 killed, each failing at least its listed ids with the listed outcome; N6 fails 0 tests, so it is equivalent with 03 row 42's reason. Extra ids, recorded, not Deviations: P5 also fails d3, k2, k4, kk1, oc2, p13, pp5, q23 (11 total); P6 also crashes (IndexError) on pp4, sc6, v8; K2-K4 as listed; K5 also crashes (KeyError) on pp2-pp5 and s_no_space; C4 crashes 157 tests.
- 114's six survivors: all 6 killed with exactly the 03 Self-check 28 ids: I3b {sc1}; I3c, B5 {sc3, sc5}; I3e {kk2, oc3, pp3, sc1, sc2} (no longer sc6, as 03 predicted); B1 {pp6, sc7}; B2 {sc8}.
- B3, S1-S6, S8-S10, S12-S14, S16, M82-M88, M73-M75: each still fails every id of its 114/05 list with the same class. Lost vs 114/05's measured sets: only S5 loses `sc6_plain_under_key_then_dash` (an extra in 114/05, not in S5's must-fail list `d_yaml_list`, which still fails); I3e loses sc6 as predicted. New ids are recorded in the table.
- S7, S11, S15: 0 failed, still equivalent.
- No non-equivalent row has 0 failed. Rows: 57 (24 new + 23 from 114 + 10 M-forms); runner `ROWS 57 OK 57 DEVIATION -`.

Runner output, whole, as printed (`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-outer-... python3 tools/mut.py <scratch> work/114/05-build-report.md`):
```
ENV True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-115-r1-cbpvl959/pyc-BUILD-mvejm6t3
BUILD: 200 passed in 0.10s | failed: -
N1: 6 failed, 194 passed in 0.18s | n_failed 6 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: nc1_quoted_item_then_plain nc2_comment_item_then_plain nc3_flow_item_then_plain nc4_quoted_key_then_plain nc5_comment_continuation_then_plain nc6_comment_line_then_plain
N2: 1 failed, 199 passed in 0.14s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: nc2_comment_item_then_plain
N3: 3 failed, 197 passed in 0.14s | n_failed 3 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: nc1_quoted_item_then_plain nc3_flow_item_then_plain nc4_quoted_key_then_plain
N4: 1 failed, 199 passed in 0.13s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: nc5_comment_continuation_then_plain
N5: 1 failed, 199 passed in 0.12s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: g4_quoted_item_then_key
N6: 200 passed in 0.10s | n_failed 0 | exc [] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
N7: 1 failed, 199 passed in 0.13s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: nc6_comment_line_then_plain
N8: 1 failed, 199 passed in 0.17s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: nc8_blank_inside_plain
C1: 1 failed, 199 passed in 0.13s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: oc1_item_after_indented_value
C2: 1 failed, 199 passed in 0.13s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: oc2_item_after_nested_item_value
C3: 1 failed, 199 passed in 0.13s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: oc3_item_after_landed_item_value
C4: 157 failed, 43 passed in 3.65s | n_failed 157 | exc ['IndexError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    IndexError: b_no_tools_line c1_tools_continuation_key c2_tools_item_continuation_key c3_disallowed_continuation_key c4_flag_cleared_by_key c5_tools_col0_item_continuation c_empty_tools d3_item_after_scalar_key d_yaml_list e_disallowed_bash er1_key_at_item_dash f1_tools_item_indents f_bash_specifier g1_item_scalar_then_key g2_indented_item_scalar_then_key g3_item_scalar_continuation g4_quoted_item_then_key g_flow_list_bash h_flow_list i1_double_quoted i2_block_single_quoted j1_stray_bracket j2_comment j3_unclosed k2_item_after_reset_key k4_reopened_level_map k_paren_comma kk1_plain_on_map_level kk2_plain_on_open_item l_duplicate m_disallowed_flow nc1_quoted_item_then_plain nc2_comment_item_then_plain nc3_flow_item_then_plain nc4_quoted_key_then_plain nc5_comment_continuation_then_plain nc6_comment_line_then_plain nc7_hash_in_word_item nc8_blank_inside_plain nk12_indented_comment_then_item nk13_space_hash_in_key nk15_hash_inside_key nk1_plain_word nk2_plain_word_last nk3_item_after_scalar nk4_map_item_after_scalar nk5_indicator_key nk6_tools_col0_list nk7_item_after_empty_key nk8_item_after_nested_map nk9_tools_blank_then_item oc1_item_after_indented_value oc2_item_after_nested_item_value oc3_item_after_landed_item_value p10_closed_sq_comment p12_plain_inner_quote p13_doc_hooks_example p14_nested_open_quote p3_tab_block_list p4_bare_dash p7_open_quote_last_line p9_closed_quoted_colon pp1_key_on_plain_level pp2_nested_key_on_plain_level pp3_key_on_plain_under_open_item pp4_plain_continued pp5_sibling_key_after_plain pp6_open_item_then_key q13_flow_next_line q15_item_open_map q18_dash_tab q21_mid_value_amp q22_quoted_amp q23_doc_mcp_example q24_closed_flow_comment q25_open_flow_last_line q26_disallowed_open q27_doc_end_marker q28_doc_start_marker q29_mid_value_markers q30_marker_prefix_text q31_mid_value_bracket q5_item_anchor q6_item_open_quote q_capital_key r_whole_quoted s1_map_dedent_between s2_tools_list_dedent s3_compact_map_in_list s4_dedent_off_level s5_indented_first_line s6_list_at_key_indent s7_nested_dash_levels s_no_space sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item sc5_stale_kind_relanded sc6_plain_under_key_then_dash sc7_empty_item_then_key sc8_item_then_one_col t1_unbalanced t2_two_parens tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator tests/test_agent_tools.py::test_tree_problems[n0_baseline] tests/test_agent_tools.py::test_tree_problems[n10_anchor_description] tests/test_agent_tools.py::test_tree_problems[n11_open_flow] tests/test_agent_tools.py::test_tree_problems[n12_no_key_line] tests/test_agent_tools.py::test_tree_problems[n13_value_colon] tests/test_agent_tools.py::test_tree_problems[n1_flow_list_bash] tests/test_agent_tools.py::test_tree_problems[n2_quoted_bash] tests/test_agent_tools.py::test_tree_problems[n3_monitor] tests/test_agent_tools.py::test_tree_problems[n4_lower_bash] tests/test_agent_tools.py::test_tree_problems[n5_file_missing] tests/test_agent_tools.py::test_tree_problems[n7_body_line] tests/test_agent_tools.py::test_tree_problems[n8_quoted_description] tests/test_agent_tools.py::test_tree_problems[n9_tab_list] u_empty_entry v10_block_folded_indicators v12_block_ends v14_key_1024 v15_key_1025_after_key v16_key_1025_indented v17_key_1024_indented v18_comment_key_then_item v19_spec_two_comments v20_comment_key_then_map v21_tools_comment_then_item v22_tools_entry_colon v24_gt_inside_value v25_bar_inside_value v26_dash_key_continuation v3_nested_value_colon v4_colon_in_comment v5_url_colon v6_continuation_colon v7_continuation_plain v8_open_parent_plain v9_block_literal v_empty_flow w11_tab_in_block_content w12_tab_in_comment_line w4_tab_in_continuation w5_tab_in_item w7_tab_in_quote w8_tab_in_comment w_miscased_disallowed x_block_scalar y1_continuation y2_blank_in_list y3_comment_first y4_indented_plain y5_inline_then_item y6_blank_comment_then_key y7_disallowed_blank z_space_before_colon
P1: 3 failed, 197 passed in 0.15s | n_failed 3 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: pp1_key_on_plain_level pp2_nested_key_on_plain_level pp3_key_on_plain_under_open_item
P2: 1 failed, 199 passed in 0.13s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: pp5_sibling_key_after_plain
P3: 1 failed, 199 passed in 0.13s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: pp3_key_on_plain_under_open_item
P4: 1 failed, 199 passed in 0.13s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: pp6_open_item_then_key
P5: 11 failed, 189 passed in 0.24s | n_failed 11 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: d3_item_after_scalar_key k2_item_after_reset_key k4_reopened_level_map kk1_plain_on_map_level oc1_item_after_indented_value oc2_item_after_nested_item_value p13_doc_hooks_example pp5_sibling_key_after_plain q23_doc_mcp_example s1_map_dedent_between s6_list_at_key_indent
P6: 5 failed, 195 passed in 0.22s | n_failed 5 | exc ['AssertionError', 'IndexError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: pp5_sibling_key_after_plain
    IndexError: pp1_key_on_plain_level pp4_plain_continued sc6_plain_under_key_then_dash v8_open_parent_plain
P7: 1 failed, 199 passed in 0.13s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: pp1_key_on_plain_level
K1: 1 failed, 199 passed in 0.13s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: kk1_plain_on_map_level
K2: 4 failed, 196 passed in 0.16s | n_failed 4 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: kk2_plain_on_open_item oc3_item_after_landed_item_value sc1_block_item_dedent sc2_block_item_content_col
K3: 64 failed, 136 passed in 0.79s | n_failed 64 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: c3_disallowed_continuation_key c4_flag_cleared_by_key c_empty_tools d_yaml_list e_disallowed_bash g3_item_scalar_continuation k2_item_after_reset_key k4_reopened_level_map kk2_plain_on_open_item l_duplicate m_disallowed_flow nc7_hash_in_word_item nc8_blank_inside_plain nk12_indented_comment_then_item nk15_hash_inside_key nk2_plain_word_last nk6_tools_col0_list nk7_item_after_empty_key oc2_item_after_nested_item_value oc3_item_after_landed_item_value p10_closed_sq_comment p12_plain_inner_quote p13_doc_hooks_example p9_closed_quoted_colon pp4_plain_continued pp5_sibling_key_after_plain pp6_open_item_then_key q21_mid_value_amp q22_quoted_amp q23_doc_mcp_example q24_closed_flow_comment q26_disallowed_open q29_mid_value_markers q30_marker_prefix_text q31_mid_value_bracket s3_compact_map_in_list s6_list_at_key_indent s7_nested_dash_levels sc2_block_item_content_col sc4_nested_item_then_item sc5_stale_kind_relanded sc6_plain_under_key_then_dash sc7_empty_item_then_key sc8_item_then_one_col tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator v10_block_folded_indicators v14_key_1024 v17_key_1024_indented v18_comment_key_then_item v19_spec_two_comments v20_comment_key_then_map v24_gt_inside_value v25_bar_inside_value v4_colon_in_comment v5_url_colon v7_continuation_plain v8_open_parent_plain v9_block_literal w11_tab_in_block_content w7_tab_in_quote w8_tab_in_comment w_miscased_disallowed y6_blank_comment_then_key y7_disallowed_blank
K4: 29 failed, 171 passed in 0.38s | n_failed 29 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    AssertionError: c5_tools_col0_item_continuation d3_item_after_scalar_key g1_item_scalar_then_key g3_item_scalar_continuation g4_quoted_item_then_key k2_item_after_reset_key kk2_plain_on_open_item nc1_quoted_item_then_plain nc2_comment_item_then_plain nc3_flow_item_then_plain nc7_hash_in_word_item nk12_indented_comment_then_item nk6_tools_col0_list nk7_item_after_empty_key nk9_tools_blank_then_item oc1_item_after_indented_value oc2_item_after_nested_item_value oc3_item_after_landed_item_value s6_list_at_key_indent sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item sc5_stale_kind_relanded sc7_empty_item_then_key sc8_item_then_one_col v18_comment_key_then_item v19_spec_two_comments v21_tools_comment_then_item
K5: 8 failed, 192 passed in 0.26s | n_failed 8 | exc ['KeyError'] | missing - | wrong_exc - | lost_vs_114/05 n/a | OK
    KeyError: pp1_key_on_plain_level pp2_nested_key_on_plain_level pp3_key_on_plain_under_open_item pp4_plain_continued pp5_sibling_key_after_plain s_no_space sc6_plain_under_key_then_dash v8_open_parent_plain
I3b: 1 failed, 199 passed in 0.13s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: sc1_block_item_dedent
I3c: 2 failed, 198 passed in 0.13s | n_failed 2 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: sc3_nested_item_then_plain sc5_stale_kind_relanded
B5: 2 failed, 198 passed in 0.13s | n_failed 2 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: sc3_nested_item_then_plain sc5_stale_kind_relanded
I3e: 5 failed, 195 passed in 0.17s | n_failed 5 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 ['sc6_plain_under_key_then_dash'] | OK
    AssertionError: kk2_plain_on_open_item oc3_item_after_landed_item_value pp3_key_on_plain_under_open_item sc1_block_item_dedent sc2_block_item_content_col
B1: 2 failed, 198 passed in 0.14s | n_failed 2 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: pp6_open_item_then_key sc7_empty_item_then_key
B2: 1 failed, 199 passed in 0.13s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: sc8_item_then_one_col
B3: 7 failed, 193 passed in 0.20s | n_failed 7 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: d_yaml_list q23_doc_mcp_example s3_compact_map_in_list s7_nested_dash_levels sc4_nested_item_then_item y2_blank_in_list y7_disallowed_blank
S1: 157 failed, 43 passed in 3.55s | n_failed 157 | exc ['IndexError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    IndexError: b_no_tools_line c1_tools_continuation_key c2_tools_item_continuation_key c3_disallowed_continuation_key c4_flag_cleared_by_key c5_tools_col0_item_continuation c_empty_tools d3_item_after_scalar_key d_yaml_list e_disallowed_bash er1_key_at_item_dash f1_tools_item_indents f_bash_specifier g1_item_scalar_then_key g2_indented_item_scalar_then_key g3_item_scalar_continuation g4_quoted_item_then_key g_flow_list_bash h_flow_list i1_double_quoted i2_block_single_quoted j1_stray_bracket j2_comment j3_unclosed k2_item_after_reset_key k4_reopened_level_map k_paren_comma kk1_plain_on_map_level kk2_plain_on_open_item l_duplicate m_disallowed_flow nc1_quoted_item_then_plain nc2_comment_item_then_plain nc3_flow_item_then_plain nc4_quoted_key_then_plain nc5_comment_continuation_then_plain nc6_comment_line_then_plain nc7_hash_in_word_item nc8_blank_inside_plain nk12_indented_comment_then_item nk13_space_hash_in_key nk15_hash_inside_key nk1_plain_word nk2_plain_word_last nk3_item_after_scalar nk4_map_item_after_scalar nk5_indicator_key nk6_tools_col0_list nk7_item_after_empty_key nk8_item_after_nested_map nk9_tools_blank_then_item oc1_item_after_indented_value oc2_item_after_nested_item_value oc3_item_after_landed_item_value p10_closed_sq_comment p12_plain_inner_quote p13_doc_hooks_example p14_nested_open_quote p3_tab_block_list p4_bare_dash p7_open_quote_last_line p9_closed_quoted_colon pp1_key_on_plain_level pp2_nested_key_on_plain_level pp3_key_on_plain_under_open_item pp4_plain_continued pp5_sibling_key_after_plain pp6_open_item_then_key q13_flow_next_line q15_item_open_map q18_dash_tab q21_mid_value_amp q22_quoted_amp q23_doc_mcp_example q24_closed_flow_comment q25_open_flow_last_line q26_disallowed_open q27_doc_end_marker q28_doc_start_marker q29_mid_value_markers q30_marker_prefix_text q31_mid_value_bracket q5_item_anchor q6_item_open_quote q_capital_key r_whole_quoted s1_map_dedent_between s2_tools_list_dedent s3_compact_map_in_list s4_dedent_off_level s5_indented_first_line s6_list_at_key_indent s7_nested_dash_levels s_no_space sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item sc5_stale_kind_relanded sc6_plain_under_key_then_dash sc7_empty_item_then_key sc8_item_then_one_col t1_unbalanced t2_two_parens tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator tests/test_agent_tools.py::test_tree_problems[n0_baseline] tests/test_agent_tools.py::test_tree_problems[n10_anchor_description] tests/test_agent_tools.py::test_tree_problems[n11_open_flow] tests/test_agent_tools.py::test_tree_problems[n12_no_key_line] tests/test_agent_tools.py::test_tree_problems[n13_value_colon] tests/test_agent_tools.py::test_tree_problems[n1_flow_list_bash] tests/test_agent_tools.py::test_tree_problems[n2_quoted_bash] tests/test_agent_tools.py::test_tree_problems[n3_monitor] tests/test_agent_tools.py::test_tree_problems[n4_lower_bash] tests/test_agent_tools.py::test_tree_problems[n5_file_missing] tests/test_agent_tools.py::test_tree_problems[n7_body_line] tests/test_agent_tools.py::test_tree_problems[n8_quoted_description] tests/test_agent_tools.py::test_tree_problems[n9_tab_list] u_empty_entry v10_block_folded_indicators v12_block_ends v14_key_1024 v15_key_1025_after_key v16_key_1025_indented v17_key_1024_indented v18_comment_key_then_item v19_spec_two_comments v20_comment_key_then_map v21_tools_comment_then_item v22_tools_entry_colon v24_gt_inside_value v25_bar_inside_value v26_dash_key_continuation v3_nested_value_colon v4_colon_in_comment v5_url_colon v6_continuation_colon v7_continuation_plain v8_open_parent_plain v9_block_literal v_empty_flow w11_tab_in_block_content w12_tab_in_comment_line w4_tab_in_continuation w5_tab_in_item w7_tab_in_quote w8_tab_in_comment w_miscased_disallowed x_block_scalar y1_continuation y2_blank_in_list y3_comment_first y4_indented_plain y5_inline_then_item y6_blank_comment_then_key y7_disallowed_blank z_space_before_colon
S2: 157 failed, 43 passed in 3.39s | n_failed 157 | exc ['KeyError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    KeyError: b_no_tools_line c1_tools_continuation_key c2_tools_item_continuation_key c3_disallowed_continuation_key c4_flag_cleared_by_key c5_tools_col0_item_continuation c_empty_tools d3_item_after_scalar_key d_yaml_list e_disallowed_bash er1_key_at_item_dash f1_tools_item_indents f_bash_specifier g1_item_scalar_then_key g2_indented_item_scalar_then_key g3_item_scalar_continuation g4_quoted_item_then_key g_flow_list_bash h_flow_list i1_double_quoted i2_block_single_quoted j1_stray_bracket j2_comment j3_unclosed k2_item_after_reset_key k4_reopened_level_map k_paren_comma kk1_plain_on_map_level kk2_plain_on_open_item l_duplicate m_disallowed_flow nc1_quoted_item_then_plain nc2_comment_item_then_plain nc3_flow_item_then_plain nc4_quoted_key_then_plain nc5_comment_continuation_then_plain nc6_comment_line_then_plain nc7_hash_in_word_item nc8_blank_inside_plain nk12_indented_comment_then_item nk13_space_hash_in_key nk15_hash_inside_key nk1_plain_word nk2_plain_word_last nk3_item_after_scalar nk4_map_item_after_scalar nk5_indicator_key nk6_tools_col0_list nk7_item_after_empty_key nk8_item_after_nested_map nk9_tools_blank_then_item oc1_item_after_indented_value oc2_item_after_nested_item_value oc3_item_after_landed_item_value p10_closed_sq_comment p12_plain_inner_quote p13_doc_hooks_example p14_nested_open_quote p3_tab_block_list p4_bare_dash p7_open_quote_last_line p9_closed_quoted_colon pp1_key_on_plain_level pp2_nested_key_on_plain_level pp3_key_on_plain_under_open_item pp4_plain_continued pp5_sibling_key_after_plain pp6_open_item_then_key q13_flow_next_line q15_item_open_map q18_dash_tab q21_mid_value_amp q22_quoted_amp q23_doc_mcp_example q24_closed_flow_comment q25_open_flow_last_line q26_disallowed_open q27_doc_end_marker q28_doc_start_marker q29_mid_value_markers q30_marker_prefix_text q31_mid_value_bracket q5_item_anchor q6_item_open_quote q_capital_key r_whole_quoted s1_map_dedent_between s2_tools_list_dedent s3_compact_map_in_list s4_dedent_off_level s5_indented_first_line s6_list_at_key_indent s7_nested_dash_levels s_no_space sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item sc5_stale_kind_relanded sc6_plain_under_key_then_dash sc7_empty_item_then_key sc8_item_then_one_col t1_unbalanced t2_two_parens tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator tests/test_agent_tools.py::test_tree_problems[n0_baseline] tests/test_agent_tools.py::test_tree_problems[n10_anchor_description] tests/test_agent_tools.py::test_tree_problems[n11_open_flow] tests/test_agent_tools.py::test_tree_problems[n12_no_key_line] tests/test_agent_tools.py::test_tree_problems[n13_value_colon] tests/test_agent_tools.py::test_tree_problems[n1_flow_list_bash] tests/test_agent_tools.py::test_tree_problems[n2_quoted_bash] tests/test_agent_tools.py::test_tree_problems[n3_monitor] tests/test_agent_tools.py::test_tree_problems[n4_lower_bash] tests/test_agent_tools.py::test_tree_problems[n5_file_missing] tests/test_agent_tools.py::test_tree_problems[n7_body_line] tests/test_agent_tools.py::test_tree_problems[n8_quoted_description] tests/test_agent_tools.py::test_tree_problems[n9_tab_list] u_empty_entry v10_block_folded_indicators v12_block_ends v14_key_1024 v15_key_1025_after_key v16_key_1025_indented v17_key_1024_indented v18_comment_key_then_item v19_spec_two_comments v20_comment_key_then_map v21_tools_comment_then_item v22_tools_entry_colon v24_gt_inside_value v25_bar_inside_value v26_dash_key_continuation v3_nested_value_colon v4_colon_in_comment v5_url_colon v6_continuation_colon v7_continuation_plain v8_open_parent_plain v9_block_literal v_empty_flow w11_tab_in_block_content w12_tab_in_comment_line w4_tab_in_continuation w5_tab_in_item w7_tab_in_quote w8_tab_in_comment w_miscased_disallowed x_block_scalar y1_continuation y2_blank_in_list y3_comment_first y4_indented_plain y5_inline_then_item y6_blank_comment_then_key y7_disallowed_blank z_space_before_colon
S3: 66 failed, 134 passed in 0.87s | n_failed 66 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: c3_disallowed_continuation_key c4_flag_cleared_by_key c_empty_tools d_yaml_list e_disallowed_bash g3_item_scalar_continuation k2_item_after_reset_key k4_reopened_level_map kk1_plain_on_map_level kk2_plain_on_open_item l_duplicate m_disallowed_flow nc7_hash_in_word_item nc8_blank_inside_plain nk12_indented_comment_then_item nk15_hash_inside_key nk2_plain_word_last nk6_tools_col0_list nk7_item_after_empty_key oc2_item_after_nested_item_value oc3_item_after_landed_item_value p10_closed_sq_comment p12_plain_inner_quote p13_doc_hooks_example p9_closed_quoted_colon pp4_plain_continued pp5_sibling_key_after_plain pp6_open_item_then_key q21_mid_value_amp q22_quoted_amp q23_doc_mcp_example q24_closed_flow_comment q26_disallowed_open q29_mid_value_markers q30_marker_prefix_text q31_mid_value_bracket s3_compact_map_in_list s6_list_at_key_indent s7_nested_dash_levels sc1_block_item_dedent sc2_block_item_content_col sc4_nested_item_then_item sc5_stale_kind_relanded sc6_plain_under_key_then_dash sc7_empty_item_then_key sc8_item_then_one_col tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator v10_block_folded_indicators v14_key_1024 v17_key_1024_indented v18_comment_key_then_item v19_spec_two_comments v20_comment_key_then_map v24_gt_inside_value v25_bar_inside_value v4_colon_in_comment v5_url_colon v7_continuation_plain v8_open_parent_plain v9_block_literal w11_tab_in_block_content w7_tab_in_quote w8_tab_in_comment w_miscased_disallowed y6_blank_comment_then_key y7_disallowed_blank
S4: 20 failed, 180 passed in 0.53s | n_failed 20 | exc ['KeyError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    KeyError: c2_tools_item_continuation_key d_yaml_list er1_key_at_item_dash f1_tools_item_indents g2_indented_item_scalar_then_key i2_block_single_quoted k4_reopened_level_map p13_doc_hooks_example p4_bare_dash pp3_key_on_plain_under_open_item pp6_open_item_then_key q23_doc_mcp_example s2_tools_list_dedent s3_compact_map_in_list s4_dedent_off_level s7_nested_dash_levels y2_blank_in_list y3_comment_first y4_indented_plain y7_disallowed_blank
S5: 6 failed, 194 passed in 0.18s | n_failed 6 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 ['sc6_plain_under_key_then_dash'] | OK
    AssertionError: d_yaml_list s3_compact_map_in_list s7_nested_dash_levels sc4_nested_item_then_item y2_blank_in_list y7_disallowed_blank
S6: 1 failed, 199 passed in 0.12s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: k2_item_after_reset_key
S7: 200 passed in 0.11s | n_failed 0 | exc [] | missing - | wrong_exc - | lost_vs_114/05 - | OK
S8: 81 failed, 119 passed in 1.80s | n_failed 81 | exc ['KeyError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    KeyError: c3_disallowed_continuation_key c4_flag_cleared_by_key c5_tools_col0_item_continuation c_empty_tools d3_item_after_scalar_key d_yaml_list e_disallowed_bash er1_key_at_item_dash g1_item_scalar_then_key g3_item_scalar_continuation g4_quoted_item_then_key k2_item_after_reset_key k4_reopened_level_map kk1_plain_on_map_level kk2_plain_on_open_item l_duplicate m_disallowed_flow nc1_quoted_item_then_plain nc2_comment_item_then_plain nc3_flow_item_then_plain nc7_hash_in_word_item nc8_blank_inside_plain nk12_indented_comment_then_item nk15_hash_inside_key nk2_plain_word_last nk6_tools_col0_list nk7_item_after_empty_key nk9_tools_blank_then_item oc1_item_after_indented_value oc2_item_after_nested_item_value oc3_item_after_landed_item_value p10_closed_sq_comment p12_plain_inner_quote p13_doc_hooks_example p9_closed_quoted_colon pp1_key_on_plain_level pp2_nested_key_on_plain_level pp4_plain_continued pp5_sibling_key_after_plain pp6_open_item_then_key q21_mid_value_amp q22_quoted_amp q23_doc_mcp_example q24_closed_flow_comment q26_disallowed_open q29_mid_value_markers q30_marker_prefix_text q31_mid_value_bracket s3_compact_map_in_list s6_list_at_key_indent s7_nested_dash_levels sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item sc5_stale_kind_relanded sc6_plain_under_key_then_dash sc7_empty_item_then_key sc8_item_then_one_col tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator v10_block_folded_indicators v14_key_1024 v17_key_1024_indented v18_comment_key_then_item v19_spec_two_comments v20_comment_key_then_map v21_tools_comment_then_item v24_gt_inside_value v25_bar_inside_value v4_colon_in_comment v5_url_colon v7_continuation_plain v8_open_parent_plain v9_block_literal w11_tab_in_block_content w7_tab_in_quote w8_tab_in_comment w_miscased_disallowed y2_blank_in_list y6_blank_comment_then_key y7_disallowed_blank
S9: 7 failed, 193 passed in 0.24s | n_failed 7 | exc ['AssertionError', 'KeyError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: sc5_stale_kind_relanded
    KeyError: kk2_plain_on_open_item oc3_item_after_landed_item_value sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item
S10: 3 failed, 197 passed in 0.14s | n_failed 3 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: er1_key_at_item_dash sc3_nested_item_then_plain sc5_stale_kind_relanded
S11: 200 passed in 0.17s | n_failed 0 | exc [] | missing - | wrong_exc - | lost_vs_114/05 - | OK
S12: 1 failed, 199 passed in 0.12s | n_failed 1 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: d3_item_after_scalar_key
S13: 25 failed, 175 passed in 0.35s | n_failed 25 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: c5_tools_col0_item_continuation g1_item_scalar_then_key g3_item_scalar_continuation g4_quoted_item_then_key k2_item_after_reset_key kk2_plain_on_open_item nc1_quoted_item_then_plain nc2_comment_item_then_plain nc3_flow_item_then_plain nc7_hash_in_word_item nk12_indented_comment_then_item nk7_item_after_empty_key nk9_tools_blank_then_item oc2_item_after_nested_item_value oc3_item_after_landed_item_value s6_list_at_key_indent sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item sc7_empty_item_then_key sc8_item_then_one_col v18_comment_key_then_item v19_spec_two_comments v21_tools_comment_then_item
S14: 12 failed, 188 passed in 0.39s | n_failed 12 | exc ['IndexError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    IndexError: kk2_plain_on_open_item oc3_item_after_landed_item_value pp1_key_on_plain_level pp2_nested_key_on_plain_level pp3_key_on_plain_under_open_item pp4_plain_continued pp5_sibling_key_after_plain s_no_space sc1_block_item_dedent sc2_block_item_content_col sc6_plain_under_key_then_dash v8_open_parent_plain
S15: 200 passed in 0.11s | n_failed 0 | exc [] | missing - | wrong_exc - | lost_vs_114/05 - | OK
S16: 7 failed, 193 passed in 0.20s | n_failed 7 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: g1_item_scalar_then_key g2_indented_item_scalar_then_key g4_quoted_item_then_key nc1_quoted_item_then_plain nc2_comment_item_then_plain nc3_flow_item_then_plain sc8_item_then_one_col
M82: 7 failed, 193 passed in 0.20s | n_failed 7 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: g1_item_scalar_then_key g2_indented_item_scalar_then_key g4_quoted_item_then_key nc1_quoted_item_then_plain nc2_comment_item_then_plain nc3_flow_item_then_plain sc8_item_then_one_col
M83: 3 failed, 197 passed in 0.15s | n_failed 3 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: er1_key_at_item_dash sc3_nested_item_then_plain sc5_stale_kind_relanded
M84: 3 failed, 197 passed in 0.15s | n_failed 3 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: d3_item_after_scalar_key k2_item_after_reset_key oc1_item_after_indented_value
M85: 3 failed, 197 passed in 0.15s | n_failed 3 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: k2_item_after_reset_key nk6_tools_col0_list sc5_stale_kind_relanded
M86: 2 failed, 198 passed in 0.14s | n_failed 2 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: nk6_tools_col0_list v19_spec_two_comments
M87: 2 failed, 198 passed in 0.13s | n_failed 2 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: k4_reopened_level_map sc5_stale_kind_relanded
M88: 13 failed, 187 passed in 0.23s | n_failed 13 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: g3_item_scalar_continuation k2_item_after_reset_key kk2_plain_on_open_item nc7_hash_in_word_item nk12_indented_comment_then_item nk7_item_after_empty_key s6_list_at_key_indent sc2_block_item_content_col sc4_nested_item_then_item sc7_empty_item_then_key sc8_item_then_one_col v18_comment_key_then_item v19_spec_two_comments
M73: 5 failed, 195 passed in 0.17s | n_failed 5 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: s1_map_dedent_between s2_tools_list_dedent s4_dedent_off_level s5_indented_first_line sc1_block_item_dedent
M74: 4 failed, 196 passed in 0.16s | n_failed 4 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: s7_nested_dash_levels sc3_nested_item_then_plain sc4_nested_item_then_item sc5_stale_kind_relanded
M75: 4 failed, 196 passed in 0.16s | n_failed 4 | exc ['AssertionError'] | missing - | wrong_exc - | lost_vs_114/05 - | OK
    AssertionError: s1_map_dedent_between s2_tools_list_dedent s4_dedent_off_level sc1_block_item_dedent
ROWS 57 OK 57 DEVIATION -
RESTORED sha256 9861f30de88fd57c4359df230e1b652a8966f20ae357f597e8973525fab09c3d == post-T4 9861f30de88fd57c4359df230e1b652a8966f20ae357f597e8973525fab09c3d
```

T6, full suite after the build. `python3 -m pytest -q`, last line:
```
1160 passed, 1 skipped in 110.37s (0:01:50)
```
Suite: 1160 passed, 1 skipped in 110.37s (0:01:50)

1160 = B 1141 + 19, same skip count (1), no failure at base or after. `python3 -m pytest -q tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator` → `1 passed in 0.02s` (real tree, 7 files, 21 lines). `python3 scripts/check_pipeline.py` before writing 05: exit 0, `115: in progress (FULL: next 05)`, I3 FAIL / A1 FAIL / INCOMPLETE / SKIPPED none.

T7: `python3.11 -m py_compile tests/test_agent_tools.py` → exit 0.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: tests/test_agent_tools.py | 74 +++++-; 1 file changed; no ccbot/, config/ or data/ file).

## Deviations from plan
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).

1. 04 says "114's 24 rows". 114/05's table and runner have 23 (I3b, I3c, B5, I3e, B1, B2, B3, S1-S16; 114/05's "21 of 24" count does not match its own table, which shows 20 killed + 3 equivalent). I ran all 23, so 57 rows in total, not 58. No row was dropped.
2. The `_frontmatter_error` docstring line is now 118 columns (was 113, the file's previous maximum), because 04 gives its text word for word (", 115" added). No line-length check is configured in the repo (no pyproject/setup.cfg/tox/flake8 setting). All new CASES lines are at most 113 columns as 04 asked.
3. Not a plan change, recorded for I3: like 114, failed ids come from a pytest hook plugin (`-p killplug`, scratch tools dir on PYTHONPATH); the pytest command is otherwise 04's. The plugin records setup and call failures.
4. Not a plan change: the T1 hook run used a pycache dir made with `mktemp -d -p <scratch>` inside my own scratch dir; every later run used Python mkdtemp.

No send-back: D-P has no mismatch, every non-equivalent row killed, T1/T3/T6 counts equal 04.

For A1 (03 D5, follow-up candidate, not fixed here): D5 (a) `hooks:` / `-` / ` b` / ` c: d` and (b) `a:` / `  |` / `    t` / `  m` give {Read, Write} after the build, while both PyYAML builds in both loaders reject them (T2 info rows). The D3 false INDENT(4) on `- |` / ` x` (114's A1 follow-up) is unchanged.

## Recurring issues checked
Read logs/recurring-issues.md first. Checked against this output:
- RI-001 (ESCALATED): each count measured, none assumed: B 1141+1s; T0 181; T1 11 failed/189 passed on the named ids; T2 11 raise/8 load; T3 200; T5 23 of 24 new killed + 1 equivalent, 6 of 6 survivors killed; T6 1160 = B + 19; real tree 1 passed.
- RI-014 (OPEN): no git or clone-depth path in the change; the `git diff` hunk is a paste only.
- RI-002 (GUARDED): no default added (diff grep 0); crashes recorded as crash (IndexError/KeyError), never as assert; P6 and S9 record both classes per id.
- RI-012 (GUARDED): each new check has a valid-looking negative pinned by a named mutant (nc7 by K3/K4, nc8 by N8, oc2 by C2, oc3 by C3/K2, pp4 by K5/P6, pp5 by P2, pp6 by P4, kk2 by K2); kills compared on full ids from the hook.
- RI-015 (GUARDED): every probe and mutant run sets PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX; env-check line pasted; asserted per row (`ENV True .../pyc-BUILD-...`). This item is one of A1's three watch items.
- RI-008 (GUARDED): `python3.11 -m py_compile` exit 0; no 3.11+ syntax.
- RI-009 (GUARDED): own mkdtemp dir, worktree inside it, no `git stash`, main checkout not switched.
- RI-006/RI-010 (GUARDED): file counts from the commands above; log line via `--log`, tests field = the `Suite:` line.
- RI-004/RI-005: 03's traces confirmed by running them (T1, T3, T5); no hand total used.
- RI-003, RI-007, RI-011, RI-013 do not apply (no calendar, scope change, merge base or realtest path).

RI-001: ESCALATED, unchanged (no filter or window rule; all counts measured)
RI-002: GUARDED, unchanged. The near miss (request shapes passing while PyYAML rejects them) is closed on this branch: nc1-nc3 NO_CONT, oc1 MAP_ITEM, pp1 VALUE, kk1 NO_KEY; post-merge probe N1, C1, P1, K1 each fail their named fixtures (here: N1 6, C1 1, P1 3, K1 1). D5 (a)/(b) remain documented known holes
RI-014: OPEN, unchanged (not touched)
RI-015: GUARDED, held (env line pasted; asserted per row; one of the 3 A1 watches)
