"""Item 125 (RI-010): scripts/conjuncts.py lists conjunct keys and checks md coverage.

Every expected output here is the text work/125/04-build-plan.md derived by hand from 03's rules a-h and
04's C1-C6 (P1, P2, P3, g1, h1, w1, e1-e8, r-a, r-b, k1-k12), never lister output pasted back (item 119).
k11b and k13-k19 are I2's additions that kill the dogfood mutants of `coverage` (04 C8); their expected
keys are also written by hand from the rules. Round 2 (work/125/06 r1 F-1 to F-3) adds k20, e9, e10, e10b
and P4, also written by hand from the rules and the docstring's stated choices. Round 3 (A1 F-A, F-B and q1;
04 `## Round 2`) adds BT, NT, w2, k21, k23, q1 and the r-a2 assertion, each expected text as 04 derived it by
hand from rule c7; c7b is I2's addition (it kills probes mt16, mt17), also written by hand from rule c7.
"""
import importlib.util
import subprocess
import sys

import pytest

from conftest import REPO

_spec = importlib.util.spec_from_file_location("conjuncts", REPO / "scripts" / "conjuncts.py")
conjuncts = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(conjuncts)

FX = r'''import re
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
'''

P1 = r'''fx/and@+1.1:swap 0 < a <= 9 and (s is None or "k" in s)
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
CONJUNCTS 45'''.splitlines()

T_SRC = r'''def t(x, y):
    y += x - 1
    return (x == y, x != "a", x >= y, x is not y, x not in y, x.lstrip(), x.rstrip(), str(x), float(x), x.endswith("z"), int(x, 2), x.strip("a"), True)
'''

P2 = r'''t/cmp@+2.1:ne x == y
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
CONJUNCTS 13'''.splitlines()

M_SRC = r'''import re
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
'''

P3 = r'''m/call@+1.1:to-fullmatch A.match(s)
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
CONJUNCTS 17'''.splitlines()

ZEROS = [f"NOT LISTED {k} 0" for k in ("other-call", "subscript", "binop", "augassign", "int-constant")]
P1_KEYS = [line.split(" ", 1)[0] for line in P1 if line.startswith("fx/")]


def _run(capsys, *argv):
    code = conjuncts.main([str(a) for a in argv])
    return code, capsys.readouterr().out.splitlines()


def _src(tmp_path, text, name="src.py"):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


def _md(tmp_path, body, name="05.md"):
    path = tmp_path / name
    path.write_text(body, encoding="utf-8")
    return path


def _table(keys, extra=()):
    rows = [f"| {k} | KILLED |" for k in keys] + [f"| {c} | x |" for c in extra]
    return "\n".join(["| Key | Outcome |", "|---|---|", *rows]) + "\n"


def _check_line(n, m, u):
    return f"CHECK {n - m} of {n} listed covered, {m} missing, {u} unknown"


# P1, P2, P3, g1, h1, w1: exact pins (04 Tests).
def test_p1_step2_pin(tmp_path, capsys):
    assert _run(capsys, _src(tmp_path, FX), "fx") == (0, P1)


def test_p2_other_kinds(tmp_path, capsys):
    assert _run(capsys, _src(tmp_path, T_SRC), "t") == (0, P2)


def test_p3_np_cases(tmp_path, capsys):
    assert _run(capsys, _src(tmp_path, M_SRC), "m") == (0, P3)


def test_g1_multiline_segment_is_one_line(tmp_path, capsys):
    path = _src(tmp_path, "def g(a, b):\n    return (a and\n            b)\n")
    want = ["g/and@+1.1:swap a and b", "g/opnd@+1.1:drop a", "g/opnd@+2.1:drop b", *ZEROS, "CONJUNCTS 3"]
    assert _run(capsys, path, "g") == (0, want)


def test_h1_decorators_and_defaults_are_not_body(tmp_path, capsys):
    path = _src(tmp_path, "@d(a or b)\ndef h(x=a and b):\n    return not x\n")
    assert _run(capsys, path, "h") == (0, ["h/not@+1.1:drop not x", *ZEROS, "CONJUNCTS 1"])


