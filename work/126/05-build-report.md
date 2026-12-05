# 05 Build report - 126
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r3-cr_qo6gb

Round 1. Built on branch daily-fixes/2026-11-29. Base commit for the F0/S0 runs: db1426a (HEAD moved to 0793349 during S0 and to 95f44fe before the build suite, because other items committed step files; `git diff --stat db1426a 95f44fe` lists only work/128/ and work/129/ files). The venv, probe, runner, pyc dirs and the mutant worktree (`git worktree add --detach <scratch>/wt`, at c3e948b, removed afterwards) were all inside the scratch dir above. No git stash was used.

## Changes made (file: what changed)
- tests/test_agent_tools.py (planned file 1 of 1):
  - CASES (a): block AG (the `# Item 126:` comment line plus 6 `ag` entries), inserted after the `"kk2_plain_on_open_item": (` line, which the build script found once by its text.
  - CASES (b): block PINS (9 entries kf2-kf5, kp5-kp9), inserted after the `"kp4_block_blank_wider": (` line, which was found once, before `}`.
  - Module docstring: edits A (096 paragraph), B (104 paragraph) and C1-C3 (Item 119 paragraph), word for word from 03 step 3. C1 was made because run (i) printed `6.0.1 False` and run (ii) printed `6.0.3 True`. Only those 3 paragraphs were re-wrapped, at 77 columns or less. Backtick spans were kept whole, with their inner spaces unchanged, and no kp/kf id is split across lines.
  - New test `test_no_unprobed_label` (03 step 4 code), placed directly after `test_known_disagreements_named`.
  - No parser function, regex constant or other test changed. The file is still ASCII.
