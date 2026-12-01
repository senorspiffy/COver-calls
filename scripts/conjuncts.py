#!/usr/bin/env python3
"""Item 125 (RI-010): list the conjunct keys of one top-level function and check that md tables cover them.

Usage: python3 scripts/conjuncts.py <file> <function> [--lines A-B] [--check <md> ...]

Written for python3.10+ (ast end positions and get_source_segment are 3.8+). Checked on 3.11 and 3.13 only
(python3.10 is not installed here, RI-008).

Rules (work/125/03 rules a-h, with 04's changes C1-C6):
a. <file> is read as bytes and decoded as strict UTF-8, parsed with ast.parse, and <function> is a
   top-level FunctionDef/AsyncFunctionDef (module body only). Errors: `ERROR unreadable: <file> (<detail>)`
   (detail `not UTF-8 at byte <n>` or the exception class name), `ERROR syntax: <file> line <n>`,
   `ERROR not found: <function>`, `ERROR ambiguous: <function> (<n> defs)`.
b. Only the function body is walked (never decorators or argument defaults), nested nodes included. With
   `--lines A-B` (absolute file lines, A <= B) only nodes whose lineno is in [A, B]. No key line at all (body
   plus regex; NOT LISTED nodes do not count, C5) is `ERROR empty window: lines A-B in <function>`; with no
   --lines the window named is the def's own lines. A malformed value is `ERROR bad --lines: <v>`.
c. Body keys, one per (node, op): c1 `opnd` each BoolOp value, `drop`; c2 `and`/`or` each BoolOp, `swap`;
   c3 `not` each UnaryOp(Not), `drop`; c4 `call`: zero-argument .strip/.lstrip/.rstrip `drop`, int/str/float
   with one positional and no keywords `drop`, .fullmatch/.match/.search `to-<each other one>` (order
   fullmatch, match, search), .startswith `lstrip`, .endswith `rstrip`; c5 `cmp` one item per Compare
   operator, ops from T1 (== and != get only ne/eq when an adjacent operand is a str Constant). c6 every
   other Call, every Subscript, BinOp, AugAssign and int/float Constant (not bool) is counted on a
   `NOT LISTED <kind> <n>` line, 0 included. c7 (item 125 round 2 plan, A1 F-A) `test` each If/While/
   IfExp/Assert test, each comprehension `if` and each match_case guard that is not None, `negate` (the
   mutant `if T:` -> `if not T:`); the window applies to the test node. A test that is already keyed
   (BoolOp, Compare, not, listed Call) gets no `test` key; its own keys are its mutants. A test's own
   NOT LISTED count is unchanged (`if xs[0]:` counts one subscript and gets a `test` key).
d. Regex sources, from calls in the window, in first-use order. d1 `<Name>.<m>(...)`, m in D1_METHODS, Name
   assigned at module level (ast.Assign/AnnAssign target): assigned more than once is np `assigned <n> times
   at module level`; one `re.compile(<str literal>)` is parsed (loc <Name>); a non-literal argument or a
   flags argument is np; anything else is not a regex and is skipped. A Name with no module-level
   assignment is skipped (an import is not an assignment). d2 `re.<fn>(<arg0>, ...)`, fn in D2_LIMIT: arg0
   must be a str Constant and there must be no flags argument (a `flags=` or `**` keyword, a starred
   argument, or more positionals than D2_LIMIT[fn]); loc `+<call line - def line>`.
e. Tokenizer (T2): literal runs (plain chars and `\\X` for non-alphanumeric X; a quantified char is its own
   atom) `drop`; `.` `drop`; `\\d \\D \\s \\S \\w \\W` and `[...]`/`[^...]` `drop`, `widen`; groups `(...)`,
   `(?:...)` `drop`, contents too; lookbehinds `(?<!...)`, `(?<=...)` `drop`, contents too; each branch of
   an alternation with >= 2 branches `drop`; a single `*`, `+`, `?` on an atom adds QC ops (star, plus, opt,
   skipping the current one). Anything else (`{`, `}`, `^`, `$`, `]` outside a class, a class starting
   with `]` or holding `[`, alphanumeric escapes, `(?` openers other than the four above, lazy/possessive
   quantifiers, a quantified lookbehind, nothing to quantify, an empty branch, an unclosed group or class)
   makes the whole pattern one `np@<loc>.<ord>:hand` key `<pattern> (<construct> at <offset>)`; an empty
   branch at the end of the pattern names `end` as its construct.
f. Key `<function>/<kind>@<loc>.<ord>:<op>` (C1). Body loc `+<node lineno - def lineno>`. ord is 1-based per
   (kind, loc), so two sources on one line keep counting. Body items sort by (lineno, col_offset,
   -end_lineno, -end_col_offset, kind rank opnd, and, or, not, cmp, call, test) (C3); atoms by (offset, -length,
   outer first). KEY_RE is used with fullmatch only.
g. Output, built whole before anything is printed (C6): `<key> <segment>` per key (body first, then regex
   sources), segments with each `\\s*\\n\\s*` run replaced by one space (C2); then the five NOT LISTED lines,
   then `CONJUNCTS <n>`. A None segment is `ERROR no source segment: line <n>`. Any ERROR is the only line
   printed, exit 2.
h. `--check <md>` (repeatable, pooled): line states from check_pipeline's _md_lines. Per md (item 133): if
   any column-0 "out" line matches a check_pipeline RUN_HEADING value (`## Test output`, `## Tests re-run`),
   only the rows after the last such opener, up to the next `# `/`## ` "out" line, are read (`### ` does not
   close); rows and `equivalent:` lines elsewhere in that md neither cover nor count as UNKNOWN, so each
   round's run section must repeat the full mutant table and any `equivalent:` lines. An md with no opener is
   read whole. A key is covered by an "out" line starting with `|` (with or without a space after it) whose
   first cell fullmatches KEY_RE, or an "out" line that fullmatches `equivalent: <key> <reason>` (column 0,
   non-blank reason). Keys with another function prefix neither cover nor count as UNKNOWN (C1). Output
   after CONJUNCTS: `MISSING <key>` in key order, `UNKNOWN <key>` in md order (first sight), then
   `CHECK <c> of <n> listed covered, <m> missing, <u> unknown`; exit 1 if m + u > 0, else 0. An unreadable
   md is `ERROR unreadable: <md> (<detail>)`.

Known gaps: a row's outcome (KILLED or SURVIVED) is not checked; NOT LISTED kinds are counted, not mapped;
with --lines, rows for the same function's keys outside the window are UNKNOWN, so name one window per
function per 05; two files with one function name share a key prefix; a regex reached through anything
but a module Name or `re.<fn>` (an attribute, a local variable) is not parsed; running the lister is a
duty in the template and agent text, not a check_pipeline rule (RI-010 limit, follow-up F-1); an md with no
run heading is read whole, so a non-template md is not round-scoped (item 133).
"""
import argparse
import ast
import re
import sys
from collections import Counter
from pathlib import Path

