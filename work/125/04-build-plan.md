# 04 Build plan - 125
Fit verdict: FIT WITH CHANGES

Fit check. This is process tooling only (scripts/, tests/, templates/, .claude/agents/). The ~$3k account, 001's strategy rules and ccbot/ are not touched, and no rule the person follows (001: slack, tolerance, cap) changes. It does not conflict with existing code. scripts/conjuncts.py is new (Glob scripts/*.py: no such file), it reads files only (no git, so RI-014 does not apply), and it imports check_pipeline's `_md_lines` the way check_handoff.py `_pipeline()` does (L57-L64). The one existing test that reads the Compound checks line (tests/test_pipeline_check.py L7407-L7419, `test_added_flag_rule_template_line`) only needs exactly one line that starts with `- Compound checks:` before the T-120 line, and the new text keeps that. No test pins the old text (Grep `Compound checks` over tests/: L7408, L7413 only). The changes below fix gaps that would make 03's own rules unbuildable or the step-2 pin underdetermined. Each one is labelled **C1-C8** and is traced in the Rule trace.

## Extra research (with sources)
1. **Positions of parenthesized operands (supports rule f's sort and rule g's segments).** Since bpo-39474 (fix PR 18477, merged 2020-02-12, backported to 3.8), a parent node's position includes the opening paren of a parenthesized child, while the child's own position excludes it ("Fix AST pos for expressions like (a)(b), (a)[b] and (a).b"). bpo-18374 made the same fix for BinOp. So on 3.10/3.11 the Compare `(n := len(ys)) > 3` starts at `(`, the outer BoolOp of `a and (b or c)` ends after `)`, and the inner `b or c` excludes both parens. The hand-derived outputs below rely on this. Sources: https://bugs.python.org/issue39474, https://mail.python.org/pipermail/python-checkins/2019-July/161639.html
2. **Decorated defs (supports rule b, "not the decorators").** On 3.7 a decorated `FunctionDef.lineno` was the first decorator's line (bpo-33211: "reported to be where the decorator starts"). From 3.8 on, `@hello\ndef f(): pass` gives lineno 2 (python-list, 2021-04, with 3.7 → 1 and 3.8 → 2 printed). So loc `+<node lineno - def lineno>` counts from the `def` line on 3.10/3.11, and the decorated-fixture test (h1 below) expects `+1` for line 3. Sources: https://mail.python.org/pipermail/new-bugs-announce/2018-April/032014.html, https://mail.python.org/pipermail/python-list/2021-April/902113.html
3. **Edge cases R3 missed, found by reading the code against rules a-h** (no outside source; each one is fixed by a C-change):
   - **C1, key namespace.** Rule f's keys carry no function name. Item 122's Compound checks named two targets in one 05 (`mutant_rows_problems` and the `incomplete()` block; audit L128), and 03 step 7 asks for `--check 05` exit 0 over several conjuncts.py functions. With unqualified keys, a row for function B's `opnd@+15.1:drop` silently covers function A's key of the same text (fail open, the RI-002 shape), and every B-only key is `UNKNOWN` for A, so step 7's "`--check 05` that exits 0" cannot hold with two targets. Fix: every key is prefixed `<function>/`, and `--check` ignores keys with another prefix (they neither cover nor count as UNKNOWN). KEY_RE becomes `([A-Za-z_][A-Za-z0-9_]*)/(opnd|and|or|not|cmp|call|re|np)@(\+[0-9]+|[A-Za-z_][A-Za-z0-9_]*)\.[1-9][0-9]*:[a-z][a-z-]*` (fullmatch only). Tests k11 and k12 below. The 20 (kind, loc, segment, op) triples in 03's Self-check are unchanged; only the printed key string gains the prefix.
   - **C2, multi-line segments.** `ast.get_source_segment` returns a multi-line node (x7's BoolOp spans L1063-L1064) with its newlines kept. Rule g says one line per key, so a raw segment would break the output into extra lines. Fix: in each segment, every run `\s*\n\s*` is replaced by one space. Test g1.
   - **C3, ties across kinds.** One node is often two items: `not rows[k][0].strip()` is both an `opnd` and a `not`, and `line.startswith(...)` is both an `opnd` and a `call`. Rule f's sort key (lineno, col, -end_lineno, -end_col) ties for these, so the line order is not defined. Fix: the fifth sort key is the kind rank opnd, and, or, not, cmp, call (KEY_RE order). ords are counted per kind, so no key string changes, only line order.
   - **C4, op order and texts left open in 03.** For the exact pins, c4's regex-method ops are listed in the order fullmatch, match, search, skipping the current one. QC ops are listed in the order star, plus, opt, skipping the current one. Each NOT LISTED line is `NOT LISTED <kind> <n>`. The np reasons are, exactly: d1 `assigned <n> times at module level` (checked first), `re.compile argument is not a str literal`, `re.compile has a flags argument`; d2 `re.<fn> argument is not a str literal`, `re.<fn> has a flags argument`. d2 counts "a flags argument" as a `flags=` keyword or more positionals than the function's non-flag count (compile 1; fullmatch, match, search, findall, finditer 2; split 3; sub, subn 4). For d1, "module-level assignment" means an `ast.Assign`/`ast.AnnAssign` whose target is that Name. An `import` is not an assignment, so `re.split(...)` goes to d2 only. Tokenizer np construct text is the triggering chars: `{`, `^`, `$`, a 2-char escape such as `\b`, a 3-char opener such as `(?P` or `(?i`, or a 2-char lazy/possessive quantifier such as `*?`. Any other malformed pattern (empty branch, nothing to quantify, unclosed group or class) is np with the char at its offset.
   - **C5, window emptiness.** "No listed node" means no key line at all (body plus regex). So a window that holds only NOT LISTED nodes (fixture line 12, `ys = ys[1:]`) is `ERROR empty window`. NOT LISTED counts in a window cover only window nodes. Tests w1 and e5.
   - **C6, error output.** All output is built before anything is printed. Any ERROR prints that one line only, to stdout, and exits 2: no key line, no NOT LISTED line, no CONJUNCTS line. The unreadable detail is `not UTF-8 at byte <UnicodeDecodeError.start>` or the exception class name, the same as check_pipeline `_read` (item 089). It is read with `read_bytes().decode("utf-8")`. `--check` output comes after the CONJUNCTS line: MISSING lines in key order, then UNKNOWN lines in md order (first sight, no repeats), then the CHECK line.
   - **C7, frozen inputs.** 03 step 4 replays "a copy of work/122/05". 122 is still open (I3 FAIL r4), and a round 5 would add lister keys and break a live read. So the replay uses a frozen excerpt (see Files). tests/conjuncts_fixture_122.py must equal 03's quoted text (check_pipeline.py L489-L491 and L1032-L1086 at 03's read). Items 124 and 127-130 build on this branch before 125 and may move or edit those lines (124 adds `mutant_base_problems`), so I2 finds them by text and copies from HEAD only if the text is identical to 03's quote. Otherwise I2 copies from the newest commit where it is identical (`git show <sha>:scripts/check_pipeline.py`) and names the sha in 05.
   - **C8, one-round scope for step 7's self-check.** 03 step 7 asks 05 to paste the lister on conjuncts.py's "main functions" with a `--check 05` that exits 0. Every tokenizer compare would then need its own row, which is unbounded for one round. Narrowed: the lister dogfoods one function, `coverage` (rule h, the code that decides exit 0/1), so that every one of its printed keys gets a row or an `equivalent:` line. The rest of the code is covered by the hand mutant ids under Guardrail tests. This is the one target on this 04's Compound checks line.