- File counts, from commands (repo root):
  - `git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'` → `0` (new)
  - `git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'` → `1` (changed)
  - `git status --porcelain --no-renames -uall -- . ':!work' ':!logs'` → ` M tests/test_agent_tools.py` (no other item's path was in the listing)
  - `git diff --stat`:
```
 tests/test_agent_tools.py | 116 ++++++++++++++++++++++++++++++++--------------
 1 file changed, 81 insertions(+), 35 deletions(-)
```

## Connectivity check
- [x] every new function/rule is used:
  - `test_no_unprobed_label` is collected and passes (222 passed). U1, U2 and C-OO each fail it.
  - The 15 new CASES run through `test_agent_tools_parser` (`sorted(CASES)`). That is 206 + 15 = 221 after step 3.
  - `test_known_disagreements_named` reads the 9 new kp/kf keys and the docstring now names 14 ids. K1, K2 and K3 each fail it.
- [x] every input has a source, every output has a consumer:
  - The 15 CASES texts are the probe texts. The probe asserts `_fm(*args, TOOLS) == "---\n" + fm + "---\nbody\n"` for all 35 rows, and AG/PINS use the same args.
  - The C1 versions come from the probe header lines.
  - The probe table and the kill table are for I3 (re-run, must match) and A1.
- [x] every branch ends in a defined result:
  - The new guard fails with its own message when the docstring is missing (C-OO), and with its label message for a capitalised label (U1) or a wrapped one (U2).
  - The probe stops (exit 3) on a raise that is not a `yaml.YAMLError` and exits 1 on any ≠ row. Neither happened.
  - The runner stops with a named error when BUILD exits ≠ 0, when a before-string matches ≠ 1 time, when the collected ids differ (after the K2/K3 renames), or when a failed id did not pass in BUILD. None fired. The sha256 check after every restore held.
- [x] no leftover TODOs or unused files:
  - `grep -nE "TODO|FIXME" tests/test_agent_tools.py` → no output.
  - All scripts and outputs are in the scratch dir only.
  - `python3.11 -m py_compile tests/test_agent_tools.py` wrote tests/__pycache__/test_agent_tools.cpython-311.pyc. It is git-ignored (not in the porcelain listing).
- Missing-data grep:
  - `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` → `38`. All of them already existed: the diff touches no ccbot/ file.
  - Run on the diff's `+` lines, the same pattern plus `[<>]` and `: float =` gives 1 hit: `+its colon. A value starting with `|` or `>` must be a block header (style,`. That is a re-wrapped docstring line from the old 104 text, not code.
  - The two patterns the grep can't see (014): no dataclass field is added. No `>`/`<` comparison is added; the new assert is `not in`, which cannot pass on an absent value because `__doc__ is not None` is asserted first.
- Feasibility numbers (04 Guardrail tests), measured:
  - KNOWN_RE ids in the docstring: 5 at base → `14` after the build. There are 14 kp/kf keys in CASES, and the two sets are equal (doc check below).
  - "not checked" in the lower-cased, flattened docstring: `base not checked: 3` → `0`.
  - `ag` ids: 0 → 6 (all 6 pass in `test_agent_tools_parser`, 222 passed).
  - Probe rows: `rows 35 mismatched 0` in both runs.
  - Real tree: no parser change. `test_no_shell_agents_leave_commands_to_orchestrator` → `1 passed, 221 deselected in 0.05s` (a check run with `-k`, not the suite).

## Test output (pasted, not summarized)
Env check (RI-015), one line per run; each run had its own fresh mkdtemp pyc dir (`pyc-` prefix; `pyc-OO-` for the only -OO run):
```
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-htsmegju
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-fcwz7k0y
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-us_wf2l6
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-g32rw0ak
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-wd7a_imm
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-r_qzsq4g
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-idndbv40
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-OO-zyvvgq9b 2
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-eiwv02oj
```
These are, in order: probe (i), probe (ii), F0, S0, after step 2, after step 3 (scratch worktree), after step 4, C-OO (the trailing `2` is `sys.flags.optimize`) and the build suite. The mutant rows print their own env line in the runner output.

### Files 1: 6.0.1 venv (route: sdist build in the venv; the fallback was not needed)
Commands: `python3 -m venv <scratch>/venv601` (no `--system-site-packages`), then `PYYAML_FORCE_LIBYAML=0 <scratch>/venv601/bin/python -m pip install --no-cache-dir --no-binary PyYAML "PyYAML==6.0.1" pytest`. Last lines of the pip output:
```
  Stored in directory: /tmp/pip-ephem-wheel-cache-5_6crdim/wheels/9c/9e/34/1e1548811b63a9d001469f21797e8b7d5c216d8eb928e7d6ad
Successfully built PyYAML
Installing collected packages: PyYAML, pygments, pluggy, packaging, iniconfig, pytest

Successfully installed PyYAML-6.0.1 iniconfig-2.3.1 packaging-26.4 pluggy-1.7.0 pygments-2.21.0 pytest-9.2.0
```
(pip put its temporary wheel cache under /tmp/pip-ephem-wheel-cache-*, pip's own temp dir. The installed package is inside the venv, as run (i)'s `file` line shows.)

### Step 1, PyYAML probe (before any edit)
Runs:
- (i) `<scratch>/venv601/bin/python -I -B -X pycache_prefix=<scratch>/pyc-htsmegju <scratch>/probe.py /home/claude/cover-calls venv601`
- (ii) `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-fcwz7k0y python3 <scratch>/probe.py /home/claude/cover-calls system`

The probe imports `agent_tools`, `_fm` and the message constants from the unedited tests/test_agent_tools.py. It holds 03's PROBE list (35 rows) and asserts the `_fm` equality for each row. Run (i) asserts that `yaml.__file__` is inside the venv. The test column is `pass` when the result is `({"Read", "Write"}, None)`; otherwise it is the error text.

Output (i), as printed:
```
run venv601 yaml 6.0.1 False file /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/venv601/lib/python3.13/site-packages/yaml/__init__.py pytest 9.2.0
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-htsmegju
kf2 P3 | fm 'hooks:\n- a\n  b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | predicted no key on frontmatter line 5 (item 096) / loads | SafeLoader: loads {'hooks': ['a b', 'c'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
kf3 P9 | fm 'description: "a\x85b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | predicted unclosed quoted value on frontmatter line 2 (item 080) / loads | SafeLoader: loads {'description': 'a b', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
kf4 P12 | fm 'description: x\n  "a" b\ntools: Read, Write\n' | test text after closing quote on frontmatter line 3 (item 080) | predicted text after closing quote on frontmatter line 3 (item 080) / loads | SafeLoader: loads {'description': 'x "a" b', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
kf5 P13 | fm 'description: x\n  [a] b\ntools: Read, Write\n' | test text after closing bracket on frontmatter line 3 (item 087) | predicted text after closing bracket on frontmatter line 3 (item 087) / loads | SafeLoader: loads {'description': 'x [a] b', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
kp5 P6 | fm 'description: a\x0c  b\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
kp6 H-2a | fm 'description: a\x01b\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
kp7 P19 | fm 'description: @x\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ScannerError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
kp8 P20 | fm 'description: %x\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ScannerError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
kp9 P21 | fm 'description: `x`\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ScannerError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
nk16 P2 | fm 'a\t#b:\n- x\ntools: Read, Write\n' | test no key on frontmatter line 2 (item 096) | predicted no key on frontmatter line 2 (item 096) / raises | SafeLoader: ScannerError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
ag1 P8 | fm 'description: a\x0cb\ntools: Read, Write\n' | test no key on frontmatter line 3 (item 096) | predicted no key on frontmatter line 3 (item 096) / raises | SafeLoader: ReaderError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
ag2 P10 | fm 'description: a\x85  b\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'a b', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
ag3 P15 | fm 'description: "x"\n  "a" b\ntools: Read, Write\n' | test text after closing quote on frontmatter line 3 (item 080) | predicted text after closing quote on frontmatter line 3 (item 080) / raises | SafeLoader: ParserError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
ag4 P16 | fm 'description: x\n  - y\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'x - y', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
ag5 P23 | fm 'description: x\n  @y\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'x @y', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
ag6 P24 | fm 'description: a@b\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'a@b', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P1 | fm 'a\t#b:\ntools: Read, Write\n' | test no key on frontmatter line 2 (item 096) | predicted no key on frontmatter line 2 (item 096) / raises | SafeLoader: ScannerError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P4 | fm 'hooks:\n- a: x\n  b: y\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | predicted no key on frontmatter line 5 (item 096) / loads | SafeLoader: loads {'hooks': [{'a': 'x', 'b': 'y'}, 'c'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P5a | fm 'hooks:\n- |\n  x\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | predicted no key on frontmatter line 5 (item 096) / loads | SafeLoader: loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P5b | fm 'hooks:\n- |\n   x\n- c\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P7 | fm 'name: x\x0c\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P6-VT | fm 'description: a\x0b  b\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P6-FS | fm 'description: a\x1c  b\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P6-GS | fm 'description: a\x1d  b\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P6-RS | fm 'description: a\x1e  b\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P9-LS | fm 'description: "a\u2028b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | predicted unclosed quoted value on frontmatter line 2 (item 080) / loads | SafeLoader: loads {'description': 'a\u2028b', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P9-PS | fm 'description: "a\u2029b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | predicted unclosed quoted value on frontmatter line 2 (item 080) / loads | SafeLoader: loads {'description': 'a\u2029b', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P10-LS | fm 'description: a\u2028  b\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'a\u2028b', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P10-PS | fm 'description: a\u2029  b\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'a\u2029b', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P14 | fm 'description: x\n  "a"\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'x "a"', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P17 | fm 'hooks:\n- a\n  - b\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'hooks': ['a - b'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P18 | fm 'description: x\n  - y: z\ntools: Read, Write\n' | test colon in unquoted value on frontmatter line 3 (item 104; quote the value) | predicted colon in unquoted value on frontmatter line 3 (item 104; quote the value) / raises | SafeLoader: ScannerError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
P22 | fm 'hooks:\n- @x\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ScannerError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
H-2b | fm 'description: a\x7fb\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
H-3 | fm 'description: x\n  \x1f\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: not measured (CSafeLoader absent, 6.0.1) | =
rows 35 mismatched 0
exit 0
```
Output (ii), as printed:
```
run system yaml 6.0.3 True file /root/.local/lib/python3.13/site-packages/yaml/__init__.py pytest 9.1.1
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-fcwz7k0y
kf2 P3 | fm 'hooks:\n- a\n  b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | predicted no key on frontmatter line 5 (item 096) / loads | SafeLoader: loads {'hooks': ['a b', 'c'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['a b', 'c'], 'tools': 'Read, Write'} | =
kf3 P9 | fm 'description: "a\x85b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | predicted unclosed quoted value on frontmatter line 2 (item 080) / loads | SafeLoader: loads {'description': 'a b', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'a b', 'tools': 'Read, Write'} | =
kf4 P12 | fm 'description: x\n  "a" b\ntools: Read, Write\n' | test text after closing quote on frontmatter line 3 (item 080) | predicted text after closing quote on frontmatter line 3 (item 080) / loads | SafeLoader: loads {'description': 'x "a" b', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'x "a" b', 'tools': 'Read, Write'} | =
kf5 P13 | fm 'description: x\n  [a] b\ntools: Read, Write\n' | test text after closing bracket on frontmatter line 3 (item 087) | predicted text after closing bracket on frontmatter line 3 (item 087) / loads | SafeLoader: loads {'description': 'x [a] b', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'x [a] b', 'tools': 'Read, Write'} | =
kp5 P6 | fm 'description: a\x0c  b\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: ReaderError | =
kp6 H-2a | fm 'description: a\x01b\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: ReaderError | =
kp7 P19 | fm 'description: @x\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ScannerError | CSafeLoader: ScannerError | =
kp8 P20 | fm 'description: %x\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ScannerError | CSafeLoader: ScannerError | =
kp9 P21 | fm 'description: `x`\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ScannerError | CSafeLoader: ScannerError | =
nk16 P2 | fm 'a\t#b:\n- x\ntools: Read, Write\n' | test no key on frontmatter line 2 (item 096) | predicted no key on frontmatter line 2 (item 096) / raises | SafeLoader: ScannerError | CSafeLoader: ParserError | =
ag1 P8 | fm 'description: a\x0cb\ntools: Read, Write\n' | test no key on frontmatter line 3 (item 096) | predicted no key on frontmatter line 3 (item 096) / raises | SafeLoader: ReaderError | CSafeLoader: ReaderError | =
ag2 P10 | fm 'description: a\x85  b\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'a b', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'a b', 'tools': 'Read, Write'} | =
ag3 P15 | fm 'description: "x"\n  "a" b\ntools: Read, Write\n' | test text after closing quote on frontmatter line 3 (item 080) | predicted text after closing quote on frontmatter line 3 (item 080) / raises | SafeLoader: ParserError | CSafeLoader: ParserError | =
ag4 P16 | fm 'description: x\n  - y\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'x - y', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'x - y', 'tools': 'Read, Write'} | =
ag5 P23 | fm 'description: x\n  @y\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'x @y', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'x @y', 'tools': 'Read, Write'} | =
ag6 P24 | fm 'description: a@b\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'a@b', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'a@b', 'tools': 'Read, Write'} | =
P1 | fm 'a\t#b:\ntools: Read, Write\n' | test no key on frontmatter line 2 (item 096) | predicted no key on frontmatter line 2 (item 096) / raises | SafeLoader: ScannerError | CSafeLoader: ParserError | =
P4 | fm 'hooks:\n- a: x\n  b: y\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | predicted no key on frontmatter line 5 (item 096) / loads | SafeLoader: loads {'hooks': [{'a': 'x', 'b': 'y'}, 'c'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': [{'a': 'x', 'b': 'y'}, 'c'], 'tools': 'Read, Write'} | =
P5a | fm 'hooks:\n- |\n  x\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | predicted no key on frontmatter line 5 (item 096) / loads | SafeLoader: loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'} | =
P5b | fm 'hooks:\n- |\n   x\n- c\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'} | =
P7 | fm 'name: x\x0c\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: ReaderError | =
P6-VT | fm 'description: a\x0b  b\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: ReaderError | =
P6-FS | fm 'description: a\x1c  b\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: ReaderError | =
P6-GS | fm 'description: a\x1d  b\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: ReaderError | =
P6-RS | fm 'description: a\x1e  b\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: ReaderError | =
P9-LS | fm 'description: "a\u2028b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | predicted unclosed quoted value on frontmatter line 2 (item 080) / loads | SafeLoader: loads {'description': 'a\u2028b', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'a\u2028b', 'tools': 'Read, Write'} | =
P9-PS | fm 'description: "a\u2029b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | predicted unclosed quoted value on frontmatter line 2 (item 080) / loads | SafeLoader: loads {'description': 'a\u2029b', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'a\u2029b', 'tools': 'Read, Write'} | =
P10-LS | fm 'description: a\u2028  b\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'a\u2028b', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'a\u2028b', 'tools': 'Read, Write'} | =
P10-PS | fm 'description: a\u2029  b\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'a\u2029b', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'a\u2029b', 'tools': 'Read, Write'} | =
P14 | fm 'description: x\n  "a"\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'description': 'x "a"', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'x "a"', 'tools': 'Read, Write'} | =
P17 | fm 'hooks:\n- a\n  - b\ntools: Read, Write\n' | test pass | predicted pass / loads | SafeLoader: loads {'hooks': ['a - b'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['a - b'], 'tools': 'Read, Write'} | =
P18 | fm 'description: x\n  - y: z\ntools: Read, Write\n' | test colon in unquoted value on frontmatter line 3 (item 104; quote the value) | predicted colon in unquoted value on frontmatter line 3 (item 104; quote the value) / raises | SafeLoader: ScannerError | CSafeLoader: ScannerError | =
P22 | fm 'hooks:\n- @x\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ScannerError | CSafeLoader: ScannerError | =
H-2b | fm 'description: a\x7fb\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: ReaderError | =
H-3 | fm 'description: x\n  \x1f\ntools: Read, Write\n' | test pass | predicted pass / raises | SafeLoader: ReaderError | CSafeLoader: ReaderError | =
rows 35 mismatched 0
exit 0
```

Probe table (35 rows, all =; built by a script from the two outputs above):

| Row | repr(fm) | Test result (today) | Predicted (03) test / verdict | 6.0.1 SafeLoader | 6.0.1 CSafeLoader | 6.0.3 SafeLoader | 6.0.3 CSafeLoader | = / ≠ |
|---|---|---|---|---|---|---|---|---|
| kf2 P3 | `'hooks:\n- a\n  b\n- c\ntools: Read, Write\n'` | no key on frontmatter line 5 (item 096) | no key on frontmatter line 5 (item 096) / loads | loads {'hooks': ['a b', 'c'], 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'hooks': ['a b', 'c'], 'tools': 'Read, Write'} | loads {'hooks': ['a b', 'c'], 'tools': 'Read, Write'} | = |
| kf3 P9 | `'description: "a\x85b"\ntools: Read, Write\n'` | unclosed quoted value on frontmatter line 2 (item 080) | unclosed quoted value on frontmatter line 2 (item 080) / loads | loads {'description': 'a b', 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'description': 'a b', 'tools': 'Read, Write'} | loads {'description': 'a b', 'tools': 'Read, Write'} | = |
| kf4 P12 | `'description: x\n  "a" b\ntools: Read, Write\n'` | text after closing quote on frontmatter line 3 (item 080) | text after closing quote on frontmatter line 3 (item 080) / loads | loads {'description': 'x "a" b', 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'description': 'x "a" b', 'tools': 'Read, Write'} | loads {'description': 'x "a" b', 'tools': 'Read, Write'} | = |
| kf5 P13 | `'description: x\n  [a] b\ntools: Read, Write\n'` | text after closing bracket on frontmatter line 3 (item 087) | text after closing bracket on frontmatter line 3 (item 087) / loads | loads {'description': 'x [a] b', 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'description': 'x [a] b', 'tools': 'Read, Write'} | loads {'description': 'x [a] b', 'tools': 'Read, Write'} | = |
| kp5 P6 | `'description: a\x0c  b\ntools: Read, Write\n'` | pass | pass / raises | ReaderError | not measured (CSafeLoader absent, 6.0.1) | ReaderError | ReaderError | = |
| kp6 H-2a | `'description: a\x01b\ntools: Read, Write\n'` | pass | pass / raises | ReaderError | not measured (CSafeLoader absent, 6.0.1) | ReaderError | ReaderError | = |
| kp7 P19 | `'description: @x\ntools: Read, Write\n'` | pass | pass / raises | ScannerError | not measured (CSafeLoader absent, 6.0.1) | ScannerError | ScannerError | = |
| kp8 P20 | `'description: %x\ntools: Read, Write\n'` | pass | pass / raises | ScannerError | not measured (CSafeLoader absent, 6.0.1) | ScannerError | ScannerError | = |
| kp9 P21 | `'description: `x`\ntools: Read, Write\n'` | pass | pass / raises | ScannerError | not measured (CSafeLoader absent, 6.0.1) | ScannerError | ScannerError | = |
| nk16 P2 | `'a\t#b:\n- x\ntools: Read, Write\n'` | no key on frontmatter line 2 (item 096) | no key on frontmatter line 2 (item 096) / raises | ScannerError | not measured (CSafeLoader absent, 6.0.1) | ScannerError | ParserError | = |
| ag1 P8 | `'description: a\x0cb\ntools: Read, Write\n'` | no key on frontmatter line 3 (item 096) | no key on frontmatter line 3 (item 096) / raises | ReaderError | not measured (CSafeLoader absent, 6.0.1) | ReaderError | ReaderError | = |
| ag2 P10 | `'description: a\x85  b\ntools: Read, Write\n'` | pass | pass / loads | loads {'description': 'a b', 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'description': 'a b', 'tools': 'Read, Write'} | loads {'description': 'a b', 'tools': 'Read, Write'} | = |
| ag3 P15 | `'description: "x"\n  "a" b\ntools: Read, Write\n'` | text after closing quote on frontmatter line 3 (item 080) | text after closing quote on frontmatter line 3 (item 080) / raises | ParserError | not measured (CSafeLoader absent, 6.0.1) | ParserError | ParserError | = |
| ag4 P16 | `'description: x\n  - y\ntools: Read, Write\n'` | pass | pass / loads | loads {'description': 'x - y', 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'description': 'x - y', 'tools': 'Read, Write'} | loads {'description': 'x - y', 'tools': 'Read, Write'} | = |
| ag5 P23 | `'description: x\n  @y\ntools: Read, Write\n'` | pass | pass / loads | loads {'description': 'x @y', 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'description': 'x @y', 'tools': 'Read, Write'} | loads {'description': 'x @y', 'tools': 'Read, Write'} | = |
| ag6 P24 | `'description: a@b\ntools: Read, Write\n'` | pass | pass / loads | loads {'description': 'a@b', 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'description': 'a@b', 'tools': 'Read, Write'} | loads {'description': 'a@b', 'tools': 'Read, Write'} | = |
| P1 | `'a\t#b:\ntools: Read, Write\n'` | no key on frontmatter line 2 (item 096) | no key on frontmatter line 2 (item 096) / raises | ScannerError | not measured (CSafeLoader absent, 6.0.1) | ScannerError | ParserError | = |
| P4 | `'hooks:\n- a: x\n  b: y\n- c\ntools: Read, Write\n'` | no key on frontmatter line 5 (item 096) | no key on frontmatter line 5 (item 096) / loads | loads {'hooks': [{'a': 'x', 'b': 'y'}, 'c'], 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'hooks': [{'a': 'x', 'b': 'y'}, 'c'], 'tools': 'Read, Write'} | loads {'hooks': [{'a': 'x', 'b': 'y'}, 'c'], 'tools': 'Read, Write'} | = |
| P5a | `'hooks:\n- \|\n  x\n- c\ntools: Read, Write\n'` | no key on frontmatter line 5 (item 096) | no key on frontmatter line 5 (item 096) / loads | loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'} | loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'} | = |
| P5b | `'hooks:\n- \|\n   x\n- c\ntools: Read, Write\n'` | pass | pass / loads | loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'} | loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'} | = |
| P7 | `'name: x\x0c\ntools: Read, Write\n'` | pass | pass / raises | ReaderError | not measured (CSafeLoader absent, 6.0.1) | ReaderError | ReaderError | = |
| P6-VT | `'description: a\x0b  b\ntools: Read, Write\n'` | pass | pass / raises | ReaderError | not measured (CSafeLoader absent, 6.0.1) | ReaderError | ReaderError | = |
| P6-FS | `'description: a\x1c  b\ntools: Read, Write\n'` | pass | pass / raises | ReaderError | not measured (CSafeLoader absent, 6.0.1) | ReaderError | ReaderError | = |
| P6-GS | `'description: a\x1d  b\ntools: Read, Write\n'` | pass | pass / raises | ReaderError | not measured (CSafeLoader absent, 6.0.1) | ReaderError | ReaderError | = |
| P6-RS | `'description: a\x1e  b\ntools: Read, Write\n'` | pass | pass / raises | ReaderError | not measured (CSafeLoader absent, 6.0.1) | ReaderError | ReaderError | = |
| P9-LS | `'description: "a\u2028b"\ntools: Read, Write\n'` | unclosed quoted value on frontmatter line 2 (item 080) | unclosed quoted value on frontmatter line 2 (item 080) / loads | loads {'description': 'a\u2028b', 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'description': 'a\u2028b', 'tools': 'Read, Write'} | loads {'description': 'a\u2028b', 'tools': 'Read, Write'} | = |
| P9-PS | `'description: "a\u2029b"\ntools: Read, Write\n'` | unclosed quoted value on frontmatter line 2 (item 080) | unclosed quoted value on frontmatter line 2 (item 080) / loads | loads {'description': 'a\u2029b', 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'description': 'a\u2029b', 'tools': 'Read, Write'} | loads {'description': 'a\u2029b', 'tools': 'Read, Write'} | = |
| P10-LS | `'description: a\u2028  b\ntools: Read, Write\n'` | pass | pass / loads | loads {'description': 'a\u2028b', 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'description': 'a\u2028b', 'tools': 'Read, Write'} | loads {'description': 'a\u2028b', 'tools': 'Read, Write'} | = |
| P10-PS | `'description: a\u2029  b\ntools: Read, Write\n'` | pass | pass / loads | loads {'description': 'a\u2029b', 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'description': 'a\u2029b', 'tools': 'Read, Write'} | loads {'description': 'a\u2029b', 'tools': 'Read, Write'} | = |
| P14 | `'description: x\n  "a"\ntools: Read, Write\n'` | pass | pass / loads | loads {'description': 'x "a"', 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'description': 'x "a"', 'tools': 'Read, Write'} | loads {'description': 'x "a"', 'tools': 'Read, Write'} | = |
| P17 | `'hooks:\n- a\n  - b\ntools: Read, Write\n'` | pass | pass / loads | loads {'hooks': ['a - b'], 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | loads {'hooks': ['a - b'], 'tools': 'Read, Write'} | loads {'hooks': ['a - b'], 'tools': 'Read, Write'} | = |
| P18 | `'description: x\n  - y: z\ntools: Read, Write\n'` | colon in unquoted value on frontmatter line 3 (item 104; quote the value) | colon in unquoted value on frontmatter line 3 (item 104; quote the value) / raises | ScannerError | not measured (CSafeLoader absent, 6.0.1) | ScannerError | ScannerError | = |
| P22 | `'hooks:\n- @x\ntools: Read, Write\n'` | pass | pass / raises | ScannerError | not measured (CSafeLoader absent, 6.0.1) | ScannerError | ScannerError | = |
| H-2b | `'description: a\x7fb\ntools: Read, Write\n'` | pass | pass / raises | ReaderError | not measured (CSafeLoader absent, 6.0.1) | ReaderError | ReaderError | = |
| H-3 | `'description: x\n  \x1f\ntools: Read, Write\n'` | pass | pass / raises | ReaderError | not measured (CSafeLoader absent, 6.0.1) | ReaderError | ReaderError | = |

Header facts: run (i) `yaml 6.0.1 False`, `yaml.__file__` inside `<scratch>/venv601`, pytest 9.2.0. Run (ii) `yaml 6.0.3 True`, /root/.local/lib/python3.13/site-packages/yaml, pytest 9.1.1. The C1 condition is met.

### Base counts (before any edit, at db1426a)
- F0: `python3 -m pytest tests/test_agent_tools.py` → `============================= 206 passed in 0.21s ==============================`
- S0: `python3 -m pytest -q` → `1 failed, 1321 passed, 1 skipped in 220.80s (0:03:40)`. The only failure is `FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`, whose failing lines are `I3 FAIL: 122` (`122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))`) with `A1 FAIL: none`, `INCOMPLETE: none` and `SKIPPED: none`. This is expected (item 071) and not a defect of this build.

### After step 2 (CASES only)
`python3 -m pytest tests/test_agent_tools.py` → `======================== 1 failed, 220 passed in 0.23s =========================`
```
E       AssertionError: docstring ids != CASES ids: ['kf2_col0_item_after_plain', 'kf3_nel_in_double_quote', 'kf4_text_after_quote_on_cont', 'kf5_text_after_flow_on_cont', 'kp5_c0_split_continuation', 'kp6_c0_inline', 'kp7_at_value', 'kp8_percent_value', 'kp9_grave_value']
```
The 04 expectation for this point was `F0 + 15 passed, 0 failed`; see Deviations 1.

### After step 3 (docstring), in the scratch worktree
I rebuilt the file from base with the same step-2 and step-3 scripts and ran it in the scratch worktree (the main checkout already held step 4): `python3 -m pytest -p no:cacheprovider tests/test_agent_tools.py` → `============================= 221 passed in 0.26s ==============================` (F0 + 15). The rebuilt docstring paragraphs are byte-equal to the build's (`cmp` of the two paragraph dumps: same).

Doc check (`ast.get_docstring` on the built file, flattened with `" ".join(s.split())`):
```
Item 096 equals 03 text: True
Item 104 equals 03 text: True
Item 119 equals 03 text: True
A in 096: True | B in 104: True | C1 in 119: True | C2 in 119: True | C3 in 119: True
KNOWN_RE ids in docstring: 14 ['kf1_block_item_one_col', 'kf2_col0_item_after_plain', 'kf3_nel_in_double_quote', 'kf4_text_after_quote_on_cont', 'kf5_text_after_flow_on_cont', 'kp1_plain_then_key_on_open_item', 'kp2_plain_at_block_header_col', 'kp3_block_dedent_inside', 'kp4_block_blank_wider', 'kp5_c0_split_continuation', 'kp6_c0_inline', 'kp7_at_value', 'kp8_percent_value', 'kp9_grave_value']
kp/kf keys in CASES: 14 equal: True
'not checked' in lower flat doc: 0
backslash in new texts: [False, False, False, False]
backslash in edited paragraphs: [False, False, False]
kept: True 8
max docstring line width: 83 lines > 77: [1]
ascii file: True
ids split across lines (raw): []
base lines >77: [1]
base not checked: 3
```
Line 1, the module's summary line, is 83 columns. It is unchanged from base (`base lines >77: [1]`). `kept: True 8` means that "That does not show that no other file PyYAML rejects passes." is present and that "This says nothing about what Claude Code does with such a file." still occurs 8 times.

### After step 4
`python3 -m pytest tests/test_agent_tools.py` → `============================= 222 passed in 0.23s ==============================` (F0 + 16, 0 failed).

`python3.11 -m py_compile tests/test_agent_tools.py` → exit 0 (Python 3.11.18).

### C-OO (scratch worktree, built file, sha256 4c0704e3...04ad)
`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-OO-zyvvgq9b python3 -OO -m pytest -p no:cacheprovider "tests/test_agent_tools.py::test_known_disagreements_named" "tests/test_agent_tools.py::test_no_unprobed_label"`:
```
E       AssertionError: module docstring missing (run without -OO)
E       assert None is not None
E       AssertionError: module docstring missing (run without -OO)
E       assert None is not None
FAILED tests/test_agent_tools.py::test_known_disagreements_named - AssertionE...
FAILED tests/test_agent_tools.py::test_no_unprobed_label - AssertionError: mo...
========================= 2 failed, 1 warning in 0.09s =========================
```
2 failed, each with `module docstring missing (run without -OO)`, as expected. The 1 warning is pytest's own warning about running with -OO, which disables plain asserts; the two guards still failed with their messages.

### Step 5, mutants (scratch worktree `<scratch>/wt`, detached at c3e948b, built file copied in)
Runner: `python3 -B <scratch>/runner.py <scratch>/wt <scratch>/build_test_agent_tools.py <scratch>`. For each row:
- every before-string is asserted to match exactly once;
- the file is restored from the build bytes and its sha256 is checked;
- pytest runs with `-p no:cacheprovider --junitxml`, PYTHONDONTWRITEBYTECODE=1 and a fresh `pyc-mut-` dir;
- the ids come from the junit XML. U1, U2 and K1 must collect BUILD's ids. K2 and K3 must collect BUILD's ids with the one named renamed id (04 change 2). A kill counts only for a failed id that passed in BUILD.

Mutant rows: 5

| Row | Edit (before → after) | Failed id(s) | Message | pytest line | Result |
|---|---|---|---|---|---|
| U1 | `"""\nimport re` → `Not checked.\n"""\nimport re` | test_no_unprobed_label | AssertionError: a 'not checked' label is in the module docstring (item 126) | 1 failed, 221 passed in 0.22s | KILLED |
| U2 | `"""\nimport re` → `not\nchecked.\n"""\nimport re` | test_no_unprobed_label | AssertionError: a 'not checked' label is in the module docstring (item 126) | 1 failed, 221 passed in 0.18s | KILLED |
| K1 | `` `kp5_c0_split_continuation` `` → `` `x` `` | test_known_disagreements_named | AssertionError: docstring ids != CASES ids: ['kp5_c0_split_continuation'] | 1 failed, 221 passed in 0.24s | KILLED |
| K2 | `"kf2_col0_item_after_plain": (` → `"ag7_col0_item_after_plain": (` | test_known_disagreements_named | AssertionError: docstring ids != CASES ids: ['kf2_col0_item_after_plain'] | 1 failed, 221 passed in 0.18s | KILLED |
| K3 | `` `kp7_at_value` `` → `` `kf6_at_value` `` and `"kp7_at_value": (` → `"kf6_at_value": (` | test_known_disagreements_named | AssertionError: kf entry expects a pass: kf6_at_value | 1 failed, 221 passed in 0.17s | KILLED |

Runner output, whole:
```
build sha256 4c0704e3c1b5659d431347440fe8523318240a6bd0804c883e90efe0429004ad
BUILD | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-mut-kv19o10w | exit 0 | 222 passed in 0.19s | ids 222 | failed []
U1 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-mut-6sg4t97n | exit 1 | 1 failed, 221 passed in 0.22s | ids 222 | failed ['test_no_unprobed_label'] | AssertionError: a 'not checked' label is in the module docstring (item 126) | KILLED
U2 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-mut-jd_f7u7_ | exit 1 | 1 failed, 221 passed in 0.18s | ids 222 | failed ['test_no_unprobed_label'] | AssertionError: a 'not checked' label is in the module docstring (item 126) | KILLED
K1 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-mut-pnwj2fws | exit 1 | 1 failed, 221 passed in 0.24s | ids 222 | failed ['test_known_disagreements_named'] | AssertionError: docstring ids != CASES ids: ['kp5_c0_split_continuation'] | KILLED
K2 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-mut-vg0qb1jr | exit 1 | 1 failed, 221 passed in 0.18s | ids 222 | failed ['test_known_disagreements_named'] | AssertionError: docstring ids != CASES ids: ['kf2_col0_item_after_plain'] | KILLED
K3 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf/pyc-mut-fz0hjtz2 | exit 1 | 1 failed, 221 passed in 0.17s | ids 222 | failed ['test_known_disagreements_named'] | AssertionError: kf entry expects a pass: kf6_at_value | KILLED
restored sha256 4c0704e3c1b5659d431347440fe8523318240a6bd0804c883e90efe0429004ad
ROWS 5
```
Each row has exactly 1 failed and F0 + 15 = 221 passed, with the 03 message. 5 of 5 rows were killed and 0 were equivalent.

### Step 6, full suite at the build (HEAD 95f44fe plus this file)
`python3 -m pytest -q` (PYTHONDONTWRITEBYTECODE=1, fresh pyc dir) → failing lines:
```
E             I3 FAIL: 122
E             A1 FAIL: none
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1337 passed, 1 skipped in 220.31s (0:03:40)
```
Round 1 suite line (superseded by round 2): `1 failed, 1337 passed, 1 skipped in 220.31s (0:03:40)`

1337 = 1321 (S0) + 16. The skipped count (1) is the same as S0's. The only failure is the same `I3 FAIL: 122` line as in S0, which is expected (item 071). Between db1426a and 95f44fe the other items added only work/128/ and work/129/ files, so no test was added there.

## Changes made (round 2)
Round 2 is a send-back from A1 FAIL r1 (logs/audit/2026-11-30-126.md F-1, F-2). Built on branch daily-fixes/2026-11-29 at HEAD 2181689 (item 130's I2 commit; it touches no file of this item). Only the module docstring of tests/test_agent_tools.py changed, and only inside the Item 119 paragraph. That paragraph was re-wrapped at 77 columns or less, with spaces inside backtick spans kept and no kp/kf id split. No CASES entry, test, parser function or regex changed, and the file is still ASCII.
- kp5 clause, as A1 asked: "at a form feed (also a vertical tab, U+001C, U+001D or U+001E) onto an indented continuation line". It also adds ", or at a form feed that ends a line (`name: x`, form feed)", which goes beyond A1's text (Deviation r2-1).
- kf3 clause, as A1 asked: "a next line character, U+0085 (also U+2028 or U+2029), which `str.splitlines()` splits at".
- kf2 clause, as A1 asked, with the measured examples added: "a column-0 `- ` item right after an indented plain line, compact-map line or `- |` content line at the node column of an earlier column-0 item (`hooks:` / `- a` / `  b` / `- c`, `kf2_col0_item_after_plain`; `hooks:` / `- a: x` / `  b: y` / `- c`; `hooks:` / `- |` / `  x` / `- c`)".
- The 096 sentence "The shapes where they disagree are named in the Item 119 paragraph." is kept. Each 096-root shape measured as a disagreement (kp5, P6-VT/FS/GS/RS, P7, kf2, P4, P5a, kf3, P9-LS/PS) is now named in that paragraph, and each new clause matches a re-probed row below.
- F-2 correction: PyYAML 6.0.1 IS installed system-wide, at /usr/lib/python3/dist-packages/yaml (`python3 -I` loads it; header line of probe (i) below). The orchestrator's "only 6.0.3" fact came from a run without `-I`, where the user site /root/.local (6.0.3) comes first. Round 1's venv route (Deviation 4) still gave the same classes as the system 6.0.1 (A1 Tests 1). In round 2 the 6.0.1 runs use the system copy through `python3 -I`, with no venv.
- File counts, from commands (repo root):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M tests/test_agent_tools.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
1
```
  - `git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'` → `0` (new); `... | grep -c '^ M'` → `1` (changed). Every listed path was made by this round.

Diff (round 2, whole):
```diff
diff --git a/tests/test_agent_tools.py b/tests/test_agent_tools.py
index a32939b..862b7dc 100644
--- a/tests/test_agent_tools.py
+++ b/tests/test_agent_tools.py
@@ -130,19 +130,22 @@ less than the first content line but past the header's key (`description: |`
 / `    a` / `  b`, `kp3_block_dedent_inside`); a whitespace-only line before
 block-scalar content with more spaces than the first content line (`a: |` /
 four spaces / `  x`, `kp4_block_blank_wider`); text split by
-`str.splitlines()` at a form feed onto an indented continuation line
-(`description: a`, form feed, `  b`, `kp5_c0_split_continuation`); a C0
-control character other than tab, LF and CR that `str.splitlines()` does not
-split at, inside a plain value (`description: a`, U+0001, `b`,
-`kp6_c0_inline`); a plain value starting with `@` (`description: @x`,
-`kp7_at_value`), `%` (`description: %x`, `kp8_percent_value`) or the grave
-accent (`kp9_grave_value`). Known fail-closed false errors (every loader
-loads the file): block-scalar content one column past the dash of a `- |`
-item (`hooks:` / `- |` / ` x`, `kf1_block_item_one_col`); a column-0 `- `
-item right after an indented plain line under an earlier column-0 item
-(`hooks:` / `- a` / `  b` / `- c`, `kf2_col0_item_after_plain`); a
-double-quoted value holding a next line character, U+0085, which
-`str.splitlines()` splits at (`description: "a`, U+0085, `b"`,
+`str.splitlines()` at a form feed (also a vertical tab, U+001C, U+001D or
+U+001E) onto an indented continuation line (`description: a`, form feed,
+`  b`, `kp5_c0_split_continuation`), or at a form feed that ends a line
+(`name: x`, form feed); a C0 control character other than tab, LF and CR that
+`str.splitlines()` does not split at, inside a plain value (`description: a`,
+U+0001, `b`, `kp6_c0_inline`); a plain value starting with `@`
+(`description: @x`, `kp7_at_value`), `%` (`description: %x`,
+`kp8_percent_value`) or the grave accent (`kp9_grave_value`). Known
+fail-closed false errors (every loader loads the file): block-scalar content
+one column past the dash of a `- |` item (`hooks:` / `- |` / ` x`,
+`kf1_block_item_one_col`); a column-0 `- ` item right after an indented plain
+line, compact-map line or `- |` content line at the node column of an earlier
+column-0 item (`hooks:` / `- a` / `  b` / `- c`, `kf2_col0_item_after_plain`;
+`hooks:` / `- a: x` / `  b: y` / `- c`; `hooks:` / `- |` / `  x` / `- c`); a
+double-quoted value holding a next line character, U+0085 (also U+2028 or
+U+2029), which `str.splitlines()` splits at (`description: "a`, U+0085, `b"`,
 `kf3_nel_in_double_quote`); text after a closed quote or a closed flow value
 on a continuation line under a plain value (`description: x` / `  "a" b`,
 `kf4_text_after_quote_on_cont`; `description: x` / `  [a] b`,
```

## Connectivity check (round 2)
- [x] every new function/rule is used: there is no new function, test or CASES id. The kp/kf id set is unchanged (14). `test_known_disagreements_named` still matches the docstring ids to CASES (M1 kills it).
- [x] every input has a source, every output has a consumer: each new clause has a source row in the re-probe below, and the rows match round 1's 05 table and A1's probe classes.
- [x] every branch ends in a defined result: the guards are unchanged, and -OO still fails both of them with `module docstring missing (run without -OO)`.
- [x] no leftover TODOs or unused files: `grep -nE "TODO|FIXME" tests/test_agent_tools.py` → no output. The probe, runner and edit scripts are in the round-2 scratch dir only.
- Missing-data grep: `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` → `38`, and `git diff --stat -- ccbot/ config/ | wc -l` → `0`. No hit is new or changed, because only docstring prose changed. No dataclass field and no `>`/`<` test is added (014).
- Line widths: `awk 'NR<=170 && length>77' tests/test_agent_tools.py` lists only line 1 (83, the same as at the base) and lines 165/167, which are code below the docstring (it ends at line 155) and unchanged. `LC_ALL=C grep -nP '[^\x00-\x7f]'` → no output.

## Test output (round 2, pasted)
Env check (RI-015), one line per run, each with its own fresh mkdtemp `pyc-` dir:
```
p601 True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc/pyc-j77rnqfl
p603 True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc/pyc-3lwfygcg
OO True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc/pyc-00ar5b4p
```
Re-probe (i), system 6.0.1 pure: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc> python3 -I -B /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc/probe.py /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc/wt`. Re-probe (ii), 6.0.3: the same without `-I`. `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc/wt` is a `git worktree add --detach` of 2181689 with the built file copied in. The probe imports `agent_tools` and `_fm` from that file and loads the frontmatter with SafeLoader (and CSafeLoader where present). The 096-root rows, as printed:
```
yaml 6.0.1 False /usr/lib/python3/dist-packages/yaml/__init__.py
kp5 | 'description: a\x0c  b\ntools: Read, Write\n' | test pass | SafeLoader: ReaderError
P6-VT | 'description: a\x0b  b\ntools: Read, Write\n' | test pass | SafeLoader: ReaderError
P6-FS | 'description: a\x1c  b\ntools: Read, Write\n' | test pass | SafeLoader: ReaderError
P6-GS | 'description: a\x1d  b\ntools: Read, Write\n' | test pass | SafeLoader: ReaderError
P6-RS | 'description: a\x1e  b\ntools: Read, Write\n' | test pass | SafeLoader: ReaderError
P7 | 'name: x\x0c\ntools: Read, Write\n' | test pass | SafeLoader: ReaderError
kf3 | 'description: "a\x85b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | SafeLoader: loads {'description': 'a b', 'tools': 'Read, Write'}
P9-LS | 'description: "a\u2028b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | SafeLoader: loads {'description': 'a\u2028b', 'tools': 'Read, Write'}
P9-PS | 'description: "a\u2029b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | SafeLoader: loads {'description': 'a\u2029b', 'tools': 'Read, Write'}
kf2 | 'hooks:\n- a\n  b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | SafeLoader: loads {'hooks': ['a b', 'c'], 'tools': 'Read, Write'}
P4 | 'hooks:\n- a: x\n  b: y\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | SafeLoader: loads {'hooks': [{'a': 'x', 'b': 'y'}, 'c'], 'tools': 'Read, Write'}
P5a | 'hooks:\n- |\n  x\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | SafeLoader: loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'}
yaml 6.0.3 True /root/.local/lib/python3.13/site-packages/yaml/__init__.py
kp5 | 'description: a\x0c  b\ntools: Read, Write\n' | test pass | SafeLoader: ReaderError | CSafeLoader: ReaderError
P6-VT | 'description: a\x0b  b\ntools: Read, Write\n' | test pass | SafeLoader: ReaderError | CSafeLoader: ReaderError
P6-FS | 'description: a\x1c  b\ntools: Read, Write\n' | test pass | SafeLoader: ReaderError | CSafeLoader: ReaderError
P6-GS | 'description: a\x1d  b\ntools: Read, Write\n' | test pass | SafeLoader: ReaderError | CSafeLoader: ReaderError
P6-RS | 'description: a\x1e  b\ntools: Read, Write\n' | test pass | SafeLoader: ReaderError | CSafeLoader: ReaderError
P7 | 'name: x\x0c\ntools: Read, Write\n' | test pass | SafeLoader: ReaderError | CSafeLoader: ReaderError
kf3 | 'description: "a\x85b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | SafeLoader: loads {'description': 'a b', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'a b', 'tools': 'Read, Write'}
P9-LS | 'description: "a\u2028b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | SafeLoader: loads {'description': 'a\u2028b', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'a\u2028b', 'tools': 'Read, Write'}
P9-PS | 'description: "a\u2029b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | SafeLoader: loads {'description': 'a\u2029b', 'tools': 'Read, Write'} | CSafeLoader: loads {'description': 'a\u2029b', 'tools': 'Read, Write'}
kf2 | 'hooks:\n- a\n  b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | SafeLoader: loads {'hooks': ['a b', 'c'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['a b', 'c'], 'tools': 'Read, Write'}
P4 | 'hooks:\n- a: x\n  b: y\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | SafeLoader: loads {'hooks': [{'a': 'x', 'b': 'y'}, 'c'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': [{'a': 'x', 'b': 'y'}, 'c'], 'tools': 'Read, Write'}
P5a | 'hooks:\n- |\n  x\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | SafeLoader: loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['x\n', 'c'], 'tools': 'Read, Write'}
```
Each row matches the clause it backs: kp5/P6-VT/FS/GS/RS/P7 pass the test and every loader raises (kp5 widened); kf3/P9-LS/PS are rejected and every loader loads (kf3 widened); kf2/P4/P5a are rejected and every loader loads (kf2 widened). The classes equal round 1's table and A1's probe. 6.0.1 CSafeLoader was not measured, because the system 6.0.1 has `__with_libyaml__` False.

`python3 -m pytest -q tests/test_agent_tools.py` (main checkout, PYTHONDONTWRITEBYTECODE=1) → `222 passed in 0.18s`; on 6.0.1 (`python3 -I -m pytest -q -p no:cacheprovider tests/test_agent_tools.py`) → `222 passed in 0.13s`.

-OO, scratch worktree, built file: `python3 -OO -m pytest -q -p no:cacheprovider tests/test_agent_tools.py::test_known_disagreements_named tests/test_agent_tools.py::test_no_unprobed_label`:
```
E       AssertionError: module docstring missing (run without -OO)
E       AssertionError: module docstring missing (run without -OO)
FAILED tests/test_agent_tools.py::test_known_disagreements_named - AssertionE...
FAILED tests/test_agent_tools.py::test_no_unprobed_label - AssertionError: mo...
2 failed, 1 warning in 0.06s
```
`python3.11 -m py_compile tests/test_agent_tools.py` → exit 0.

Mutants: round 1's runner, copied into the round-2 dir with its ROWS replaced. Command: `PYTHONDONTWRITEBYTECODE=1 python3 -B /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc/runner.py /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc/wt /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc/built.py /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc`. Each row runs with its own `pyc-mut-` dir, which the runner prints.

Mutant rows: 3

| Row | Edit (before → after) | Failed id(s) | Message | pytest line | Result |
|---|---|---|---|---|---|
| M1 | `U+001E) onto` → ``U+001E; `kp5_x`) onto`` | test_known_disagreements_named | AssertionError: docstring ids != CASES ids: ['kp5_x'] | 1 failed, 221 passed in 0.22s | KILLED |
| M2 | `(also U+2028 or\nU+2029)` → `(also U+2028, not\nchecked, or U+2029)` | test_no_unprobed_label | AssertionError: a 'not checked' label is in the module docstring (item 126) | 1 failed, 221 passed in 0.23s | KILLED |
| W1 | ` (also U+2028 or\nU+2029)` → (removed) | none | none | 222 passed in 0.20s | SURVIVED |

Runner output, whole:
```
build sha256 094a41a34eda42a2c9399aa7f896d58c93dea93f42bbbbe75e7b8fca047b88ef
BUILD | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc/pyc-mut-z0a8_hzu | exit 0 | 222 passed in 0.18s | ids 222 | failed []
M1 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc/pyc-mut-t0gff0vd | exit 1 | 1 failed, 221 passed in 0.22s | ids 222 | failed ['test_known_disagreements_named'] | AssertionError: docstring ids != CASES ids: ['kp5_x'] | KILLED
M2 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc/pyc-mut-9nghlt15 | exit 1 | 1 failed, 221 passed in 0.23s | ids 222 | failed ['test_no_unprobed_label'] | AssertionError: a 'not checked' label is in the module docstring (item 126) | KILLED
W1 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r2-2p4b8tfc/pyc-mut-_50vzirf | exit 0 | 222 passed in 0.20s | ids 222 | failed [] |  | SURVIVED
restored sha256 094a41a34eda42a2c9399aa7f896d58c93dea93f42bbbbe75e7b8fca047b88ef
ROWS 3
```
W1 SURVIVED as expected. No test pins the wording of a clause, only the ids (KNOWN_RE) and the "not checked" phrase, so a removed widening is not caught. This was the same at the base and in round 1, and 03/04 add no wording guard. It is listed under Deviations for I3/A1. The worktree file's sha256 after the runner equals the built file's (094a41a3..., the `restored sha256` line).

Full suite, main checkout, built file: `env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q`, last lines:
```
tests/test_pipeline_check.py:245: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1374 passed, 1 skipped in 135.49s (0:02:15)
```
Round 2 suite line (superseded by round 3): `1 failed, 1374 passed, 1 skipped in 135.49s (0:02:15)`

`python3 scripts/check_pipeline.py`, red lines (as printed, grep for FAIL/126/STUCK/SKIPPED/UNTRACKED/UNCOMMITTED):
```
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
126: A1 FAIL (FULL; sent back, needs a later A1 PASS line (item 042))
STUCK: none
I3 FAIL: 122
A1 FAIL: 126
UNTRACKED CHANGE: none
UNCOMMITTED STEP: none
SKIPPED: none
```
The only failure is `test_repo_pipeline_has_no_skipped_items`, on `I3 FAIL: 122` and `A1 FAIL: 126`. Both name items that were sent back, so this is expected (item 071) and not a defect of this build. 1374 = 1337 + 37 tests that item 130 (commit 2181689) added between rounds. This item adds no test in round 2 (the file still has 222).

## Changes made (round 3)
Round 3 is a send-back from I3 FAIL r2 (work/126/06-verification.md, round-2 section: F-r2-1, F-r2-2). Built on branch daily-fixes/2026-11-29 at HEAD 85cec31 (item 124's I2 commit; it touches no file of this item). Only the module docstring of tests/test_agent_tools.py changed: the end of the Item 096 paragraph and two places in the Item 119 paragraph. No CASES entry, test, parser function or regex changed. The file is still ASCII, and every docstring line is 77 columns or less except line 1 (83, as at the base). No kp/kf id is split or added; the bare words kp5, kf2 and kf3 in the 096 paragraph do not match KNOWN_RE (`\bk[pf]\d+_\w+`), so the id set is still 14.
- (1, required) 096 sentence. "The shapes where they disagree are named in the Item 119 paragraph." is replaced. The new text no longer says every disagreeing shape is named. It says the Item 119 paragraph names at least one measured shape for each root, lists the roots, and says other shapes of the same roots can disagree and are not all named, with two measured unnamed examples. The roots are text split by `str.splitlines()` at a form feed, vertical tab, U+001C, U+001D, U+001E, U+0085, U+2028 or U+2029 (under kp5 and kf3), and a column-0 `- ` item after an indented line under an earlier column-0 item (under kf2). The examples are a vertical tab that ends a line (Y3: passes, every loader raises) and U+0085 inside a single-quoted value (Y6: rejected, every loader loads). Clause by clause:
  - "at least one measured shape for each of these roots": form feed is kp5. Vertical tab, U+001C, U+001D and U+001E are P6-VT/FS/GS/RS, named in kp5's "(also ...)". U+0085 is kf3. U+2028 and U+2029 are P9-LS/PS, named in kf3's "(also ...)". The column-0 item root is kf2. Each is a KP or KF row below, on 6.0.1 and 6.0.3.
  - "Other shapes of the same roots can disagree too, and not all of them are named": Y3 (KP) and Y6 (KF) below. Neither is named in the Item 119 paragraph: kp5 names a vertical tab only onto an indented continuation line, and kf3 names only a double-quoted value.
- (2) kf disclaimer. After the kf list, "That does not show that no other file PyYAML loads is rejected." is added, next to the kp list's existing "That does not show that no other file PyYAML rejects passes."
- (3) kf2. Round 1's scope ("an indented plain line under an earlier column-0 item", any indent) is not restored, because my probe found two measured rows where it is false. A plain line at column 2 (E1) or column 1 (E2) after a compact-map item `- a: x` is rejected by the test and by every loader (agree). So the clause now names only measured KF shapes, with the node-column condition kept only for the compact-map key line and the `- |` content line. The clause reads: "a column-0 `- ` item right after one of these lines under an earlier column-0 item:
  - a plain line at column 1 to 4 after a plain item (kf2 col 2, Z1 col 1, Y1 col 3, Z2 col 4: all KF);
  - a plain line at column 3 or 4 after a compact-map item (Y2 col 3, E3 col 4: KF; E1 col 2 and E2 col 1 agree, so they are left out);
  - a key line of the compact map at the item's node column (P4: KF; Z3 col 3 agrees);
  - or a `- |` content line at the item's node column (P5a: KF; P5b col 3 and Z4 col 4 agree)."
- File counts, from commands (repo root):
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
1
$ git status --porcelain --no-renames -uall -- . ':!work' ':!logs'
 M tests/test_agent_tools.py
```
  Every listed path was made by this round.

