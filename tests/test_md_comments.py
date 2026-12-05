"""Item 139 (RI-017): every HTML comment in the shared rule and log markdown files is closed.

Rule: the CommonMark 0.31.2 §4.6 / GFM 0.29 type 2 HTML block rule (https://spec.commonmark.org/0.31.2/,
https://github.github.com/gfm/). A line that begins, after up to three spaces of indentation, with `<!--`
starts a block that ends at the first line containing `-->` (the start line included). With no such line
the block runs to the last line of the document, so every later line is hidden from the person on GitHub.

Scanner (comment_scan). Lines are split on LF only (CommonMark §2.1 line endings after _read's newline
normalisation; never str.splitlines, which also splits on form feed, U+2028 and others):
  (i)   outside a comment, code fences are tracked (check_pipeline.FENCE_OPEN, no backtick in a backtick
        info string; the closer rule of check_pipeline._md_lines) and fenced lines are skipped; an
        unclosed fence runs to the end of the file;
  (ii)  outside a fence and a comment, OPENER (0-3 spaces then `<!--`, .match) opens a comment at column p;
  (iii) the closer is the first `-->` at index >= p+2 on the opener line (so `<!-->` and `<!--->` close on
        their own line), else the first later line holding `-->`; inside a comment fence lines are text,
        and a `-->` inside backticks still closes it (HTML block lines are raw, not parsed for code spans);
  (iv)  a `<!--` before the closer (index >= p+4 on the opener line, anywhere on later lines) is NESTED;
  (v)   after a closer, the rest of that line is scanned again for `<!--`, which opens a comment the same way;
  (vi)  no closer is UNCLOSED at the opener line, hiding it to the last line.
Problems are sorted by (line, kind), so the first problem is the earliest line.

Strict choices (they fail closed; they follow the request's rule "closed by `-->` before the next `<!--`",
they are not renderer claims): NESTED (comments do not nest) and (v) the reopen rescan. In CommonMark the
rest of a closer line stays in the same raw HTML block; whether GitHub then hides later text is not
measured.

Not checked (pinned as today's behaviour by test_scan_fixture): a mid-line `<!--` (GFM shows an unclosed
inline one as text), `- <!--` and `> <!--` (container blocks), and a stray `-->`. Reported anyway (fail
closed): a 1-3 space opener under a list item, and a line-start `<!--` inside a type 1, 6 or 7 HTML block
(e.g. on the line after a `<div>` line), which CommonMark treats as part of that block.

BOM: one leading U+FEFF is dropped before splitting (cmark-gfm blocks.c S_process_line skips a UTF-8 BOM
on the first line), so a file starting with BOM + `<!--` is checked; line numbers are unchanged.

Scope (scope_files): logs/recurring-issues.md, templates/*.md, .claude/agents/*.md, .claude/commands/*.md,
each read through check_pipeline._read. Never an rglob over .claude: Claude Code puts worktrees under
.claude/worktrees/<name>/, so an rglob would scan other checkouts. test_claude_md_dirs_in_scope fails when a
new .claude/<dir>/*.md appears, until its scope is decided. An unreadable file, an empty glob, a missing
recurring-issues.md or a missing fixture is a failure with its reason, never "no comments" or a skip.
Known gap: work/ and logs/audit/ are out of scope (item 139 step 9), and check_pipeline._md_lines drops
comments before it tracks fences (the item 077 gap, check_pipeline L357-360).
"""
import importlib.util
import re

import pytest

from conftest import REPO

_spec = importlib.util.spec_from_file_location("check_pipeline_139", REPO / "scripts" / "check_pipeline.py")
cp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cp)

OPENER = re.compile(r" {0,3}<!--")          # .match only
HEADING = re.compile(r"## RI-\d{3}:")       # .match only
TEMPLATE_HEADING = "## RI-<NNN>: <short name>"
SCOPE_DIRS = ("templates", ".claude/agents", ".claude/commands")
RI = "logs/recurring-issues.md"
FIXTURE = REPO / "tests" / "md_comment_fixture_8c9d8b3_recurring_issues.md"   # git show 8c9d8b3:logs/recurring-issues.md
FIXTURE_NAME = "logs/recurring-issues.md@8c9d8b3"
FIXTURE_LINES = 175                          # wc -l of the stored fixture (05 gate)