def test_w1_window_lines_13_14(tmp_path, capsys):
    code, out = _run(capsys, _src(tmp_path, FX), "fx", "--lines", "13-14")
    body = [ln for ln in P1 if ln.startswith(("fx/call@+6.", "fx/call@+7."))]
    regex = [ln for ln in P1 if ln.startswith(("fx/re@P.", "fx/np@Q.", "fx/np@R."))]
    assert (len(body), len(regex)) == (7, 18)
    assert (code, out) == (0, [*body, *regex, *ZEROS, "CONJUNCTS 25"])
    assert all(ln in P1 for ln in out if ln.startswith("fx/"))


# Error cases e1-e8 (03 step 3, C6): one stdout line, exit 2.
def test_e1_missing_file(tmp_path, capsys):
    path = tmp_path / "missing.py"
    assert _run(capsys, path, "f") == (2, [f"ERROR unreadable: {path} (FileNotFoundError)"])


def test_e1b_not_utf8(tmp_path, capsys):
    path = tmp_path / "bad.py"
    path.write_bytes(b"def f():\n    return 1\xff\n")
    assert _run(capsys, path, "f") == (2, [f"ERROR unreadable: {path} (not UTF-8 at byte 21)"])


def test_e2_syntax_error(tmp_path, capsys):
    path = _src(tmp_path, "def f(:\n")
    assert _run(capsys, path, "f") == (2, [f"ERROR syntax: {path} line 1"])


def test_e3_not_found(tmp_path, capsys):
    assert _run(capsys, _src(tmp_path, FX), "g") == (2, ["ERROR not found: g"])


def test_e3b_nested_def_is_not_top_level(tmp_path, capsys):
    path = _src(tmp_path, "def outer():\n    def inner():\n        return a or b\n")
    assert _run(capsys, path, "inner") == (2, ["ERROR not found: inner"])


def test_e4_ambiguous(tmp_path, capsys):
    path = _src(tmp_path, "def f():\n    return a or b\ndef f():\n    return a or b\n")
    assert _run(capsys, path, "f") == (2, ["ERROR ambiguous: f (2 defs)"])


@pytest.mark.parametrize("window", ["12-12", "1-6"])
def test_e5_empty_window(tmp_path, capsys, window):
    assert _run(capsys, _src(tmp_path, FX), "fx", "--lines", window) == (
        2, [f"ERROR empty window: lines {window} in fx"])


def test_e6_no_source_segment(tmp_path, capsys, monkeypatch):
    path = _src(tmp_path, FX)
    monkeypatch.setattr(conjuncts.ast, "get_source_segment", lambda *a, **k: None)
    assert _run(capsys, path, "fx") == (2, ["ERROR no source segment: line 8"])


@pytest.mark.parametrize("value", ["5", "9-3", "0-3", "a-b"])
def test_e7_bad_lines(tmp_path, capsys, value):
    assert _run(capsys, _src(tmp_path, FX), "fx", "--lines", value) == (2, [f"ERROR bad --lines: {value}"])


def test_e8_missing_md(tmp_path, capsys):
    md = tmp_path / "missing.md"
    assert _run(capsys, _src(tmp_path, FX), "fx", "--check", md) == (
        2, [f"ERROR unreadable: {md} (FileNotFoundError)"])


# Round 2 (06 r1 F-2, F-3): the 05 Deviation 3 and 4 choices, pinned.
def test_e9_no_key_and_no_lines_is_empty_window(tmp_path, capsys):
    path = _src(tmp_path, "def f(x):\n    return x\n")        # the window named is the def's own lines
    assert _run(capsys, path, "f") == (2, ["ERROR empty window: lines 1-2 in f"])


def test_e10_nul_byte_syntax_line_na(tmp_path, capsys):
    path = tmp_path / "nul.py"
    path.write_bytes(b"def f():\n    return 1\x00\n")        # SyntaxError with lineno None (3.11, 3.13)
    assert _run(capsys, path, "f") == (2, [f"ERROR syntax: {path} line n/a"])


def test_e10b_value_error_syntax_line_na(tmp_path, capsys, monkeypatch):
    path = _src(tmp_path, FX)                                    # python3.10 raises ValueError for a NUL byte
    real = conjuncts.ast.parse

    def parse(source, *a, **k):                                  # only FX fails; pytest's own parses still work
        if source == FX:
            raise ValueError("source code string cannot contain null bytes")
        return real(source, *a, **k)
    monkeypatch.setattr(conjuncts.ast, "parse", parse)
    assert _run(capsys, path, "fx") == (2, [f"ERROR syntax: {path} line n/a"])