Diff (round 3, whole):
```diff
diff --git a/tests/test_agent_tools.py b/tests/test_agent_tools.py
index 862b7dc..3a40766 100644
--- a/tests/test_agent_tools.py
+++ b/tests/test_agent_tools.py
@@ -49,8 +49,16 @@ paragraph), where the test and every loader agree: a key with a tab before
 text that `str.splitlines()` splits at a form feed into a column-0 line with
 no key (`description: a`, form feed, `b`, ag1) are rejected; a plain value
 split at a next line character, U+0085, onto an indented continuation line
-(`description: a`, U+0085, `  b`, ag2) passes and loads. The shapes where
-they disagree are named in the Item 119 paragraph.
+(`description: a`, U+0085, `  b`, ag2) passes and loads. Shapes where they
+disagree are named in the Item 119 paragraph, at least one measured shape for
+each of these roots: text that `str.splitlines()` splits at a form feed,
+vertical tab, U+001C, U+001D, U+001E, U+0085, U+2028 or U+2029 (under kp5
+and kf3), and a column-0 `- ` item after an indented line under an earlier
+column-0 item (under kf2). Other shapes of the same roots can disagree too,
+and not all of them are named: for example a vertical tab that ends a line
+(`name: x`, vertical tab) passes while every loader raises, and U+0085 inside
+a single-quoted value (`description: 'a`, U+0085, `b'`) is rejected while
+every loader loads (work/126/05, 06).
 
 Item 104: a plain value (after a key or `- `, not quoted, not `[`/`{`, not a
 block header) may not hold `:` followed by a space, a tab or its end, outside
@@ -140,18 +148,21 @@ U+0001, `b`, `kp6_c0_inline`); a plain value starting with `@`
 `kp8_percent_value`) or the grave accent (`kp9_grave_value`). Known
 fail-closed false errors (every loader loads the file): block-scalar content
 one column past the dash of a `- |` item (`hooks:` / `- |` / ` x`,
-`kf1_block_item_one_col`); a column-0 `- ` item right after an indented plain
-line, compact-map line or `- |` content line at the node column of an earlier
-column-0 item (`hooks:` / `- a` / `  b` / `- c`, `kf2_col0_item_after_plain`;
-`hooks:` / `- a: x` / `  b: y` / `- c`; `hooks:` / `- |` / `  x` / `- c`); a
+`kf1_block_item_one_col`); a column-0 `- ` item right after one of these
+lines under an earlier column-0 item: a plain line at column 1 to 4 after a
+plain item (`hooks:` / `- a` / `  b` / `- c`, `kf2_col0_item_after_plain`),
+a plain line at column 3 or 4 after a compact-map item (`hooks:` / `- a: x` /
+`   b` / `- c`), a key line of the compact map at the item's node column
+(`hooks:` / `- a: x` / `  b: y` / `- c`), or a `- |` content line at the
+item's node column (`hooks:` / `- |` / `  x` / `- c`); a
 double-quoted value holding a next line character, U+0085 (also U+2028 or
 U+2029), which `str.splitlines()` splits at (`description: "a`, U+0085, `b"`,
 `kf3_nel_in_double_quote`); text after a closed quote or a closed flow value
 on a continuation line under a plain value (`description: x` / `  "a" b`,
 `kf4_text_after_quote_on_cont`; `description: x` / `  [a] b`,
 `kf5_text_after_flow_on_cont`). That does not show that no other file PyYAML
-rejects passes. This says nothing about what Claude Code does with such a
-file.
+rejects passes. That does not show that no other file PyYAML loads is
+rejected. This says nothing about what Claude Code does with such a file.
 """
 import re
 
```

## Connectivity check (round 3)
- [x] every new function/rule is used: there is no new function, test or CASES id. The kp/kf id set is unchanged (14). `test_known_disagreements_named` still matches the docstring ids to CASES (M1 kills it), and `test_no_unprobed_label` still reads the docstring (M2 kills it).
- [x] every input has a source, every output has a consumer: each kept or new clause has a source row in the probe below. The output goes to I3 (re-run) and A1.
- [x] every branch ends in a defined result: the guards are unchanged, and -OO still fails both of them with `module docstring missing (run without -OO)`.
- [x] no leftover TODOs or unused files: `grep -nE "TODO|FIXME" tests/test_agent_tools.py | wc -l` → `0`. The probe, runner and edit scripts are in the round-3 scratch dir only.
- Missing-data grep: `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` → `38`, and `git diff --stat -- ccbot/ config/ | wc -l` → `0`. No hit is new or changed, because only docstring prose changed. No dataclass field and no `>`/`<` test was added (014).
- Line widths: `awk 'NR<=175 && length>77 {print NR, length}' tests/test_agent_tools.py` → `1 83` (line 1, the same as at the base). `LC_ALL=C grep -cP '[^\x00-\x7f]' tests/test_agent_tools.py` → `0`.

## Test output (round 3, pasted)
Scratch worktree: `git worktree add --detach <scratch>/wt HEAD` (85cec31), with the built file copied in (`sha256sum` of the built file: `5342f0ebc7bfc8ae78f1a95a11e086f473a7588789a1b60bc8d5ccbca850ab2b`). Every probe, mutant, -OO and py_compile run set `PYTHONDONTWRITEBYTECODE=1` and a fresh mkdtemp `pyc-` prefix. The probe header prints `dontwrite True prefix <dir>`, and each runner row prints `env True <dir>`. `find <scratch>/wt -name '*.pyc' | wc -l` → `0` after all runs (RI-015).

Probe, my own script `probe.py` (24 rows). It imports `agent_tools` and `_fm` from the worktree's test file and loads the frontmatter with SafeLoader, plus CSafeLoader where `__with_libyaml__` is True. 6.0.1: `PYTHONDONTWRITEBYTECODE=1 python3 -I -B -X pycache_prefix=<pyc> probe.py <wt>`. 6.0.3: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc> python3 -B probe.py <wt>`. The class is KP (test passes, every loader raises), KF (test rejects, every loader loads), agree, or MIXED (loaders differ). 6.0.1 output, whole:
```
yaml 6.0.1 False /usr/lib/python3/dist-packages/yaml/__init__.py dontwrite True prefix /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r3-cr_qo6gb/pyc-p1-ktg4yry8 isolated 1
kp5 | 'description: a\x0c  b\ntools: Read, Write\n' | test pass | Safe: ReaderError | KP
P6-VT | 'description: a\x0b  b\ntools: Read, Write\n' | test pass | Safe: ReaderError | KP
P6-FS | 'description: a\x1c  b\ntools: Read, Write\n' | test pass | Safe: ReaderError | KP
P6-GS | 'description: a\x1d  b\ntools: Read, Write\n' | test pass | Safe: ReaderError | KP
P6-RS | 'description: a\x1e  b\ntools: Read, Write\n' | test pass | Safe: ReaderError | KP
P7 | 'name: x\x0c\ntools: Read, Write\n' | test pass | Safe: ReaderError | KP
kf3 | 'description: "a\x85b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | KF
P9-LS | 'description: "a\u2028b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | KF
P9-PS | 'description: "a\u2029b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | KF
Y3-VT-ends-line | 'name: x\x0b\ntools: Read, Write\n' | test pass | Safe: ReaderError | KP
Y6-NEL-single-quote | "description: 'a\x85b'\ntools: Read, Write\n" | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | KF
kf2 | 'hooks:\n- a\n  b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | KF
Z1-plain-col1 | 'hooks:\n- a\n b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | KF
Y1-plain-col3 | 'hooks:\n- a\n   b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | KF
Z2-plain-col4 | 'hooks:\n- a\n    b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | KF
Y2-map-then-plain-col3 | 'hooks:\n- a: x\n   b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | KF
E1-map-then-plain-col2 | 'hooks:\n- a: x\n  b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 4 (item 096) | Safe: ScannerError | agree
E2-map-then-plain-col1 | 'hooks:\n- a: x\n b\n- c\ntools: Read, Write\n' | test indent matches no open level on frontmatter line 4 (item 106) | Safe: ParserError | agree
E3-map-then-plain-col4 | 'hooks:\n- a: x\n    b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | KF
P4-mapkey-col2 | 'hooks:\n- a: x\n  b: y\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | KF
Z3-mapkey-col3 | 'hooks:\n- a: x\n   b: y\n- c\ntools: Read, Write\n' | test colon in unquoted value on frontmatter line 4 (item 104; quote the value) | Safe: ScannerError | agree
P5a-block-col2 | 'hooks:\n- |\n  x\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | KF
P5b-block-col3 | 'hooks:\n- |\n   x\n- c\ntools: Read, Write\n' | test pass | Safe: loads | agree
Z4-block-col4 | 'hooks:\n- |\n    x\n- c\ntools: Read, Write\n' | test pass | Safe: loads | agree
```
6.0.3 output, whole:
```
yaml 6.0.3 True /root/.local/lib/python3.13/site-packages/yaml/__init__.py dontwrite True prefix /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r3-cr_qo6gb/pyc-p2-3aazth2a isolated 0
kp5 | 'description: a\x0c  b\ntools: Read, Write\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
P6-VT | 'description: a\x0b  b\ntools: Read, Write\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
P6-FS | 'description: a\x1c  b\ntools: Read, Write\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
P6-GS | 'description: a\x1d  b\ntools: Read, Write\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
P6-RS | 'description: a\x1e  b\ntools: Read, Write\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
P7 | 'name: x\x0c\ntools: Read, Write\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
kf3 | 'description: "a\x85b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | CSafe: loads | KF
P9-LS | 'description: "a\u2028b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | CSafe: loads | KF
P9-PS | 'description: "a\u2029b"\ntools: Read, Write\n' | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | CSafe: loads | KF
Y3-VT-ends-line | 'name: x\x0b\ntools: Read, Write\n' | test pass | Safe: ReaderError | CSafe: ReaderError | KP
Y6-NEL-single-quote | "description: 'a\x85b'\ntools: Read, Write\n" | test unclosed quoted value on frontmatter line 2 (item 080) | Safe: loads | CSafe: loads | KF
kf2 | 'hooks:\n- a\n  b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
Z1-plain-col1 | 'hooks:\n- a\n b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
Y1-plain-col3 | 'hooks:\n- a\n   b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
Z2-plain-col4 | 'hooks:\n- a\n    b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
Y2-map-then-plain-col3 | 'hooks:\n- a: x\n   b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
E1-map-then-plain-col2 | 'hooks:\n- a: x\n  b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 4 (item 096) | Safe: ScannerError | CSafe: ScannerError | agree
E2-map-then-plain-col1 | 'hooks:\n- a: x\n b\n- c\ntools: Read, Write\n' | test indent matches no open level on frontmatter line 4 (item 106) | Safe: ParserError | CSafe: ParserError | agree
E3-map-then-plain-col4 | 'hooks:\n- a: x\n    b\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
P4-mapkey-col2 | 'hooks:\n- a: x\n  b: y\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
Z3-mapkey-col3 | 'hooks:\n- a: x\n   b: y\n- c\ntools: Read, Write\n' | test colon in unquoted value on frontmatter line 4 (item 104; quote the value) | Safe: ScannerError | CSafe: ScannerError | agree
P5a-block-col2 | 'hooks:\n- |\n  x\n- c\ntools: Read, Write\n' | test no key on frontmatter line 5 (item 096) | Safe: loads | CSafe: loads | KF
P5b-block-col3 | 'hooks:\n- |\n   x\n- c\ntools: Read, Write\n' | test pass | Safe: loads | CSafe: loads | agree
Z4-block-col4 | 'hooks:\n- |\n    x\n- c\ntools: Read, Write\n' | test pass | Safe: loads | CSafe: loads | agree
```
`diff` of the name/test/class columns, 6.0.1 against 6.0.3: no difference (`SAME name/test/class 6.0.1 vs 6.0.3`). `grep -c MIXED` → 0 in both files. The same probe on the HEAD file (before the edit) gave identical rows (`SAME as HEAD-file probe`), as expected: only the docstring changed. Rows E1, E2 and E3 are new in this round. Every other row repeats an I3 r2 row (Y1-Y3, Y6, Z1-Z4) or a 05 r2 row, and each has the class I3 or 05 gave it.

`tests/test_agent_tools.py` in the worktree: 6.0.1 (`python3 -I -B -X pycache_prefix=<pyc> -m pytest -q -p no:cacheprovider tests/test_agent_tools.py`) → `222 passed in 0.17s`; 6.0.3 → `222 passed in 0.14s`.

-OO, worktree, built file:
```
E       AssertionError: module docstring missing (run without -OO)
E       assert None is not None
E       AssertionError: module docstring missing (run without -OO)
E       assert None is not None
FAILED tests/test_agent_tools.py::test_known_disagreements_named - AssertionE...
FAILED tests/test_agent_tools.py::test_no_unprobed_label - AssertionError: mo...
2 failed, 1 warning in 0.10s
```
`python3.11 -m py_compile tests/test_agent_tools.py` → `py_compile exit 0`.

Mutants: round 2's runner, copied into the round-3 dir with its ROWS replaced. Each before-string must occur exactly once. After each row the runner restores the build bytes and checks their sha256. It asserts the collected ids equal BUILD's, and it counts a kill only for an id that passed in BUILD. Command: `PYTHONDONTWRITEBYTECODE=1 python3 -B <scratch>/runner.py <scratch>/wt <scratch>/built.py <scratch>`. It is not `scripts/mutants.py`; see Deviation r3-2.

Mutant base: none (item 126 is below MUTANT_BASE_FROM 131; this round uses its own runner, not scripts/mutants.py, Deviation r3-2)
Mutant rows: 4

| Row | Edit (before → after) | Failed id(s) | Message | pytest line | Result |
|---|---|---|---|---|---|
| M1 | ``kf2_col0_item_after_plain`),`` → ``kf2_col0_item_after_plain`, `kf2_x`),`` | test_known_disagreements_named | AssertionError: docstring ids != CASES ids: ['kf2_x'] | 1 failed, 221 passed in 0.17s | KILLED |
| M2 | `and not all of them are named:` → `and not all of them are named (not checked):` | test_no_unprobed_label | AssertionError: a 'not checked' label is in the module docstring (item 126) | 1 failed, 221 passed in 0.21s | KILLED |
| W1 | `at least one measured shape for` → `all of them, for` (096 sentence made closed again) | none | none | 222 passed in 0.17s | SURVIVED |
| W2 | ` That does not show that no other file PyYAML loads is\nrejected.` → (removed) | none | none | 222 passed in 0.17s | SURVIVED |

Runner output, whole:
```
build sha256 5342f0ebc7bfc8ae78f1a95a11e086f473a7588789a1b60bc8d5ccbca850ab2b
BUILD | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r3-cr_qo6gb/pyc-mut-w1iaxlg3 | exit 0 | 222 passed in 0.16s | ids 222 | failed []
M1 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r3-cr_qo6gb/pyc-mut-9dt08o4a | exit 1 | 1 failed, 221 passed in 0.17s | ids 222 | failed ['test_known_disagreements_named'] | AssertionError: docstring ids != CASES ids: ['kf2_x'] | KILLED
M2 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r3-cr_qo6gb/pyc-mut-q01p_f1h | exit 1 | 1 failed, 221 passed in 0.21s | ids 222 | failed ['test_no_unprobed_label'] | AssertionError: a 'not checked' label is in the module docstring (item 126) | KILLED
W1 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r3-cr_qo6gb/pyc-mut-0wya83_l | exit 0 | 222 passed in 0.17s | ids 222 | failed [] |  | SURVIVED
W2 | env True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r3-cr_qo6gb/pyc-mut-z55uzpym | exit 0 | 222 passed in 0.17s | ids 222 | failed [] |  | SURVIVED
restored sha256 5342f0ebc7bfc8ae78f1a95a11e086f473a7588789a1b60bc8d5ccbca850ab2b
ROWS 4
```
W1 and W2 survive as expected. No test pins the wording of a clause, only the ids (KNOWN_RE) and the "not checked" phrase. This was the same in rounds 1 and 2 (05 r2 Deviation r2-2, I3 r2 W1-W3). A wrong or closed-sounding claim is still caught only by review.

Full suite, main checkout, built file: `env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q`, last lines:
```
tests/test_pipeline_check.py:247: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1472 passed, 1 skipped in 191.98s (0:03:11)
```
Suite: 1 failed, 1472 passed, 1 skipped in 191.98s (0:03:11)

`python3 scripts/check_pipeline.py`, red lines (grep for FAIL/126/STUCK/SKIPPED/UNTRACKED/UNCOMMITTED/INCOMPLETE, as printed), `exit 1`:
```
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
126: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
STUCK: none
I3 FAIL: 122, 126
A1 FAIL: none
INCOMPLETE: none
UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
UNCOMMITTED STEP: none
SKIPPED: none
```
The only failure is `test_repo_pipeline_has_no_skipped_items`. It fails on `I3 FAIL: 122, 126` (both items were sent back, which is expected under item 071) and on `UNTRACKED CHANGE: ab4effa`. ab4effa is item 124's build commit, which I3 is verifying now; the orchestrator named it as known. No path in it belongs to this item, so neither cause is a defect of this build. 1472 = 1374 + 98. `git log --oneline 6e4ab23..HEAD -- tests/ scripts/` lists only `ab4effa Item 124: build scripts/mutants.py and the Mutant base check`, so the 98 tests come from item 124. This item adds no test in round 3 (the file still has 222).

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: `tests/test_agent_tools.py`; no ccbot/, config/ or data/ file)

