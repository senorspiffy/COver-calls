# 05 Build report - 133
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b

Inside it: `pyc-nhzp1ccs` (bytecode prefix for every run), `base` (detached worktree at the parent 98c1694 for the baseline suite), `pre` (detached worktree at 98c1694 with only the new tests/test_conjuncts.py copied in, for the "pins bind" proof), `c125.py` (`git show 78ee5ad:scripts/conjuncts.py`), `gen_rows.py`, `rows.json`, `rows_meta.json`, `runs` (the mutant runner's `--scratch`).

## Changes made (file: what changed)
- `scripts/conjuncts.py`: new helper `_last_run_rows(cp, rows)` placed just above `coverage`, body exactly as 04 Files 1 (opener = the two `check_pipeline.RUN_HEADING` values each in `(?:...)` joined by `|`; `starts` = "out" rows matching it with `re.match`; no opener -> all rows; else `cp._section_flags(rows, opener)` and the rows after `starts[-1]` that are inside). `coverage` iterates `_last_run_rows(cp, cp._md_lines(text)[0])`; nothing else in `coverage` changed. Module docstring rule h rewritten as 04 says (last run section per md, `### ` does not close, rows/`equivalent:` lines elsewhere neither cover nor count as UNKNOWN, each round's run section repeats the full table and `equivalent:` lines, a no-opener md is read whole, a row starts with `|` with or without a space). Known gaps gains "an md with no run heading is read whole, so a non-template md is not round-scoped (item 133)". Rule c7 text unchanged.
- `tests/test_conjuncts.py`: appended block (no existing test changed): `test_a1_window_on_multiline_test_node` [3-3, 7-7, 2-2, 6-6], `test_a2_bare_namedexpr_constant_binop_tests`, `test_k24_no_space_row_covers` (comment `# kills a1-pipe-space`), `test_b1_round_scope` [i, i-06, ii, iii, iii-b, iv, v-fence, v-indent, vi, vii, viii]; each with the whole expected tuple 04 gives.

File count (step 4), run in the main checkout BEFORE the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"   # 01:17:25 UTC, HEAD 4a78170782c0
 M scripts/conjuncts.py
 M tests/test_conjuncts.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
2
```
Both listed paths were made by this round; no other path is listed. Matches 04 (`2 files planned`).
Build commit (code + 05 build part, item 053): `7d3fdac75853b2ab91be0ac3e13abe0bb19a6e56`, parent `686a1f6`. HEAD was 98c1694 when I2 started; 4a78170 (`Item 131: A1 result PASS`) and 686a1f6 (`Item 137: A1 result PASS`) landed in between; `git diff --stat 98c1694 686a1f6` lists only logs/audit/2026-12-01-131.md, logs/audit/2026-12-01-137.md, work/131/07-audit-task.md and work/137/07-audit-task.md.

## Connectivity check
- [x] every new function/rule is used: `_last_run_rows` has one caller, `coverage` (`grep -n "_last_run_rows" scripts/conjuncts.py` -> L429 def, L443 call). It reads `check_pipeline.RUN_HEADING`, `_section_flags` and `_md_lines` from the module as they are; nothing is copied. Every new test is collected and passes: tests/test_conjuncts.py went from 71 to 88 ids (the mutant runner's BASE line in 125 r3 was `71 ids`, here `88 ids`).
- [x] every input has a source, every output has a consumer: the input is the md text `_need` read; the output (MISSING/UNKNOWN/CHECK lines and exit code) goes to I2/I3 05/06 pastes, as before. The new docstring rule h is the text I2/I3 follow until the follow-up template clause (04 C3) lands.
- [x] every branch ends in a defined result: no opener -> the whole md (pinned by (vi) and the existing headless k-tests); opener present -> the rows of the last section, which may be empty, and then every listed key is `MISSING`, exit 1, with no fallback (pinned by (viii)); an unreadable md is still `ERROR unreadable`, exit 2 (k9/e8 unchanged).
- [x] no leftover TODOs or unused files: `git diff 686a1f6 7d3fdac -- scripts/ tests/ | grep -E '^\+' | grep -nE "...|TODO|: float = "` printed only one line, the rewritten docstring line `... exit 1 if m + u > 0, else 0. An unreadable` (an `else 0` in prose that was already in rule h; not code). No scratch file is in the repo.

Missing-data policy (item 014): `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` -> `38`; none is new or changed (`git diff --stat 686a1f6 7d3fdac -- ccbot/ config/` prints nothing). In the changed files the same pattern matched only the docstring line above (prose, the rule's existing exit wording). No dataclass field was added. The one new `>` test, `i > starts[-1]`, compares two ints (enumerate index and a list index), never NaN; an empty `starts` returns before it.

Feasibility numbers 04 names (real output pasted in Test output below): step 1 window counts 1/1/0/0 (a1 [3-3] 1 key, [7-7] 1 key, [2-2] and [6-6] ERROR empty window) pass; step 2 CONJUNCTS 3, binop 1, int-constant 1 passes; Measurements (b) `CHECK 78 of 78 listed covered, 0 missing, 0 unknown` exit 0; (c) the same, exit 0.

## Test output (pasted, not summarized)
Bytecode guard (item 107; RI-015). `pyc-nhzp1ccs` was used for the baseline suite, the "pins bind" first run, the lister/row generator and the mutant runner's parent process; my first `python3.11 -m py_compile` ran without the guard (Deviation 4), so every later command uses the new `pyc-_z_lvlxi`. Every `$` command pasted in this file ran with both variables set on the command itself, even where the pasted line leaves them out:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/pyc-nhzp1ccs python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/pyc-nhzp1ccs
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/pyc-_z_lvlxi python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/pyc-_z_lvlxi
```

Proof that the pins bind (04 Expected result), on the pre-build code at the parent 98c1694 (a scratch worktree with only the new tests/test_conjuncts.py copied in; `probe_pre.py` is in the scratch dir and runs `conjuncts.main` on each case's md):
```
$ python3 -m pytest -q -p no:cacheprovider --tb=no tests/test_conjuncts.py   # in <scratch>/pre = detached worktree of 98c1694, only tests/test_conjuncts.py replaced by the build's
........................................................................ [ 81%]
.....FF.F.F....F                                                         [100%]
=========================== short test summary info ============================
FAILED tests/test_conjuncts.py::test_b1_round_scope[i] - assert (1, ['fx/and@...
FAILED tests/test_conjuncts.py::test_b1_round_scope[i-06] - assert (1, ['fx/a...
FAILED tests/test_conjuncts.py::test_b1_round_scope[iii] - AssertionError: as...
FAILED tests/test_conjuncts.py::test_b1_round_scope[iv] - AssertionError: ass...
FAILED tests/test_conjuncts.py::test_b1_round_scope[viii] - AssertionError: a...
5 failed, 83 passed in 0.67s
exit 1
$ python3 <scratch>/probe_pre.py <scratch>/pre <scratch>   # prints each case's exit and non-key lines on the pre-build conjuncts.py
i exit 1 ['UNKNOWN fx/cmp@+99.1:gt', 'CHECK 45 of 45 listed covered, 0 missing, 1 unknown']
i-06 exit 1 ['UNKNOWN fx/cmp@+99.1:gt', 'CHECK 45 of 45 listed covered, 0 missing, 1 unknown']
iii exit 0 ['CHECK 45 of 45 listed covered, 0 missing, 0 unknown']
iv exit 0 ['CHECK 45 of 45 listed covered, 0 missing, 0 unknown']
viii exit 0 ['CHECK 45 of 45 listed covered, 0 missing, 0 unknown']
exit 0
```
(i), (i-06), (iii) and (viii) fail on the parent with exactly the outputs 04 predicts (`UNKNOWN fx/cmp@+99.1:gt` with `CHECK 45 of 45 ... 1 unknown`; exit 0 with 45 of 45). (iv) fails there too (Deviation 1).

Full suite, baseline at the parent (scratch worktree `base` of 98c1694; output file written until 01:19:08 UTC), last lines and the failing check_pipeline lines:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-nhzp1ccs python3 -m pytest -q -p no:cacheprovider   # in <scratch>/base
...
___________________ test_repo_pipeline_has_no_skipped_items ____________________

tmp_path = PosixPath('/tmp/pytest-of-root/pytest-192/test_repo_pipeline_has_no_skip0')

    @NO_GIT
    def test_repo_pipeline_has_no_skipped_items(tmp_path):
        """The committed work/ folder: no item may skip a step (RI-007). Runs on a detached worktree of
        HEAD, so another item's uncommitted step files in this tree don't fail it (item 066); run
        check_pipeline.py in the tree for uncommitted files (run-item.md)."""
        flag = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=REPO, capture_output=True,
                              text=True, encoding="utf-8")
        if flag.returncode != 0 or flag.stdout.strip() != "false":
            pytest.skip("REPO is a shallow clone: 083 is judged strictly (item 084); run git fetch --unshallow")
        stash = subprocess.run(["git", "stash", "list"], cwd=REPO, capture_output=True, text=True, encoding="utf-8",
                               errors="replace")         # item 097: the HEAD worktree shares refs/stash
        assert stash.returncode == 0, stash.stderr
        code, out = _run_head(REPO, tmp_path, "check_pipeline.py")
        if stash.stdout.strip():                           # a stash entry: exit 1 by the STASH line alone
            n = len([l for l in stash.stdout.splitlines() if l.strip()])
            assert code == 1, out
            assert _pick(out, "STASH:").startswith(f"STASH: {n} (first: "), out
        else:
>           assert code == 0, out
E           AssertionError: 001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
E             002: complete (FULL)
E             003: complete (FULL)
E             004: LEGACY (07 is combined in work/003/07-audit-task.md)
E             005: LEGACY (07 is combined in work/003/07-audit-task.md)
E             006: LEGACY (07 is combined in work/003/07-audit-task.md)
E             007: LEGACY (07 is combined in work/003/07-audit-task.md)
E             008: LEGACY (07 is combined in work/003/07-audit-task.md)
E             009: complete (FULL)
E             010: complete (FULL)
E             011: complete (FULL)
E             012: complete (FULL)
E             013: complete (FULL)
E             014: complete (FULL)
E             015: complete (FULL)
E             016: complete (FULL)
E             017: complete (FULL)
E             018: complete (FULL)
E             019: complete (FULL)
E             020: complete (FULL)
E             021: complete (FULL)
E             022: complete (FULL)
E             023: complete (RESEARCH ONLY; Waived: 02 (A1, 2026-10-31, item 026: the screen was already delivered; R3's fact check was run afterwards in 026; the person can ask for the R2 language search))
E             024: complete (FULL; Waived: 01 02 03 04 (person, 2026-10-31: approved by merging PR #6, which asked for this waiver by name. Written by A1 in item 026: built and merged before the step check existed; the rule is the person's own decision in 001; I3 ran afterwards in 026. Who-field updated in item 031.))
E             025: complete (FULL)
E             026: complete (FULL)
E             027: complete (FULL)
E             028: complete (FULL)
E             029: complete (FULL)
E             030: complete (FULL)
E             031: complete (FULL)
E             032: complete (FULL)
E             033: complete (FULL)
E             034: complete (FULL)
E             035: complete (FULL)
E             036: complete (FULL)
E             037: complete (FULL)
E             038: complete (FULL)
E             039: complete (FULL)
E             040: complete (FAST)
E             041: complete (FULL)
E             042: complete (FULL)
E             043: complete (FULL)
E             044: complete (FULL)
E             045: complete (FULL)
E             046: complete (FULL)
E             047: complete (FULL)
E             048: complete (FULL)
E             049: complete (FULL)
E             050: complete (FULL)
E             051: complete (FULL)
E             052: complete (FULL)
E             053: complete (FULL)
E             054: complete (FULL)
E             055: complete (FULL)
E             056: complete (FULL)
E             057: complete (RESEARCH ONLY)
E             058: complete (FULL)
E             059: complete (FULL)
E             060: complete (FULL)
E             061: complete (FULL)
E             062: complete (FULL)
E             063: complete (FULL)
E             064: complete (FULL)
E             065: complete (FULL)
E             066: complete (FULL)
E             067: complete (FULL)
E             068: complete (FULL)
E             069: complete (FULL)
E             070: complete (FULL)
E             071: complete (FULL)
E             072: complete (FULL)
E             073: complete (FULL)
E             074: complete (FULL)
E             075: complete (FULL)
E             076: complete (FULL)
E             077: complete (FULL)
E             078: complete (FULL)
E             079: complete (FULL)
E             080: complete (FULL)
E             081: complete (FULL)
E             082: complete (FULL)
E             083: complete (FULL)
E             084: complete (FULL)
E             085: complete (FULL)
E             086: complete (FULL)
E             087: complete (FULL)
E             088: complete (FULL)
E             089: complete (FULL)
E             090: complete (FULL)
E             091: complete (FULL)
E             092: complete (FULL)
E             093: complete (FULL)
E             094: complete (FULL)
E             095: complete (FULL)
E             096: complete (FULL)
E             097: complete (FULL)
E             098: complete (FULL)
E             099: complete (FULL)
E             100: complete (FULL)
E             101: complete (FULL)
E             102: complete (FULL)
E             103: complete (FULL)
E             104: complete (FULL)
E             105: complete (FULL)
E             106: complete (FULL)
E             107: complete (FULL)
E             108: complete (FULL)
E             109: complete (FULL)
E             110: complete (FULL)
E             111: complete (FULL)
E             112: complete (FULL)
E             113: complete (FULL)
E             114: complete (FULL)
E             115: complete (FULL)
E             116: complete (FULL)
E             117: complete (FULL)
E             118: complete (FULL)
E             119: complete (FULL)
E             120: complete (FULL)
E             121: complete (FULL)
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             123: complete (FULL)
E             124: complete (FULL)
E             125: complete (FULL)
E             126: complete (FULL)
E             127: complete (FULL)
E             128: complete (FULL)
E             129: complete (FULL)
E             130: complete (FULL)
E             131: awaiting A1 (FULL)
E             132: complete (FULL)
E             133: in progress (FULL: next 05)
E             134: in progress (FULL: next 05)
E             135: complete (FULL)
E             136: in progress (FULL: next 05)
E             137: awaiting A1 (FULL)
E             138: in progress (FULL: next 06)
E             139: in progress (FULL: next 05)
E             STUCK: none
E             AWAITING A1: 131, 137
E             IN PR: none
E             OPEN BRANCHES (not merged into HEAD):
E               origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-11-29 (2 days)
E               origin/daily-fixes/2026-11-26: items none; merges cleanly; last commit 2026-11-29 (2 days)
E             RULES BRANCH: none
E             ID CLASH: none
E             I3 FAIL: 122
E             A1 FAIL: none
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: none
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
E             LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
E             RESEARCH CODE: none
E             REAL-DATA FIELD: none
E             UNCOMMITTED STEP: none
E             STASH: none
E             ORPHAN LOG: none
E             UNREADABLE: none
E             INBOX: none
E             SKIPPED: none
E             
E           assert 1 == 0

tests/test_pipeline_check.py:247: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1574 passed, 1 skipped in 299.33s (0:04:59)
exit 1
```
Baseline failing set (the parent's, treated as the baseline): `test_repo_pipeline_has_no_skipped_items` only, on `I3 FAIL: 122`, `LOOP LIMIT: 122`, `RULE NOT SEEN: 083`, `UNTRACKED CHANGE: ab4effa ...` (plus the information line `AWAITING A1: 131, 137`).

Full suite on the build, main checkout, run after this 05 had its mutant table (uncommitted) and before the I2 log line (item 076: `python3 -m pytest -q` from the repo root):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-_z_lvlxi python3 -m pytest -q -p no:cacheprovider   # main checkout, HEAD d4b318ceaf42, start 01:28:37 UTC
...
___________________ test_repo_pipeline_has_no_skipped_items ____________________

tmp_path = PosixPath('/tmp/pytest-of-root/pytest-332/test_repo_pipeline_has_no_skip0')

    @NO_GIT
    def test_repo_pipeline_has_no_skipped_items(tmp_path):
        """The committed work/ folder: no item may skip a step (RI-007). Runs on a detached worktree of
        HEAD, so another item's uncommitted step files in this tree don't fail it (item 066); run
        check_pipeline.py in the tree for uncommitted files (run-item.md)."""
        flag = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=REPO, capture_output=True,
                              text=True, encoding="utf-8")
        if flag.returncode != 0 or flag.stdout.strip() != "false":
            pytest.skip("REPO is a shallow clone: 083 is judged strictly (item 084); run git fetch --unshallow")
        stash = subprocess.run(["git", "stash", "list"], cwd=REPO, capture_output=True, text=True, encoding="utf-8",
                               errors="replace")         # item 097: the HEAD worktree shares refs/stash
        assert stash.returncode == 0, stash.stderr
        code, out = _run_head(REPO, tmp_path, "check_pipeline.py")
        if stash.stdout.strip():                           # a stash entry: exit 1 by the STASH line alone
            n = len([l for l in stash.stdout.splitlines() if l.strip()])
            assert code == 1, out
            assert _pick(out, "STASH:").startswith(f"STASH: {n} (first: "), out
        else:
>           assert code == 0, out
E           AssertionError: 001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
E             002: complete (FULL)
E             003: complete (FULL)
E             004: LEGACY (07 is combined in work/003/07-audit-task.md)
E             005: LEGACY (07 is combined in work/003/07-audit-task.md)
E             006: LEGACY (07 is combined in work/003/07-audit-task.md)
E             007: LEGACY (07 is combined in work/003/07-audit-task.md)
E             008: LEGACY (07 is combined in work/003/07-audit-task.md)
E             009: complete (FULL)
E             010: complete (FULL)
E             011: complete (FULL)
E             012: complete (FULL)
E             013: complete (FULL)
E             014: complete (FULL)
E             015: complete (FULL)
E             016: complete (FULL)
E             017: complete (FULL)
E             018: complete (FULL)
E             019: complete (FULL)
E             020: complete (FULL)
E             021: complete (FULL)
E             022: complete (FULL)
E             023: complete (RESEARCH ONLY; Waived: 02 (A1, 2026-10-31, item 026: the screen was already delivered; R3's fact check was run afterwards in 026; the person can ask for the R2 language search))
E             024: complete (FULL; Waived: 01 02 03 04 (person, 2026-10-31: approved by merging PR #6, which asked for this waiver by name. Written by A1 in item 026: built and merged before the step check existed; the rule is the person's own decision in 001; I3 ran afterwards in 026. Who-field updated in item 031.))
E             025: complete (FULL)
E             026: complete (FULL)
E             027: complete (FULL)
E             028: complete (FULL)
E             029: complete (FULL)
E             030: complete (FULL)
E             031: complete (FULL)
E             032: complete (FULL)
E             033: complete (FULL)
E             034: complete (FULL)
E             035: complete (FULL)
E             036: complete (FULL)
E             037: complete (FULL)
E             038: complete (FULL)
E             039: complete (FULL)
E             040: complete (FAST)
E             041: complete (FULL)
E             042: complete (FULL)
E             043: complete (FULL)
E             044: complete (FULL)
E             045: complete (FULL)
E             046: complete (FULL)
E             047: complete (FULL)
E             048: complete (FULL)
E             049: complete (FULL)
E             050: complete (FULL)
E             051: complete (FULL)
E             052: complete (FULL)
E             053: complete (FULL)
E             054: complete (FULL)
E             055: complete (FULL)
E             056: complete (FULL)
E             057: complete (RESEARCH ONLY)
E             058: complete (FULL)
E             059: complete (FULL)
E             060: complete (FULL)
E             061: complete (FULL)
E             062: complete (FULL)
E             063: complete (FULL)
E             064: complete (FULL)
E             065: complete (FULL)
E             066: complete (FULL)
E             067: complete (FULL)
E             068: complete (FULL)
E             069: complete (FULL)
E             070: complete (FULL)
E             071: complete (FULL)
E             072: complete (FULL)
E             073: complete (FULL)
E             074: complete (FULL)
E             075: complete (FULL)
E             076: complete (FULL)
E             077: complete (FULL)
E             078: complete (FULL)
E             079: complete (FULL)
E             080: complete (FULL)
E             081: complete (FULL)
E             082: complete (FULL)
E             083: complete (FULL)
E             084: complete (FULL)
E             085: complete (FULL)
E             086: complete (FULL)
E             087: complete (FULL)
E             088: complete (FULL)
E             089: complete (FULL)
E             090: complete (FULL)
E             091: complete (FULL)
E             092: complete (FULL)
E             093: complete (FULL)
E             094: complete (FULL)
E             095: complete (FULL)
E             096: complete (FULL)
E             097: complete (FULL)
E             098: complete (FULL)
E             099: complete (FULL)
E             100: complete (FULL)
E             101: complete (FULL)
E             102: complete (FULL)
E             103: complete (FULL)
E             104: complete (FULL)
E             105: complete (FULL)
E             106: complete (FULL)
E             107: complete (FULL)
E             108: complete (FULL)
E             109: complete (FULL)
E             110: complete (FULL)
E             111: complete (FULL)
E             112: complete (FULL)
E             113: complete (FULL)
E             114: complete (FULL)
E             115: complete (FULL)
E             116: complete (FULL)
E             117: complete (FULL)
E             118: complete (FULL)
E             119: complete (FULL)
E             120: complete (FULL)
E             121: complete (FULL)
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             123: complete (FULL)
E             124: complete (FULL)
E             125: complete (FULL)
E             126: complete (FULL)
E             127: complete (FULL)
E             128: complete (FULL)
E             129: complete (FULL)
E             130: complete (FULL)
E             131: complete (FULL)
E             132: complete (FULL)
E             133: in progress (FULL: next 06)
E             134: in progress (FULL: next 05)
E             135: complete (FULL)
E             136: in progress (FULL: next 05)
E             137: complete (FULL)
E             138: complete (FULL)
E             139: in progress (FULL: next 05)
E             STUCK: none
E             AWAITING A1: none
E             IN PR: none
E             OPEN BRANCHES (not merged into HEAD):
E               origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-11-29 (2 days)
E               origin/daily-fixes/2026-11-26: items none; merges cleanly; last commit 2026-11-29 (2 days)
E             RULES BRANCH: none
E             ID CLASH: none
E             I3 FAIL: 122
E             A1 FAIL: none
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: 133 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
E             LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
E             RESEARCH CODE: none
E             REAL-DATA FIELD: none
E             UNCOMMITTED STEP: none
E             STASH: none
E             ORPHAN LOG: none
E             UNREADABLE: none
E             INBOX: none
E             SKIPPED: none
E             
E           assert 1 == 0

tests/test_pipeline_check.py:247: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1591 passed, 1 skipped in 271.50s (0:04:31)
exit 1
```
Suite: 1 failed, 1591 passed, 1 skipped in 271.50s (0:04:31)

The only failing test is `test_repo_pipeline_has_no_skipped_items`. Its non-`none` lines are the baseline set above (`I3 FAIL: 122`, `LOOP LIMIT: 122`, `RULE NOT SEEN: 083`, `UNTRACKED CHANGE: ab4effa`) plus `INCOMPLETE: 133 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))`. That line is this step in progress: the test runs check_pipeline on a detached worktree of HEAD (its docstring, item 066), and HEAD holds the build commit's 05 part only; the uncommitted 05 here has both markers, and `python3 scripts/check_pipeline.py` run in this checkout at 01:28 UTC printed `INCOMPLETE: 133 (no log line for I2)` only. The I2 line is written from this `Suite:` line right after and committed with this 05. Not a defect of this build (item 071 shape). The earlier build run (HEAD d76aaa7, 01:22-01:26 UTC) printed `1 failed, 1591 passed, 1 skipped in 285.38s (0:04:45)` with the same set. 1574 -> 1591 passed is 17 new ids = a1 4 + a2 1 + k24 1 + b1 11.

python3.11 compile check (RI-008; python3.10 is not installed: `which python3.10` printed nothing, so 3.10 not run):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-_z_lvlxi python3.11 -X pycache_prefix=<scratch>/pyc-_z_lvlxi -m py_compile scripts/conjuncts.py tests/test_conjuncts.py; echo "py_compile exit $?"
py_compile exit 0
```

Measurement (b), 03 step 7(b): the BUILT conjuncts.py checks 125's `coverage` (copied from 78ee5ad, 125's round 3 build sha; `git diff --quiet 78ee5ad HEAD -- scripts/conjuncts.py` at 98c1694 exit 0, so it is also the pre-133 file) against 125/05, whole output:
```
$ python3 scripts/conjuncts.py <scratch>/c125.py coverage --check work/125/05-build-report.md   # 01:22:11 UTC, HEAD d76aaa7d556b
coverage/cmp@+5.1:eq state != "out"
coverage/call@+7.1:to-match EQUIV_RE.fullmatch(line)
coverage/call@+7.1:to-search EQUIV_RE.fullmatch(line)
coverage/test@+8.1:negate m
coverage/call@+8.1:drop re.split(r"(?<!\\)\|", line)[1].strip()
coverage/call@+8.2:lstrip line.startswith("|")
coverage/call@+9.1:to-match KEY_RE.fullmatch(key)
coverage/call@+9.1:to-search KEY_RE.fullmatch(key)
coverage/or@+10.1:swap not k or k[1] != func_name
coverage/opnd@+10.1:drop not k
coverage/not@+10.1:drop not k
coverage/opnd@+10.2:drop k[1] != func_name
coverage/cmp@+10.1:eq k[1] != func_name
coverage/cmp@+10.1:lt k[1] != func_name
coverage/cmp@+10.1:gt k[1] != func_name
coverage/cmp@+12.1:not-in key in listed
coverage/cmp@+14.1:in key not in unknown
coverage/cmp@+16.1:in k not in covered
coverage/np@EQUIV_RE.1:hand re.compile argument is not a str literal
coverage/re@+8.1:drop (?<!\\)
coverage/re@+8.2:drop \\
coverage/re@+8.3:drop \|
coverage/re@KEY_RE.1:drop ([A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.2:drop [A-Za-z_]
coverage/re@KEY_RE.2:widen [A-Za-z_]
coverage/re@KEY_RE.3:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.3:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.3:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.3:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.4:drop /
coverage/re@KEY_RE.5:drop (opnd|and|or|not|cmp|call|re|np|test)
coverage/re@KEY_RE.6:drop opnd
coverage/re@KEY_RE.7:drop opnd
coverage/re@KEY_RE.8:drop and
coverage/re@KEY_RE.9:drop and
coverage/re@KEY_RE.10:drop or
coverage/re@KEY_RE.11:drop or
coverage/re@KEY_RE.12:drop not
coverage/re@KEY_RE.13:drop not
coverage/re@KEY_RE.14:drop cmp
coverage/re@KEY_RE.15:drop cmp
coverage/re@KEY_RE.16:drop call
coverage/re@KEY_RE.17:drop call
coverage/re@KEY_RE.18:drop re
coverage/re@KEY_RE.19:drop re
coverage/re@KEY_RE.20:drop np
coverage/re@KEY_RE.21:drop np
coverage/re@KEY_RE.22:drop test
coverage/re@KEY_RE.23:drop test
coverage/re@KEY_RE.24:drop @
coverage/re@KEY_RE.25:drop (\+[0-9]+|[A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.26:drop \+[0-9]+
coverage/re@KEY_RE.27:drop \+
coverage/re@KEY_RE.28:drop [0-9]+
coverage/re@KEY_RE.28:widen [0-9]+
coverage/re@KEY_RE.28:star [0-9]+
coverage/re@KEY_RE.28:opt [0-9]+
coverage/re@KEY_RE.29:drop [A-Za-z_][A-Za-z0-9_]*
coverage/re@KEY_RE.30:drop [A-Za-z_]
coverage/re@KEY_RE.30:widen [A-Za-z_]
coverage/re@KEY_RE.31:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.31:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.31:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.31:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.32:drop \.
coverage/re@KEY_RE.33:drop [1-9]
coverage/re@KEY_RE.33:widen [1-9]
coverage/re@KEY_RE.34:drop [0-9]*
coverage/re@KEY_RE.34:widen [0-9]*
coverage/re@KEY_RE.34:plus [0-9]*
coverage/re@KEY_RE.34:opt [0-9]*
coverage/re@KEY_RE.35:drop :
coverage/re@KEY_RE.36:drop [a-z]
coverage/re@KEY_RE.36:widen [a-z]
coverage/re@KEY_RE.37:drop [a-z-]*
coverage/re@KEY_RE.37:widen [a-z-]*
coverage/re@KEY_RE.37:plus [a-z-]*
coverage/re@KEY_RE.37:opt [a-z-]*
NOT LISTED other-call 7
NOT LISTED subscript 4
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 78
CHECK 78 of 78 listed covered, 0 missing, 0 unknown
exit 0
```
Measurement (c), info, against 125/06:
```
$ python3 scripts/conjuncts.py <scratch>/c125.py coverage --check work/125/06-verification.md   # 01:22:11 UTC, HEAD d76aaa7d556b
coverage/cmp@+5.1:eq state != "out"
coverage/call@+7.1:to-match EQUIV_RE.fullmatch(line)
coverage/call@+7.1:to-search EQUIV_RE.fullmatch(line)
coverage/test@+8.1:negate m
coverage/call@+8.1:drop re.split(r"(?<!\\)\|", line)[1].strip()
coverage/call@+8.2:lstrip line.startswith("|")
coverage/call@+9.1:to-match KEY_RE.fullmatch(key)
coverage/call@+9.1:to-search KEY_RE.fullmatch(key)
coverage/or@+10.1:swap not k or k[1] != func_name
coverage/opnd@+10.1:drop not k
coverage/not@+10.1:drop not k
coverage/opnd@+10.2:drop k[1] != func_name
coverage/cmp@+10.1:eq k[1] != func_name
coverage/cmp@+10.1:lt k[1] != func_name
coverage/cmp@+10.1:gt k[1] != func_name
coverage/cmp@+12.1:not-in key in listed
coverage/cmp@+14.1:in key not in unknown
coverage/cmp@+16.1:in k not in covered
coverage/np@EQUIV_RE.1:hand re.compile argument is not a str literal
coverage/re@+8.1:drop (?<!\\)
coverage/re@+8.2:drop \\
coverage/re@+8.3:drop \|
coverage/re@KEY_RE.1:drop ([A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.2:drop [A-Za-z_]
coverage/re@KEY_RE.2:widen [A-Za-z_]
coverage/re@KEY_RE.3:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.3:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.3:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.3:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.4:drop /
coverage/re@KEY_RE.5:drop (opnd|and|or|not|cmp|call|re|np|test)
coverage/re@KEY_RE.6:drop opnd
coverage/re@KEY_RE.7:drop opnd
coverage/re@KEY_RE.8:drop and
coverage/re@KEY_RE.9:drop and
coverage/re@KEY_RE.10:drop or
coverage/re@KEY_RE.11:drop or
coverage/re@KEY_RE.12:drop not
coverage/re@KEY_RE.13:drop not
coverage/re@KEY_RE.14:drop cmp
coverage/re@KEY_RE.15:drop cmp
coverage/re@KEY_RE.16:drop call
coverage/re@KEY_RE.17:drop call
coverage/re@KEY_RE.18:drop re
coverage/re@KEY_RE.19:drop re
coverage/re@KEY_RE.20:drop np
coverage/re@KEY_RE.21:drop np
coverage/re@KEY_RE.22:drop test
coverage/re@KEY_RE.23:drop test
coverage/re@KEY_RE.24:drop @
coverage/re@KEY_RE.25:drop (\+[0-9]+|[A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.26:drop \+[0-9]+
coverage/re@KEY_RE.27:drop \+
coverage/re@KEY_RE.28:drop [0-9]+
coverage/re@KEY_RE.28:widen [0-9]+
coverage/re@KEY_RE.28:star [0-9]+
coverage/re@KEY_RE.28:opt [0-9]+
coverage/re@KEY_RE.29:drop [A-Za-z_][A-Za-z0-9_]*
coverage/re@KEY_RE.30:drop [A-Za-z_]
coverage/re@KEY_RE.30:widen [A-Za-z_]
coverage/re@KEY_RE.31:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.31:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.31:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.31:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.32:drop \.
coverage/re@KEY_RE.33:drop [1-9]
coverage/re@KEY_RE.33:widen [1-9]
coverage/re@KEY_RE.34:drop [0-9]*
coverage/re@KEY_RE.34:widen [0-9]*
coverage/re@KEY_RE.34:plus [0-9]*
coverage/re@KEY_RE.34:opt [0-9]*
coverage/re@KEY_RE.35:drop :
coverage/re@KEY_RE.36:drop [a-z]
coverage/re@KEY_RE.36:widen [a-z]
coverage/re@KEY_RE.37:drop [a-z-]*
coverage/re@KEY_RE.37:widen [a-z-]*
coverage/re@KEY_RE.37:plus [a-z-]*
coverage/re@KEY_RE.37:opt [a-z-]*
NOT LISTED other-call 7
NOT LISTED subscript 4
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 78
CHECK 78 of 78 listed covered, 0 missing, 0 unknown
exit 0
```
Both are 78 of 78, exit 0, as 03 computed by reading; no contradiction (item 119).

Compound checks (item 125), target 1 `scripts/conjuncts.py::coverage`, lister output whole:
```
$ python3 scripts/conjuncts.py scripts/conjuncts.py coverage   # 01:27:08 UTC, scripts/conjuncts.py as committed in 7d3fdac
coverage/cmp@+5.1:eq state != "out"
coverage/call@+7.1:to-match EQUIV_RE.fullmatch(line)
coverage/call@+7.1:to-search EQUIV_RE.fullmatch(line)
coverage/test@+8.1:negate m
coverage/call@+8.1:drop re.split(r"(?<!\\)\|", line)[1].strip()
coverage/call@+8.2:lstrip line.startswith("|")
coverage/call@+9.1:to-match KEY_RE.fullmatch(key)
coverage/call@+9.1:to-search KEY_RE.fullmatch(key)
coverage/or@+10.1:swap not k or k[1] != func_name
coverage/opnd@+10.1:drop not k
coverage/not@+10.1:drop not k
coverage/opnd@+10.2:drop k[1] != func_name
coverage/cmp@+10.1:eq k[1] != func_name
coverage/cmp@+10.1:lt k[1] != func_name
coverage/cmp@+10.1:gt k[1] != func_name
coverage/cmp@+12.1:not-in key in listed
coverage/cmp@+14.1:in key not in unknown
coverage/cmp@+16.1:in k not in covered
coverage/np@EQUIV_RE.1:hand re.compile argument is not a str literal
coverage/re@+8.1:drop (?<!\\)
coverage/re@+8.2:drop \\
coverage/re@+8.3:drop \|
coverage/re@KEY_RE.1:drop ([A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.2:drop [A-Za-z_]
coverage/re@KEY_RE.2:widen [A-Za-z_]
coverage/re@KEY_RE.3:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.3:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.3:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.3:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.4:drop /
coverage/re@KEY_RE.5:drop (opnd|and|or|not|cmp|call|re|np|test)
coverage/re@KEY_RE.6:drop opnd
coverage/re@KEY_RE.7:drop opnd
coverage/re@KEY_RE.8:drop and
coverage/re@KEY_RE.9:drop and
coverage/re@KEY_RE.10:drop or
coverage/re@KEY_RE.11:drop or
coverage/re@KEY_RE.12:drop not
coverage/re@KEY_RE.13:drop not
coverage/re@KEY_RE.14:drop cmp
coverage/re@KEY_RE.15:drop cmp
coverage/re@KEY_RE.16:drop call
coverage/re@KEY_RE.17:drop call
coverage/re@KEY_RE.18:drop re
coverage/re@KEY_RE.19:drop re
coverage/re@KEY_RE.20:drop np
coverage/re@KEY_RE.21:drop np
coverage/re@KEY_RE.22:drop test
coverage/re@KEY_RE.23:drop test
coverage/re@KEY_RE.24:drop @
coverage/re@KEY_RE.25:drop (\+[0-9]+|[A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.26:drop \+[0-9]+
coverage/re@KEY_RE.27:drop \+
coverage/re@KEY_RE.28:drop [0-9]+
coverage/re@KEY_RE.28:widen [0-9]+
coverage/re@KEY_RE.28:star [0-9]+
coverage/re@KEY_RE.28:opt [0-9]+
coverage/re@KEY_RE.29:drop [A-Za-z_][A-Za-z0-9_]*
coverage/re@KEY_RE.30:drop [A-Za-z_]
coverage/re@KEY_RE.30:widen [A-Za-z_]
coverage/re@KEY_RE.31:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.31:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.31:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.31:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.32:drop \.
coverage/re@KEY_RE.33:drop [1-9]
coverage/re@KEY_RE.33:widen [1-9]
coverage/re@KEY_RE.34:drop [0-9]*
coverage/re@KEY_RE.34:widen [0-9]*
coverage/re@KEY_RE.34:plus [0-9]*
coverage/re@KEY_RE.34:opt [0-9]*
coverage/re@KEY_RE.35:drop :
coverage/re@KEY_RE.36:drop [a-z]
coverage/re@KEY_RE.36:widen [a-z]
coverage/re@KEY_RE.37:drop [a-z-]*
coverage/re@KEY_RE.37:widen [a-z-]*
coverage/re@KEY_RE.37:plus [a-z-]*
coverage/re@KEY_RE.37:opt [a-z-]*
NOT LISTED other-call 8
NOT LISTED subscript 4
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 78
exit 0
```
and with `--check work/133/05-build-report.md` (this file as committed with this section):
```
$ python3 scripts/conjuncts.py scripts/conjuncts.py coverage --check work/133/05-build-report.md
coverage/cmp@+5.1:eq state != "out"
coverage/call@+7.1:to-match EQUIV_RE.fullmatch(line)
coverage/call@+7.1:to-search EQUIV_RE.fullmatch(line)
coverage/test@+8.1:negate m
coverage/call@+8.1:drop re.split(r"(?<!\\)\|", line)[1].strip()
coverage/call@+8.2:lstrip line.startswith("|")
coverage/call@+9.1:to-match KEY_RE.fullmatch(key)
coverage/call@+9.1:to-search KEY_RE.fullmatch(key)
coverage/or@+10.1:swap not k or k[1] != func_name
coverage/opnd@+10.1:drop not k
coverage/not@+10.1:drop not k
coverage/opnd@+10.2:drop k[1] != func_name
coverage/cmp@+10.1:eq k[1] != func_name
coverage/cmp@+10.1:lt k[1] != func_name
coverage/cmp@+10.1:gt k[1] != func_name
coverage/cmp@+12.1:not-in key in listed
coverage/cmp@+14.1:in key not in unknown
coverage/cmp@+16.1:in k not in covered
coverage/np@EQUIV_RE.1:hand re.compile argument is not a str literal
coverage/re@+8.1:drop (?<!\\)
coverage/re@+8.2:drop \\
coverage/re@+8.3:drop \|
coverage/re@KEY_RE.1:drop ([A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.2:drop [A-Za-z_]
coverage/re@KEY_RE.2:widen [A-Za-z_]
coverage/re@KEY_RE.3:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.3:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.3:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.3:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.4:drop /
coverage/re@KEY_RE.5:drop (opnd|and|or|not|cmp|call|re|np|test)
coverage/re@KEY_RE.6:drop opnd
coverage/re@KEY_RE.7:drop opnd
coverage/re@KEY_RE.8:drop and
coverage/re@KEY_RE.9:drop and
coverage/re@KEY_RE.10:drop or
coverage/re@KEY_RE.11:drop or
coverage/re@KEY_RE.12:drop not
coverage/re@KEY_RE.13:drop not
coverage/re@KEY_RE.14:drop cmp
coverage/re@KEY_RE.15:drop cmp
coverage/re@KEY_RE.16:drop call
coverage/re@KEY_RE.17:drop call
coverage/re@KEY_RE.18:drop re
coverage/re@KEY_RE.19:drop re
coverage/re@KEY_RE.20:drop np
coverage/re@KEY_RE.21:drop np
coverage/re@KEY_RE.22:drop test
coverage/re@KEY_RE.23:drop test
coverage/re@KEY_RE.24:drop @
coverage/re@KEY_RE.25:drop (\+[0-9]+|[A-Za-z_][A-Za-z0-9_]*)
coverage/re@KEY_RE.26:drop \+[0-9]+
coverage/re@KEY_RE.27:drop \+
coverage/re@KEY_RE.28:drop [0-9]+
coverage/re@KEY_RE.28:widen [0-9]+
coverage/re@KEY_RE.28:star [0-9]+
coverage/re@KEY_RE.28:opt [0-9]+
coverage/re@KEY_RE.29:drop [A-Za-z_][A-Za-z0-9_]*
coverage/re@KEY_RE.30:drop [A-Za-z_]
coverage/re@KEY_RE.30:widen [A-Za-z_]
coverage/re@KEY_RE.31:drop [A-Za-z0-9_]*
coverage/re@KEY_RE.31:widen [A-Za-z0-9_]*
coverage/re@KEY_RE.31:plus [A-Za-z0-9_]*
coverage/re@KEY_RE.31:opt [A-Za-z0-9_]*
coverage/re@KEY_RE.32:drop \.
coverage/re@KEY_RE.33:drop [1-9]
coverage/re@KEY_RE.33:widen [1-9]
coverage/re@KEY_RE.34:drop [0-9]*
coverage/re@KEY_RE.34:widen [0-9]*
coverage/re@KEY_RE.34:plus [0-9]*
coverage/re@KEY_RE.34:opt [0-9]*
coverage/re@KEY_RE.35:drop :
coverage/re@KEY_RE.36:drop [a-z]
coverage/re@KEY_RE.36:widen [a-z]
coverage/re@KEY_RE.37:drop [a-z-]*
coverage/re@KEY_RE.37:widen [a-z-]*
coverage/re@KEY_RE.37:plus [a-z-]*
coverage/re@KEY_RE.37:opt [a-z-]*
NOT LISTED other-call 8
NOT LISTED subscript 4
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 78
CHECK 78 of 78 listed covered, 0 missing, 0 unknown
exit 0
```
Target 2 `scripts/conjuncts.py::_last_run_rows`, lister output whole:
```
$ python3 scripts/conjuncts.py scripts/conjuncts.py _last_run_rows   # 01:27:08 UTC, scripts/conjuncts.py as committed in 7d3fdac
_last_run_rows/and@+3.1:swap state == "out" and re.match(opener, line)
_last_run_rows/opnd@+3.1:drop state == "out"
_last_run_rows/cmp@+3.1:ne state == "out"
_last_run_rows/opnd@+3.2:drop re.match(opener, line)
_last_run_rows/call@+3.1:to-fullmatch re.match(opener, line)
_last_run_rows/call@+3.1:to-search re.match(opener, line)
_last_run_rows/not@+4.1:drop not starts
_last_run_rows/and@+7.1:swap i > starts[-1] and inside
_last_run_rows/opnd@+7.1:drop i > starts[-1]
_last_run_rows/cmp@+7.1:ge i > starts[-1]
_last_run_rows/cmp@+7.1:le i > starts[-1]
_last_run_rows/opnd@+7.2:drop inside
_last_run_rows/np@+3.1:hand re.match argument is not a str literal
NOT LISTED other-call 6
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 13
exit 0
```
and with `--check work/133/05-build-report.md`:
```
$ python3 scripts/conjuncts.py scripts/conjuncts.py _last_run_rows --check work/133/05-build-report.md
_last_run_rows/and@+3.1:swap state == "out" and re.match(opener, line)
_last_run_rows/opnd@+3.1:drop state == "out"
_last_run_rows/cmp@+3.1:ne state == "out"
_last_run_rows/opnd@+3.2:drop re.match(opener, line)
_last_run_rows/call@+3.1:to-fullmatch re.match(opener, line)
_last_run_rows/call@+3.1:to-search re.match(opener, line)
_last_run_rows/not@+4.1:drop not starts
_last_run_rows/and@+7.1:swap i > starts[-1] and inside
_last_run_rows/opnd@+7.1:drop i > starts[-1]
_last_run_rows/cmp@+7.1:ge i > starts[-1]
_last_run_rows/cmp@+7.1:le i > starts[-1]
_last_run_rows/opnd@+7.2:drop inside
_last_run_rows/np@+3.1:hand re.match argument is not a str literal
NOT LISTED other-call 6
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 13
CHECK 13 of 13 listed covered, 0 missing, 0 unknown
exit 0
```
NOT LISTED kinds with n > 0. `coverage`: other-call 8 -> hand rows ho1 (`covered.add`), mh4 (`unknown.append`), b1-read-all-sections (the new `_last_run_rows(...)` call), b1-equivalent-file-wide and b1-ignore-fence-state (same call's argument); the other calls (`_pipeline()`, `set(keys)`, `cp._md_lines(text)`) are inputs whose replacement crashes every --check test, none: not a decision point. subscript 4 and int-constant 4 -> hs1-hs4 (each subscript's int index). `_last_run_rows`: other-call 6 -> l13 (`"|".join`), b1-only-05-opener and b1-only-06-opener (`cp.RUN_HEADING.values()`), b1-no-close-at-h2 (`cp._section_flags`); `enumerate(rows)`, `enumerate(zip(...))`/`zip(...)` are iteration plumbing, none: not a decision point (their index use is mutated by l09-l12, b1-first-not-last, ls-int). subscript 1 -> b1-first-not-last (`starts[-1]` -> `starts[0]`). int-constant 1 -> ls-int (`-1` -> `-2`). binop 0 and augassign 0 in both: none, n is 0.

Mutants. Run at the build commit 7d3fdac (code + this 05's build part, item 053/124) with `scripts/mutants.py` from that commit (`git diff --stat 7d3fdac -- scripts/mutants.py` printed nothing). Rows file `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/rows.json` and cell file `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/rows_meta.json`, written by `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/gen_rows.py`, which asserts each anchor occurs exactly once in scripts/conjuncts.py and builds each KEY_RE row by editing the pattern at the tokenizer's atom offsets (its key set equals the two listers' 78 + 13 = 91 keys: `set(k)==set(l)` True, no duplicate). Selection: tests/test_conjuncts.py only (`--paths`). The table's Outcome and Failed cells are copied by `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/mktable.py` from the runner lines below (with more than 3 ids: the count and the first two, sorted). Run 01:17:45 to 01:21:38 UTC.
Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/pyc-nhzp1ccs python3 scripts/mutants.py --ref 7d3fdac75853b2ab91be0ac3e13abe0bb19a6e56 --rows /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/rows.json --paths tests/test_conjuncts.py --scratch /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs` (exit 0).

Mutant base: 88 ids at 7d3fdac75853
Mutant rows: 114

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| coverage/cmp@+5.1:eq | c01 | `state != "out"` -> `==` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/call@+7.1:to-match | c02 | EQUIV_RE `.fullmatch` -> `.match` | SURVIVED | none |
| coverage/call@+7.1:to-search | c03 | EQUIV_RE `.fullmatch` -> `.search` | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r] |
| coverage/test@+8.1:negate | c22 | IfExp test `m` -> `not m` | KILLED | 46 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/call@+8.1:drop | c04 | first cell `.strip()` dropped | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/call@+8.2:lstrip | c05 | `line.startswith("\|")` -> `line.lstrip().startswith("\|")` | KILLED | test_k13_indented_row_does_not_cover |
| coverage/call@+9.1:to-match | c06 | KEY_RE `.fullmatch` -> `.match` | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/call@+9.1:to-search | c07 | KEY_RE `.fullmatch` -> `.search` | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x] |
| coverage/or@+10.1:swap | c08 | `or` -> `and` | KILLED | 46 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/opnd@+10.1:drop | c09 | operand `not k` dropped | KILLED | 46 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/not@+10.1:drop | c10 | `not k` -> `k` | KILLED | 46 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/opnd@+10.2:drop | c11 | operand `k[1] != func_name` dropped | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a], test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:eq | c12 | `!=` -> `==` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/cmp@+10.1:lt | c13 | `!=` -> `<` | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[g] |
| coverage/cmp@+10.1:gt | c14 | `!=` -> `>` | KILLED | test_k11_other_function_prefix_neither_covers_nor_is_unknown[a] |
| coverage/cmp@+12.1:not-in | c15 | `in` -> `not in` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/cmp@+14.1:in | c16 | `not in` -> `in` | KILLED | 4 ids, first test_k19_one_letter_op_is_a_key_shape, test_k23_duplicate_unknown_is_reported_once[one-md] |
| coverage/cmp@+16.1:in | c17 | `not in` -> `in` | KILLED | 46 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/np@EQUIV_RE.1:hand | c18 | EQUIV_RE reason `(.*\S.*)` -> `(.*)` | KILLED | test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ] |
| coverage/re@+8.1:drop | c19 | lookbehind `(?<!\\)` dropped | SURVIVED | none |
| coverage/re@+8.2:drop | c20 | lookbehind body `\\` dropped | KILLED | 45 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@+8.3:drop | c21 | `\\\|` dropped | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.1:drop | r01 | KEY_RE `([A-Za-z_][A-Za-z0-9_]*)` drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.2:drop | r02 | KEY_RE `[A-Za-z_]` drop | SURVIVED | none |
| coverage/re@KEY_RE.2:widen | r03 | KEY_RE `[A-Za-z_]` widen | SURVIVED | none |
| coverage/re@KEY_RE.3:drop | r04 | KEY_RE `[A-Za-z0-9_]*` drop | KILLED | 42 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.3:widen | r05 | KEY_RE `[A-Za-z0-9_]*` widen | KILLED | test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.3:plus | r06 | KEY_RE `[A-Za-z0-9_]*` plus | KILLED | test_k15_one_letter_function, test_k18_three_digit_ord |
| coverage/re@KEY_RE.3:opt | r07 | KEY_RE `[A-Za-z0-9_]*` opt | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.4:drop | r08 | KEY_RE `/` drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.5:drop | r09 | KEY_RE `(opnd\|and\|or\|not\|cmp\|call\|re\|np\|test)` drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.6:drop | r10 | KEY_RE `opnd` drop | KILLED | 42 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.7:drop | r11 | KEY_RE `opnd` drop | KILLED | 42 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.8:drop | r12 | KEY_RE `and` drop | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.9:drop | r13 | KEY_RE `and` drop | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.10:drop | r14 | KEY_RE `or` drop | KILLED | 42 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.11:drop | r15 | KEY_RE `or` drop | KILLED | 42 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.12:drop | r16 | KEY_RE `not` drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.13:drop | r17 | KEY_RE `not` drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.14:drop | r18 | KEY_RE `cmp` drop | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.15:drop | r19 | KEY_RE `cmp` drop | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.16:drop | r20 | KEY_RE `call` drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.17:drop | r21 | KEY_RE `call` drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.18:drop | r22 | KEY_RE `re` drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.19:drop | r23 | KEY_RE `re` drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.20:drop | r24 | KEY_RE `np` drop | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.21:drop | r25 | KEY_RE `np` drop | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.22:drop | r26 | KEY_RE `test` drop | KILLED | test_k21_test_keys_are_key_shapes |
| coverage/re@KEY_RE.23:drop | r27 | KEY_RE `test` drop | KILLED | test_k21_test_keys_are_key_shapes |
| coverage/re@KEY_RE.24:drop | r28 | KEY_RE `@` drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.25:drop | r29 | KEY_RE `(\+[0-9]+\|[A-Za-z_][A-Za-z0-9_]*)` drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.26:drop | r30 | KEY_RE `\+[0-9]+` drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.27:drop | r31 | KEY_RE `\+` drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.28:drop | r32 | KEY_RE `[0-9]+` drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.28:widen | r33 | KEY_RE `[0-9]+` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le], test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.28:star | r34 | KEY_RE `[0-9]+` star | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le] |
| coverage/re@KEY_RE.28:opt | r35 | KEY_RE `[0-9]+` opt | KILLED | 6 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.29:drop | r36 | KEY_RE `[A-Za-z_][A-Za-z0-9_]*` drop | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.30:drop | r37 | KEY_RE `[A-Za-z_]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le] |
| coverage/re@KEY_RE.30:widen | r38 | KEY_RE `[A-Za-z_]` widen | KILLED | 4 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le] |
| coverage/re@KEY_RE.31:drop | r39 | KEY_RE `[A-Za-z0-9_]*` drop | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.31:widen | r40 | KEY_RE `[A-Za-z0-9_]*` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop] |
| coverage/re@KEY_RE.31:plus | r41 | KEY_RE `[A-Za-z0-9_]*` plus | KILLED | 40 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.31:opt | r42 | KEY_RE `[A-Za-z0-9_]*` opt | KILLED | test_k16_long_name_two_digit_loc_and_ord |
| coverage/re@KEY_RE.32:drop | r43 | KEY_RE `\.` drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.33:drop | r44 | KEY_RE `[1-9]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le] |
| coverage/re@KEY_RE.33:widen | r45 | KEY_RE `[1-9]` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le] |
| coverage/re@KEY_RE.34:drop | r46 | KEY_RE `[0-9]*` drop | KILLED | test_k16_long_name_two_digit_loc_and_ord, test_k18_three_digit_ord |
| coverage/re@KEY_RE.34:widen | r47 | KEY_RE `[0-9]*` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le], test_k20_equivalent_reason_naming_another_key_covers |
| coverage/re@KEY_RE.34:plus | r48 | KEY_RE `[0-9]*` plus | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.34:opt | r49 | KEY_RE `[0-9]*` opt | KILLED | test_k18_three_digit_ord |
| coverage/re@KEY_RE.35:drop | r50 | KEY_RE `:` drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.36:drop | r51 | KEY_RE `[a-z]` drop | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:] |
| coverage/re@KEY_RE.36:widen | r52 | KEY_RE `[a-z]` widen | KILLED | test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le] |
| coverage/re@KEY_RE.37:drop | r53 | KEY_RE `[a-z-]*` drop | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| coverage/re@KEY_RE.37:widen | r54 | KEY_RE `[a-z-]*` widen | KILLED | 5 ids, first test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE], test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)] |
| coverage/re@KEY_RE.37:plus | r55 | KEY_RE `[a-z-]*` plus | KILLED | test_k19_one_letter_op_is_a_key_shape |
| coverage/re@KEY_RE.37:opt | r56 | KEY_RE `[a-z-]*` opt | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| ho1 | ho1 | other-call `covered.add(key)` -> `pass` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| mh4 | mh4 | other-call `unknown.append(key)` -> `pass` | KILLED | 4 ids, first test_k19_one_letter_op_is_a_key_shape, test_k23_duplicate_unknown_is_reported_once[one-md] |
| hs1 | hs1 | subscript/int `_md_lines(text)[0]` -> `[1]` | KILLED | 46 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| hs2 | hs2 | subscript/int `m[1]` -> `m[0]` | KILLED | test_b1_round_scope[iii-b], test_k20_equivalent_reason_naming_another_key_covers, test_k4_equivalent_line_covers |
| hs3 | hs3 | subscript/int first cell `[1]` -> `[2]` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| hs4 | hs4 | subscript/int `k[1]` -> `k[2]` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/and@+3.1:swap | l01 | `and` -> `or` | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/opnd@+3.1:drop | l02 | operand `state == "out"` dropped | KILLED | test_b1_round_scope[v-fence] |
| _last_run_rows/cmp@+3.1:ne | l03 | `==` -> `!=` | KILLED | 6 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/opnd@+3.2:drop | l04 | operand `re.match(opener, line)` dropped | KILLED | 44 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/call@+3.1:to-fullmatch | l05 | `re.match` -> `re.fullmatch` | KILLED | 5 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/call@+3.1:to-search | l06 | `re.match` -> `re.search` | KILLED | test_b1_round_scope[v-indent] |
| _last_run_rows/not@+4.1:drop | l07 | `not starts` -> `starts` | KILLED | 41 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/and@+7.1:swap | l08 | `and` -> `or` | KILLED | 5 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/opnd@+7.1:drop | l09 | operand `i > starts[-1]` dropped | KILLED | 4 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/cmp@+7.1:ge | l10 | `>` -> `>=` | SURVIVED | none |
| _last_run_rows/cmp@+7.1:le | l11 | `>` -> `<` | KILLED | 10 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| _last_run_rows/opnd@+7.2:drop | l12 | operand `inside` dropped | KILLED | test_b1_round_scope[iv] |
| _last_run_rows/np@+3.1:hand | l13 | opener `"\|".join` -> `"".join` | KILLED | 5 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| ls-int | ls-int | int-constant `starts[-1]` -> `starts[-2]` | KILLED | 8 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| i3x1 | i3x1 | If/While test window on the statement line, not the test node | KILLED | 4 ids, first test_a1_window_on_multiline_test_node[2-2], test_a1_window_on_multiline_test_node[3-3] |
| i3x7 | i3x7 | NamedExpr counted as keyed | KILLED | test_a2_bare_namedexpr_constant_binop_tests |
| i3x8 | i3x8 | Constant counted as keyed | KILLED | test_a2_bare_namedexpr_constant_binop_tests |
| i3x9 | i3x9 | BinOp counted as keyed | KILLED | test_a2_bare_namedexpr_constant_binop_tests |
| a1r3-i3x7-namedexpr | a1r3-i3x7-namedexpr | `isinstance(t, ast.NamedExpr) or` prepended to `_keyed` | KILLED | test_a2_bare_namedexpr_constant_binop_tests |
| a1-pipe-space | a1-pipe-space | `line.startswith("\|")` -> `line.startswith("\| ")` | KILLED | test_k24_no_space_row_covers |
| b1-read-all-sections | b1-read-all-sections | `_last_run_rows(...)` call removed (whole md read, the pre-133 pooling) | KILLED | 5 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| b1-first-not-last | b1-first-not-last | subscript `starts[-1]` -> `starts[0]` | KILLED | 4 ids, first test_b1_round_scope[i-06], test_b1_round_scope[i] |
| b1-only-05-opener | b1-only-05-opener | opener from the 05 heading only | KILLED | test_b1_round_scope[i-06] |
| b1-only-06-opener | b1-only-06-opener | opener from the 06 heading only | KILLED | 4 ids, first test_b1_round_scope[i], test_b1_round_scope[iii] |
| b1-equivalent-file-wide | b1-equivalent-file-wide | `equivalent:` lines read from the whole md, rows from the last section | KILLED | test_b1_round_scope[iii] |
| b1-no-close-at-h2 | b1-no-close-at-h2 | `_section_flags` replaced by all-True (section never closes) | KILLED | test_b1_round_scope[iv] |
| b1-ignore-fence-state | b1-ignore-fence-state | every row given state `out` (fences ignored) | KILLED | test_b1_round_scope[v-fence], test_k3_row_inside_a_fence |
| b1-fallback-whole-when-last-empty | b1-fallback-whole-when-last-empty | last section with no row falls back to the whole md | KILLED | test_b1_round_scope[viii] |
| b1-headless-reads-nothing | b1-headless-reads-nothing | no opener -> no rows read | KILLED | 35 ids, first test_b1_round_scope[vi], test_k10_two_mds_are_pooled |
| b1-close-even-without-opener | b1-close-even-without-opener | no opener -> rows only up to the first `## ` line | KILLED | test_b1_round_scope[vi] |

equivalent: coverage/call@+7.1:to-match EQUIV_RE ends in `(.*\S.*)`, and an md line from splitlines holds no `\n`, so any `.match` of a line extends its last `.*` to the end of the line. `.match` and `.fullmatch` therefore agree on every line, with the same group 1 (125's reason; the line source is unchanged by 133).
equivalent: coverage/re@+8.1:drop without the lookbehind the split also cuts at `\|`. The first piece then ends in `\`, and with the lookbehind the first cell holds `\|`. Neither can fullmatch KEY_RE (it ends in `[a-z-]`, and `|` and `\` are in no part of it), so a row with `\|` in its first cell is ignored either way (125's reason, unchanged).
equivalent: coverage/re@KEY_RE.2:drop only keys whose group 1 equals the function name (an identifier, since find_function found a def with that name) count. A string whose group 1 is an identifier matches the original prefix `[A-Za-z_][A-Za-z0-9_]*` too, and the rest of the pattern is unchanged (125's reason, unchanged).
equivalent: coverage/re@KEY_RE.2:widen same reason as KEY_RE.2:drop. With group 1 equal to an identifier, `.` matches only what `[A-Za-z_]` matches (125's reason, unchanged).
equivalent: _last_run_rows/cmp@+7.1:ge the only extra index `i >= starts[-1]` admits is `starts[-1]` itself, the last opener row; `_section_flags` tests the opener first and appends False for it, so `inside` is False there and the row is dropped either way.

Runner output, whole:
```
REF 7d3fdac75853b2ab91be0ac3e13abe0bb19a6e56 = 7d3fdac75853b2ab91be0ac3e13abe0bb19a6e56
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 7d3fdac75853:pyproject.toml
FILE scripts/conjuncts.py sha256 eb824d58617c73babd712e5f65407db5a3488ecd89456ee1a20339a2ba837a46 == 7d3fdac75853:scripts/conjuncts.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 7d3fdac75853:tests/conftest.py
FILE tests/test_conjuncts.py sha256 7d14a4751e9573288a7e427319723e3b650c64df3cd4ab70858948048a91cfa6 == 7d3fdac75853:tests/test_conjuncts.py
CLEAN 0 lines
SELECT tests/test_conjuncts.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-base-8gwobrx8
BASE exit 0 | 88 ids | 7d3fdac75853 | 88 passed, 0 skipped
c01 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-0-d1w0f58d
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c02 SURVIVED | 0 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-1-7eynea4a
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c03 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-2-e_m1ts8n
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c22 KILLED | 46 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-3-hpl7epgv
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c04 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-4-j9gy1y38
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c05 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-5-3g9_lq6_
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c06 KILLED | 3 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-6-xpc95jxe
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c07 KILLED | 3 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-7-s71a7p77
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c08 KILLED | 46 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-8-yfh3f_lb
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c09 KILLED | 46 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-9-df9z9tze
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c10 KILLED | 46 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-10-0t2l_g5t
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c11 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-11-hhhkb7fb
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c12 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-12-f4315pfv
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c13 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-13-82352kz0
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c14 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-14-753yunrj
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c15 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-15-p7nuevyt
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c16 KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-16-icg1ofnf
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c17 KILLED | 46 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-17-0q1tli4w
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c18 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-18-i5s1r31e
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c19 SURVIVED | 0 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-19-0ibgfepb
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c20 KILLED | 45 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-20-ivszcwf7
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
c21 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-21-i1chcnuz
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r01 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-22-_kt0i7jn
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r02 SURVIVED | 0 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-23-c8gypxzc
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r03 SURVIVED | 0 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-24-oesv4k59
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r04 KILLED | 42 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-25-12sljwo5
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r05 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-26-h9vnqwni
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r06 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-27-3ot4bdcf
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r07 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-28-sd0uve1s
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r08 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-29-9ishmpoe
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r09 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-30-qksgjy9v
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r10 KILLED | 42 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-31-5sa2d179
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r11 KILLED | 42 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-32-bvdo53m8
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r12 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-33-uzq8rcmm
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r13 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-34-cwrrlg18
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r14 KILLED | 42 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-35-9wjqap_v
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r15 KILLED | 42 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-36-fgursni4
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r16 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-37-e5j1gai4
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r17 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-38-k0hqzkal
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r18 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-39-fg0sr3c6
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r19 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-40-wqcql7jb
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r20 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-41-p3_r4o1h
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r21 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-42-_21twvcd
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r22 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-43-1o276aqb
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r23 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-44-mjqhs85g
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r24 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-45-cgkgjh6k
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r25 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-46-ld9c4p34
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r26 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-47-dicud2ra
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r27 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-48-58nnjzjd
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r28 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-49-x5tlkx5e
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r29 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-50-lbvzwzw0
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r30 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-51-_qlml0il
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r31 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-52-um55yz8b
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r32 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-53-tpozor71
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r33 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-54-atuxeyah
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r34 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-55-v7awozpe
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r35 KILLED | 6 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-56-5nxf2hr0
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r36 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-57-fukhr_lc
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r37 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-58-oy088sz5
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r38 KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-59-__dn0ok_
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r39 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-60-tpefz8fi
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r40 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-61-utd072gh
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r41 KILLED | 40 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-62-bzv8aoer
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r42 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-63-e_lg29b3
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r43 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-64-co7myh2o
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r44 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-65-f7gbnmx2
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r45 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-66-n2p8ppem
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r46 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-67-ouy9vk2f
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r47 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-68-1eb67rtk
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r48 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-69-dbqey8gp
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r49 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-70-ksvyuwkr
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r50 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-71-9py2ryyt
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r51 KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-72-_omd568c
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r52 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-73-6h7ccoeh
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r53 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-74-kajd4x9l
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r54 KILLED | 5 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-75-4hxw1112
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r55 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-76-ivho_31j
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
RESTORED scripts/conjuncts.py sha256 eb824d58617c
r56 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-77-zi4g6z01
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
ho1 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-78-of9zup7o
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
mh4 KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-79-_pw668yb
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
hs1 KILLED | 46 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-80-mtl42yku
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
hs2 KILLED | 3 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-81-56m1l39q
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
RESTORED scripts/conjuncts.py sha256 eb824d58617c
hs3 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-82-xz3ak_e_
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
hs4 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-83-ti5878g6
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l01 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-84-8tck1nk8
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l02 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-85-zrkb7zf1
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l03 KILLED | 6 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-86-1fpc02v6
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l04 KILLED | 44 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-87-dqlchzaf
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l05 KILLED | 5 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-88-wc7g1ojo
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l06 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-89-utz16qt0
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l07 KILLED | 41 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-90-jifjnx29
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
    FAILED tests.test_conjuncts::test_replay_rb_122_table_is_flagged
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l08 KILLED | 5 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-91-lrsm3rk8
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l09 KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-92-lkhm2stb
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l10 SURVIVED | 0 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-93-bhccbtmg
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l11 KILLED | 10 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-94-95sajmvn
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[ii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii-b]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l12 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-95-ccqtigfb
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
l13 KILLED | 5 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-96-_xu6zcmy
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
ls-int KILLED | 8 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-97-mpgk9owo
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_b1_round_scope[v-indent]
    FAILED tests.test_conjuncts::test_b1_round_scope[vii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
i3x1 KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-98-9ab0li_f
    FAILED tests.test_conjuncts::test_a1_window_on_multiline_test_node[2-2]
    FAILED tests.test_conjuncts::test_a1_window_on_multiline_test_node[3-3]
    FAILED tests.test_conjuncts::test_a1_window_on_multiline_test_node[6-6]
    FAILED tests.test_conjuncts::test_a1_window_on_multiline_test_node[7-7]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
i3x7 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-99-px_htcaj
    FAILED tests.test_conjuncts::test_a2_bare_namedexpr_constant_binop_tests
RESTORED scripts/conjuncts.py sha256 eb824d58617c
i3x8 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-100-8xwda8yr
    FAILED tests.test_conjuncts::test_a2_bare_namedexpr_constant_binop_tests
RESTORED scripts/conjuncts.py sha256 eb824d58617c
i3x9 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-101-qrqwb766
    FAILED tests.test_conjuncts::test_a2_bare_namedexpr_constant_binop_tests
RESTORED scripts/conjuncts.py sha256 eb824d58617c
a1r3-i3x7-namedexpr KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-102-6ywk3678
    FAILED tests.test_conjuncts::test_a2_bare_namedexpr_constant_binop_tests
RESTORED scripts/conjuncts.py sha256 eb824d58617c
a1-pipe-space KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-103-rrtnm4b5
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-read-all-sections KILLED | 5 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-104-17ftb4yf
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-first-not-last KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-105-mj3gwq8y
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-only-05-opener KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-106-mjs7_4zw
    FAILED tests.test_conjuncts::test_b1_round_scope[i-06]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-only-06-opener KILLED | 4 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-107-8hktcs_l
    FAILED tests.test_conjuncts::test_b1_round_scope[i]
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-equivalent-file-wide KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-108-2ek2b0np
    FAILED tests.test_conjuncts::test_b1_round_scope[iii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-no-close-at-h2 KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-109-ivkkrmvw
    FAILED tests.test_conjuncts::test_b1_round_scope[iv]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-ignore-fence-state KILLED | 2 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-110-fi1fycot
    FAILED tests.test_conjuncts::test_b1_round_scope[v-fence]
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-fallback-whole-when-last-empty KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-111-itr_duwm
    FAILED tests.test_conjuncts::test_b1_round_scope[viii]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-headless-reads-nothing KILLED | 35 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-112-7x0db6_y
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
    FAILED tests.test_conjuncts::test_k10_two_mds_are_pooled
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[a]
    FAILED tests.test_conjuncts::test_k11_other_function_prefix_neither_covers_nor_is_unknown[g]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.0:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:-le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:lE]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le (dup)]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1:le_x]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.1x:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+1.:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@+x.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@-1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/cmp@1.1:le]
    FAILED tests.test_conjuncts::test_k12_k17_not_a_key_shape_is_ignored[fx/re@P-1.1:drop]
    FAILED tests.test_conjuncts::test_k13_indented_row_does_not_cover
    FAILED tests.test_conjuncts::test_k15_one_letter_function
    FAILED tests.test_conjuncts::test_k16_long_name_two_digit_loc_and_ord
    FAILED tests.test_conjuncts::test_k18_three_digit_ord
    FAILED tests.test_conjuncts::test_k19_one_letter_op_is_a_key_shape
    FAILED tests.test_conjuncts::test_k1_every_key_has_a_row
    FAILED tests.test_conjuncts::test_k20_equivalent_reason_naming_another_key_covers
    FAILED tests.test_conjuncts::test_k21_test_keys_are_key_shapes
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[one-md]
    FAILED tests.test_conjuncts::test_k23_duplicate_unknown_is_reported_once[two-mds]
    FAILED tests.test_conjuncts::test_k24_no_space_row_covers
    FAILED tests.test_conjuncts::test_k2_row_removed
    FAILED tests.test_conjuncts::test_k3_row_inside_a_fence
    FAILED tests.test_conjuncts::test_k4_equivalent_line_covers
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[  equivalent: {} r]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[equivalent: {} ]
    FAILED tests.test_conjuncts::test_k5_k6_k8_blank_reason_indent_prose_do_not_cover[see {} here]
    FAILED tests.test_conjuncts::test_k7_unlisted_key_is_unknown
RESTORED scripts/conjuncts.py sha256 eb824d58617c
b1-close-even-without-opener KILLED | 1 failed of 88 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-133-r1-2tmlzq3b/runs/tmp4hjdaf_7/pyc-113-5n078qnz
    FAILED tests.test_conjuncts::test_b1_round_scope[vi]
RESTORED scripts/conjuncts.py sha256 eb824d58617c
ROWS 114
exit 0
```

Results: 109 KILLED, 5 SURVIVED (c02, c19, r02, r03, l10), each with an `equivalent:` line above; 0 ERROR. All 6 request targets are KILLED by a named test: i3x1 by `test_a1_window_on_multiline_test_node` (4 ids), i3x7, i3x8, i3x9 and a1r3-i3x7-namedexpr by `test_a2_bare_namedexpr_constant_binop_tests`, a1-pipe-space by `test_k24_no_space_row_covers`. Every b1 hand mutant is KILLED (table rows b1-*). i3x6 stays open (I3 judged it equivalent, 125/06 L5443); "c7 fully pinned" is not claimed. 3.10 not run. No ccbot/, config/, broker or order change.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 686a1f6 7d3fdac` lists only scripts/conjuncts.py, tests/test_conjuncts.py and work/133/05-build-report.md; no TRIGGER file)

## Deviations from plan
1. (iv) also fails on the parent (exit 0, 45 of 45), besides the (i), (i-06), (iii), (viii) that 04 names. Information only: it is one more pin that binds.
2. 04 names `b1-first-not-last` and a NOT LISTED subscript hand row `starts[-1]` -> `[0]`; these are the same edit, so one row (`b1-first-not-last`) serves both, and the int-constant hand row is `ls-int` (`-1` -> `-2`), as 04 says.
3. Where a b1 hand mutant's natural form equals a lister row, I used a different form with the named behaviour so no two rows are the same edit: b1-no-close-at-h2 replaces `_section_flags` by all-True (l12 drops the `inside` operand); b1-ignore-fence-state gives every row state `out` in `coverage` (l02 drops `state == "out"` in `_last_run_rows`); b1-headless-reads-nothing returns `[]`. All are KILLED.
4. Bytecode slip: my first `python3.11 -m py_compile scripts/conjuncts.py tests/test_conjuncts.py` (01:17:50 UTC, main checkout) ran without the guard and wrote `scripts/__pycache__/conjuncts.cpython-311.pyc` and `tests/__pycache__/test_conjuncts.cpython-311.pyc` (git-ignored by `.gitignore:11:__pycache__/`; python3.13 never reads a cpython-311 file). I deleted those two files (mine, by timestamp), made a new pyc dir `pyc-_z_lvlxi`, and re-ran the compile under it (output above). The mutant runner works in its own worktree with per-run prefixes (its `ENV True` lines) and was not affected.
5. The parent of the build commit is 686a1f6, not 98c1694 (two A1 commits landed; diff listed above). The baseline suite ran at 98c1694; 686a1f6 adds only work/ and logs/audit files.
6. Follow-up for the orchestrator (04 C3): open a request to add to templates/build-report.md and templates/verification.md beside `Mutant rows:` the clause "each round's run section repeats the full mutant table and any `equivalent:` lines; --check reads only the latest run section (item 133)" (RULE_PATHS, needs the person's OK). Until then the docstring rule h states it and a stale placement fails closed (`MISSING`, exit 1).

`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).

Recurring issues checked (logs/recurring-issues.md read first; each open or ESCALATED entry checked against this build):
- RI-001 (ESCALATED): every window/filter count 04 names was computed and printed: a1 1/1/0/0, a2 CONJUNCTS 3, (b)/(c) 78 of 78; the empty last section and empty window give named results (MISSING all, `ERROR empty window`), pinned by (viii) and a1 [2-2]/[6-6]. Held.
- RI-014 (OPEN): no git call added to conjuncts.py; `git show` was used only for measurement (b). Not touched.
- RI-016 (OPEN): mutants only via scripts/mutants.py at the committed build sha; FILE sha256 lines, CLEAN 0 lines, BASE exit 0, same ids per row (no IDS CHANGED). Held.
- RI-017 (OPEN): the change reads md only through `_md_lines`; no comment rule invented (04 Extra research 3). No markdown structure of a shared log edited (this 05 has one HTML comment-free layout). Not touched.
- GUARDED entries touched: RI-002 (no fallback when the last section is empty, killed mutant b1-fallback-whole-when-last-empty); RI-004/RI-005 (expected outputs taken from 04 and confirmed by the parent run); RI-006 (mutant count from the runner's ROWS line, 114, never typed); RI-008 (py_compile on 3.11, 3.10 not run, stated); RI-010 (agent-facing clause sent as follow-up, Deviation 6); RI-012 (opener via `re.match`, pins (v-fence)/(v-indent)); RI-015 (env lines above; one slip, Deviation 4).
- RI-003, RI-007, RI-009, RI-011, RI-013: not touched by this change (RI-009: probes only in scratch worktrees; no git stash).

RI-001: held (counts computed and printed)
RI-002: held (no silent fallback; pinned)
RI-008: held (3.11 compile; 3.10 not run, stated)
RI-015: near miss, not counted (one py_compile without the guard wrote 2 git-ignored cpython-311 files in the main checkout; deleted, new pyc dir; Deviation 4)
RI-016: held