def _lines(text):
    """The text's lines, split on LF only; one leading U+FEFF dropped; a final empty element dropped."""
    text = text[1:] if text.startswith("﻿") else text
    lines = text.split("\n")
    if lines[-1] == "":
        lines.pop()
    return lines


def comment_scan(text):
    """(problems, comment_lines, openers) for a markdown text (rules (i)-(vi) in the module docstring).
    problems: sorted [(line, "UNCLOSED", last line) or (line, "NESTED", line)]; comment_lines: the set of
    line numbers from each opener to its closer (to the last line when unclosed); openers: comments opened."""
    lines = _lines(text)
    problems, comment_lines, openers = [], set(), 0
    fence, start, pos, nest = None, None, 0, 0
    for n, line in enumerate(lines, 1):
        if fence is not None:
            if re.fullmatch(rf" {{0,3}}{re.escape(fence[0])}{{{fence[1]},}}[ \t]*", line):
                fence = None
            continue
        if start is None:
            m = cp.FENCE_OPEN.fullmatch(line)
            if m and not (m[1][0] == "`" and "`" in m[2]):
                fence = (m[1][0], len(m[1]))
                continue
            m = OPENER.match(line)
            if not m:
                continue
            start, openers, pos, nest = n, openers + 1, m.end() - 2, m.end()
        else:
            pos, nest = 0, 0
        while start is not None:
            close = line.find("-->", pos)
            end = len(line) if close == -1 else close
            k = line.find("<!--", nest)
            while k != -1 and k < end:
                problems.append((n, "NESTED", n))
                k = line.find("<!--", k + 4)
            if close == -1:
                break
            comment_lines.update(range(start, n + 1))
            start = None
            k = line.find("<!--", close + 3)
            if k != -1:
                start, openers, pos, nest = n, openers + 1, k + 2, k + 4
    if start is not None:
        problems.append((start, "UNCLOSED", len(lines)))
        comment_lines.update(range(start, len(lines) + 1))
    return sorted(problems), comment_lines, openers


def message(name, problem):
    """The failure text for one comment_scan problem in the file shown as name."""
    n, kind, end = problem
    if kind == "UNCLOSED":
        return f"{name}:{n} <!-- never closed; hides L{n}-L{end}"
    return f"{name}:{n} <!-- inside an open comment (comments do not nest)"


def hidden_headings(text, comment_lines):
    """(visible, hidden): line numbers of the `## RI-NNN:` heading lines outside and inside comment_lines."""
    rows = [n for n, line in enumerate(_lines(text), 1) if HEADING.match(line)]
    return [n for n in rows if n not in comment_lines], [n for n in rows if n in comment_lines]


def scope_files(root):
    """(files, problems): the scoped markdown files under root, and a reason for each absent input."""
    files, problems = [], []
    ri = root / RI
    if ri.is_file():
        files.append(ri)
    else:
        problems.append(f"missing: {RI}")
    for d in SCOPE_DIRS:
        found = sorted((root / d).glob("*.md"))
        if not found:
            problems.append(f"no files under {d}")
        files += found
    return files, problems


def scan_paths(paths, root):
    """(messages, openers) over paths; an unreadable file is a message with its reason, never skipped."""
    messages, openers = [], 0
    for p in paths:
        text, why = cp._read(p)
        if why:
            messages.append(f"{why} ({cp._UNREAD.get(cp._shown(p), '?')})")
            continue
        problems, _, n = comment_scan(text)
        openers += n
        messages += [message(p.relative_to(root).as_posix(), x) for x in problems]
    return messages, openers


def load_fixture(path):
    """(text, None), or (None, reason) when the fixture is missing or unreadable (never a skip)."""
    if not path.is_file():
        return None, f"fixture missing: {path}"
    text, why = cp._read(path)
    if why:
        return None, f"{why} ({cp._UNREAD.get(cp._shown(path), '?')})"
    return text, None


def _head_ri():
    text, why = cp._read(REPO / RI)
    assert why is None, why
    return text


def _scope_tree(root, skip=()):
    """A minimal valid scope under root (one 'ok' file per input), leaving out the inputs named in skip."""
    for rel in (RI, *(f"{d}/a.md" for d in SCOPE_DIRS)):
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if rel not in skip:
            path.write_text("ok\n", encoding="utf-8")


def test_repo_markdown_comments_closed():
    files, problems = scope_files(REPO)
    assert problems == []
    messages, openers = scan_paths(files, REPO)
    assert messages == [], "\n".join(messages)
    assert openers >= 11                     # 03 step 3: 10 template + 1 recurring-issues line-start openers