4. **Item 124 interface (same branch, built first).** 124's 03 (work/124/03-handoff.md L104, L109, L122) adds scripts/mutants.py, a `Mutant base:` line, and `MUTANT_BASE_FROM = 131`. It also rewrites the mutant sentence in i2-builder.md, i3-verifier.md and a1-auditor.md. So 125's 05 needs `Mutant rows:` (MUTANT_ROWS_FROM 124 ≤ 125), not `Mutant base:` (125 < 131; I2 may still copy the BASE line on). Step 7 runs with `scripts/mutants.py` if it is on HEAD at build time, and otherwise with a scratch runner in 122 format with BASE exit 0. 125's agent sentences go after 124's sentence, found by text (see Files).

## Files to create/change
7 files (I2 counts them with the item-123 git status commands; this list is not a count source).

1. **scripts/conjuncts.py (new).** Usage `python3 scripts/conjuncts.py <file> <function> [--lines A-B] [--check <md> ...]` (argparse, `--check` with `action="append"`). The module docstring opens with "Item 125 (RI-010)" and states rules a-h with C1-C6, the known gaps (a row's outcome is not checked; NOT LISTED kinds are counted, not mapped; with `--lines`, rows for the same function's keys outside the window are UNKNOWN, so name one window per function per 05; two files with one function name share a prefix), and the 3.10 note (written for 3.10+, run here on 3.11 only). Functions:
   - `main(argv=None) -> int`: prints and returns the exit code. `if __name__ == "__main__": sys.exit(main())`.
   - `_read(path) -> (text, detail)`: bytes, then strict UTF-8 decode (C6 detail).
   - `find_function(tree, name)`: top-level `FunctionDef`/`AsyncFunctionDef` in `tree.body` only (rule a).
   - `parse_window(value) -> (A, B)` or a bad-value error: fullmatch `([1-9][0-9]*)-([1-9][0-9]*)` with A ≤ B (rule b).
   - `body_items(func, source, window)`: walks `func.body` (never `decorator_list` or `args`) and yields items per c1-c5 plus the c6 counts (bool Constants excluded: `type(v) in (int, float)`).
   - `regex_sources(module, func, window)`: d1/d2 with C4.
   - `tokenize_pattern(pattern) -> atoms | np`: table T2.
   - `keys(...)`: rule f sort with C3 tie-break, ords, KEY_RE, C1 prefix.
   - `render(...)`: rule g with C2.
   - `coverage(keys, func_name, md_texts) -> (missing, unknown)`: rule h with C1. It uses `_md_lines`, a first cell `re.split(r"(?<!\\)\|", line)[1].strip()` on "out" lines that start with `|`, and column-0 "out" lines that fullmatch `equivalent: (<KEY_RE>) (.*\S.*)`.

   Every read goes through `_read`, and the file has no `read_text`/`write_text` (tests/test_safety.py L51-L64 holds) and no same-quote f-strings (L93-L98). KEY_RE and every pattern are used with `.fullmatch` only (RI-012).
2. **tests/test_conjuncts.py (new).** All tests below. The fixtures are `r'''...'''` strings written to `tmp_path`. `main([...])` runs in-process with `capsys` (needed for the monkeypatch in e6), plus one subprocess smoke test with `sys.executable scripts/conjuncts.py`. Expected outputs are the literal texts in this plan, never lister output pasted back in (03 Notes for I1, item 119).
3. **tests/conjuncts_fixture_122.py (new).** `import re`, then a verbatim copy of check_pipeline.py's MUTANT_ROWS_VALUE, ROWS_LINE and TABLE_DELIM lines (L489-L491 in 03), then `mutant_rows_problems` (L1032-L1086 in 03), per C7. It is parsed only, never imported, and its name does not match pytest's `test_*.py`, so it is not collected (pyproject testpaths/pythonpath only). It is compiled by `test_every_py_compiles_on_oldest_python`.
4. **tests/conjuncts_fixture_122_05.md (new).** A verbatim copy of work/122/05-build-report.md from the line `Mutant rows: 97` (L582 today) through the last row of the table under it (C7). The ids in it are hand ids (`a1`, `x2`, `r8`, ...), and none fullmatches KEY_RE.
5. **templates/build-plan.md.** The line that starts `- Compound checks:` (L14 today, found by text) is replaced by 03 step 6's text, word for word:
   `- Compound checks: <file>::<function> [lines A-B] → I2 pastes, whole and fenced, the output of python3 scripts/conjuncts.py <file> <function> [--lines A-B] and of the same command with --check 05; one mutant row per printed key (first cell = the key), each with the fixture it fails (assert or crash), or a column-0 equivalent: <key> <reason>; each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125)`
6. **.claude/agents/i2-builder.md.** In step 2, find the mutant sentence ending "`Mutant rows: none (<reason>)` when no mutant ran (item 122)." by its text. If 124's sentence (ending "(item 124).") follows it, put this sentence after that one; otherwise put it after the 122 sentence. Item 128 edits step 4; leave step 4 alone. Sentence (S-I2):
   `For each Compound checks target in 04, paste whole and fenced the output of python3 scripts/conjuncts.py <file> <function> [--lines A-B] and of the same command with --check work/<ID>/05-build-report.md, which must exit 0 (item 125).`