P4 = [  # (call, its 2 call keys' ops, the np reason or construct); body at +1 of `def f(s, a, kw):`
    ('re.search(r"d", *a)', ("to-fullmatch", "to-match"), "re.search has a flags argument"),
    ('re.search(r"d", s, **kw)', ("to-fullmatch", "to-match"), "re.search has a flags argument"),
    ('re.match(r"a}", s)', ("to-fullmatch", "to-search"), "a} (} at 1)"),
    ('re.match(r"a]", s)', ("to-fullmatch", "to-search"), "a] (] at 1)"),
    ('re.match(r"a|", s)', ("to-fullmatch", "to-search"), "a| (end at 2)"),
]


@pytest.mark.parametrize("call, ops, np", P4, ids=["starred", "kwargs", "brace", "bracket", "end"])
def test_p4_flags_args_and_np_constructs(tmp_path, capsys, call, ops, np):
    path = _src(tmp_path, f"import re\n\n\ndef f(s, a, kw):\n    {call}\n")
    want = [f"f/call@+1.1:{op} {call}" for op in ops] + [f"f/np@+1.1:hand {np}", *ZEROS, "CONJUNCTS 3"]
    assert _run(capsys, path, "f") == (0, want)


# Round 3 (04 `## Round 2`, R2-1 to R2-3): rule c7 `test` keys, duplicate UNKNOWN, Starred conversion.
BT_SRC = """def bt(a, b, xs, m):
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
"""

BT = """bt/test@+1.1:negate a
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
CONJUNCTS 8""".splitlines()
BT_KEYS = [line.split(" ", 1)[0] for line in BT if line.startswith("bt/")]


def test_bt_every_test_source(tmp_path, capsys):
    assert _run(capsys, _src(tmp_path, BT_SRC), "bt") == (0, BT)


def test_nt_keyed_tests_get_no_test_key(tmp_path, capsys):
    path = _src(tmp_path, "def nt(a, s):\n    if not a:\n        return s\n    while a > 1:\n        a = a.prev\n")
    want = ["nt/not@+1.1:drop not a", "nt/cmp@+3.1:ge a > 1", "nt/cmp@+3.1:le a > 1", *ZEROS[:4],
            "NOT LISTED int-constant 1", "CONJUNCTS 3"]
    assert _run(capsys, path, "nt") == (0, want)


def test_w2_window_applies_to_the_test_node(tmp_path, capsys):
    want = ["bt/test@+5.1:negate b.flag", "bt/test@+7.1:negate x", *ZEROS, "CONJUNCTS 2"]
    assert _run(capsys, _src(tmp_path, BT_SRC), "bt", "--lines", "6-8") == (0, want)


def test_k21_test_keys_are_key_shapes(tmp_path, capsys):
    src = _src(tmp_path, BT_SRC)
    assert _run(capsys, src, "bt", "--check", _md(tmp_path, _table(BT_KEYS))) == (0, [*BT, _check_line(8, 0, 0)])
    md = _md(tmp_path, _table(BT_KEYS[1:]), "less.md")
    assert _run(capsys, src, "bt", "--check", md) == (
        1, [*BT, "MISSING bt/test@+1.1:negate", _check_line(8, 1, 0)])


@pytest.mark.parametrize("mds", [[_table(P1_KEYS, ["fx/cmp@+99.1:gt", "fx/cmp@+99.1:gt"])],
                                 [_table(P1_KEYS, ["fx/cmp@+99.1:gt"]), _table([], ["fx/cmp@+99.1:gt"])]],
                         ids=["one-md", "two-mds"])
def test_k23_duplicate_unknown_is_reported_once(tmp_path, capsys, mds):
    assert _check(tmp_path, capsys, *mds) == (1, [*P1, "UNKNOWN fx/cmp@+99.1:gt", _check_line(45, 0, 1)])


def test_c7b_second_comprehension_if_and_unary_test(tmp_path, capsys):   # I2: kills probes mt16, mt17
    path = _src(tmp_path, "def u(xs, a):\n    ys = [x for x in xs if x if -x]\n    if -a:\n        pass\n")
    want = ["u/test@+1.1:negate x", "u/test@+1.2:negate -x", "u/test@+2.1:negate -a", *ZEROS, "CONJUNCTS 3"]
    assert _run(capsys, path, "u") == (0, want)


