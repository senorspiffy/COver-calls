# 05 Build report - 126
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-126-r1-acj4h4jf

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
Suite: 1 failed, 1337 passed, 1 skipped in 220.31s (0:03:40)

1337 = 1321 (S0) + 16. The skipped count (1) is the same as S0's. The only failure is the same `I3 FAIL: 122` line as in S0, which is expected (item 071). Between db1426a and 95f44fe the other items added only work/128/ and work/129/ files, so no test was added there.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: `tests/test_agent_tools.py`; no ccbot/, config/ or data/ file)

## Deviations from plan
1. **Expected count after step 2 alone.** 04 Tests ("After step 2") and 03 map step 2 expected `F0 + 15 passed, 0 failed` with only CASES changed. Measured: `1 failed, 220 passed`. `test_known_disagreements_named` fails by design until step 3 names the 9 new ids in the docstring (its message lists exactly those 9). This is an intermediate checkpoint only, and it was not improvised around: no built text changed. After step 3 the measured count is 221 = F0 + 15 (03 step 3's "`test_known_disagreements_named` passes" holds), and after step 4 it is 222 = F0 + 16, both as planned. I3 should know that the step-2 expectation in 03/04 cannot hold as written.
2. **The step-3 count was measured on a rebuild.** The step-3 run was made on a scratch-worktree rebuild of the file (the same scripts, applied to the base file), because the main checkout already held step 4 when I took it. The rebuilt docstring paragraphs equal the build's.
3. **Re-wrap whitespace, fixed before any test.** My first re-wrap collapsed the spaces inside existing backtick spans of the 119 paragraph (for example `    t` became ` t`). I found this in the diff before running any test, restored the file from `git show HEAD:tests/test_agent_tools.py` (a copy in scratch, no git checkout or stash), and re-ran steps 2-3 with a flatten that collapses whitespace outside backtick spans only. The diff now shows every pre-existing span unchanged (`  |`, `    t`, `  m`, `    a`, `  b`, four spaces / `  x`).
4. **Where 6.0.1 came from.** 6.0.1 was built from the sdist in a scratch venv with `PYYAML_FORCE_LIBYAML=0` (04 change 1), so `__with_libyaml__` is False on purpose. The fallback route was not needed.

None of these contradicts text that 03 fixed, so 03 is not sent back. No probe row was ≠.

## Recurring issues checked (item 013)
logs/recurring-issues.md was read first. My status for each entry:
RI-001: ESCALATED (unchanged). Every selector count was measured: probe rows 35 (`rows 35 mismatched 0` twice), kp/kf ids 5 → 14, "not checked" 3 → 0, ag ids 0 → 6.
RI-002: GUARDED (held). No loader verdict was assumed: all 35 rows were measured in the 3 runs, and a non-YAMLError raise would have stopped the probe. A missing `__doc__` fails closed in both guards (C-OO, 2 failed).
RI-004/RI-005: GUARDED (held). Every predicted test result in 03 equals the measured one (35 of 35), and the counts are measured (206 → 221 → 222).
RI-006: GUARDED (held). `Mutant rows: 5` is copied from the runner's fenced `ROWS 5`. The file counts come from the pasted commands. The probe table has no marker.
RI-008: GUARDED (held). `python3.11 -m py_compile` exit 0.
RI-009: GUARDED (held). Probes and mutants ran only in my own scratch dir and worktree. No other item's path was in the porcelain listing, and no git stash was used.
RI-010: GUARDED (held). The log line is written by `check_pipeline.py --log`, and the commit is made by `commit_step.py`.
RI-012: GUARDED (held). The new guard matches a fixed phrase on the whole normalised text, and KNOWN_RE is unchanged. K1/K2 cover both mismatch directions.
RI-014: OPEN (not applicable). No git or clone path is touched.
RI-015: GUARDED (held). The env line is pasted for every run, and every probe/mutant/C-OO run set both variables (run (i): `-I -B -X pycache_prefix`, which prints `True <dir>`).
RI-016: OPEN (held here). BUILD exit 0 with 222 ids. Every row collected BUILD's ids (K2/K3 with their one named rename), and the sha256 matched after each restore. Kills were counted only for ids that passed in BUILD.
Not applicable: RI-003, RI-007 (FULL scope, 01-04 existed before the build), RI-011, RI-013.