def test_scope_pins():
    files, problems = scope_files(REPO)
    assert problems == []
    assert REPO / RI in files
    for d, pin in (("templates", 8), (".claude/agents", 7), (".claude/commands", 2)):
        assert sum(p.parent == REPO / d for p in files) >= pin, d


def test_claude_md_dirs_in_scope():
    files, _ = scope_files(REPO)
    under_claude = {p for p in files if REPO / ".claude" in p.parents}
    assert set((REPO / ".claude").glob("*/*.md")) == under_claude


def test_scope_ignores_worktrees(tmp_path):
    _scope_tree(tmp_path)
    bad = tmp_path / ".claude" / "worktrees" / "x" / ".claude" / "agents" / "bad.md"
    bad.parent.mkdir(parents=True)
    bad.write_text("<!-- x\n", encoding="utf-8")
    files, problems = scope_files(tmp_path)
    assert problems == [] and bad not in files and len(files) == 4
    assert scan_paths(files, tmp_path) == ([], 0)


def test_ri_headings_visible():
    text = _head_ri()
    _, comment_lines, _ = comment_scan(text)
    visible, hidden = hidden_headings(text, comment_lines)
    assert hidden == [] and len(visible) >= 17   # 03 step 4: 18 `## RI-` lines minus the template line
    template = [n for n, line in enumerate(_lines(text), 1) if line == TEMPLATE_HEADING]
    assert template and all(n in comment_lines for n in template)


def test_hidden_heading_fixture():
    text = "<!--\n## RI-001: x\n"
    assert hidden_headings(text, comment_scan(text)[1]) == ([], [2])
    assert hidden_headings("x ## RI-001: y\n", set()) == ([], [])   # line-start headings only


def test_heading_after_code_span_closer():
    assert hidden_headings(CODE_SPAN_CLOSER, comment_scan(CODE_SPAN_CLOSER)[1]) == ([3], [])


def test_8c9d8b3_copy_fails_at_line_6():
    text, problem = load_fixture(FIXTURE)
    assert problem is None
    problems, comment_lines, _ = comment_scan(text)
    assert problems[0] == (6, "UNCLOSED", FIXTURE_LINES)
    assert message(FIXTURE_NAME, problems[0]).startswith(f"{FIXTURE_NAME}:6 ")
    assert hidden_headings(text, comment_lines)[1]


def test_closer_dropped_from_head_copy_hides_headings():
    # 2026-12-01 head: end = 186 (old L187, the backticked `-->` in RI-017), problems [], comment L6-L186
    # (181 lines), 17 of 17 headings hidden. The scan alone does not catch this shape here;
    # test_ri_headings_visible does. Expected values are derived from the file, not literals (A1 edits it).
    lines = _lines(_head_ri())
    assert OPENER.match(lines[5]) and "-->" not in lines[5]   # the L6 opener, no same-line closer
    del lines[lines.index("-->")]                # synthetic: the head file with its first `-->` line removed
    text = "\n".join(lines) + "\n"
    end = next((k for k in range(7, len(lines) + 1) if "-->" in lines[k - 1]), None)   # independent closer
    problems, comment_lines, _ = comment_scan(text)
    if end is None:
        assert problems[0] == (6, "UNCLOSED", len(lines))
    else:
        assert all(p[0] != 6 for p in problems)
        assert set(range(6, end + 1)) <= comment_lines
    assert hidden_headings(text, comment_lines)[1]


