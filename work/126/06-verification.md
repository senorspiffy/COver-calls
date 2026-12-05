# 06 Verification - 126
Verdict: PASS (round 3; earlier rounds: r1 PASS, then A1 FAIL r1; r2 FAIL)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r2-pfon_4go
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r3-8v96jwwg

Head verified: 63f4dc1 (I2's build commit, branch HEAD). Worktrees, both made with `git worktree add --detach` at 63f4dc1 inside the scratch dir: `wt` (full suite only) and `wtm` (probe target, step checks, C-OO, mutants). `sha256sum tests/test_agent_tools.py` in `wtm` = `git show 63f4dc1:tests/test_agent_tools.py | sha256sum` = 4c0704e3c1b5659d431347440fe8523318240a6bd0804c883e90efe0429004ad, the same as 05's build sha. Own PyYAML 6.0.1 venv (`venv601`, no system site packages, `PYYAML_FORCE_LIBYAML=0 ... pip install --no-binary PyYAML "PyYAML==6.0.1" pytest`, the 04 route) inside the scratch dir. Every run set PYTHONDONTWRITEBYTECODE=1 (or `-I -B -X pycache_prefix=`) and its own fresh mkdtemp pyc dir in the scratch dir (RI-015). No git stash. Nothing run or edited in the main checkout except this file, 07 and the --log line. The main checkout holds item 130's uncommitted scripts/check_pipeline.py edit (I2's build of 130); I did not touch it.

## I1 audit (plan vs research)
- 03 is READY, and check_handoff re-run gives PASS (75 rows -> 56 / 15 / 4), the same as 03's pasted block (output below).
- 04 uses R3's map step by step: probe first (D-P stop rules word for word), blocks AG and PINS by text anchor, edits A, B, C1-C3 word for word, `test_no_unprobed_label` exactly 03 step 4, mutants U1/U2/K1/K2/K3, suite S0 + 16. The Rule trace covers every map step, D1-D4, D-P, each Missing-inputs row and the removed claims. The two DROPPED rows (Follow-up 1 and 2) are R3's own "not built here" items, with the scope call as reason.
- The three plan changes are sourced and do not add behaviour:
  1. 6.0.1 from a scratch venv: orchestrator fact (6.0.3 only on the system) plus PyPI/setup.py sources for `PYYAML_FORCE_LIBYAML=0`. I used the same route and got `6.0.1 False`, `yaml.__file__` inside my venv.
  2. Collected-ids rule for K2/K3: follows from the mutant texts (each renames one parametrized id); my runner asserts it and it held.
  3. C-OO: a run for 03 Missing inputs row 6, whose result 03 stated but planned no run for. It is a check, not a code change.
- Extra research 3 (pytest needed in the venv) checks out: tests/test_agent_tools.py base L132 `import pytest`, L134 `from conftest import REPO`; tests/conftest.py L5 `import pytest`.
- No unsourced addition found. One plan error inherited from 03: 04 "After step 2" expects `F0 + 15 passed, 0 failed` with only CASES changed, which cannot hold (see Deviation 1 below). It is an intermediate checkpoint and changes no built text.

## I2 audit (build vs plan)
- Only tests/test_agent_tools.py changed outside work/ and logs/ (`git show --stat 63f4dc1`: that file, 05, the I2 log line). No parser function, regex constant or other test changed (the diff has three hunks: docstring, CASES, the new test).
- Line by line against 03/04, by script on the built file (`doccheck2.py`, `ast.get_docstring`, whitespace collapsed outside backtick spans only):
```
096 == base with A: True
104 == base with B: True
119 == base with C1-C3: True
other paragraphs byte-equal: True 8
Item 096 base spans kept: False ['`a\t#b:`'] | spans split across lines: []
Item 104 base spans kept: True [] | spans split across lines: []
Item 119 base spans kept: True [] | spans split across lines: []
lines >77 in docstring: [(1, 80)]
backslash in A/B/C2/C3: [False, False, False, False] | non-ascii file: False
ids in doc: 14 | 'not checked' in flat lower doc: 0 base: 3
kept sentence: True | 'This says nothing...' base/new: 8 8
'YAML' bare (not PyYAML) in new texts: [[], [], [], []]
```
  The one base span not kept in 096 (`a<tab>#b:`) is inside the old label that edit A deletes, as planned. Line 1 (the summary line) is the only line over 77 and is unchanged from base. Every pre-existing backtick span in 104 and 119 is kept verbatim (Deviation 3 fixed). 03's new texts contain no bare "YAML" (D4).
- CASES and test, by exact-text count on the built file: 03 block AG (7 lines) directly after the kk2 entry and before `# Item 119:` = 1; 03 block PINS (9 lines) directly after the kp4 entry and before `}` = 1; 03 step 4 code directly after `test_known_disagreements_named` with two blank lines each side = 1. Keys in CASES: 6 `ag`, 14 kp/kf.
- Probe: my own probe script (written from 03's PROBE list, not 05's) gives row lines byte-identical to 05's outputs (i) and (ii) (`cmp` of the 35 row lines each: identical). The probe ran against the build file; its parser is unchanged from base (diff hunks above), so the test column equals the unedited file's.
- Deviations in 05, judged:
  1. Step-2 count `1 failed, 220 passed` instead of `F0 + 15, 0 failed`: confirmed by my own rebuild (build file with base docstring, no new test): `1 failed, 220 passed`, with `docstring ids != CASES ids: [the 9 new ids]`. The guard is meant to fail until the docstring names the ids, so the 03/04 checkpoint was wrong, not the build. Accepted. For A1: R3's Self-check 15 and I1's re-derivation both missed an intermediate state of an existing guard.
  2. Step-3 count measured on a rebuild: confirmed independently (build file minus `test_no_unprobed_label`): `221 passed`. Accepted.
  3. Re-wrap collapsed spaces inside backtick spans, caught and redone before any test: the built file keeps every pre-existing span (check above). Accepted.
  4. 6.0.1 source: this is 04 change 1, not a real deviation. Accepted.
- Connectivity re-done: `test_no_unprobed_label` is collected (222 ids in BUILD) and killed by U1, U2, O1, O2, C-OO; the 15 new CASES run through `test_agent_tools_parser`; `test_known_disagreements_named` reads the 9 new keys (K1-K3 kill it). No TODO/FIXME added.
- Grep reasons in 05: the ccbot/ missing-data grep (38) is pre-existing, the diff touches no ccbot/ file; the one `+`-line hit is re-wrapped docstring prose. Agreed. No data-hole check applies (no data window).
- 05's mutant worktree was at c3e948b with the build file copied in (sha matched); `git diff --stat c3e948b 63f4dc1 -- . ':!work' ':!logs'` lists only tests/test_agent_tools.py, so its other files equal the build commit's (RI-016). My runs are at 63f4dc1 itself.

## Tests re-run (output)
Env lines (RI-015), each a fresh dir: probe (i) `True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-p1-y1wjshjt`; probe (ii) `True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-p2-al73is9x`; suite `True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-suite-5mu80198`; C-OO `True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-OO-9nfu5z25 2` (2 = sys.flags.optimize); mutant rows print their own below.

Probe run (i) `venv601/bin/python -I -B -X pycache_prefix=<pyc-p1> probe.py wtm venv601` header and tail:
```
run venv601 yaml 6.0.1 False file /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/venv601/lib/python3.13/site-packages/yaml/__init__.py pytest 9.2.0
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-p1-y1wjshjt
rows 35 mismatched 0
exit 0
```
Probe run (ii) `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc-p2> python3 probe.py wtm system`:
```
run system yaml 6.0.3 True file /root/.local/lib/python3.13/site-packages/yaml/__init__.py pytest 9.1.1
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-p2-al73is9x
rows 35 mismatched 0
exit 0
```
The 35 row lines of each run are byte-identical to 05's (i) and (ii) blocks (05 L88-L122, L130-L164), so 05's probe table is reproduced; not pasted again.