7. **.claude/agents/i3-verifier.md.** In step 3, after "another step's `ROWS` line is quoted in prose, never in a fence (item 122)." (and after 124's sentence if it follows that one, found by text). Sentence (S-I3):
   `For each Compound checks target in 04, re-run python3 scripts/conjuncts.py with --check on 05 and with --check on your own 06 and paste both outputs whole; the 05 run must exit 0 (item 125).`

Items 5-7 are RULE_PATHS (check_pipeline.py L562) and need the person's OK in PR review (03 Notes). No other file changes. In particular there is no edit to scripts/check_pipeline.py (a check_pipeline rule is follow-up F-1).

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

All of the following are in tests/test_conjuncts.py. In the expected outputs below, line 1 of each fixture is its first line (no leading blank line), and indentation is 4 spaces.

**P1, step-2 pin (03 step 2).** Fixture FX, function `fx`:
```
import re
P = re.compile(r"a[0-9]+(?: x)?|b\S*")
Q = re.compile(r"x{2}")
R = re.compile(f"{s}")


def fx(a, s, xs):
    if 0 < a <= 9 and (s is None or "k" in s):
        return not a
    ys = [int(x) for x in xs if x.strip()]
    while (n := len(ys)) > 3:
        ys = ys[1:]
    assert s.startswith("a"), "s"
    b = P.fullmatch(s) if Q.search(s) else R.match(s)
    return re.split(r"(?<!\\)\|", s), b
```
Expected stdout, exact (exit 0). `fx/re@P.5:drop` is followed by two spaces, because the segment ` x` starts with a space:
```
fx/and@+1.1:swap 0 < a <= 9 and (s is None or "k" in s)
fx/opnd@+1.1:drop 0 < a <= 9
fx/cmp@+1.1:le 0 < a <= 9
fx/cmp@+1.1:ge 0 < a <= 9
fx/cmp@+1.2:lt 0 < a <= 9
fx/cmp@+1.2:gt 0 < a <= 9
fx/opnd@+1.2:drop s is None or "k" in s
fx/or@+1.1:swap s is None or "k" in s
fx/opnd@+1.3:drop s is None
fx/cmp@+1.3:is-not s is None
fx/opnd@+1.4:drop "k" in s
fx/cmp@+1.4:not-in "k" in s
fx/not@+2.1:drop not a
fx/call@+3.1:drop int(x)
fx/call@+3.2:drop x.strip()
fx/cmp@+4.1:ge (n := len(ys)) > 3
fx/cmp@+4.1:le (n := len(ys)) > 3
fx/call@+6.1:lstrip s.startswith("a")
fx/call@+7.1:to-match P.fullmatch(s)
fx/call@+7.1:to-search P.fullmatch(s)
fx/call@+7.2:to-fullmatch Q.search(s)
fx/call@+7.2:to-match Q.search(s)
fx/call@+7.3:to-fullmatch R.match(s)
fx/call@+7.3:to-search R.match(s)
fx/re@P.1:drop a[0-9]+(?: x)?
fx/re@P.2:drop a
fx/re@P.3:drop [0-9]+
fx/re@P.3:widen [0-9]+
fx/re@P.3:star [0-9]+
fx/re@P.3:opt [0-9]+
fx/re@P.4:drop (?: x)?
fx/re@P.4:star (?: x)?
fx/re@P.4:plus (?: x)?
fx/re@P.5:drop  x
fx/re@P.6:drop b\S*
fx/re@P.7:drop b
fx/re@P.8:drop \S*
fx/re@P.8:widen \S*
fx/re@P.8:plus \S*
fx/re@P.8:opt \S*
fx/np@Q.1:hand x{2} ({ at 1)
fx/np@R.1:hand re.compile argument is not a str literal
fx/re@+8.1:drop (?<!\\)
fx/re@+8.2:drop \\
fx/re@+8.3:drop \|
NOT LISTED other-call 2
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 4
CONJUNCTS 45
```
How these were derived (rules c-g with C1-C4). Line 8 is +1 (def at line 7). The outer `and` (col 7, ending after `)`) sorts before the Compare at col 7. The opnd item comes before the cmp/or item of the same node (C3). The `<` ops are le, ge and the `<=` ops are lt, gt (T1). `is` → is-not and `in` → not-in. other-call = `len(ys)`, `re.split(...)`. subscript = `ys[1:]`. int-constant = 0, 9, 3, 1. P's atoms are sorted by (offset, −length): branch 1 @0, `a` @0, `[0-9]+` @1, group @7, ` x` @10, branch 2 @15, `b` @15, `\S*` @16. The inline source is at +8 (line 15). `re` comes from `import re`, so d1 skips it (C4).

**P2, the other kinds (c4, c5 T1 rows, c6).** Fixture T, function `t`:
```
def t(x, y):
    y += x - 1
    return (x == y, x != "a", x >= y, x is not y, x not in y, x.lstrip(), x.rstrip(), str(x), float(x), x.endswith("z"), int(x, 2), x.strip("a"), True)
```
Expected (exit 0):
```
t/cmp@+2.1:ne x == y
t/cmp@+2.1:le x == y
t/cmp@+2.1:ge x == y
t/cmp@+2.2:eq x != "a"
t/cmp@+2.3:gt x >= y
t/cmp@+2.3:lt x >= y
t/cmp@+2.4:is x is not y
t/cmp@+2.5:in x not in y
t/call@+2.1:drop x.lstrip()
t/call@+2.2:drop x.rstrip()
t/call@+2.3:drop str(x)
t/call@+2.4:drop float(x)
t/call@+2.5:rstrip x.endswith("z")
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 1
NOT LISTED augassign 1
NOT LISTED int-constant 2
CONJUNCTS 13
```
How these were derived. `int(x, 2)` and `x.strip("a")` are other-call (not zero-argument, not one positional). `True` is not an int-constant. The int-constants are `1` and `2`. `!=` next to a str Constant gets eq only.

**P3, np cases (d1, d2, T2 fallback; C4 reasons).** Fixture M, function `m`:
```
import re
A = re.compile(r"a", re.I)
B = re.compile(r"b")
B = re.compile(r"c")
C = "x"
def m(s, p):
    A.match(s)
    B.search(s)
    C.split(s)
    re.fullmatch(p, s)
    re.search(r"d", s, re.M)
    re.match(r"^e", s)
    re.findall(r"f*?", s)
    re.sub(r"g", "h", s)
```
Expected (exit 0):
```
m/call@+1.1:to-fullmatch A.match(s)
m/call@+1.1:to-search A.match(s)
m/call@+2.1:to-fullmatch B.search(s)
m/call@+2.1:to-match B.search(s)
m/call@+4.1:to-match re.fullmatch(p, s)
m/call@+4.1:to-search re.fullmatch(p, s)
m/call@+5.1:to-fullmatch re.search(r"d", s, re.M)
m/call@+5.1:to-match re.search(r"d", s, re.M)
m/call@+6.1:to-fullmatch re.match(r"^e", s)
m/call@+6.1:to-search re.match(r"^e", s)
m/np@A.1:hand re.compile has a flags argument
m/np@B.1:hand assigned 2 times at module level
m/np@+4.1:hand re.fullmatch argument is not a str literal
m/np@+5.1:hand re.search has a flags argument
m/np@+6.1:hand ^e (^ at 0)
m/np@+7.1:hand f*? (*? at 1)
m/re@+8.1:drop g
NOT LISTED other-call 3
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 17
```
How these were derived. `C` is a str, so it is skipped. `re.sub` with 3 positionals is under its 4, so it is parsed. A np pattern gets no atom keys.

**g1, multi-line segment (C2).** Fixture `def g(a, b):\n    return (a and\n            b)\n`. Expected: `g/and@+1.1:swap a and b`, `g/opnd@+1.1:drop a`, `g/opnd@+2.1:drop b`, the five NOT LISTED lines at 0, `CONJUNCTS 3`.

**h1, decorators and defaults are not body (rule b).** Fixture `@d(a or b)\ndef h(x=a and b):\n    return not x\n`. Expected: `h/not@+1.1:drop not x`, the five NOT LISTED lines at 0, `CONJUNCTS 1` (research 2: def lineno is line 2).

**w1, window (rule b, C5).** FX with `--lines 13-14`. Expected: the P1 lines whose key loc is +6 or +7 (7 lines, same text and order), then the P1 lines for P, Q and R (18 lines), then the five NOT LISTED lines all at 0, then `CONJUNCTS 25`. Line 13 (A) is in and line 15 (B+1, the inline `re.split`) is out, which pins both bounds. A second assertion checks that every w1 key line is also a P1 line: keys do not move under a window.

**Error cases (03 step 3; each is exactly one stdout line, exit 2, no key/NOT LISTED/CONJUNCTS line; C6):**
- e1: missing file → `ERROR unreadable: <path> (FileNotFoundError)`. e1b: the bytes `def f():\n    return 1\xff\n` → `ERROR unreadable: <path> (not UTF-8 at byte 21)`.
- e2: `def f(:\n` → `ERROR syntax: <path> line 1`.
- e3: FX asking for `g` → `ERROR not found: g`. e3b: `def outer():\n    def inner():\n        return a or b\n` asking for `inner` → `ERROR not found: inner` (top level only).
- e4: two top-level `def f():\n    return a or b\n` → `ERROR ambiguous: f (2 defs)`.
- e5: FX `--lines 12-12` → `ERROR empty window: lines 12-12 in fx` (only NOT LISTED nodes, C5). e5b: FX `--lines 1-6` → `ERROR empty window: lines 1-6 in fx`.
- e6: FX with `conjuncts.ast.get_source_segment` monkeypatched to return None → `ERROR no source segment: line 8`.
- e7: FX with `--lines` values `5`, `9-3`, `0-3`, `a-b` → `ERROR bad --lines: <v>` for each.
- e8: FX with `--check <missing.md>` → `ERROR unreadable: <md> (FileNotFoundError)`; k9 is the non-UTF-8 case.

**Replay (03 step 4).**
- r-a: `conjuncts.py tests/conjuncts_fixture_122.py mutant_rows_problems` exits 0, its output has no `np@` key (03 Self-check: 0 np keys), and it contains each of these 22 key/segment pairs, which are the 20 parts of 01 F2 (r3 is two keys). Each key is prefixed `mutant_rows_problems/`. Body: `opnd@+24.4:drop found` (x6), `opnd@+31.3:drop rows[k][0].startswith("|")` (x7), `opnd@+15.1:drop state == "out"` (A-mkstate), `opnd@+39.3:drop k == len(rows)` (A-eof: at L1071 the opnds are `not table`, `not (...)`, `k == len(rows)`, ...), `cmp@+48.1:gt len(counts) != len(found)` (q18), `call@+22.3:drop line.strip()` (A-strip: `int(m[1])` and `ROWS_LINE.fullmatch(...)` come first on L1054), `call@+29.1:drop rows[k][0].strip()` (q1), `call@+39.1:drop rows[k][0].strip()` (q2), `call@+15.1:lstrip line.startswith("Mutant rows:")` (r9), `call@+22.1:drop int(m[1])` (r8). Regex: `re@ROWS_LINE.5:drop  ` (r1, the segment is one space), `re@TABLE_DELIM.4:drop :?` and `re@TABLE_DELIM.6:drop :?` (r3), `re@TABLE_DELIM.9:drop \s*` (r4), `re@TABLE_DELIM.5:star -+` (r5), `re@MUTANT_ROWS_VALUE.7:widen \S` (q3), `re@MUTANT_ROWS_VALUE.6:opt .*` and `re@MUTANT_ROWS_VALUE.8:opt .*` (q4, q5), `re@TABLE_DELIM.3:opt \s*` and `re@TABLE_DELIM.7:opt \s*` (q6, q7), `re@TABLE_DELIM.9:opt \s*` (q8). The TABLE_DELIM atom order is `\|`@0, group@2, `\s*`@5, `:?`@8, `-+`@10, `:?`@12, `\s*`@14, `\|`@17, `\s*`@21. The MUTANT_ROWS_VALUE atom order is branch 1@0, `[1-9]`@0, `[0-9]*`@5, branch 2@12, `none \(`@12, `.*`@19, `\S`@21, `.*`@23, `\)`@25.
- r-b: the same command with `--check tests/conjuncts_fixture_122_05.md` exits 1. Its MISSING line count equals the n on its `CONJUNCTS <n>` line, and there is no UNKNOWN line. Both numbers are read from the output, never typed.

**--check (03 step 5, keys from P1).** The md fixtures are built in the test from P1's 45 expected keys:
- k1: a table whose first cells hold every key → no MISSING, `CHECK 45 of 45 listed covered, 0 missing, 0 unknown`, exit 0.
- k2: one row removed → `MISSING <that key>`, exit 1.
- k3: that row moved inside a ``` fence → MISSING, exit 1.
- k4: that row replaced by `equivalent: <key> because x` at column 0 → exit 0.
- k5: `equivalent: <key> ` with a blank reason → MISSING.
- k6: `  equivalent: <key> r` (indented) → MISSING.
- k7: all rows plus a row `fx/cmp@+99.1:gt` → `UNKNOWN fx/cmp@+99.1:gt`, exit 1.
- k8: one row removed and the key written in prose (`see <key> here`) → still MISSING (RI-012).
- k9: md with byte `\xff` → `ERROR unreadable: <md> (not UTF-8 at byte <n>)`, exit 2.
- k10: two md files with half the keys each → exit 0 (pooled).
- k11 (C1): all rows except `fx/cmp@+1.1:le`, plus a row `g/cmp@+1.1:le` → `MISSING fx/cmp@+1.1:le`, no UNKNOWN line, exit 1 (the other prefix neither covers nor is unknown).
- k12 (KEY_RE shape): all rows plus a row `fx/cmp@+1.0:le` (ord 0) → exit 0 and no UNKNOWN (not a key shape, so ignored).

**Rule text pins (03 step 6, item 082 pattern):** `templates/build-plan.md` holds the step-5 line exactly once (`splitlines().count(...) == 1`) and still has exactly one line starting with `- Compound checks:`. `i2-builder.md` holds S-I2 exactly once, and `i3-verifier.md` holds S-I3 exactly once. The existing `test_added_flag_rule_template_line` stays green.

**CLI smoke:** `subprocess.run([sys.executable, "scripts/conjuncts.py", <FX path>, "fx"], cwd=REPO)` → exit 0, stdout equal to P1.

**Checks I2 runs (03 steps 7-9):** the full suite. Then `python3.11 -m py_compile scripts/conjuncts.py tests/test_conjuncts.py tests/conjuncts_fixture_122.py`, and 05 says python3.10 was not run (RI-008). Then the step-8 real runs, pasted whole: `python3 scripts/conjuncts.py scripts/check_pipeline.py mutant_rows_problems`, and `python3 scripts/conjuncts.py scripts/check_pipeline.py incomplete --lines A-B`, where A-B is the item-122 block in `incomplete()` found by text at build HEAD (from `if int(item_dir.name) >= MUTANT_ROWS_FROM:` through that block's `missing += problems + ...` line). Then the step-7 mutants (Guardrail tests).

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Fact check: 10 fixed rows (F24 PIT ROR, Numbers classes 9/10/20, match_case guard, MutRex classes, 2.3% reading, Japanese attribution, R2 lines) | Used as fixed: T1 includes ROR rows (P2 `x == y` → ne, le, ge); r8 is a conversion call (c4, r-a `call@+22.1:drop`); the guard is reached by walking every body node; regex ops are T2's own `drop` plus QC. The rest are not load-bearing for code |
| Decision Q1 (op sets per class, no truth tables) | T1/T2 as written; C4 fixes their order |
| Decision Q2 (own tokenizer, fails closed) | `tokenize_pattern`; P3 np cases; mutants me4, me7 |
| Decision Q3 (key, fullmatch KEY_RE, rows or column-0 equivalent; check in the lister) | Changed by C1 (function prefix). k1-k12. No check_pipeline edit (F-1) |
| Decision Q4 (`--lines A-B`, empty window is an error) | `parse_window`; w1, e5, e5b, e7; C5 |
| Decision Q5 (124 owns runner and `Mutant base:`; 125 owns lister, template line, mapping) | Files 5-7 only; build-report.md/verification.md untouched; step 7 uses scripts/mutants.py if on HEAD (research 4) |
| Decision Q6 (equivalent line with a non-blank reason, no pin per key) | k4, k5, k6 |
| Decision on hole 12 (E-1 out of scope) | DROPPED: out of scope by 03; follow-up F-4 |
| Map step 1 (scripts/conjuncts.py, usage, docstring, UTF-8, no same-quote f-strings) | File 1; test_safety L51-L64 and L93-L98 stay green |
| Map step 1 Feasibility: function lookup 1 of 1 | r-a runs on the frozen copy; step-8 real run on HEAD (Grep `^def mutant_rows_problems` today: L1032 only) |
| Map step 1 Feasibility: 122 block window = 9 keys (information) | Step-8 `--lines` real run, printed `CONJUNCTS <n>` pasted (Info rows) |
| Map step 1 Feasibility: empty window is a named error | e5, e5b |
| Map step 1 Feasibility: key collisions with existing text 0 | r-b (no UNKNOWN in the 122 excerpt) |
| Map step 2 (pin fixture with each kind; exact output derived by hand in 04) | P1 (text above), plus P2, P3, g1, h1 for kinds P1 lacks (`.endswith`, `str`/`float`, ROR, bool, binop/augassign, d1/d2 np reasons) |
| Map step 3 (c-err1 to c-err7) | e1/e1b, e2, e3/e3b, e4, e5/e5b, e6, e7; e8 added for a missing md |
| Map step 4 (frozen 122 fixture, 20 triples, `--check` on 122/05 → exit 1) | Files 3 and 4 (C7); r-a (22 keys = 20 parts), r-b |
| Map step 5 (k1-k10) | k1-k10, plus k11 and k12 (C1, KEY_RE shape) |
| Map step 6 (template L14 text; i2/i3 sentences; 124 owns `Mutant base:`) | Files 5-7, rule text pins |
| Map step 7 (mutants; ids only; rows for a, b, c1-c6, d, e, f, h; 05 pastes lister on its main functions with `--check 05` exit 0) | Mutant ids below; narrowed by C8 to `coverage` for the dogfood `--check` |
| Map step 8 (real runs, information) | Checks I2 runs; Info rows |
| Map step 9 (suite, py_compile 3.11, 3.10 note) | Checks I2 runs |
| Rule a (target, 4 errors) | `find_function`, `_read`; e1-e4 |
| Rule b (body only, window, 2 errors) | `body_items`, `parse_window`; h1, w1, e5, e7; C5 |
| Rule c1-c5 | P1, P2, P3 |
| Rule c6 (NOT LISTED, 0 included) | P1/P2 NOT LISTED lines incl. `binop 0`; mutant mc12 |
| Rule d1, d2 (regex sources, np) | `regex_sources`; P1 (P, Q, R, inline), P3; C4 |
| Rule e and table T2 | `tokenize_pattern`; P1 atoms, r-a atom keys, P3 `^`, `*?` |
| Rule f (keys, order, KEY_RE) | `keys`; P1 order; C1 prefix, C3 tie-break; k12 |
| Rule g (output, None segment) | `render`; P1-P3; e6; C2 (g1); C6 |
| Rule h (`--check`, pooled, known gaps) | `coverage`; k1-k12; e8; docstring gaps |
| Table T1 | P1 (`<`, `<=`, `>`, `is`, `in`), P2 (`==`, `!=` with str, `>=`, `is not`, `not in`); `<`/`>` paired rows `>`/`<=` checked by mutant mc9 |
| Missing inputs table (11 rows) | Guardrail tests, Missing inputs |
| Self-check rows (x6, x7, r1, q18 worked examples; window 9; k1/k2 exits) | r-a keys; Info rows; k1, k2 |
| Recurring issues checked (03) | Re-checked below |
| Follow-ups F-1 to F-4 | DROPPED: out of scope by 03, not opened here |
| Notes for I1 (find by text; RULE_PATHS needs the person's OK; pin differences are a Deviation to R3) | Files 6-7 by text; Files note; Tests (expected outputs never copied from lister output) |

## Guardrail tests
- Feasibility: `--lines` window rule → w1 pins 25 keys for lines 13-14 of FX (A included, B+1 excluded); e5/e5b pin the empty-window error. Function lookup (1 of 1 top-level def) → e3b and e4 pin the not-found and ambiguous counts; r-a runs on the real function's frozen copy.
- Missing inputs: `<file>` unreadable → e1, e1b; does not parse → e2; function absent/ambiguous → e3, e3b, e4; empty window → e5, e5b; bad `--lines` → e7; no end position → e6; regex Name not a literal/flags/assigned twice → P1 (R), P3 (A, B); construct outside the subset → P1 (Q), P3 (`^`, `*?`); md unreadable → k9, e8; no row/equivalent for a key → k2, k3; blank reason → k5; python3.10 → 05 RI-008 note.
- Compound checks: `scripts/conjuncts.py::coverage` → I2 pastes, whole and fenced, the output of `python3 scripts/conjuncts.py scripts/conjuncts.py coverage` and of the same command with `--check work/125/05-build-report.md` (must exit 0); one mutant row per printed key (first cell = the key), each with the fixture it fails (assert or crash), or a column-0 `equivalent: <key> <reason>`; each NOT LISTED kind with n > 0 gets hand rows or `none: <reason>` (items 114, 125; C8). A hand id below that is the same mutation as a printed key uses the key as its row id instead (one row).
- Info rows: step-8 `CONJUNCTS <n>` for `mutant_rows_problems` on HEAD, and for the 122 block of `incomplete()` → 03 Self-check "Window feasibility" (9, R3's Read). If the block's text at HEAD equals 03's L1287-L1304 and the printed n is not 9, that is a Deviation back to R3 (item 119), not a number to copy. If the block text changed (124's edits), 05 says so and the printed n is information only.
- Guard flags: none (this item adds no flag tuple).
- Mutant ids (ids only; I2/I3 copy the count from the runner's ROWS line, item 122). Rule a: ma1 (lookup walks nested defs), ma2 (ambiguous `> 1` → `> 2`), ma3 (SyntaxError not caught), ma4 (decode detail → class name). Rule b: mb1 (window `<= B` → `< B`), mb2 (`>= A` → `> A`), mb3 (empty-window check removed), mb4 (A ≤ B check removed), mb5 (walk the whole FunctionDef, decorators and defaults included). Rule c: mc1 (no opnd keys), mc2 (no and/or swap keys), mc3 (no not keys), mc4 (strip zero-argument check removed), mc5 (conversion one-positional check removed), mc6 (regex-method ops include the current method), mc7 (startswith/endswith ops swapped), mc8 (T1 str-Constant guard removed), mc9 (T1 `<` and `>` op pairs swapped), mc10 (one cmp item per Compare instead of per operator), mc11 (bool counted as int-constant), mc12 (NOT LISTED printed only when n > 0). Rule d: md1 (multiple-assignment check removed), md2 (d1 flags check removed), md3 (`split` missing from the d2 set), md4 (d2 positional limit off by one), md5 (d2 non-literal arg parsed). Rule e: me1 (literal runs split per char), me2 (QC includes the current quantifier), me3 (widen removed), me4 (np pattern still emits atoms), me5 (lookbehind contents not listed), me6 (branch drop removed), me7 (lazy quantifier accepted). Rule f: mf1 (KEY_RE ord `[1-9][0-9]*` → `[0-9]+`), mf2 (C3 kind tie-break removed), mf3 (`-end` tie-breaks removed), mf4 (ord counted per kind over the whole function, not per loc), mf5 (atom sort `-length` → `length`), mf6 (C1 prefix dropped from keys). Rule g: mg1 (C2 collapse removed), mg2 (None-segment check removed), mg3 (keys printed before an ERROR). Rule h: mh1 (fence state ignored), mh2 (equivalent column 0 not required), mh3 (blank reason accepted), mh4 (UNKNOWN not reported), mh5 (first cell `.fullmatch` → `.search`), mh6 (other-prefix keys reported UNKNOWN), mh7 (other-prefix key covers by suffix), mh8 (only the first `--check` md read), mh9 (exit 1 on `m > 0` only), mh10 (unreadable md read as empty). Each row runs with the RI-015 env line pasted. A survivor gets `equivalent:` with a measured reason or a new test.

## Expected result
- `python3 scripts/conjuncts.py <file> <function>` prints one `<function>/<kind>@<loc>.<ord>:<op> <segment>` line per key, the five NOT LISTED lines and `CONJUNCTS <n>`. P1, P2, P3, g1, h1 and w1 equal this plan's texts exactly. Every missing input is a single named ERROR line with exit 2 (or an `np` key that must be covered like any key). Nothing becomes "0 conjuncts" or a pass.
- On the frozen 122 function, the output holds a key for each of the 20 parts 122's reviewers found over 4 rounds (22 keys), which is 125's "Done looks like". `--check` on the frozen 122/05 table exits 1 with one MISSING line per listed key, so a hand-written table is flagged.
- `--check` exits 0 only when every listed key of the named function has a column-0, out-of-fence table row (first cell = the key) or a column-0 `equivalent: <key> <reason>` line, and no row names an unlisted key of that function.
- templates/build-plan.md's Compound checks line and the i2/i3 sentences name the lister and `--check`. Running it is still a text duty, not enforced by check_pipeline (RI-010 limit; F-1).
- The full suite passes, with test_safety and `test_added_flag_rule_template_line` green. 05 has a `Mutant rows:` table matching the runner's ROWS line, and the dogfood `--check 05` on `coverage` exits 0.

Recurring issues checked (each open or ESCALATED entry, plus the GUARDED ones this item touches):
- RI-001 (ESCALATED): the window rule has a computed, re-runnable count pinned by a test (w1: 25 on FX lines 13-14; e5/e5b for empty), and the function lookup is pinned by e3b/e4. The real-repo 9 is labelled information, with a stated Deviation rule. No "always" without a count.
- RI-014 (OPEN): no git path in the lister. It reads files only. C7's `git show` is I2's build step, not code.
- RI-016 (OPEN): step 7 uses 124's scripts/mutants.py if it is on HEAD (BASE exit 0, sha256 file check). Otherwise it uses a scratch runner with a BASE row that exits 0 and kills counted only by ids passing in BASE (122 format).
- RI-002 (GUARDED): C1 closes a fail-open (cross-function coverage by key text, k11). Every absent input is a named error or MISSING.
- RI-006 (GUARDED): no typed totals. The 25/45/13/17/3/1 counts in fixtures are hand-derived expectations for tests, not counts reported as measured. `CONJUNCTS`, `CHECK` and ROWS are printed by the code.
- RI-010 (GUARDED, near miss source): the list comes from a script and a missing row exits 1. The duty to run it is still text only (F-1).
- RI-012 (GUARDED): KEY_RE, the equivalent line and the window value use fullmatch only. k8 (key in prose) and k12 are the negative tests.
- RI-015 (GUARDED): the env line is pasted per mutant run.
- RI-008 (GUARDED): py_compile on 3.11, 3.10 not available and stated. Only 3.8+ ast APIs are used (positions, `get_source_segment`).
- RI-004/RI-005 (GUARDED): each worked expectation above was derived from the rules (T1/T2, C3/C4), and the 22 replay keys were re-derived from check_pipeline.py L1046-L1080 and the three patterns, not copied from 03.
- RI-007 (GUARDED): Scope FULL; I2 and I3 follow.

Sources: https://bugs.python.org/issue39474, https://mail.python.org/pipermail/python-checkins/2019-July/161639.html, https://mail.python.org/pipermail/new-bugs-announce/2018-April/032014.html, https://mail.python.org/pipermail/python-list/2021-April/902113.html

Log fields: FIT WITH CHANGES | 7 files planned

## Round 2 (2026-11-30, I1, after A1 FAIL)
Input: logs/audit/2026-11-30-125.md (Result: FAIL; F-A error, F-B gap, q1 information), work/125/06-verification.md (PASS r2) and work/125/07-audit-task.md, plus the request, scripts/conjuncts.py and tests/test_conjuncts.py as built (4d9976b), tests/conjuncts_fixture_122.py, templates/build-plan.md and 05's dogfood output (L2614-L2671). I1 re-read logs/recurring-issues.md. Orchestrator ruling: the fix is in scope at plan level, no new R1-R3 round. No shell. Scratch dir (given by the orchestrator): /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i1-125-r3-nat2r5w_ (not used; no files written there).

Fit verdict (round 2): FIT WITH CHANGES. Same scope as round 1 (process tooling; no ccbot/, config/ or order path; no rule the person follows changes). Round 2 adds one body kind to the lister and four kinds of tests. Only scripts/conjuncts.py and tests/test_conjuncts.py change. templates/build-plan.md, i2-builder.md and i3-verifier.md do **not** change: Grep for `opnd`, `KEY_RE` and `if/while` over templates/ and .claude/agents/ finds no line that names the key kinds (the round 1 template line says "one mutant row per printed key", so a new kind is covered by that text as written). The A1 FAIL shows round 1 had a fit gap: the new template line is narrower than the old one ("one mutant per ... if/while test") for bare tests. R2-1 closes it.

**Base for round 2.** I2 builds on HEAD of daily-fixes/2026-11-29 (the r2 code is e0cc72c's scripts/conjuncts.py plus c9be366's tests). 05 names that HEAD sha under a new round heading (ROUND_BUILD_HEADING form, item 098).

### Extra research (round 2)
5. **Where the test expressions are in the AST.** The abstract grammar gives `If(expr test, ...)`, `While(expr test, ...)`, `IfExp(expr test, expr body, expr orelse)`, `Assert(expr test, expr? msg)`, `comprehension = (expr target, expr iter, expr* ifs, int is_async)` and `match_case = (pattern pattern, expr? guard, stmt* body)`. So a comprehension can have zero or more `ifs`, and `guard` is None when a case has no `if` (two absent cases, pinned in R2-1). `comprehension` and `match_case` are neither `ast.expr` nor `ast.stmt`, so the new code must look at them before `body_items`' `continue` at L183, the same way the BoolOp operand line L181-L182 already does. An `elif` is an `If` in `orelse` (A1 checked this locally on 3.11 and 3.13), so the walk reaches it with no special case. Source: https://docs.python.org/3/library/ast.html (abstract grammar block, fetched 2026-11-30).
6. **KEY_RE edit and the dogfood keys.** `coverage` calls `KEY_RE.fullmatch`, so the KEY_RE pattern is a d1 regex source of the dogfood target (05 L2618-L2671: atoms `KEY_RE.1` to `KEY_RE.35`, with the kind branches `opnd` to `np` at `.6`-`.21`). Each new branch adds two atoms: the literal run and the branch. Put `test` at the end of the kind group, `(opnd|and|or|not|cmp|call|re|np|test)`. Then the existing branch keys `.6`-`.21` keep their ords, the new atoms are `.22` and `.23` (both `drop test`), and every atom after the group moves up by 2 (`@` `.22` → `.24`, ..., `[a-z-]*` `.35` → `.37`). Placing `test` anywhere else would also renumber the `re`/`np` branch keys. The two equivalent lines that name KEY_RE keys (r02/r03, `KEY_RE.2`) come before the group and do not change.

### R2-1 (F-A): body kind `test`, op `negate`
Rule c7 (new, a correction to 03 rule c; 03 row 63's claim "a guard is covered without naming it" is wrong for a bare guard, as A1 showed). For each test expression **T**:
- `If.test`, `While.test`, `IfExp.test`, `Assert.test`;
- each element of `comprehension.ifs` (zero or more);
- `match_case.guard` when it is not None,

if T is **not already keyed**, the item `(T, "test", ("negate",))` is added when T's lineno is in the window. "Already keyed" means T is an `ast.BoolOp`, an `ast.Compare`, an `ast.UnaryOp` with `ast.Not`, or an `ast.Call` for which `_call_ops(T)` is not None. Every other test is keyed: Name, Attribute, Subscript, other-call, NamedExpr, Constant, BinOp, and so on. T's own NOT LISTED count is unchanged: `if xs[0]:` still counts one subscript and now also gets a `test` key. The op `negate` means the mutant `if T:` → `if not T:` (for a guard, `case p if not T:`).

Code changes in scripts/conjuncts.py:
- `KEY_RE`: kind group `(opnd|and|or|not|cmp|call|re|np|test)` (research 6). Fullmatch only, as before.
- `KINDS = ("opnd", "and", "or", "not", "cmp", "call", "test")`. This is the C3 rank. A test item never ties exactly with another item, because a keyed test node is excluded and a bare one is no other item, but the rank keeps `KINDS.index` total.
- New helper `_tests(node)`: returns `[node.test]` for If/While/IfExp/Assert, `node.ifs` for `ast.comprehension`, `[node.guard]` for `ast.match_case` when the guard is not None, and `[]` otherwise. New helper `_keyed(t)`: the "already keyed" test above.
- In `body_items`, inside the walk and before the `continue` at L183: `items += [(t, "test", ("negate",)) for t in _tests(node) if not _keyed(t) and _in(t, window)]`.
- Docstring: rule c gets c7 (the text above, short form). Rule f's rank list gets `test`. The "Known gaps" stay. Add one sentence: "a test that is already keyed (BoolOp, Compare, not, listed Call) gets no `test` key; its own keys are its mutants."

Feasibility (RI-001; the filter is "a test not already keyed"). Dated, non-zero counts:
- 3 in the frozen 122 function. My read of tests/conjuncts_fixture_122.py on 2026-11-30: def at L7; `if bad:` L27 (+20), `if table:` L41 (+34), `if twice:` L53 (+46). Every other test in L21-L60 is a BoolOp, a Compare or a `not`.
- 1 in the dogfood target `coverage`: `m[1] if m else ...` at L409, def at L401, so +8.
- 147 in 43 functions of scripts/check_pipeline.py (A1 probe/bare.py, 2026-11-30; information only).

Each is pinned by r-a2 and the dogfood below.

Tests (all in tests/test_conjuncts.py; each expected text is derived here by hand from c7, never pasted from lister output, item 119):

**BT, every test source (pins A1 probe p1's three shapes and the rest).** Fixture BT, function `bt`. Line 1 is the def:
```
def bt(a, b, xs, m):
    if a:
        pass
    elif b:
        pass
    while b.flag:
        b = b.next
    ys = [x for x in xs if x]
    z = a if xs[0] else b
    assert m.ok
    match m:
        case [y] if y:
            pass
        case _ if len(m):
            pass
        case _:
            pass
    return [x for x in xs]
```
Expected stdout, exact (exit 0):
```
bt/test@+1.1:negate a
bt/test@+3.1:negate b
bt/test@+5.1:negate b.flag
bt/test@+7.1:negate x
bt/test@+8.1:negate xs[0]
bt/test@+9.1:negate m.ok
bt/test@+11.1:negate y
bt/test@+13.1:negate len(m)
NOT LISTED other-call 1
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 8
```
How these were derived:
- `if a:` (L2), `while b.flag:` (L6) and `[x for x in xs if x]` (L8) are A1's three probe shapes: a Name, an Attribute and a comprehension `if`.
- `elif b:` (L4) is the If in `orelse`. `xs[0]` (L9) is an IfExp test and a Subscript: it counts subscript 1, and its `0` counts int-constant 1. `m.ok` (L10) is an Assert test.
- `y` (L12) is a Name guard. `len(m)` (L14) is an other-call guard: it counts other-call 1 and is still keyed, because it is not a listed Call.
- `case _:` (L16, guard None) and `[x for x in xs]` (L18, empty `ifs`) are the two absent cases. They add nothing and must not crash.
- The match patterns `[y]` and `_` are pattern nodes, not expressions, so nothing is counted for them.

**NT, keyed tests get no `test` key.** Fixture `def nt(a, s):\n    if not a:\n        return s\n    while a > 1:\n        a = a.prev\n`. Expected (exit 0): `nt/not@+1.1:drop not a`, `nt/cmp@+3.1:ge a > 1`, `nt/cmp@+3.1:le a > 1`, then `NOT LISTED other-call 0`, `subscript 0`, `binop 0`, `augassign 0`, `int-constant 1`, then `CONJUNCTS 3`. P1 stays exactly as above. Its tests are a BoolOp (L8), a listed Call in a comprehension (L10, `x.strip()`), a Compare (L11), a listed Call in an Assert (L13) and a listed Call in an IfExp (L14), so P1 already pins "no `test` key for a BoolOp test or a listed-Call test". No existing fixture (FX, T, M, g1, h1, e-fixtures, P4, LONG_SRC, the k18 source) has a bare test (Grep of tests/test_conjuncts.py for `if`/`while`/`assert`/`case` in the fixtures: only FX L28-L34), so every existing expected text is unchanged.

**w2, the window applies to the test node.** BT with `--lines 6-8` → `bt/test@+5.1:negate b.flag`, `bt/test@+7.1:negate x`, the five NOT LISTED lines at 0 (line 7 is `b = b.next`: Attribute only), `CONJUNCTS 2`. Line 6 (A) is in and line 8 (B) is in. Line 4 (`elif b`) and line 9 (`xs[0]`) are out, which pins both bounds.

**k21, `test` keys are key shapes for `--check`.** BT with `--check` on a `_table` of BT's 8 keys → BT's output plus `CHECK 8 of 8 listed covered, 0 missing, 0 unknown`, exit 0. The same table without `bt/test@+1.1:negate` → `MISSING bt/test@+1.1:negate`, `CHECK 7 of 8 listed covered, 1 missing, 0 unknown`, exit 1.

**r-a2, the replay keys at 122's +20, +34, +46.** In `test_replay_ra_122_parts_have_keys`, the lines of the output that contain `/test@` equal exactly, in this order:
- `mutant_rows_problems/test@+20.1:negate bad`
- `mutant_rows_problems/test@+34.1:negate table`
- `mutant_rows_problems/test@+46.1:negate twice`

The REPLAY list stays at its 21 pairs (the A1-measured 21, not 04 r-a's typed "22"). The `/test@` assertion is separate, so the 21 assert is not edited. r-b needs no edit: its MISSING count is read from the printed CONJUNCTS n, which goes up by 3.

Mutant ids for R2-1 (ids only; the count comes from the runner's ROWS line):
- mt1: If test skipped (BT +1, +3).
- mt2: While test skipped (BT +5).
- mt3: comprehension `ifs` skipped (BT +7).
- mt4: IfExp skipped (BT +8).
- mt5: Assert skipped (BT +9).
- mt6: match guard skipped (BT +11, +13).
- mt7: the guard `is not None` check removed (BT crashes on `case _:`).
- mt8: `_keyed` always False (P1 and NT gain `test` lines).
- mt9: the Not clause removed from `_keyed` (NT).
- mt10: the Compare clause removed (NT, P1 L11).
- mt11: the BoolOp clause removed (P1 L8).
- mt12: the listed-Call clause `_call_ops(t) is not None` changed to `True` (BT `len(m)` lost).
- mt12b: the listed-Call clause removed (P1 gains `test` keys at +3, +6, +7).
- mt13: the `_in(t, window)` check removed (w2).
- mt14: `test` dropped from KINDS (crash in `KINDS.index`, BT).
- mt15: `|test` removed from KEY_RE (k21: the rows are no longer key shapes, so the key is MISSING).

Each row pastes the RI-015 env line.

### R2-2 (F-B): duplicate UNKNOWN, first sight only
**k23** (new): `_table(P1_KEYS, ["fx/cmp@+99.1:gt", "fx/cmp@+99.1:gt"])` → `(1, [*P1, "UNKNOWN fx/cmp@+99.1:gt", _check_line(45, 0, 1)])`. Exactly one UNKNOWN line and `1 unknown`. A second parametrized case puts one such row in each of two md files (`_check(tmp_path, capsys, md_a, md_b)`) and expects the same output, because the mds are pooled (rule h). This kills A1's `a1-dup-unknown` (`elif key not in unknown:` → `else:`, which prints two UNKNOWN lines and `2 unknown`). The C6 text "first sight, no repeats" was already in round 1's plan. Only the test is new, and the code does not change.

### R2-3 (optional q1 pin, taken)
**q1** (new, closes A1 follow-up 1): `def f(a):\n    return int(*a)\n` → `(2, ["ERROR empty window: lines 1-2 in f"])`. `int(*a)` is an other-call (the Starred check in `_call_ops` L157), so there is no key and the window is empty. This kills 06 r2 probe q1 (the mutant prints `CONJUNCTS 1`, exit 0). A1 follow-up 2 (the `|key|` no-space row) is not taken: the orchestrator did not rule it in, and it fails closed.

### Dogfood and replay counts change (I2 re-measures; nothing is copied)
Only `coverage` is a dogfood target (C8). The hand-derived expectation is `CONJUNCTS 78`, up from 75:
- +1 `coverage/test@+8.1:negate m`, the mutant `m[1] if not m else ...`. On a table row m is None, so `m[1]` raises TypeError (crash, k1). An equivalent line is no longer read (k4).
- +2 `coverage/re@KEY_RE.22:drop test` and `coverage/re@KEY_RE.23:drop test`. Expected KILLED by k21: with the branch gone or empty, `bt/test@...` is not a key shape, so it is MISSING.
- KEY_RE `.22`-`.35` are renamed `.24`-`.37` (research 6). The mutation in each of those rows is the same as before, but the row id is the printed key, so 05's rows for them get the new keys and are re-run in the new rows file.
- The group atom `KEY_RE.5:drop` keeps its key, and its segment text gains `|test`.

If the printed n is not 78, 05 says why under a Deviation heading. The printed number stands; I2 does not adjust it to match. The dogfood `--check work/125/05-build-report.md` must exit 0 with the CHECK line as printed. The step-8 real runs (`mutant_rows_problems` on HEAD and the `incomplete()` block) and r-b's CONJUNCTS also change. They are information, pasted whole.

### Commit order for I2 (orchestrator ruling; run-item L19, 124 R2-1)
1. One commit with scripts/conjuncts.py, tests/test_conjuncts.py and work/125/05-build-report.md, using explicit paths. 05 holds at least the new round heading, the base sha, the files changed and the suite output. No code-only commit at any point.
2. Run `scripts/mutants.py --ref <that sha>`, with the R2 rows (mt1-mt15, mt12b, a1-dup-unknown, q1, and every new or renamed `coverage` key row).
3. A later commit with the runner output, the `Mutant rows:` marker and table, and the dogfood outputs in 05, and then the `--log I2` line through scripts/commit_step.py.

### Rule trace (round 2)
One row per conjunct kind the request names (request → rule → test), as A1 asked under F-A. Then one row per round 2 change.

| Request kind or round 2 rule | Plan line, or DROPPED: <reason> |
|---|---|
| Request "and/or operand" | Rules c1 (`opnd`, drop) and c2 (`and`/`or`, swap) → P1 L8 opnd/and/or lines, g1, r-a x6/x7 and A-mkstate/A-eof |
| Request "comparison" | Rule c5 and table T1 → P1 (`<`, `<=`, `>`, `is`, `in`), P2 (`==`, `!=`, `>=`, `is not`, `not in`), NT `a > 1`, r-a q18 |
| Request "if/while test" | Rule c7 (new, R2-1) for a bare test. A keyed test goes through c1-c5 (BoolOp, Compare, not, listed Call) → BT (If, elif, While, comprehension `if`, IfExp, Assert, match guard: Name and other-call), NT and P1 (keyed tests get no `test` key), w2, k21, r-a2 (+20, +34, +46) |
| Request "regex part" | Rules d1/d2, e and table T2 → P1 P/Q/R and inline atoms, P3 np reasons, P4, r-a regex keys (r1, r3-r5, q3-q8) |
| Request "a row missing for a listed conjunct is flagged" | Rule h → k2, k3, k21 (second leg), r-b |
| F-A: rule c7 Feasibility (3 / 1 / 147 dated counts) | BT pins 8 keys, r-a2 pins 122's 3, dogfood `coverage/test@+8.1` pins 1. The 147 is A1's information |
| F-A: optional inputs `match_case.guard` (None) and `comprehension.ifs` (empty) | BT L16 `case _:` and L18 `[x for x in xs]` (absent cases, no key, no crash); mt7 |
| F-A: KEY_RE gains `test` (research 6) | k21; mt15; the dogfood KEY_RE `.22`/`.23` rows |
| F-A: KINDS rank gains `test` | mt14 (BT crash) |
| F-A: template/agent text | DROPPED: no template or agent line names the key kinds (Grep 2026-11-30), so no text change. "One mutant row per printed key" covers `test` as written |
| F-A: A1's process guardrail (Rule trace row per request kind) | Done in this 04 (the first five rows above). Making it a template rule is a RULE_PATHS change outside "touch only work/125": DROPPED for this item, suggested as a follow-up below |
| F-B: C6 "first sight, no repeats" | k23 (one md, and two pooled mds) |
| q1 (A1 follow-up 1) | q1 pin |
| A1 follow-up 2 (`|key|` no space) | DROPPED: not ruled in, fails closed; stays a follow-up |
| Commit order | Steps 1-3 above |

### Guardrail tests (round 2)
- Feasibility: rule c7 → BT (8 keys), r-a2 (122's 3 keys at +20/+34/+46) and the dogfood `coverage/test@+8.1:negate`.
- Missing inputs: guard None → BT `case _:`; `ifs` empty → BT L18; an Assert with no msg → BT L10 (msg absent, test keyed).
- Compound checks: `scripts/conjuncts.py::coverage` as in round 1 (same line, same rules). Expected `CONJUNCTS 78`, measured by I2. Every new or renamed key gets a row or a column-0 `equivalent:`. NOT LISTED kinds with n > 0 keep round 1's hand rows.
- Info rows: the step-8 real-run CONJUNCTS and r-b's n go up. They are pasted, not compared to a typed number.
- Guard flags: none.
- Mutant ids: mt1-mt15, mt12b, a1-dup-unknown, q1, plus the dogfood key rows.

### Expected result (round 2)
- A bare if/while/IfExp/Assert test, comprehension `if` or match guard prints one `<function>/test@<loc>.<ord>:negate <segment>` key. A keyed test prints none. BT, NT, w2, k21, k23 and q1 equal this section's texts. P1, P2, P3, g1, h1, w1 and every k-test are unchanged.
- On the frozen 122 function the output has the 21 round 1 pairs plus exactly the three `test` keys at +20, +34 and +46. So the request's "if/while test" kind is listed, and I2 is asked for a mutant on `if bad:`.
- `--check` prints one UNKNOWN line per unlisted key, however many rows name it.
- Full suite green. The dogfood `--check 05` on `coverage` exits 0. Every mt row and a1-dup-unknown and q1 is KILLED, or has a measured `equivalent:` reason.

### Follow-up (suggested request text; no work/ dir created)
- EFFICIENCY: "templates/build-plan.md Rule trace: add one row per kind or case the request's 'What we want' names (request → rule → test), so a kind dropped between R1 and 03 shows as a missing row (item 125 A1 F-A root cause)." This is a RULE_PATHS change and needs the person's OK.

Recurring issues checked (round 2; each open or ESCALATED entry, plus the GUARDED ones this round touches):
- RI-001 (ESCALATED): rule c7 is a filter with dated, non-zero counts (3 frozen-122 tests, 1 in `coverage`, 147 in check_pipeline.py by A1, all 2026-11-30). Each is pinned (BT, r-a2, dogfood). The window on test nodes is pinned by w2.
- RI-014 (OPEN): unchanged. The lister has no git path.
- RI-016 (OPEN): mutants run only through scripts/mutants.py `--ref` at the commit that holds code and 05 (commit order step 1), with BASE exit 0 and the sha256 file check.
- RI-002 (GUARDED): F-A was a fail-open in the guardrail itself (a decision with no key and no count). c7 gives every bare test a key. The two absent cases are pinned.
- RI-006 (GUARDED): 78, 8, 3 and 2 are hand-derived expectations for tests. 05 pastes the printed CONJUNCTS, CHECK and ROWS. A mismatch is a Deviation, never an edit to fit.
- RI-010 (GUARDED): this round adds the request-kind rows to the Rule trace, so the request's kinds are traced back.
- RI-012 (GUARDED): KEY_RE stays fullmatch only. k21's second leg and k23 are negative tests.
- RI-015 (GUARDED): the env line is pasted per mutant row.
- RI-008 (GUARDED): `ast.match_case` exists from 3.10, the project's minimum (3.10+). py_compile runs on 3.11. The BT fixture uses `match`, so it needs a 3.10+ parser, which every supported Python has.

Sources: https://docs.python.org/3/library/ast.html

Log fields: FIT WITH CHANGES | 2 files planned
