# 06 Verification - 126
Verdict: FAIL (round 2; earlier rounds: r1 PASS, then A1 FAIL r1)
Sent back to: I2
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r1-n9m945jw
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-126-r2-pfon_4go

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

## Real-data effect (diff_reports output, pasted)
not required (round 1 `git show --stat 63f4dc1` and round 2 `git show --stat 6e4ab23`: tests/test_agent_tools.py, work/126/05-build-report.md, logs/implementation/2026-11-30.md; no TRIGGER file or TRIGGER_DIRS path)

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

## Pipeline line (step 2)
check_pipeline line: `126: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))`

Round 2: run in the main checkout (whose scripts/check_pipeline.py holds another item's uncommitted edit) and again with the committed script (`git show HEAD:scripts/check_pipeline.py` copied into my scratch dir, run from the repo root); both print the line above. Both ran after this file and the --log line (`01:14 | I3 | 126 | FAIL | sent to audit: no`) were written; exit 1, with `I3 FAIL: 122, 126` (this FAIL round is expected, item 071), STUCK, A1 FAIL, INCOMPLETE, UNTRACKED CHANGE, UNCOMMITTED STEP and SKIPPED all `none`. Round 1's line was `126: awaiting A1 (FULL)`.

Run in the main checkout after this file and the --log line were written, with the committed script (`git show HEAD:scripts/check_pipeline.py` copied into the scratch dir and run from the repo root) and with the working copy that holds 130's uncommitted edit; both print the line above. Both exit 1, only because of `I3 FAIL: 122` (item 071).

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