Extra probes (information only, not in 03; the old 104 label's shape class beyond 03's rows), both versions/all loaders:
```
X1 flow after, quoted parent | 'description: "x"\n  [a] b\n...' | test text after closing bracket on frontmatter line 3 (item 087) | 6.0.1 Safe ParserError | 6.0.3 Safe ParserError | CSafe ParserError
X2 single-quote after, quoted parent | "description: 'x'\n  'a' b\n..." | test text after closing quote on frontmatter line 3 (item 080) | ParserError x3
X3 brace flow after, plain parent | 'description: x\n  {a} b\n...' | test text after closing bracket on frontmatter line 3 (item 087) | loads x3
X4 quote after on item continuation | 'hooks:\n- x\n  "a" b\n...' | test text after closing quote on frontmatter line 4 (item 080) | loads x3
```
All four fit the new 104 text (under a quoted value: agree, rejected; under a plain value: disagree). No contradiction.

tests/test_agent_tools.py at the build (BUILD row of the runner): `222 passed` = F0 206 + 16. Intermediate states (my rebuilds in `wtm`, restored, sha re-checked 4c0704e3...04ad, `git status --porcelain` empty): step 2 only `1 failed, 220 passed in 0.17s`; step 3 `221 passed in 0.17s`.

C-OO (`python3 -OO -m pytest -q -p no:cacheprovider` on the two guards, in `wtm`):
```
E       AssertionError: module docstring missing (run without -OO)
E       assert None is not None
E       AssertionError: module docstring missing (run without -OO)
E       assert None is not None
FAILED tests/test_agent_tools.py::test_known_disagreements_named - AssertionE...
FAILED tests/test_agent_tools.py::test_no_unprobed_label - AssertionError: mo...
2 failed, 1 warning in 0.09s
```

Full suite in `wt` at 63f4dc1 (`python3 -m pytest -q -p no:cacheprovider`):
```
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             I3 FAIL: 122
E             A1 FAIL: none
E             INCOMPLETE: none
E             SKIPPED: none
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1337 passed, 1 skipped in 241.84s (0:04:01)
```
Same counts as 05's `Suite:` line (1 failed, 1337 passed, 1 skipped). The only failure is the known 122 I3 FAIL (item 071). `tests/test_safety.py::test_every_py_compiles_on_oldest_python` and `test_no_shell_agents_leave_commands_to_orchestrator` run alone: `2 passed in 0.24s`. The compile test ran on python3.11 (3.11.18) only: python3.10 is not on PATH (`command not found`). `python3.11` ast.parse of the built file: ok.

check_handoff (`python3 scripts/check_handoff.py 126`, in `wtm` and in the main checkout, both exit 0):
```
sources count (unique URLs in 01-research.md): 6
fact-check rows: 75
totals line: 75 rows -> 56 as-is, 15 fixed, 4 removed
PASS
```

Mutants: my own runner (`runner.py`), in `wtm` at 63f4dc1. Per row: each before-string asserted to occur once; file restored from the build bytes with a sha256 check; pytest with `-p no:cacheprovider --junitxml` and a fresh pyc dir; collected ids asserted equal to BUILD's (K2/K3: with the one renamed id); a kill counts only for a failed id present and passing in BUILD. Rows U1-K3 are 03's; O1 and O2 are mine: put each original label paragraph back (096 and 104 paragraphs replaced by their base text), which is the original error, to show the new guard catches it.

Mutant rows: 7

| Row | Edit (before → after) | Failed id(s) | Message | pytest line | Result |
|---|---|---|---|---|---|
| U1 | `"""\nimport re` → `Not checked.\n"""\nimport re` | test_no_unprobed_label | a 'not checked' label is in the module docstring (item 126) | 1 failed, 221 passed | KILLED |
| U2 | `"""\nimport re` → `not\nchecked.\n"""\nimport re` | test_no_unprobed_label | a 'not checked' label is in the module docstring (item 126) | 1 failed, 221 passed | KILLED |
| K1 | `` `kp5_c0_split_continuation` `` → `` `x` `` | test_known_disagreements_named | docstring ids != CASES ids: ['kp5_c0_split_continuation'] | 1 failed, 221 passed | KILLED |
| K2 | `"kf2_col0_item_after_plain": (` → `"ag7_col0_item_after_plain": (` | test_known_disagreements_named | docstring ids != CASES ids: ['kf2_col0_item_after_plain'] | 1 failed, 221 passed | KILLED |
| K3 | `` `kp7_at_value` `` → `` `kf6_at_value` `` and `"kp7_at_value": (` → `"kf6_at_value": (` | test_known_disagreements_named | kf entry expects a pass: kf6_at_value | 1 failed, 221 passed | KILLED |
| O1 | built 096 paragraph → base 096 paragraph (label "Also rejected (YAML's reading not checked)" back) | test_no_unprobed_label | a 'not checked' label is in the module docstring (item 126) | 1 failed, 221 passed | KILLED |
| O2 | built 104 paragraph → base 104 paragraph (label "Not checked (YAML's reading not checked)" back) | test_no_unprobed_label | a 'not checked' label is in the module docstring (item 126) | 1 failed, 221 passed | KILLED |

Runner output, whole:
```
build sha256 4c0704e3c1b5659d431347440fe8523318240a6bd0804c883e90efe0429004ad
BUILD | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-mut-5eos82kv | exit 0 | 222 passed in 0.16s | ids 222 | failed []
U1 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-mut-sm7rq4x8 | exit 1 | 1 failed, 221 passed in 0.25s | ids 222 | failed ['test_no_unprobed_label'] | AssertionError: a 'not checked' label is in the module docstring (item 126) | KILLED
U2 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-mut-p8bwak92 | exit 1 | 1 failed, 221 passed in 0.21s | ids 222 | failed ['test_no_unprobed_label'] | AssertionError: a 'not checked' label is in the module docstring (item 126) | KILLED
K1 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-mut-7r3szquf | exit 1 | 1 failed, 221 passed in 0.30s | ids 222 | failed ['test_known_disagreements_named'] | AssertionError: docstring ids != CASES ids: ['kp5_c0_split_continuation'] | KILLED
K2 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-mut-yciiplar | exit 1 | 1 failed, 221 passed in 0.19s | ids 222 | failed ['test_known_disagreements_named'] | AssertionError: docstring ids != CASES ids: ['kf2_col0_item_after_plain'] | KILLED
K3 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-mut-4_p75q7c | exit 1 | 1 failed, 221 passed in 0.31s | ids 222 | failed ['test_known_disagreements_named'] | AssertionError: kf entry expects a pass: kf6_at_value | KILLED
O1 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-mut-5asoyeh7 | exit 1 | 1 failed, 221 passed in 0.27s | ids 222 | failed ['test_no_unprobed_label'] | AssertionError: a 'not checked' label is in the module docstring (item 126) | KILLED
O2 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw/pyc-mut-_sis8kmb | exit 1 | 1 failed, 221 passed in 0.33s | ids 222 | failed ['test_no_unprobed_label'] | AssertionError: a 'not checked' label is in the module docstring (item 126) | KILLED
restored sha256 4c0704e3c1b5659d431347440fe8523318240a6bd0804c883e90efe0429004ad
ROWS 7
```
7 of 7 killed, 0 equivalent. The five 03 rows give the same failed ids, messages and counts as 05's table (05's runner line reads `ROWS 5`).