## Deviations from plan
1. **Expected count after step 2 alone.** 04 Tests ("After step 2") and 03 map step 2 expected `F0 + 15 passed, 0 failed` with only CASES changed. Measured: `1 failed, 220 passed`. `test_known_disagreements_named` fails by design until step 3 names the 9 new ids in the docstring (its message lists exactly those 9). This is an intermediate checkpoint only, and it was not improvised around: no built text changed. After step 3 the measured count is 221 = F0 + 15 (03 step 3's "`test_known_disagreements_named` passes" holds), and after step 4 it is 222 = F0 + 16, both as planned. I3 should know that the step-2 expectation in 03/04 cannot hold as written.
2. **The step-3 count was measured on a rebuild.** The step-3 run was made on a scratch-worktree rebuild of the file (the same scripts, applied to the base file), because the main checkout already held step 4 when I took it. The rebuilt docstring paragraphs equal the build's.
3. **Re-wrap whitespace, fixed before any test.** My first re-wrap collapsed the spaces inside existing backtick spans of the 119 paragraph (for example `    t` became ` t`). I found this in the diff before running any test, restored the file from `git show HEAD:tests/test_agent_tools.py` (a copy in scratch, no git checkout or stash), and re-ran steps 2-3 with a flatten that collapses whitespace outside backtick spans only. The diff now shows every pre-existing span unchanged (`  |`, `    t`, `  m`, `    a`, `  b`, four spaces / `  x`).
4. **Where 6.0.1 came from.** 6.0.1 was built from the sdist in a scratch venv with `PYYAML_FORCE_LIBYAML=0` (04 change 1), so `__with_libyaml__` is False on purpose. The fallback route was not needed.

None of these contradicts text that 03 fixed, so 03 is not sent back. No probe row was ≠.

## Deviations from plan (round 2)
1. **r2-1, kp5 widened past A1's text.** A1's F-1 counted 8 shapes. The base 096 label's "text split by `str.splitlines()` at ... \x0c ..." also covers P7 (`name: x`, form feed: the test passes, every loader raises; probe rows above and round 1's table). Without it the kept 096 sentence would still be false for one measured row. So kp5 also says "or at a form feed that ends a line (`name: x`, form feed)". It is a docstring clause backed by a measured row, with no code or CASES change. If I3/A1 rule it out of scope, deleting that clause is the only undo.
2. **r2-2, no wording guard (W1 SURVIVED).** The widened clauses are not pinned by any test, as was already the case for every clause. Adding a test would change the plan, so none was added. It is suggested for A1 as a follow-up if wanted.
3. **r2-3, 6.0.1 route.** Round 2 used the system 6.0.1 (`python3 -I`), not a venv (F-2).