SCAN_FIXTURES = {   # 03 Self-check rows; expected problems as comment_scan returns them
    "unclosed": ("a\nb\n<!-- x\nc\n", [(3, "UNCLOSED", 4)]),
    "three_space": ("   <!-- x\n", [(1, "UNCLOSED", 1)]),
    "four_space": ("    <!-- x\n", []),
    "tab": ("\t<!-- x\n", []),
    "short_gt": ("<!-->\n", []),
    "short_dash_gt": ("<!--->\n", []),
    "code_span_mid": ("x `<!--` y\n", []),
    "code_span_start": ("`<!--` here\n", []),
    "backtick_fence": ("```\n<!-- x\n```\nok\n", []),
    "tilde_fence": ("~~~\n<!-- x\n~~~\nok\n", []),
    "unclosed_fence": ("```\n<!-- x\n", []),
    "fence_in_comment": ("<!--\n```\n-->\nok\n", []),
    "nested_line": ("<!-- a\n<!-- b\n-->\nc\n", [(2, "NESTED", 2)]),
    "nested_inline": ("<!-- a <!-- b -->\n", [(1, "NESTED", 1)]),
    "reopen_unclosed": ("<!-- a -->x<!-- b\nc\n", [(1, "UNCLOSED", 2)]),
    "reopen_closed": ("<!-- a --> <!-- b -->\n", []),
    "lf_only_formfeed": ("a\x0cb\n<!--\n", [(2, "UNCLOSED", 2)]),
    "lf_only_after_multiline": ("<!-- a\nb\n-->\nc\n<!-- d\n", [(5, "UNCLOSED", 5)]),
    "daily_audit_shape": ("<!-- a\nb\nc\nd -->\nok\n", []),
    "bom_unclosed": ("﻿<!-- x\nb\n", [(1, "UNCLOSED", 2)]),
    "not_checked_midline": ("see <!-- x\n", []),
    "not_checked_list": ("- <!-- x\n", []),
    "not_checked_quote": ("> <!-- x\n", []),
    "stray_closer": ("a -->\n", []),
    "not_checked_after_div": ("<div>\n<!-- x\n", [(2, "UNCLOSED", 2)]),
    "sorted_first": ("<!-- a\n<!-- b\n", [(1, "UNCLOSED", 2), (2, "NESTED", 2)]),
    "closer_in_code_span": ("<!-- a\nx `-->` y\n## RI-001: z\n", []),   # raw HTML block: backticks do not count
    # mutant-row fixtures (05 Deviations): fence open/close edges, BOM only at offset 0
    "fence_closer_with_text": ("```\n```x\n<!-- y\n", []),
    "fence_midline_not_opener": ("x ```\n<!-- y\n", [(2, "UNCLOSED", 2)]),
    "backtick_info_backtick": ("```a`\n<!-- x\n", [(2, "UNCLOSED", 2)]),
    "tilde_info_backtick": ("~~~a`\n<!-- x\n", []),
    "short_closer_in_long_fence": ("````\n```\n<!-- x\n````\n", []),
    "tilde_fence_then_opener": ("~~~\n~~~\n<!-- x\n", [(3, "UNCLOSED", 3)]),
    "lf_then_bom": ("\n\ufeff\n<!-- x\n", [(3, "UNCLOSED", 3)]),
}
CODE_SPAN_CLOSER = SCAN_FIXTURES["closer_in_code_span"][0]


@pytest.mark.parametrize("text,expected", SCAN_FIXTURES.values(), ids=SCAN_FIXTURES.keys())
def test_scan_fixture(text, expected):
    assert comment_scan(text)[0] == expected


def test_message_format():
    assert message("f.md", (3, "UNCLOSED", 9)) == "f.md:3 <!-- never closed; hides L3-L9"
    assert message("f.md", (2, "NESTED", 2)) == "f.md:2 <!-- inside an open comment (comments do not nest)"


def test_scan_paths_reports_every_file(tmp_path):
    a, b = tmp_path / "a.md", tmp_path / "b.md"
    a.write_text("<!-- x\n", encoding="utf-8")
    b.write_text("ok\n", encoding="utf-8")
    assert scan_paths([a, b], tmp_path) == (["a.md:1 <!-- never closed; hides L1-L1"], 1)


def _unreadable(tmp_path):
    bad = tmp_path / "bad.md"
    bad.write_bytes(b"<!-- \xff\n")
    return scan_paths([bad], tmp_path)[0], [f"{bad.as_posix()} unreadable (not UTF-8 at byte 5)"]


def _empty_dir(tmp_path):
    _scope_tree(tmp_path, skip=(".claude/commands/a.md",))
    return scope_files(tmp_path)[1], ["no files under .claude/commands"]


def _no_ri_file(tmp_path):
    _scope_tree(tmp_path, skip=(RI,))
    return scope_files(tmp_path)[1], [f"missing: {RI}"]


def _fixture_missing(tmp_path):
    path = tmp_path / "none.md"
    return list(load_fixture(path)), [None, f"fixture missing: {path}"]


MISSING = {"unreadable": _unreadable, "empty_dir": _empty_dir, "no_ri_file": _no_ri_file,
           "fixture_missing": _fixture_missing}


@pytest.mark.parametrize("case", MISSING.values(), ids=MISSING.keys())
def test_missing_inputs(case, tmp_path):
    got, expected = case(tmp_path)
    assert got == expected