## I1 audit (round 2)
- Round 2 is A1's send-back (logs/audit/2026-11-30-126.md F-1, docstring only). No 04 change was made or needed: A1's F-1 fix text is the source for every r2 edit, and A1 named it docstring-only with no new CASES. No unsourced addition from I1 in this round.
- F-2 (04 L27 / 07 point 1 "6.0.1 no longer installed system-wide") is wrong, as A1 found. Re-measured: `python3 -I -c 'import yaml; ...'` -> `6.0.1 False /usr/lib/python3/dist-packages/yaml/__init__.py`; without `-I` -> `6.0.3 True /root/.local/lib/python3.13/site-packages/yaml/__init__.py`. 05 r2 records the correction; it changes no class (my probe below).

## I2 audit (round 2)
- `git show --stat 6e4ab23`: tests/test_agent_tools.py (29 lines), work/126/05-build-report.md, logs/implementation/2026-11-30.md. The test-file diff is one hunk inside the Item 119 paragraph (L130-L151); no CASES, test, parser or regex line changed. `sha256sum` at the head = 094a41a3...88ef, equal to 05 r2's `build sha256`. The other files in `git diff --stat 63f4dc1 6e4ab23` (check_pipeline.py, test_pipeline_check.py, run-item.md, templates/request.md) are item 130's commit 2181689, not this item's.
- Against A1's fix text: kp5, kf3 and kf2 each carry A1's words. Docstring lines are 77 columns or less except line 1 (83, as at the base); file is ASCII (`grep -cP '[^\x00-\x7f]'` -> 0).
- Deviations, judged:
  1. r2-1 (kp5 also names `name: x`, form feed, P7): backed by a measured row (my P7: test pass, every loader ReaderError, 6.0.1 and 6.0.3). Accepted. But the same reasoning applies to VT/FS/GS/RS ending a line, which are still unnamed (F-r2-2).
  2. r2-2 (no wording guard; W1 survives): confirmed by my own W1-W3 (all SURVIVED). No plan step asked for a wording guard, so this is not a build defect; but it means a wrong or narrowed clause is caught only by review, which is how F-r2-1 got in. Accepted as a note.
  3. r2-3 (system 6.0.1 via `python3 -I`, no venv): accepted; my runs use the same route.
- Defect in the build (F-r2-1): the kf2 clause was narrowed. Round 1 said "right after an indented plain line under an earlier column-0 item" (any indent). Round 2 says "right after an indented plain line, compact-map line or `- |` content line at the node column of an earlier column-0 item", so the node-column condition now also applies to plain lines. Measured: a plain line at column 1, 3 or 4 (Z1, Y1, Z2) and a plain line at column 3 after a compact map (Y2) are rejected by the test while every loader loads them (KF). Round 1's wording named them; round 2's does not. The condition is right only for `- |` content (P5b col 3 and Z4 col 4 agree) and for a compact-map key line (Z3 col 3 agrees).
- Defect in the docstring claim (F-r2-2): the kept 096 sentence "The shapes where they disagree are named in the Item 119 paragraph." is still false for measured shapes of the old 096 label ("text split by `str.splitlines()` at \x0b, \x0c, \x1c, \x1d, \x1e, \x85, U+2028 or U+2029"):
  - KP (fail-open, RI-002 direction): VT, U+001C, U+001D, U+001E ending a line (Y3, Y4, Z5, Z6; kp5 names only a form feed there); a form feed or VT that splits into a column-0 key line (`description: a`, form feed, `b: c`, Y7; VT, Z8; kp5 names only "onto an indented continuation line" and "a form feed that ends a line").
  - KF: U+0085, U+2028, U+2029 inside a single-quoted value (Y6, Y5, Z7; kf3 says "a double-quoted value").
  - KF: the kf2 rows of F-r2-1.
  None of these was in 05 or round-1 06; I found them by probing the edges of each widened clause. They have the same root as A1's F-1: a closed-sounding claim over an open shape class.
- Connectivity: unchanged from round 1 (no new id, function or test; kp/kf set 14 = CASES set; both guards fail closed under -OO, pasted below).

## Tests re-run (round 2)
Own scratch dir (mkdtemp `i3-126-r2-`), worktree `wt` = `git worktree add --detach` at 6e4ab23. Every run set `PYTHONDONTWRITEBYTECODE=1` and `-B` (the probe header prints `dontwrite True`); mutant rows each print a fresh `pyc-mut-` dir. The wt had 0 `.pyc` before the runs. After the full suite and `python3.11 -m py_compile` it had 2 (`scripts/__pycache__/check_pipeline.cpython-313.pyc`, `tests/__pycache__/test_agent_tools.cpython-311.pyc`, both written in this run from head sources); I removed both before the mutant runner (`find -name '*.pyc' | wc -l` -> 0 before and after it) (RI-015). No git stash; nothing run in the main checkout except check_pipeline, the --log line and the commit.