def test_q1_starred_conversion_is_an_other_call(tmp_path, capsys):
    path = _src(tmp_path, "def f(a):\n    return int(*a)\n")
    assert _run(capsys, path, "f") == (2, ["ERROR empty window: lines 1-2 in f"])


# Replay (03 step 4, C7): the frozen copy of item 122's function and 05 table.
REPLAY = r'''opnd@+24.4:drop found
opnd@+31.3:drop rows[k][0].startswith("|")
opnd@+15.1:drop state == "out"
opnd@+39.3:drop k == len(rows)
cmp@+48.1:gt len(counts) != len(found)
call@+22.3:drop line.strip()
call@+29.1:drop rows[k][0].strip()
call@+39.1:drop rows[k][0].strip()
call@+15.1:lstrip line.startswith("Mutant rows:")
call@+22.1:drop int(m[1])
re@TABLE_DELIM.4:drop :?
re@TABLE_DELIM.6:drop :?
re@TABLE_DELIM.9:drop \s*
re@TABLE_DELIM.5:star -+
re@MUTANT_ROWS_VALUE.7:widen \S
re@MUTANT_ROWS_VALUE.6:opt .*
re@MUTANT_ROWS_VALUE.8:opt .*
re@TABLE_DELIM.3:opt \s*
re@TABLE_DELIM.7:opt \s*
re@TABLE_DELIM.9:opt \s*'''.splitlines() + ["re@ROWS_LINE.5:drop  "]   # r1: the segment is one space


def test_replay_ra_122_parts_have_keys(capsys):
    code, out = _run(capsys, REPO / "tests" / "conjuncts_fixture_122.py", "mutant_rows_problems")
    assert code == 0
    assert not [ln for ln in out if "/np@" in ln]
    assert len(REPLAY) == 21
    assert [p for p in REPLAY if f"mutant_rows_problems/{p}" not in out] == []
    assert [ln for ln in out if "/test@" in ln] == [            # r-a2 (04 round 2): 122's bare tests
        "mutant_rows_problems/test@+20.1:negate bad",
        "mutant_rows_problems/test@+34.1:negate table",
        "mutant_rows_problems/test@+46.1:negate twice"]


def test_replay_rb_122_table_is_flagged(capsys):
    code, out = _run(capsys, REPO / "tests" / "conjuncts_fixture_122.py", "mutant_rows_problems",
                     "--check", REPO / "tests" / "conjuncts_fixture_122_05.md")
    n = [int(ln.split()[1]) for ln in out if ln.startswith("CONJUNCTS ")]
    assert code == 1 and len(n) == 1
    assert len([ln for ln in out if ln.startswith("MISSING ")]) == n[0]
    assert not [ln for ln in out if ln.startswith("UNKNOWN ")]


# --check (03 step 5, keys from P1).
def _check(tmp_path, capsys, *mds):
    args = [x for n, md in enumerate(mds) for x in ("--check", _md(tmp_path, md, f"md{n}.md"))]
    return _run(capsys, _src(tmp_path, FX), "fx", *args)


def test_k1_every_key_has_a_row(tmp_path, capsys):
    assert _check(tmp_path, capsys, _table(P1_KEYS)) == (0, [*P1, _check_line(45, 0, 0)])


def test_k2_row_removed(tmp_path, capsys):
    gone = P1_KEYS[5]
    md = _table([k for k in P1_KEYS if k != gone])
    assert _check(tmp_path, capsys, md) == (1, [*P1, f"MISSING {gone}", _check_line(45, 1, 0)])


def test_k3_row_inside_a_fence(tmp_path, capsys):
    gone = P1_KEYS[5]
    md = _table([k for k in P1_KEYS if k != gone]) + f"\n```\n| {gone} | KILLED |\n```\n"
    assert _check(tmp_path, capsys, md) == (1, [*P1, f"MISSING {gone}", _check_line(45, 1, 0)])


def test_k4_equivalent_line_covers(tmp_path, capsys):
    gone = P1_KEYS[5]
    md = _table([k for k in P1_KEYS if k != gone]) + f"\nequivalent: {gone} because x\n"
    assert _check(tmp_path, capsys, md) == (0, [*P1, _check_line(45, 0, 0)])


def test_k20_equivalent_reason_naming_another_key_covers(tmp_path, capsys):   # 06 r1 F-1 (r05)
    gone = "fx/cmp@+1.1:le"
    md = _table([k for k in P1_KEYS if k != gone]) + f"\nequivalent: {gone} same as fx/cmp@+1.2:lt here\n"
    assert _check(tmp_path, capsys, md) == (0, [*P1, _check_line(45, 0, 0)])