KEY_RE = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)/(opnd|and|or|not|cmp|call|re|np|test)@(\+[0-9]+|[A-Za-z_][A-Za-z0-9_]*)"
                    r"\.[1-9][0-9]*:[a-z][a-z-]*")               # .fullmatch only (RI-012)
EQUIV_RE = re.compile(r"equivalent: (" + KEY_RE.pattern + r") (.*\S.*)")
WINDOW_RE = re.compile(r"([1-9][0-9]*)-([1-9][0-9]*)")
COLLAPSE = re.compile(r"\s*\n\s*")                                # C2: a multi-line segment is one line
KINDS = ("opnd", "and", "or", "not", "cmp", "call", "test")        # C3 tie-break rank
NOT_LISTED = ("other-call", "subscript", "binop", "augassign", "int-constant")
STRIPS = ("strip", "lstrip", "rstrip")
CONVERSIONS = ("int", "str", "float")
METHODS = ("fullmatch", "match", "search")
D1_METHODS = ("fullmatch", "match", "search", "split", "findall", "finditer", "sub", "subn")
D2_LIMIT = {"compile": 1, "fullmatch": 2, "match": 2, "search": 2, "findall": 2, "finditer": 2, "split": 3,
            "sub": 4, "subn": 4}                                  # non-flag positionals per re function