Probe: my own script `tools/probe.py` (44 rows: every ag/kp/kf/nk16 id from `CASES` in wt, 03's info rows P1, P4, P5a/b, P6-VT/FS/GS/RS, P7, P9-LS/PS, P10-LS/PS, P22, H-2b, H-3, and my edge rows Y1-Y7) and `tools/probe2.py` (9 edge rows Z1-Z9). It imports `agent_tools` and `_fm` from wt's test file and loads the frontmatter with SafeLoader (and CSafeLoader where libyaml is present). 6.0.1: `python3 -I -B`; 6.0.3: `python3 -B`. Headers:
```
yaml 6.0.1 False /usr/lib/python3/dist-packages/yaml/__init__.py dontwrite True prefix /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r2-pfon_4go/pyc-p1-37pxa_1r isolated 1
yaml 6.0.3 True /root/.local/lib/python3.13/site-packages/yaml/__init__.py dontwrite True prefix /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r2-pfon_4go/pyc-p2-ibf92n9t isolated 0
```
The test and class columns are identical across 6.0.1 and 6.0.3 (`diff` of name/test/class columns: same, for both scripts); no MIXED row (0 in all four outputs). Full outputs: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r2-pfon_4go/probe601.txt, probe603.txt, probe2_601.txt, probe2_603.txt. Every CASES row and every 05 r2 row has the class 05 r2 gives (kp5, P6-VT/FS/GS/RS, P7 KP; kf3, P9-LS/PS KF; kf2, P4, P5a KF), so each named r2 clause holds as worded. The rows that are relevant to the findings, 6.0.3 run (6.0.1 is the same with no CSafe column):
```
P5b | '---\nhooks:\n- |\n   x\n- c\ntools: Read, Write\n---\nbody\n' | test pass | Safe: loads | CSafe: loads | agree
Y1-plain-col3 | '---\nhooks:\n- a\n   b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
Y2-map-col3 | '---\nhooks:\n- a: x\n   b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
Y3-VT-ends-line | '---\nname: x\x0b\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
Y4-FS-ends-line | '---\nname: x\x1c\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
Y5-LS-single-quote | "---\ndescription: 'a b'\ntools: Read, Write\n---\nbody\n" | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | CSafe: loads | KF
Y6-NEL-single-quote | "---\ndescription: 'a\x85b'\ntools: Read, Write\n---\nbody\n" | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | CSafe: loads | KF
Y7-FF-cont-col0-key | '---\ndescription: a\x0cb: c\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
Z1-plain-col1 | '---\nhooks:\n- a\n b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
Z2-plain-col4 | '---\nhooks:\n- a\n    b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
Z3-map-key-col3 | '---\nhooks:\n- a: x\n   b: y\n- c\ntools: Read, Write\n---\nbody\n' | test colon in unquoted value on frontmatter line 4 (item 104; quote the value) | Safe: ScannerError | CSafe: ScannerError | agree
Z4-block-col4 | '---\nhooks:\n- |\n    x\n- c\ntools: Read, Write\n---\nbody\n' | test pass | Safe: loads | CSafe: loads | agree
Z5-GS-ends-line | '---\nname: x\x1d\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
Z6-RS-ends-line | '---\nname: x\x1e\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
Z7-PS-single-quote | "---\ndescription: 'a b'\ntools: Read, Write\n---\nbody\n" | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | CSafe: loads | KF
Z8-VT-to-col0-key | '---\ndescription: a\x0bb: c\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
Z9-LS-to-col0-key | '---\ndescription: a b: c\ntools: Read, Write\n---\nbody\n' | test pass | Safe: loads | CSafe: loads | agree
```

tests/test_agent_tools.py in wt: 6.0.1 (`python3 -I -B -m pytest -q -p no:cacheprovider`) `222 passed in 0.13s`; 6.0.3 `222 passed in 0.15s`.

-OO on the two guards:
```
E       AssertionError: module docstring missing (run without -OO)
E       assert None is not None
E       AssertionError: module docstring missing (run without -OO)
E       assert None is not None
FAILED tests/test_agent_tools.py::test_known_disagreements_named - AssertionE...
FAILED tests/test_agent_tools.py::test_no_unprobed_label - AssertionError: mo...
2 failed, 1 warning in 0.06s
```
`python3.11 -m py_compile tests/test_agent_tools.py` -> exit 0. python3.10 is not on PATH, so the 3.10 half of `test_every_py_compiles_on_oldest_python` cannot run here.

Full suite in wt at 6e4ab23 (`PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider`), last lines:
```
E             I3 FAIL: 122
E             A1 FAIL: 126
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1374 passed, 1 skipped in 141.74s (0:02:21)
```
Same counts as 05 r2's `Suite:` line. The only failure lists the sent-back items 122 and 126 (item 071).

check_handoff (`python3 scripts/check_handoff.py 126`, in wt):
```
sources count (unique URLs in 01-research.md): 6
fact-check rows: 75
totals line: 75 rows -> 56 as-is, 15 fixed, 4 removed
PASS
```

Mutants: my own runner `tools/runner.py` in wt, on the head file. It asserts each before-string occurs once, restores the head bytes with a sha256 check after each row, asserts the collected ids equal BUILD's, and counts a kill only for an id that passed in BUILD. O1 is the original error (the base 096 label back); W1 is 05 r2's row, re-run; W2 and W3 are mine (remove the kp5 and kf2 widenings).

Mutant rows: 4

| Row | Edit (before → after) | Failed id(s) | Message | pytest line | Result |
|---|---|---|---|---|---|
| O1 | built 096 paragraph → base 096 paragraph (95f44fe) | test_no_unprobed_label | a 'not checked' label is in the module docstring (item 126) | 1 failed, 221 passed | KILLED |
| W1 | ` (also U+2028 or\nU+2029)` → (removed) | none | none | 222 passed | SURVIVED |
| W2 | ` (also a vertical tab, U+001C, U+001D or\nU+001E)` → (removed) | none | none | 222 passed | SURVIVED |
| W3 | kf2 clause from `, compact-map line or` to `column-0 item` (its 2 lines) → ` under an earlier column-0 item` (round 1 wording) | none | none | 222 passed | SURVIVED |

Runner output, whole:
```
build sha256 094a41a34eda42a2c9399aa7f896d58c93dea93f42bbbbe75e7b8fca047b88ef
BUILD | pyc /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r2-pfon_4go/pyc-mut-76p4gya_ | exit 0 | 222 passed in 0.15s | ids 222 | failed []
O1 | built 096 paragraph -> base 096 paragraph | pyc /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r2-pfon_4go/pyc-mut-v5_psr6h | exit 1 | 1 failed, 221 passed in 0.25s | ids 222 | failed ['test_no_unprobed_label'] | AssertionError: a 'not checked' label is in the module docstring (item 126) | KILLED
W1 | kf3 widening removed | pyc /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r2-pfon_4go/pyc-mut-9zi1csi9 | exit 0 | 222 passed in 0.17s | ids 222 | failed [] |  | SURVIVED
W2 | kp5 widening removed | pyc /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r2-pfon_4go/pyc-mut-r69eiq7w | exit 0 | 222 passed in 0.15s | ids 222 | failed [] |  | SURVIVED
W3 | kf2 widening removed | pyc /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r2-pfon_4go/pyc-mut-bzr5zin2 | exit 0 | 222 passed in 0.19s | ids 222 | failed [] |  | SURVIVED
restored sha256 094a41a34eda42a2c9399aa7f896d58c93dea93f42bbbbe75e7b8fca047b88ef
ROWS 4
```
The guard still catches the original error (O1). The W rows survive, as 05 r2 said: no test pins clause wording, only ids and the "not checked" phrase. 05 r2's own runner line reads `ROWS 3`.

## I1 audit (round 3)
- Round 3 is my r2 send-back (F-r2-1, F-r2-2), docstring only. No 04 change was made or needed: the fix text for both findings is in 06 r2 `## Sent back / sent to Audit (round 2)`, and I2 r3 follows it. No unsourced addition from I1 in this round.

## I2 audit (round 3)
- `git show --stat 8aee35f`: tests/test_agent_tools.py (27 lines), work/126/05-build-report.md, logs/implementation/2026-11-30.md. The test-file diff has two hunks, both inside the module docstring (end of the Item 096 paragraph; kf2 clause and the kf disclaimer in the Item 119 paragraph). No CASES, test, parser or regex line changed. `sha256sum` at the head (main checkout and my worktree) = 5342f0eb...ab2b, equal to 05 r3's `build sha256`. Docstring lines 77 columns or less except line 1 (83, as at the base); `LC_ALL=C grep -cP '[^\x00-\x7f]'` -> 0. `not checked` does not occur in the docstring (test passes; O1/O2 below put it back and fail).
- F-r2-1 (kf2 regression): closed. The clause now lists four line kinds, each with the columns measured KF. My rows K1-c1..c4 (plain line col 1-4 after a plain item), K2-c3/c4 (plain line col 3/4 after a compact-map item), K3 (compact-map key line at the node column), K4 (`- |` content at the node column) are KF on 6.0.1 and 6.0.3. To test that each sub-clause is true as a shape class and not only for its one example, I added variants with other keys, other words, two continuation lines, a later item, a key before `hooks:`, and `- >`: V1-V11, all KF. The left-out rows agree (E-c2, E-c1, A-c3, A-c4), so the clause names none of them.
- F-r2-2 (096 sentence): closed. The sentence now claims only "at least one measured shape for each of these roots". Root by root against my rows: form feed R-FF-kp5 and R-FF-ends (kp5); VT/FS/GS/RS R-VT/R-FS/R-GS/R-RS (kp5 "(also ...)"); U+0085 R-NEL-dq (kf3); U+2028/U+2029 R-LS-dq/R-PS-dq (kf3 "(also ...)"); column-0 item after an indented line, K1-K4 (kf2). All are KP or KF as named. The two "not named" examples hold: EX-VT-ends (`name: x`, VT) passes and every loader raises (KP), and EX-NEL-sq (U+0085 in a single-quoted value) is rejected and every loader loads (KF). Neither is named in the 119 paragraph: kp5 names VT only onto an indented continuation line, and kf3 names only a double-quoted value. "Other shapes of the same roots can disagree too, and not all of them are named" also covers my r2 rows Y4, Z5, Z6 (FS/GS/RS ending a line), Y7, Z8 (FF/VT into a column-0 key) and Y5, Z7 (LS/PS in a single-quoted value). The new kf disclaimer matches the kp one.
- The 096 paragraph's agree sentences (ag1, ag2) still hold: AG-ff-col0 and AG-nel-cont agree, and so do the CASES rows ag1-ag6 and nk16.
- Deviations, judged:
  1. r3-1 (kf2 not restored to round-1 scope): accepted. My r2 fix text suggested "an indented plain line under an earlier column-0 item" for plain lines. It is false for a plain line at column 1 or 2 after a compact-map item: E-c1 and E-c2 are rejected by the test and raise in every loader (agree), on both versions. I2's narrower clause is the correct one. "Columns past 4 were not probed, so they are not claimed" is true: the clause says "column 1 to 4" and "column 3 or 4".
  2. r3-2 (I2's mutants not run with scripts/mutants.py): accepted. Item 124 (which adds the rule) is unverified, and check_pipeline gates `Mutant base:` from MUTANT_BASE_FROM = 131. I2's runner has the same checks (sha256 restore, equal id sets, kills only by ids passing in BUILD). My own agent file (from ab4effa) now says to use `scripts/mutants.py --ref <build sha>`, so I ran my mutants with it at 8aee35f (below). Its rows M1/W1/W2 match I2's M1/W1/W2 results.
  3. r3-3 (bare kp5/kf3/kf2 in the 096 paragraph): accepted. KNOWN_RE needs `_\w+`, so the bare words add no id. `test_known_disagreements_named` passes at the head (id set 14 = CASES), and M1 below shows it still reads the 119 ids. Each bare word names exactly one full id that appears in the 119 paragraph, so a reader can resolve it.
- Connectivity: unchanged since round 1 (no new id, function or test). The guards still fail closed under -OO (pasted below).

## Tests re-run (round 3)
Own scratch dir (mkdtemp `i3-126-r3-`); worktree `wt` = `git worktree add --detach` at 8aee35f inside it. Every run set `PYTHONDONTWRITEBYTECODE=1` and its own fresh `pyc-` dir in the scratch dir (`-X pycache_prefix=` under `-I`, else `PYTHONPYCACHEPREFIX`). `wt` had 0 `.pyc` before my runs. The full suite wrote one, `scripts/__pycache__/check_pipeline.cpython-313.pyc` (its child processes ran check_pipeline with no prefix set). I deleted it before the targeted re-run, and the count was 0 after that. The mutant run used mutants.py's own fresh worktree. No git stash. Nothing was edited in the main checkout except this file, 07 and the --log line.

Probe: my own script `tools/probe.py`, 57 rows: every ag/kp/kf/nk16 id from wt's `CASES` (20), each root shape the 096 sentence cites (R-*), the two 096 examples (EX-*), each kf2 sub-clause (K1-K4) with variants (V1-V11), the left-out edges (E-c1, E-c2, A-c3, A-c4), and the 096 agree forms (AG-*). It imports `agent_tools` and `_fm` from wt's test file and loads the frontmatter with SafeLoader, plus CSafeLoader where `__with_libyaml__` is True. Class: KP (the test passes, every loader raises), KF (the test rejects, every loader loads), agree, or MIXED (the loaders differ). 6.0.1: `PYTHONDONTWRITEBYTECODE=1 python3 -I -B -X pycache_prefix=<pyc> tools/probe.py wt`. 6.0.3: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc> python3 -B tools/probe.py wt`. 6.0.1 header:
```
yaml 6.0.1 False /usr/lib/python3/dist-packages/yaml/__init__.py dontwrite True prefix /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r3-8v96jwwg/pyc-p1-hQFr isolated 1
```
`diff` of the name, test and class columns, 6.0.1 against 6.0.3: `SAME`. `grep -c MIXED` -> 0 in both. Full 6.0.1 output: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r3-8v96jwwg/probe601.txt. 6.0.3 output, whole:
```
yaml 6.0.3 True /root/.local/lib/python3.13/site-packages/yaml/__init__.py dontwrite True prefix /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r3-8v96jwwg/pyc-p2-KKBo isolated 0
ag1_ff_split_to_col0 | '---\ndescription: a\x0cb\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 3 (item 096) | Safe: ReaderError | CSafe: ReaderError | agree
ag2_nel_continuation | '---\ndescription: a\x85  b\ntools: Read, Write\n---\nbody\n' | test pass | Safe: loads | CSafe: loads | agree
ag3_text_after_quote_quoted_parent | '---\ndescription: "x"\n  "a" b\ntools: Read, Write\n---\nbody\n' | test text after closing quote on frontmatter line 3 (item 080) | Safe: ParserError | CSafe: ParserError | agree
ag4_dash_continuation | '---\ndescription: x\n  - y\ntools: Read, Write\n---\nbody\n' | test pass | Safe: loads | CSafe: loads | agree
ag5_at_on_continuation | '---\ndescription: x\n  @y\ntools: Read, Write\n---\nbody\n' | test pass | Safe: loads | CSafe: loads | agree
ag6_at_inside_value | '---\ndescription: a@b\ntools: Read, Write\n---\nbody\n' | test pass | Safe: loads | CSafe: loads | agree
kf1_block_item_one_col | '---\nhooks:\n- |\n x\ntools: Read, Write\n---\nbody\n' | test indent matches no open level on frontmatter line 4 (item 106) | Safe: loads | CSafe: loads | KF
kf2_col0_item_after_plain | '---\nhooks:\n- a\n  b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
kf3_nel_in_double_quote | '---\ndescription: "a\x85b"\ntools: Read, Write\n---\nbody\n' | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | CSafe: loads | KF
kf4_text_after_quote_on_cont | '---\ndescription: x\n  "a" b\ntools: Read, Write\n---\nbody\n' | test text after closing quote on frontmatter line 3 (item 080) | Safe: loads | CSafe: loads | KF
kf5_text_after_flow_on_cont | '---\ndescription: x\n  [a] b\ntools: Read, Write\n---\nbody\n' | test text after closing bracket on frontmatter line 3 (item 087) | Safe: loads | CSafe: loads | KF
kp1_plain_then_key_on_open_item | '---\nhooks:\n-\n b\n c: d\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ScannerError | CSafe: ScannerError | KP
kp2_plain_at_block_header_col | '---\na:\n  |\n    t\n  m\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ParserError | CSafe: ParserError | KP
kp3_block_dedent_inside | '---\ndescription: |\n    a\n  b\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ParserError | CSafe: ParserError | KP
kp4_block_blank_wider | '---\na: |\n    \n  x\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ParserError | CSafe: ParserError | KP
kp5_c0_split_continuation | '---\ndescription: a\x0c  b\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
kp6_c0_inline | '---\ndescription: a\x01b\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
kp7_at_value | '---\ndescription: @x\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ScannerError | CSafe: ScannerError | KP
kp8_percent_value | '---\ndescription: %x\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ScannerError | CSafe: ScannerError | KP
kp9_grave_value | '---\ndescription: `x`\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ScannerError | CSafe: ScannerError | KP
nk16_tab_hash_empty_key_then_item | '---\na\t#b:\n- x\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 2 (item 096) | Safe: ScannerError | CSafe: ParserError | agree
R-FF-kp5 | '---\ndescription: a\x0c  b\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
R-VT | '---\ndescription: a\x0b  b\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
R-FS | '---\ndescription: a\x1c  b\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
R-GS | '---\ndescription: a\x1d  b\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
R-RS | '---\ndescription: a\x1e  b\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
R-FF-ends | '---\nname: x\x0c\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
R-NEL-dq | '---\ndescription: "a\x85b"\ntools: Read, Write\n---\nbody\n' | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | CSafe: loads | KF
R-LS-dq | '---\ndescription: "a\u2028b"\ntools: Read, Write\n---\nbody\n' | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | CSafe: loads | KF
R-PS-dq | '---\ndescription: "a\u2029b"\ntools: Read, Write\n---\nbody\n' | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | CSafe: loads | KF
EX-VT-ends | '---\nname: x\x0b\ntools: Read, Write\n---\nbody\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
EX-NEL-sq | "---\ndescription: 'a\x85b'\ntools: Read, Write\n---\nbody\n" | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | CSafe: loads | KF
K1-c1 | '---\nhooks:\n- a\n b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
K1-c2 | '---\nhooks:\n- a\n  b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
K1-c3 | '---\nhooks:\n- a\n   b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
K1-c4 | '---\nhooks:\n- a\n    b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
V1-otherkey | '---\nskills:\n- foo bar\n  baz qux\n- zz\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
V2-two-cont | '---\nhooks:\n- a\n  b\n  c\n- d\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 6 (item 096) | Safe: loads | CSafe: loads | KF
V3-second-item | '---\nhooks:\n- z\n- a\n  b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 6 (item 096) | Safe: loads | CSafe: loads | KF
V4-c2-after-name | '---\nname: x\nhooks:\n- a\n  b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 6 (item 096) | Safe: loads | CSafe: loads | KF
V5-c3-words | '---\nhooks:\n- one two\n   three\n- four\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
K2-c3 | '---\nhooks:\n- a: x\n   b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
K2-c4 | '---\nhooks:\n- a: x\n    b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
V6-c3-words | '---\nskills:\n- k: v w\n   more\n- z\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
V7-c4-words | '---\nskills:\n- k: v w\n    more\n- z\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
E-c2 | '---\nhooks:\n- a: x\n  b\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 4 (item 096) | Safe: ScannerError | CSafe: ScannerError | agree
E-c1 | '---\nhooks:\n- a: x\n b\n- c\ntools: Read, Write\n---\nbody\n' | test indent matches no open level on frontmatter line 4 (item 106) | Safe: ParserError | CSafe: ParserError | agree
K3 | '---\nhooks:\n- a: x\n  b: y\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
V8-k3-words | '---\nskills:\n- name: q\n  kind: r\n- z\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
V9-k3-two | '---\nhooks:\n- a: x\n  b: y\n  c: z\n- d\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 6 (item 096) | Safe: loads | CSafe: loads | KF
K4 | '---\nhooks:\n- |\n  x\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
V10-k4-two | '---\nhooks:\n- |\n  x\n  y\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 6 (item 096) | Safe: loads | CSafe: loads | KF
V11-k4-gt | '---\nhooks:\n- >\n  x\n- c\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
A-c3 | '---\nhooks:\n- |\n   x\n- c\ntools: Read, Write\n---\nbody\n' | test pass | Safe: loads | CSafe: loads | agree
A-c4 | '---\nhooks:\n- |\n    x\n- c\ntools: Read, Write\n---\nbody\n' | test pass | Safe: loads | CSafe: loads | agree
AG-ff-col0 | '---\ndescription: a\x0cb\ntools: Read, Write\n---\nbody\n' | test no key on frontmatter line 3 (item 096) | Safe: ReaderError | CSafe: ReaderError | agree
AG-nel-cont | '---\ndescription: a\x85  b\ntools: Read, Write\n---\nbody\n' | test pass | Safe: loads | CSafe: loads | agree
rows 57
```

tests/test_agent_tools.py in wt: 6.0.1 (`python3 -I -B -X pycache_prefix=<pyc> -m pytest -q -p no:cacheprovider`) `222 passed in 0.14s`; 6.0.3 `222 passed in 0.17s`.

-OO on the two guards (`python3 -OO -B -m pytest -q -p no:cacheprovider tests/test_agent_tools.py -k "known_disagreements_named or no_unprobed_label"`):
```
E       AssertionError: module docstring missing (run without -OO)
E       assert None is not None
E       AssertionError: module docstring missing (run without -OO)
E       assert None is not None
FAILED tests/test_agent_tools.py::test_known_disagreements_named - AssertionE...
FAILED tests/test_agent_tools.py::test_no_unprobed_label - AssertionError: mo...
2 failed, 220 deselected, 1 warning in 0.07s
```
`python3.11 -m py_compile tests/test_agent_tools.py` -> exit 0. python3.10 is not on PATH, so the 3.10 half of `test_every_py_compiles_on_oldest_python` is skipped here (the suite's 1 skip).

Full suite in wt at 8aee35f (`env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc> python3 -m pytest -q -p no:cacheprovider`), last lines:
```
tests/test_pipeline_check.py:247: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1472 passed, 1 skipped in 269.26s (0:04:29)
```
Same counts as 05 r3's `Suite:` line. I re-ran the failing test alone and its red lines are the known ones only:
```
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             126: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             I3 FAIL: 122, 126
E             A1 FAIL: none
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: none
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
```

check_handoff (`python3 scripts/check_handoff.py 126`, in wt):
```
sources count (unique URLs in 01-research.md): 6
fact-check rows: 75
totals line: 75 rows -> 56 as-is, 15 fixed, 4 removed
PASS
```

Mutants: `scripts/mutants.py` at the committed build sha, run from the main checkout with `--scratch` set to my scratch dir. Rows file: `rows.json` in my scratch dir. O1 and O2 are the original error (the base 95f44fe 096 and 104 paragraphs, with their "(YAML's reading not checked)" labels, put back). M1 renames the kf2 id in the docstring. W1 closes the 096 sentence again, and W2 removes the new kf disclaimer. Env check (`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'`):
```
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r3-8v96jwwg/pyc-chew8mmj
```
Command: `PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/mutants.py --ref 8aee35f --rows <scratch>/rows.json --paths tests/test_agent_tools.py --scratch <scratch>` -> exit 0.

Mutant base: 222 ids at 8aee35f6071c
Mutant rows: 5

| Row | Edit (before → after) | Failed id(s) | Message | pytest line | Result |
|---|---|---|---|---|---|
| O1 | built 096 paragraph → base 096 paragraph (95f44fe) | test_no_unprobed_label | a 'not checked' label is in the module docstring (item 126) | 1 failed of 222 ids | KILLED |
| O2 | built 104 paragraph → base 104 paragraph (95f44fe) | test_no_unprobed_label | a 'not checked' label is in the module docstring (item 126) | 1 failed of 222 ids | KILLED |
| M1 | ``kf2_col0_item_after_plain`),`` → ``kf2_col0_item_after_plainX`),`` | test_known_disagreements_named | docstring ids != CASES ids: ['kf2_col0_item_after_plain', 'kf2_col0_item_after_plainX'] | 1 failed of 222 ids | KILLED |
| W1 | `at least one measured shape for` → `all of them, for` | none | none | 0 failed of 222 ids | SURVIVED |
| W2 | ` That does not show that no other file PyYAML loads is\nrejected.` → (removed) | none | none | 0 failed of 222 ids | SURVIVED |

Runner output, whole:
```
REF 8aee35f = 8aee35f6071cdb7ca91495e16370a9cf1d594b0e
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8aee35f6071c:pyproject.toml
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 8aee35f6071c:tests/conftest.py
FILE tests/test_agent_tools.py sha256 5342f0ebc7bfc8ae78f1a95a11e086f473a7588789a1b60bc8d5ccbca850ab2b == 8aee35f6071c:tests/test_agent_tools.py
CLEAN 0 lines
SELECT tests/test_agent_tools.py
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r3-8v96jwwg/tmp3heu82m2/pyc-base-0piilbmx
BASE exit 0 | 222 ids | 8aee35f6071c | 222 passed, 0 skipped
O1 KILLED | 1 failed of 222 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r3-8v96jwwg/tmp3heu82m2/pyc-0-tafs9ehz
    FAILED tests.test_agent_tools::test_no_unprobed_label
RESTORED tests/test_agent_tools.py sha256 5342f0ebc7bf
O2 KILLED | 1 failed of 222 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r3-8v96jwwg/tmp3heu82m2/pyc-1-q57tg_3h
    FAILED tests.test_agent_tools::test_no_unprobed_label
RESTORED tests/test_agent_tools.py sha256 5342f0ebc7bf
M1 KILLED | 1 failed of 222 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r3-8v96jwwg/tmp3heu82m2/pyc-2-o6aou64w
    FAILED tests.test_agent_tools::test_known_disagreements_named
RESTORED tests/test_agent_tools.py sha256 5342f0ebc7bf
W1 SURVIVED | 0 failed of 222 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r3-8v96jwwg/tmp3heu82m2/pyc-3-xeyev76h
RESTORED tests/test_agent_tools.py sha256 5342f0ebc7bf
W2 SURVIVED | 0 failed of 222 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r3-8v96jwwg/tmp3heu82m2/pyc-4-g9zbz60s
RESTORED tests/test_agent_tools.py sha256 5342f0ebc7bf
ROWS 5
```
The Message column for M1 comes from my hand runner. Before mutants.py I ran the same five rows with my r2 runner (copied into this round's dir), on wt against my copies of the built and base files. It gave the same KILLED and SURVIVED result for each row, and printed this message for M1. mutants.py prints failed ids only. The guard catches the original error for both labels (O1 and O2; the bug's guardrail is in place). The W rows survive as in rounds 1 and 2: no test pins the wording of a clause, so a closed-sounding claim is caught only by review. This is a note for A1, not a defect of this build (no plan step asked for a wording guard).

## Real-data effect (diff_reports output, pasted)
not required (round 1 `git show --stat 63f4dc1`, round 2 `git show --stat 6e4ab23` and round 3 `git show --stat 8aee35f`: tests/test_agent_tools.py, work/126/05-build-report.md, logs/implementation/2026-11-30.md; no TRIGGER file or TRIGGER_DIRS path)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-016, RI-002, RI-004, RI-005, RI-006, RI-008, RI-009, RI-010, RI-012, RI-015
- RI-001 (ESCALATED): each feasibility number re-measured and equal to what the docstring/plan cites: probe rows 35 (mismatched 0, both runs); kp/kf ids 5 → 14 (docstring set = CASES set); `ag` keys 0 → 6; "not checked" 3 → 0; real tree unchanged (`test_no_shell_agents_leave_commands_to_orchestrator` passes, no parser change). The C1 claim "items 115, 119 and 126" with "6.0.1 (SafeLoader) and 6.0.3 (SafeLoader and CSafeLoader)" matches the versions my probe printed.
- RI-014 (OPEN): no git, clone or check_pipeline path touched. Not applicable.
- RI-016 (OPEN): my runner has a BUILD run (exit 0, 222 ids), sha256 file check per row, collected-ids assertion per row, kills only by ids passing in BUILD; 05's worktree base checked above. Held.
- RI-002 (GUARDED; near miss for 126, not counted): no removed default exists to put back (test-only diff, no ccbot/ change), so the RI-002 probe is O1/O2: the original unprobed labels restored → 1 failed each. kp pins name the files PyYAML rejects that pass (the RI-002 direction), so a silent drift fails `test_known_disagreements_named` (K1-K3). A missing `__doc__` fails closed (C-OO).
- RI-004/RI-005: every docstring clause re-checked against the measured rows (A: nk16, ag1 reject + raise, ag2 pass + load; B: ag3 reject + raise, ag4-ag6 pass + load; C2 kp5-kp9 pass + raise in all 3 runs; C3 kf2-kf5 reject + load in all 3 runs).
- RI-006: `Mutant rows: 7` copied from my runner's fenced `ROWS 7`; 05's `ROWS 5` quoted in prose only. Counts 206/220/221/222/1337 are from pasted output.
- RI-008: python3.11 compile test passes; python3.10 absent (said above).
- RI-009: everything in my own scratch dir and worktrees; I2's 130 edit in the main checkout untouched; no git stash.
- RI-010: log line via `check_pipeline.py --log`, commit via `commit_step.py`.
- RI-012: the new guard tests for a fixed phrase anywhere in the whole normalised docstring; it does not classify an error or reply from text (item 059 rule not triggered). Its near-negatives are in the built text itself ("Checked against", "does not split", "does not show") and the BUILD row passes on them. KNOWN_RE unchanged; both mismatch directions killed (K1, K2).
- RI-015: env line pasted for every run; fresh pyc dir each.
- Not applicable: RI-003, RI-007 (FULL, 01-05 present), RI-011, RI-013. No 001 rule the person follows changes; no simulator/replay (item 062) is involved.
- Round 2 (same entries, re-checked on 6e4ab23):
  - RI-001: every count re-measured (probe 44 + 9 rows, 0 MIXED, classes equal across 6.0.1 and 6.0.3; kp/kf ids 14 = CASES; 222 tests; `ROWS 4`). The claims checked against measurement are the three r2 clauses and the 096 sentence; the sentence fails (F-r2-2).
  - RI-002: the r2 build leaves measured fail-open shapes unnamed under a sentence that says they are named (Y3, Y4, Z5, Z6, Y7, Z8: test passes, every loader raises). The RI-002 probe is O1 (original label back, KILLED). Near miss, before merge; for A1 to count.
  - RI-004/RI-005: each r2 clause re-checked against its own rows: kp5/P6-*/P7 KP, kf3/P9-* KF, kf2/P4/P5a KF hold. The kf2 wording excludes measured KF rows (F-r2-1).
  - RI-006: `Mutant rows: 4` copied from my fenced `ROWS 4`; 05 r2's `ROWS 3` quoted in prose only; 1374 and 222 from pasted output.
  - RI-008: python3.11 py_compile exit 0; python3.10 not on PATH.
  - RI-009: own r2 scratch dir and worktree only; untracked scripts/mutants.py in the main checkout belongs to another item and was not touched; no git stash.
  - RI-010: log line via `check_pipeline.py --log`, commit via `commit_step.py`.
  - RI-012: no new text classifier; the guards are unchanged since round 1 (negatives as in round 1).
  - RI-014: not applicable (no git or clone path touched).
  - RI-015: `PYTHONDONTWRITEBYTECODE=1` and `-B` on every run; 2 pyc written by the suite and py_compile were deleted before the mutant runner; 0 before and after it.
  - RI-016: BUILD row exit 0 with 222 ids; ids equal per row; sha256 restored per row; final sha equals the head file's.
- Round 3 (same entries, re-checked on 8aee35f):
  - RI-001 (ESCALATED): I re-measured every count cited: probe 57 rows, 0 MIXED, classes equal on 6.0.1 and 6.0.3; kp/kf ids 14 = CASES; 222 tests; suite 1472/1/1; `ROWS 5`, `BASE ... 222 ids`. Each r3 claim has a measured row: every root in the 096 sentence (R-*), both "not named" examples (EX-*), each kf2 sub-clause plus variants (K1-K4, V1-V11 KF), and the left-out edges (E-*, A-* agree).
  - RI-002 (GUARDED; near miss for 126, not counted): this diff removes no default, so I used O1/O2 (the original unprobed labels put back) as the RI-002 probe: both KILLED by `test_no_unprobed_label`. The 096 sentence no longer claims a closed set, so the fail-open rows of r2 (Y3, Y4, Z5, Z6, Y7, Z8) are covered by a true statement and one of them is named as an example.
  - RI-004/RI-005: each r3 clause was checked against its own rows (I2 audit round 3). All hold.
  - RI-006: `Mutant rows: 5` and `Mutant base: 222 ids at 8aee35f6071c` are copied from mutants.py's fenced `ROWS 5` and `BASE exit 0 | 222 ids | 8aee35f6071c`. 05 r3's `ROWS 4` is quoted in prose only. My hand runner's own ROWS line is not pasted.
  - RI-008: python3.11 py_compile exit 0; python3.10 is not on PATH.
  - RI-009: I used my own r3 scratch dir and worktree only, and ran no git stash. mutants.py made and removed its own worktree under my scratch dir.
  - RI-010: log line via `check_pipeline.py --log`, commit via `commit_step.py`.
  - RI-012: no new text classifier; the guards are unchanged since round 1.
  - RI-014: not applicable (no git or clone path touched).
  - RI-015: every run set `PYTHONDONTWRITEBYTECODE=1` and a fresh prefix, and the env line is pasted. The one pyc the suite wrote was deleted before my next run (0 after). mutants.py printed `ENV True <prefix>` per row.
  - RI-016 (OPEN): mutants.py BASE exit 0 with 222 ids; FILE sha256 equal to the blob at 8aee35f; CLEAN 0 lines; RESTORED sha per row; kills only by ids passing in BASE. Held.

## Pipeline line (step 2)
check_pipeline line: `126: A1 FAIL (FULL; sent back, needs a later A1 PASS line (item 042))`

Round 3: run in the main checkout at 8aee35f plus this file, 07 and the --log line (`02:07 | I3 | 126 | PASS | sent to audit: yes`), after all three were written; exit 1. The 126 line is A1 FAIL, not I3 FAIL: this PASS round clears the item-071 state, and the last `A1 result:` line in 07 is still A1's round-1 FAIL until A1 adds its round-3 result (the same as item 096 07 point 5). Not SKIPPED or INCOMPLETE. The other red lines are the known ones: `I3 FAIL: 122`, `A1 FAIL: 126`, `LOOP LIMIT: 122`, `UNTRACKED CHANGE: ab4effa` (item 124). STUCK, INCOMPLETE, UNCOMMITTED STEP and SKIPPED are all `none`. Round 2's line was `126: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))`.

Round 2: run in the main checkout (whose scripts/check_pipeline.py holds another item's uncommitted edit) and again with the committed script (`git show HEAD:scripts/check_pipeline.py` copied into my scratch dir, run from the repo root); both print the line above. Both ran after this file and the --log line (`01:14 | I3 | 126 | FAIL | sent to audit: no`) were written; exit 1, with `I3 FAIL: 122, 126` (this FAIL round is expected, item 071), STUCK, A1 FAIL, INCOMPLETE, UNTRACKED CHANGE, UNCOMMITTED STEP and SKIPPED all `none`. Round 1's line was `126: awaiting A1 (FULL)`.

Run in the main checkout after this file and the --log line were written, with the committed script (`git show HEAD:scripts/check_pipeline.py` copied into the scratch dir and run from the repo root) and with the working copy that holds 130's uncommitted edit; both print the line above. Both exit 1, only because of `I3 FAIL: 122` (item 071).

## Sent back / sent to Audit (round 3)
PASS, round 3. Sent back: none. Sent to Audit: yes (work/126/07-audit-task.md `## Audit task (round 3)`). Judged against the request: no "(YAML's reading not checked)" label is left (O1, O2 KILLED; the test passes at the head), and every claim in the 096 and 119 paragraphs that r1-r3 touched is true on PyYAML 6.0.1 (`python3 -I`) and 6.0.3 (Safe and CSafe) by the 57-row probe. F-r2-1 and F-r2-2 are closed. Deviations r3-1, r3-2 and r3-3 are accepted. Notes for A1, none blocking:
1. Clause wording is still not pinned by any test (W1, W2 SURVIVED; r1/r2 W rows too).
2. Measured disagreements that are still unnamed but covered by "not all of them are named" or the kp/kf disclaimers: Y4, Z5, Z6, Y7, Z8 (KP) and Y5, Z7 (KF) from 06 r2; H-2b and H-3 from 05 r1.
3. The full suite's child processes wrote `scripts/__pycache__/check_pipeline.cpython-313.pyc` into the worktree even though the outer pytest had a prefix set (see Tests re-run (round 3)). It did not affect a mutant run here, but it is relevant to RI-015.

## Sent back / sent to Audit (round 2)
FAIL, round 2. Sent back to: I2 (docstring only; no plan change needed, A1 already allowed both fix routes). Sent to Audit: no. No new 07 is written; the round-1 07 stays as committed and is stale until a later PASS round.

Problems for I2:
1. F-r2-1 (regression from round 1). The kf2 clause's "at the node column of an earlier column-0 item" now also limits the plain-line case. Measured KF that round 1 named and round 2 does not: `hooks:` / `- a` / ` b` / `- c` (Z1, col 1), `   b` (Y1, col 3), `    b` (Z2, col 4), `- a: x` / `   b` / `- c` (Y2). Fix: keep the node-column condition only for the `- |` content line (P5b col 3 and Z4 col 4 agree) and the compact-map key line (Z3 col 3 agrees), e.g. "right after an indented plain line under an earlier column-0 item, or after a compact-map line or `- |` content line at that item's node column".
2. F-r2-2. The 096 sentence "The shapes where they disagree are named in the Item 119 paragraph." is false for measured rows of the old 096 label's class: VT, U+001C, U+001D, U+001E ending a line (Y3, Y4, Z5, Z6; KP); form feed or VT splitting into a column-0 key line (Y7, Z8; KP); U+0085, U+2028, U+2029 in a single-quoted value (Y6, Y5, Z7; KF). Required: reword the sentence so it claims only the measured shapes (A1's second route), e.g. "The measured shapes where they disagree are named in the Item 119 paragraph; other shapes of the same kinds may disagree too (work/126/05, 06).", and add to the kf list the same disclaimer the kp list has ("That does not show that no other file PyYAML loads is rejected."). Recommended as well: widen kp5 ("at a form feed, vertical tab, U+001C, U+001D or U+001E, onto an indented continuation line, into a column-0 key line or at the end of a line") and kf3 ("a single- or double-quoted value"), each backed by a re-probed row on 6.0.1 (`python3 -I`) and 6.0.3. Without the reword any further edge probe can make the sentence false again (round 1 F-1, round 2 F-r2-2).
3. Keep: lines 77 columns or less, ASCII, every kp/kf id unsplit, `test_no_unprobed_label` and `test_known_disagreements_named` passing, O1 still KILLED. The W rows (wording not pinned) stay a note for A1 unless I1 adds a wording guard.

## Sent back / sent to Audit
PASS, round 1. Sent to Audit: yes (work/126/07-audit-task.md). Nothing sent back. Findings for A1, none blocking:
1. 03/04 step-2 checkpoint (`F0 + 15, 0 failed`) cannot hold; measured `1 failed, 220 passed` (Deviation 1). No effect on the build.
2. Measured disagreements left unnamed in the docstring by R3's one-id-per-root decision (D2): kf-class P4 (`hooks:` / `- a: x` / `  b: y` / `- c`) and P5a (`- |` / `  x` / `- c`) are rejected by the test while every loader loads them, but the kf2 clause names only "an indented plain line". kp-class P7, VT/FS/GS/RS, H-2b (DEL, not C0) and H-3 pass while every loader raises; only the disclaimer "That does not show that no other file PyYAML rejects passes." covers them. The old 096 label's VT/FS/GS/RS/LS/PS mentions are now measured (05/06 info rows) but not stated.