@pytest.mark.parametrize("line", ["equivalent: {} ", "  equivalent: {} r", "see {} here"])
def test_k5_k6_k8_blank_reason_indent_prose_do_not_cover(tmp_path, capsys, line):
    gone = P1_KEYS[5]
    md = _table([k for k in P1_KEYS if k != gone]) + "\n" + line.format(gone) + "\n"
    assert _check(tmp_path, capsys, md) == (1, [*P1, f"MISSING {gone}", _check_line(45, 1, 0)])


def test_k7_unlisted_key_is_unknown(tmp_path, capsys):
    md = _table(P1_KEYS, ["fx/cmp@+99.1:gt"])
    assert _check(tmp_path, capsys, md) == (1, [*P1, "UNKNOWN fx/cmp@+99.1:gt", _check_line(45, 0, 1)])


def test_k9_md_not_utf8(tmp_path, capsys):
    md = tmp_path / "bad.md"
    md.write_bytes(b"| a |\n\xff\n")
    assert _run(capsys, _src(tmp_path, FX), "fx", "--check", md) == (
        2, [f"ERROR unreadable: {md} (not UTF-8 at byte 6)"])


def test_k10_two_mds_are_pooled(tmp_path, capsys):
    assert _check(tmp_path, capsys, _table(P1_KEYS[:20]), _table(P1_KEYS[20:])) == (
        0, [*P1, _check_line(45, 0, 0)])


@pytest.mark.parametrize("prefix", ["g", "a"])        # k11 (04: g), k11b: a prefix before "fx" too
def test_k11_other_function_prefix_neither_covers_nor_is_unknown(tmp_path, capsys, prefix):
    md = _table([k for k in P1_KEYS if k != "fx/cmp@+1.1:le"], [f"{prefix}/cmp@+1.1:le"])
    assert _check(tmp_path, capsys, md) == (1, [*P1, "MISSING fx/cmp@+1.1:le", _check_line(45, 1, 0)])


NEAR_MISS = ["fx/cmp@+1.0:le", "fx/cmp@+x.1:le", "fx/cmp@+.1:le", "fx/cmp@1.1:le", "fx/cmp@-1.1:le",
             "fx/re@P-1.1:drop", "fx/cmp@+1.1x:le", "fx/cmp@+1.:le", "fx/cmp@+1.1:-le", "fx/cmp@+1.1:",
             "fx/cmp@+1.1:le_x", "fx/cmp@+1.1:le (dup)", "fx/cmp@+1.1:lE"]


@pytest.mark.parametrize("cell", NEAR_MISS)      # k12 is the first; k17: the other KEY_RE edges
def test_k12_k17_not_a_key_shape_is_ignored(tmp_path, capsys, cell):
    assert _check(tmp_path, capsys, _table(P1_KEYS, [cell])) == (0, [*P1, _check_line(45, 0, 0)])


def test_k13_indented_row_does_not_cover(tmp_path, capsys):
    gone = P1_KEYS[5]
    md = _table([k for k in P1_KEYS if k != gone]) + f"\n  | {gone} | KILLED |\n"
    assert _check(tmp_path, capsys, md) == (1, [*P1, f"MISSING {gone}", _check_line(45, 1, 0)])


def test_k19_one_letter_op_is_a_key_shape(tmp_path, capsys):
    md = _table(P1_KEYS, ["fx/cmp@+1.1:x"])
    assert _check(tmp_path, capsys, md) == (1, [*P1, "UNKNOWN fx/cmp@+1.1:x", _check_line(45, 0, 1)])


def test_k15_one_letter_function(tmp_path, capsys):
    path = _src(tmp_path, "@d(a or b)\ndef h(x=a and b):\n    return not x\n")
    md = _md(tmp_path, _table(["h/not@+1.1:drop"]))
    assert _run(capsys, path, "h", "--check", md) == (
        0, ["h/not@+1.1:drop not x", *ZEROS, "CONJUNCTS 1", _check_line(1, 0, 0)])


LONG_SRC = ('import re\nLONG_RE = re.compile(r"a")\n\n\ndef long_name(a, b, c, d, e, f, g, h, i, j):\n'
            + "    pass\n" * 9 + "    return LONG_RE.match(a) or b or c or d or e or f or g or h or i or j\n")