T1 = {ast.Lt: ("le", "ge"), ast.LtE: ("lt", "gt"), ast.Gt: ("ge", "le"), ast.GtE: ("gt", "lt"),
      ast.Eq: ("ne", "le", "ge"), ast.NotEq: ("eq", "lt", "gt"), ast.Is: ("is-not",), ast.IsNot: ("is",),
      ast.In: ("not-in",), ast.NotIn: ("in",)}
QC = (("*", "star"), ("+", "plus"), ("?", "opt"))


class Error(Exception):
    """One `ERROR <text>` line, exit 2."""


class _NP(Exception):
    """A pattern construct outside the T2 subset: (construct text, offset)."""


def _read(path):
    """(text, None), or (None, detail): `not UTF-8 at byte <n>` or the exception class name (item 089)."""
    try:
        return Path(path).read_bytes().decode("utf-8"), None
    except UnicodeDecodeError as err:
        return None, f"not UTF-8 at byte {err.start}"
    except OSError as err:
        return None, type(err).__name__


def _need(path):
    text, detail = _read(path)
    if detail is not None:
        raise Error(f"unreadable: {path} ({detail})")
    return text


def _pipeline():
    """scripts/check_pipeline.py as a module, imported the way check_handoff.py _pipeline() does."""
    here = str(Path(__file__).resolve().parent)
    if here not in sys.path:
        sys.path.insert(0, here)
    import check_pipeline
    return check_pipeline


def find_function(tree, name):
    """Rule a: the one top-level def named `name`."""
    found = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == name]
    if not found:
        raise Error(f"not found: {name}")
    if len(found) > 1:
        raise Error(f"ambiguous: {name} ({len(found)} defs)")
    return found[0]


def parse_window(value):
    """Rule b: (A, B) from `A-B` with 1 <= A <= B."""
    m = WINDOW_RE.fullmatch(value)
    if not m or int(m[1]) > int(m[2]):
        raise Error(f"bad --lines: {value}")
    return int(m[1]), int(m[2])


def _in(node, window):
    return window is None or window[0] <= node.lineno <= window[1]


def _call_ops(node):
    """Rule c4: the ops of a listed Call, or None (an other-call)."""
    f, args, kw = node.func, node.args, node.keywords
    if isinstance(f, ast.Attribute):
        if f.attr in STRIPS and not args and not kw:
            return ("drop",)
        if f.attr in METHODS:
            return tuple(f"to-{m}" for m in METHODS if m != f.attr)
        if f.attr == "startswith":
            return ("lstrip",)
        if f.attr == "endswith":
            return ("rstrip",)
    elif (isinstance(f, ast.Name) and f.id in CONVERSIONS and len(args) == 1 and not kw
          and not isinstance(args[0], ast.Starred)):
        return ("drop",)
    return None


def _tests(node):
    """Rule c7: the test expressions `node` holds (If/While/IfExp/Assert test, comprehension ifs, match guard)."""
    if isinstance(node, (ast.If, ast.While, ast.IfExp, ast.Assert)):
        return [node.test]
    if isinstance(node, ast.comprehension):
        return node.ifs
    if isinstance(node, ast.match_case) and node.guard is not None:
        return [node.guard]
    return []


def _keyed(t):
    """Rule c7: a test that already has keys of its own (BoolOp, Compare, not, listed Call)."""
    return (isinstance(t, (ast.BoolOp, ast.Compare)) or (isinstance(t, ast.UnaryOp) and isinstance(t.op, ast.Not))
            or (isinstance(t, ast.Call) and _call_ops(t) is not None))


def _is_str(node):
    return isinstance(node, ast.Constant) and isinstance(node.value, str)


