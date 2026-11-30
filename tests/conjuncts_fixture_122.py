import re
MUTANT_ROWS_VALUE = re.compile(r"[1-9][0-9]*|none \(.*\S.*\)")
ROWS_LINE = re.compile(r"ROWS ([0-9]+)(?: .*)?")
TABLE_DELIM = re.compile(r"\|(?:\s*:?-+:?\s*\|)+\s*")


def mutant_rows_problems(text, step):
    """Item 122 (RI-006): the entries for the `Mutant rows:` markers of a 05/06 text, [] when good. Lines are
    _md_lines rows (HTML comments dropped). A marker is an "out" line starting at column 0 with `Mutant rows:`;
    its value (the rest, stripped) must fullmatch MUTANT_ROWS_VALUE (a count or `none (<reason>)`). No marker,
    or a bad value, returns only those entries. A `none` marker with any other marker or any ROWS line is one
    entry. Each count marker (ordinal i, 1-based over the count markers) must be followed, after blank "out"
    lines, by a table: an "out" `|` header line, a TABLE_DELIM row, the body (consecutive "out" `|` lines), then
    a blank line or the end of the file; the body has as many rows as the count, and their first cells (split
    on `|` not preceded by `\\`) are distinct. ROWS lines are "in" lines whose stripped text fullmatches
    ROWS_LINE; there must be one per count marker, paired in file order, with equal numbers (int compare).
    Known gaps: header and delimiter cell counts are not compared (GFM Example 203: such a table renders as a
    paragraph); this is a consistency check of marker, table and ROWS, not proof the runner printed the line
    (02 AGAINST 1); BUILD (the unmutated run) is never a row, by the agent text, not by this check."""
    rows = _md_lines(text)[0]
    markers = [(j, line[len("Mutant rows:"):].strip()) for j, (line, state) in enumerate(rows)
               if state == "out" and line.startswith("Mutant rows:")]
    if not markers:
        return [f"{step} has no 'Mutant rows:' line (item 122)"]
    bad = [f"{step} 'Mutant rows:' value '{v}' is not a count or none (<reason>) (item 122)"
           for _, v in markers if not MUTANT_ROWS_VALUE.fullmatch(v)]
    if bad:
        return bad
    found = [int(m[1]) for line, state in rows if state == "in" and (m := ROWS_LINE.fullmatch(line.strip()))]
    counts = [(j, int(v)) for j, v in markers if not v.startswith("none")]
    if len(counts) < len(markers) and (len(markers) > 1 or found):
        return [f"{step} has 'Mutant rows: none' and mutant rows (item 122)"]
    out = []
    for i, (j, n) in enumerate(counts, 1):
        k = j + 1
        while k < len(rows) and rows[k][1] == "out" and not rows[k][0].strip():
            k += 1
        table = (k + 1 < len(rows) and rows[k][1] == "out" and rows[k][0].startswith("|")
                 and rows[k + 1][1] == "out" and TABLE_DELIM.fullmatch(rows[k + 1][0]))
        body = []
        if table:
            k += 2
            while k < len(rows) and rows[k][1] == "out" and rows[k][0].startswith("|"):
                body.append(rows[k][0])
                k += 1
        if not table or not (k == len(rows) or (rows[k][1] == "out" and not rows[k][0].strip())):
            out.append(f"{step} 'Mutant rows: {n}' (marker {i}) is not followed by a table (item 122)")
            continue
        if len(body) != n:
            out.append(f"{step} 'Mutant rows: {n}' (marker {i}), table has {len(body)} body rows (item 122)")
        ids = [re.split(r"(?<!\\)\|", r)[1].strip() for r in body]   # a body row starts with `|`: >= 2 parts
        twice = sorted({x for x in ids if ids.count(x) > 1})
        if twice:
            out.append(f"{step} table under marker {i} repeats id(s) {', '.join(twice)} (item 122)")
    if len(counts) != len(found):
        out.append(f"{step} has {len(counts)} 'Mutant rows:' count line(s) and {len(found)} fenced ROWS line(s) "
                   f"(item 122)")
    else:
        out += [f"{step} 'Mutant rows: {n}' (marker {i}) but ROWS line {i} says {r} (item 122)"
                for i, ((_, n), r) in enumerate(zip(counts, found), 1) if n != r]
    return out