LONG_KEYS = (["long_name/or@+10.1:swap", "long_name/opnd@+10.1:drop", "long_name/call@+10.1:to-fullmatch",
              "long_name/call@+10.1:to-search"] + [f"long_name/opnd@+10.{n}:drop" for n in range(2, 11)]
             + ["long_name/re@LONG_RE.1:drop"])          # C3: opnd 1 and its call share a position


def test_k16_long_name_two_digit_loc_and_ord(tmp_path, capsys):
    code, out = _run(capsys, _src(tmp_path, LONG_SRC), "long_name", "--check", _md(tmp_path, _table(LONG_KEYS)))
    assert code == 0
    assert [ln.split(" ", 1)[0] for ln in out if ln.startswith("long_name/")] == LONG_KEYS
    assert out[-1] == _check_line(14, 0, 0)


def test_k18_three_digit_ord(tmp_path, capsys):
    src = "def q(x):\n    return " + " or ".join(f"x{n}" for n in range(100)) + "\n"
    want = ["q/or@+1.1:swap"] + [f"q/opnd@+1.{n}:drop" for n in range(1, 101)]
    code, out = _run(capsys, _src(tmp_path, src), "q", "--check", _md(tmp_path, _table(want)))
    assert code == 0 and out[-1] == _check_line(101, 0, 0)


# Rule text pins (03 step 6, item 082 pattern).
TEMPLATE_LINE = ("- Compound checks: <file>::<function> [lines A-B] → I2 pastes, whole and fenced, the output of "
                 "python3 scripts/conjuncts.py <file> <function> [--lines A-B] and of the same command with --check "
                 "05; one mutant row per printed key (first cell = the key), each with the fixture it fails (assert "
                 "or crash), or a column-0 equivalent: <key> <reason>; each NOT LISTED kind with n > 0 gets hand "
                 "rows or \"none: <reason>\" (items 114, 125)")
S_I2 = ("For each Compound checks target in 04, paste whole and fenced the output of python3 scripts/conjuncts.py "
        "<file> <function> [--lines A-B] and of the same command with --check work/<ID>/05-build-report.md, "
        "which must exit 0 (item 125).")
S_I3 = ("For each Compound checks target in 04, re-run python3 scripts/conjuncts.py with --check on 05 and with "
        "--check on your own 06 and paste both outputs whole; the 05 run must exit 0 (item 125).")


def test_rule_text_pins():
    lines = (REPO / "templates" / "build-plan.md").read_text(encoding="utf-8").splitlines()
    assert lines.count(TEMPLATE_LINE) == 1
    assert len([ln for ln in lines if ln.startswith("- Compound checks:")]) == 1
    assert (REPO / ".claude" / "agents" / "i2-builder.md").read_text(encoding="utf-8").count(S_I2) == 1
    assert (REPO / ".claude" / "agents" / "i3-verifier.md").read_text(encoding="utf-8").count(S_I3) == 1


def test_cli_smoke(tmp_path):
    path = _src(tmp_path, FX)
    r = subprocess.run([sys.executable, "scripts/conjuncts.py", str(path), "fx"], cwd=REPO, capture_output=True,
                       text=True, encoding="utf-8")
    assert (r.returncode, r.stdout.splitlines()) == (0, P1)


# Item 133 (work/133/04): rule c7 window/type pins, the `|key|` row form, and rule h round scope. Every
# expected output is the one 04 derived by hand from rules c6, c7 and h (item 119).
A1_SRC = "def h(a):\n    if (\n        a\n    ):\n        pass\n    while (\n        a\n    ):\n        pass\n"


@pytest.mark.parametrize("window, want", [
    ("3-3", (0, ["h/test@+2.1:negate a", *ZEROS, "CONJUNCTS 1"])),
    ("7-7", (0, ["h/test@+6.1:negate a", *ZEROS, "CONJUNCTS 1"])),
    ("2-2", (2, ["ERROR empty window: lines 2-2 in h"])),
    ("6-6", (2, ["ERROR empty window: lines 6-6 in h"]))], ids=["3-3", "7-7", "2-2", "6-6"])
def test_a1_window_on_multiline_test_node(tmp_path, capsys, window, want):   # kills i3x1
    assert _run(capsys, _src(tmp_path, A1_SRC), "h", "--lines", window) == want