def _cmp_ops(node):
    """Rule c5 / T1: one ops tuple per operator of a Compare, in operator order."""
    sides = [node.left, *node.comparators]
    for i, op in enumerate(node.ops):
        ops = T1[type(op)]
        if isinstance(op, (ast.Eq, ast.NotEq)) and (_is_str(sides[i]) or _is_str(sides[i + 1])):
            ops = ops[:1]
        yield ops


def body_items(func, window):
    """Rules b, c (c1-c7): ([(node, kind, ops)], NOT LISTED counts) for the body nodes in the window."""
    items, counts = [], Counter({k: 0 for k in NOT_LISTED})
    for stmt in func.body:
        for node in ast.walk(stmt):
            if isinstance(node, ast.BoolOp):
                items += [(v, "opnd", ("drop",)) for v in node.values if _in(v, window)]
            items += [(t, "test", ("negate",)) for t in _tests(node) if not _keyed(t) and _in(t, window)]
            if not isinstance(node, (ast.expr, ast.stmt)) or not _in(node, window):
                continue
            if isinstance(node, ast.BoolOp):
                items.append((node, "and" if isinstance(node.op, ast.And) else "or", ("swap",)))
            elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
                items.append((node, "not", ("drop",)))
            elif isinstance(node, ast.Compare):
                items += [(node, "cmp", ops) for ops in _cmp_ops(node)]
            elif isinstance(node, ast.Call):
                ops = _call_ops(node)
                if ops is None:
                    counts["other-call"] += 1
                else:
                    items.append((node, "call", ops))
            elif isinstance(node, ast.Subscript):
                counts["subscript"] += 1
            elif isinstance(node, ast.BinOp):
                counts["binop"] += 1
            elif isinstance(node, ast.AugAssign):
                counts["augassign"] += 1
            elif isinstance(node, ast.Constant) and type(node.value) in (int, float):
                counts["int-constant"] += 1
    return items, counts


def _pos(node):
    """Sort position (lineno, col, -end_lineno, -end_col); a node with no end position is an ERROR."""
    if node.end_lineno is None or node.end_col_offset is None:
        raise Error(f"no source segment: line {node.lineno}")
    return node.lineno, node.col_offset, -node.end_lineno, -node.end_col_offset


def _literal(call, fn):
    """Rules d1, d2: (pattern, None) or (None, np reason) for a `re.<fn>(...)` call."""
    args = call.args
    if not args or not _is_str(args[0]):
        return None, f"re.{fn} argument is not a str literal"
    if (len(args) > D2_LIMIT[fn] or any(isinstance(a, ast.Starred) for a in args)
            or any(k.arg in ("flags", None) for k in call.keywords)):
        return None, f"re.{fn} has a flags argument"
    return args[0].value, None


def _is_re_call(node):
    f = getattr(node, "func", None)
    return (isinstance(node, ast.Call) and isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name)
            and f.value.id == "re" and f.attr in D2_LIMIT)


def regex_sources(module, func, window):
    """Rule d: [(loc, pattern, np reason)] in first-use order; exactly one of pattern and reason is None."""
    assigned = {}
    for st in module.body:
        targets = st.targets if isinstance(st, ast.Assign) else [st.target] if isinstance(st, ast.AnnAssign) else []
        for t in targets:
            if isinstance(t, ast.Name):
                assigned.setdefault(t.id, []).append(st.value)
    calls = sorted((n for st in func.body for n in ast.walk(st) if isinstance(n, ast.Call) and _in(n, window)),
                   key=_pos)
    out, seen = [], set()
    for call in calls:
        f = call.func
        if not (isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name)):
            continue
        name = f.value.id
        if name in assigned and f.attr in D1_METHODS:
            if name in seen:
                continue
            seen.add(name)
            values = assigned[name]
            if len(values) > 1:
                out.append((name, None, f"assigned {len(values)} times at module level"))
            elif _is_re_call(values[0]) and values[0].func.attr == "compile":
                out.append((name, *_literal(values[0], "compile")))
        elif name == "re" and f.attr in D2_LIMIT and name not in assigned:
            out.append((f"+{call.lineno - func.lineno}", *_literal(call, f.attr)))
    return out