## Deviations from plan (round 3)
1. **r3-1, kf2 not restored to round-1 scope.** The orchestrator allowed either route. Round 1's "an indented plain line under an earlier column-0 item" (any indent) is false for E1 and E2 (a plain line at column 2 or 1 after `- a: x`: the test and every loader reject it, on 6.0.1 and 6.0.3). So the clause names only measured KF shapes, by line kind and column: rows kf2, Z1, Y1, Z2, Y2, E3, P4 and P5a are KF; rows E1, E2, Z3, P5b and Z4 agree and are outside the clause. E1-E3 are new probe rows this round. Columns past 4 were not probed, so they are not claimed.
2. **r3-2, mutants not run with `scripts/mutants.py`.** templates/build-report.md now says to run mutants only with `python3 scripts/mutants.py` at the committed build sha, with a `Mutant base:` line. That rule came in with item 124 (ab4effa), which I3 is verifying now, and check_pipeline gates it from MUTANT_BASE_FROM = 131, above this item. This round used round 2's own runner (same checks: sha256 restore, id-set equality, kills only for ids that passed in BUILD), on a scratch worktree with the built file copied in. To be explicit, 05 carries `Mutant base: none (<reason>)`. If I3/A1 want a mutants.py run, it can be made at this round's commit with the 4 rows above.
3. **r3-3, bare short ids in the 096 paragraph.** The new text refers to "kp5", "kf3" and "kf2" without their suffixes, so KNOWN_RE does not read them and the docstring id set stays equal to CASES (14). Spelling them out in full would also pass the guard (set equality). I kept them short so the 096 paragraph adds no id.