def test_a2_bare_namedexpr_constant_binop_tests(tmp_path, capsys):   # kills i3x7, i3x8, i3x9, a1r3-i3x7-namedexpr
    path = _src(tmp_path, "def g(a):\n    while (y := a.next):\n        pass\n    while True:\n        pass\n"
                          "    if a + 1:\n        pass\n")
    want = ["g/test@+1.1:negate y := a.next", "g/test@+3.1:negate True", "g/test@+5.1:negate a + 1",
            "NOT LISTED other-call 0", "NOT LISTED subscript 0", "NOT LISTED binop 1", "NOT LISTED augassign 0",
            "NOT LISTED int-constant 1", "CONJUNCTS 3"]
    assert _run(capsys, path, "g") == (0, want)


A3_SRC = "def h(a, b):\n    if (\n        a\n        > b\n    ):\n        pass\n"


@pytest.mark.parametrize("window, want", [
    ("3-3", (0, ["h/cmp@+2.1:ge a > b", "h/cmp@+2.1:le a > b", *ZEROS, "CONJUNCTS 2"])),
    ("4-4", (2, ["ERROR empty window: lines 4-4 in h"])),
], ids=["3-3", "4-4"])
def test_a3_window_on_multiline_compare(tmp_path, capsys, window, want):   # kills x4 (A1 133)
    assert _run(capsys, _src(tmp_path, A3_SRC), "h", "--lines", window) == want


GONE = P1_KEYS[5]                                   # fx/cmp@+1.2:gt
LESS = [k for k in P1_KEYS if k != GONE]


def test_k24_no_space_row_covers(tmp_path, capsys):   # kills a1-pipe-space
    md = _table(LESS) + f"|{GONE}|KILLED|\n"
    assert _check(tmp_path, capsys, md) == (0, [*P1, _check_line(45, 0, 0)])


O5, R5 = "## Test output (pasted, not summarized)\n", "## Test output (round 2, pasted)\n"
O6, R6 = "## Tests re-run (output)\n", "## Tests re-run (round 2)\n"
MISS_GONE = (1, [*P1, f"MISSING {GONE}", _check_line(45, 1, 0)])
ALL_COVERED = (0, [*P1, _check_line(45, 0, 0)])
B1 = {
    "i": (O5 + _table(P1_KEYS, ["fx/cmp@+99.1:gt"]) + R5 + _table(LESS), MISS_GONE),
    "i-06": (O6 + _table(P1_KEYS, ["fx/cmp@+99.1:gt"]) + R6 + _table(LESS), MISS_GONE),
    "ii": (O6 + R6 + _table(P1_KEYS[:20]) + "### more\n" + _table(P1_KEYS[20:]), ALL_COVERED),
    "iii": (O5 + _table(LESS) + f"equivalent: {GONE} r\n" + R5 + _table(LESS), MISS_GONE),
    "iii-b": (O5 + _table(LESS) + R5 + _table(LESS) + f"equivalent: {GONE} r\n", ALL_COVERED),
    "iv": (O5 + _table(LESS) + "## Deviations from plan\n" + f"| {GONE} | KILLED |\n", MISS_GONE),
    "v-fence": ("## Test output (x)\n" + _table(P1_KEYS) + "```\n## Test output (round 9)\n```\n", ALL_COVERED),
    "v-indent": ("## Test output (x)\n" + _table(P1_KEYS) + "  ## Test output (round 9)\n", ALL_COVERED),
    "vi": (_table(LESS) + "## Deviations from plan\n" + f"| {GONE} | KILLED |\n", ALL_COVERED),
    "vii": (O5 + _table(LESS) + f"| {GONE} | SURVIVED |\n", ALL_COVERED),
    "viii": (O5 + _table(P1_KEYS) + R5 + "No table this round.\n",
             (1, [*P1, *[f"MISSING {k}" for k in P1_KEYS], _check_line(45, 45, 0)])),
    "ix-outputs": ("## Test output (x)\n" + _table(LESS) + "## Test outputs (notes)\n" + _table(P1_KEYS),
                   MISS_GONE),   # kills x1
    "x-key-first": (O5 + f"| {GONE} | KILLED |\n" + _table(LESS), ALL_COVERED),   # kills x2
}


@pytest.mark.parametrize("case", list(B1))
def test_b1_round_scope(tmp_path, capsys, case):
    md, want = B1[case]
    assert _check(tmp_path, capsys, md) == want