def _class_end(p, i):
    """The offset after the `]` closing the class that opens at p[i]."""
    j = i + 1
    if j < len(p) and p[j] == "^":
        j += 1
    if j < len(p) and p[j] == "]":
        raise _NP("]", j)
    while j < len(p) and p[j] != "]":
        if p[j] == "[":
            raise _NP("[", j)
        j += 2 if p[j] == "\\" else 1
    if j >= len(p):
        raise _NP("[", i)
    return j + 1


def _seq(p, i, depth, atoms):
    """One branch from p[i] up to `|`, `)` or the end; returns the end offset."""
    run = None
    while i < len(p) and p[i] not in "|)":
        start, c = i, p[i]
        if c == "\\":
            if i + 1 >= len(p):
                raise _NP("\\", i)
            e = p[i + 1]
            if e in "dDsSwW":
                kind = "class"
            elif e.isascii() and e.isalnum():
                raise _NP(p[i:i + 2], i)
            else:
                kind = "lit"
            i += 2
        elif c == ".":
            kind, i = "dot", i + 1
        elif c == "[":
            kind, i = "class", _class_end(p, i)
        elif c == "(":
            if p.startswith("(?:", i):
                kind, inner = "group", i + 3
            elif p.startswith("(?<!", i) or p.startswith("(?<=", i):
                kind, inner = "look", i + 4
            elif p.startswith("(?", i):
                raise _NP(p[i:i + 3], i)
            else:
                kind, inner = "group", i + 1
            j = _alt(p, inner, depth + 1, atoms)
            if j >= len(p) or p[j] != ")":
                raise _NP("(", start)
            i = j + 1
        elif c in "*+?{}^$]":
            raise _NP(c, i)
        else:
            kind, i = "lit", i + 1
        q = None
        if i < len(p) and p[i] in "*+?":
            if i + 1 < len(p) and p[i + 1] in "?+":
                raise _NP(p[i:i + 2], i)
            if kind == "look":
                raise _NP(p[i], i)
            q, i = p[i], i + 1
        if kind == "lit" and q is None:
            run = (start if run is None else run[0], i)
            continue
        if run is not None:
            atoms.append((run[0], p[run[0]:run[1]], ("drop",), depth))
            run = None
        ops = ("drop",) + (("widen",) if kind == "class" else ())
        ops += tuple(name for ch, name in QC if q is not None and ch != q)
        atoms.append((start, p[start:i], ops, depth))
    if run is not None:
        atoms.append((run[0], p[run[0]:run[1]], ("drop",), depth))
    return i


def _alt(p, i, depth, atoms):
    """Branches from p[i] up to an unmatched `)` or the end; returns the end offset."""
    branches = []
    while True:
        j = _seq(p, i, depth + 1, atoms)
        if j == i:
            raise _NP(p[i] if i < len(p) else "end", i)
        branches.append((i, j))
        if j < len(p) and p[j] == "|":
            i = j + 1
            continue
        break
    if len(branches) > 1:
        atoms += [(a, p[a:b], ("drop",), depth) for a, b in branches]
    return j


def tokenize_pattern(pattern):
    """Rule e / T2: ([(text, ops)] sorted by (offset, -length, outer first), None) or (None, (construct, offset))."""
    atoms = []
    try:
        end = _alt(pattern, 0, 0, atoms)
        if end != len(pattern):
            raise _NP(pattern[end], end)
    except _NP as np:
        return None, np.args
    atoms.sort(key=lambda a: (a[0], -len(a[1]), a[3]))
    return [(text, ops) for _, text, ops, _ in atoms], None


def keys(func_name, func, items, sources):
    """Rule f: [(key, node or segment text)] in output order (body by C3 sort, then regex sources)."""
    ords, out = Counter(), []

    def add(kind, loc, ops, seg):
        ords[(kind, loc)] += 1
        out.extend((f"{func_name}/{kind}@{loc}.{ords[(kind, loc)]}:{op}", seg) for op in ops)

    for node, kind, ops in sorted(items, key=lambda it: (*_pos(it[0]), KINDS.index(it[1]))):
        add(kind, f"+{node.lineno - func.lineno}", ops, node)
    for loc, pattern, reason in sources:
        atoms, np = (None, None) if pattern is None else tokenize_pattern(pattern)
        if reason is not None:
            add("np", loc, ("hand",), reason)
        elif np is not None:
            add("np", loc, ("hand",), f"{pattern} ({np[0]} at {np[1]})")
        else:
            for text, ops in atoms:
                add("re", loc, ops, text)
    return out