## Recurring issues checked (item 013)
logs/recurring-issues.md was read first. My status for each entry:
RI-001: ESCALATED (unchanged). Every selector count was measured: probe rows 35 (`rows 35 mismatched 0` twice), kp/kf ids 5 → 14, "not checked" 3 → 0, ag ids 0 → 6. Round 2: every count was measured (12 re-probe rows in each run, kp/kf ids still 14, `ROWS 3`). Round 3: every count was measured: probe 24 rows (0 MIXED, classes equal across 6.0.1 and 6.0.3), kp/kf ids 14, 222 tests, `ROWS 4`.
RI-002: GUARDED (held). No loader verdict was assumed: all 35 rows were measured in the 3 runs, and a non-YAMLError raise would have stopped the probe. A missing `__doc__` fails closed in both guards (C-OO, 2 failed). Round 2: A1 F-1 is closed in the docstring. The 4 fail-open shapes VT/FS/GS/RS and P7 are named under kp5, and the fail-closed LS/PS and P4/P5a are named under kf3/kf2. Every clause has a re-probed row on 6.0.1 and 6.0.3. W1 shows that clause wording is not test-pinned (Deviation r2-2). Round 3: the 096 sentence no longer says every disagreeing shape is named (F-r2-2). It now says other shapes of the same roots can disagree and are not all named, with measured examples Y3 (KP) and Y6 (KF), and the kf list carries its own disclaimer. -OO still fails closed in both guards.
RI-004/RI-005: GUARDED (held). Every predicted test result in 03 equals the measured one (35 of 35), and the counts are measured (206 → 221 → 222). Round 2: the 3 widened clauses were checked against the measured rows they claim (12 of 12 match). Round 3: each kept or new clause was checked against its own rows (kp5/P6/P7 KP; kf3/P9 KF; kf2 clause: 8 KF rows in, 5 agree rows out; Y3/Y6 unnamed examples). Round 1's kf2 wording was not restored because E1/E2 contradict it (Deviation r3-1).
RI-006: GUARDED (held). `Mutant rows: 5` is copied from the runner's fenced `ROWS 5`. The file counts come from the pasted commands. The probe table has no marker. Round 2: `Mutant rows: 3` is copied from the fenced `ROWS 3`. The file count `1` comes from the pasted command. Round 3: `Mutant rows: 4` is copied from the fenced `ROWS 4`, and the file counts come from the pasted commands.
RI-008: GUARDED (held). `python3.11 -m py_compile` exit 0. Round 2: `python3.11 -m py_compile` exit 0. Round 3: `python3.11 -m py_compile` exit 0.
RI-009: GUARDED (held). Probes and mutants ran only in my own scratch dir and worktree. No other item's path was in the porcelain listing, and no git stash was used. Round 2: the probes and mutants ran only in the new r2 scratch dir and its worktree. No git stash. The porcelain listing shows only this item's file. Round 3: the probes and mutants ran only in the new r3 scratch dir and its worktree. No git stash. The porcelain listing shows only this item's file.
RI-010: GUARDED (held). The log line is written by `check_pipeline.py --log`, and the commit is made by `commit_step.py`. Round 2: the log line is written by `--log` and the commit is made by `commit_step.py`. Round 3: the log line is written by `--log`, and the commit is made by `commit_step.py`.
RI-012: GUARDED (held). The new guard matches a fixed phrase on the whole normalised text, and KNOWN_RE is unchanged. K1/K2 cover both mismatch directions.
RI-014: OPEN (not applicable). No git or clone path is touched.
RI-015: GUARDED (held). The env line is pasted for every run, and every probe/mutant/C-OO run set both variables (run (i): `-I -B -X pycache_prefix`, which prints `True <dir>`). Round 2: my first ad-hoc probe pair and two hand mutant runs set only `PYTHONDONTWRITEBYTECODE=1` (with `-B`), not a pyc prefix. All of them were re-run with both variables and a fresh pyc dir, and only the re-runs are pasted (env lines above). The worktree had 0 `.pyc` before and after. Round 3: every probe/mutant/-OO/py_compile run set `PYTHONDONTWRITEBYTECODE=1` and a fresh mkdtemp pyc prefix (the env lines are pasted), and the worktree had 0 `.pyc` afterwards.
RI-016: OPEN (held here). BUILD exit 0 with 222 ids. Every row collected BUILD's ids (K2/K3 with their one named rename), and the sha256 matched after each restore. Kills were counted only for ids that passed in BUILD. Round 2: BUILD exit 0 with 222 ids. Each row collected BUILD's ids, and the sha256 after the restore equals the built file's. Round 3: BUILD exit 0 with 222 ids. Each row collected BUILD's ids, and the sha256 after the restore equals the built file's (5342f0eb...). The run used its own runner, not scripts/mutants.py (Deviation r3-2).
Not applicable: RI-003, RI-007 (FULL scope, 01-04 existed before the build), RI-011, RI-013.