def render(pairs, source):
    """Rule g: one `<key> <segment>` line per pair; body segments from get_source_segment (C2 collapse)."""
    lines = []
    for key, seg in pairs:
        if isinstance(seg, ast.AST):
            text = ast.get_source_segment(source, seg)
            if text is None:
                raise Error(f"no source segment: line {seg.lineno}")
            seg = text
        lines.append(f"{key} {COLLAPSE.sub(' ', seg)}")
    return lines


def _last_run_rows(cp, rows):
    """Rule h (item 133): the rows of the last run section of one md, or all rows when the md has no opener."""
    opener = "|".join(f"(?:{h})" for h in cp.RUN_HEADING.values())
    starts = [i for i, (line, state) in enumerate(rows) if state == "out" and re.match(opener, line)]
    if not starts:
        return rows
    flags = cp._section_flags(rows, opener)
    return [r for i, (r, inside) in enumerate(zip(rows, flags)) if i > starts[-1] and inside]


def coverage(keys, func_name, md_texts):
    """Rule h: (missing keys in key order, unknown keys in md order) over the pooled md texts."""
    cp, listed, covered, unknown = _pipeline(), set(keys), set(), []
    for text in md_texts:
        for line, state in _last_run_rows(cp, cp._md_lines(text)[0]):
            if state != "out":
                continue
            m = EQUIV_RE.fullmatch(line)
            key = m[1] if m else re.split(r"(?<!\\)\|", line)[1].strip() if line.startswith("|") else ""
            k = KEY_RE.fullmatch(key)
            if not k or k[1] != func_name:
                continue
            if key in listed:
                covered.add(key)
            elif key not in unknown:
                unknown.append(key)
    return [k for k in keys if k not in covered], unknown


def run(path, name, lines_value, checks):
    """(output lines, exit code); raises Error for every rule-a/b/g/h error."""
    window = None if lines_value is None else parse_window(lines_value)
    source = _need(path)
    try:
        module = ast.parse(source)
    except (SyntaxError, ValueError) as err:
        line = getattr(err, "lineno", None)
        raise Error(f"syntax: {path} line {'n/a' if line is None else line}")
    func = find_function(module, name)
    items, counts = body_items(func, window)
    pairs = keys(name, func, items, regex_sources(module, func, window))
    if not pairs:
        a, b = window if window is not None else (func.lineno, func.end_lineno)
        raise Error(f"empty window: lines {a}-{b} in {name}")
    out = render(pairs, source)
    out += [f"NOT LISTED {k} {counts[k]}" for k in NOT_LISTED]
    out.append(f"CONJUNCTS {len(pairs)}")
    if not checks:
        return out, 0
    missing, unknown = coverage([k for k, _ in pairs], name, [_need(md) for md in checks])
    out += [f"MISSING {k}" for k in missing] + [f"UNKNOWN {k}" for k in unknown]
    out.append(f"CHECK {len(pairs) - len(missing)} of {len(pairs)} listed covered, {len(missing)} missing, "
               f"{len(unknown)} unknown")
    return out, 1 if missing or unknown else 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="conjuncts.py", description=__doc__.splitlines()[0])
    ap.add_argument("file")
    ap.add_argument("function")
    ap.add_argument("--lines", default=None)
    ap.add_argument("--check", action="append", default=[])
    args = ap.parse_args(argv)
    try:
        out, code = run(args.file, args.function, args.lines, args.check)
    except Error as err:
        out, code = [f"ERROR {err}"], 2
    print("\n".join(out))
    return code


if __name__ == "__main__":
    sys.exit(main())
