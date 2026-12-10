"""Recap branch check (item 129, RI-003): which NYSE trading days have a recap that is due and absent.

Read-only: it runs `git rev-parse` and `git ls-tree` on the recap ref and reads config/holidays.json through
ccbot.expiries; it writes no file and never reads a recap's text (names only).

Usage: python3 scripts/recap_check.py --ref <ref> [--now <ISO with offset>] [--repo <root>]

A recap for trading day D (Mon-Fri, not in config/holidays.json `holidays`; an `early_closes` day is a
trading day) is due at 05:30 America/New_York on D+1 (journal/RECAP_INSTRUCTIONS.md on the recap branch:
runs Tue-Sat, covers the previous trading day). Start = the earliest dated recap file on the ref.
The summary span runs from the first to the last expected day; start only bounds the candidates.
Candidates = trading days in [start, ET(now)]; expected = candidates with now >= due(D);
present = expected with a file; absent = expected without one (expected == present + absent);
not yet due = candidates with now < due(D); extra = file dates that are not candidates (not a trading day,
or after ET(now)); other = names that are not journal/recaps/<YYYY-MM-DD>.md.

Exit codes: 0 checked (absent days are for the person, not a repo error), 1 not checked (only the line
`RECAP: not checked (<reason>)` is printed, never `RECAP ABSENT: none`), 2 usage error.
"""
import argparse
import re
import subprocess
import sys
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from ccbot import expiries  # noqa: E402  (after the sys.path line, so the checkout's own ccbot is used)

NY = "America/New_York"
WEEKDAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
NAME = re.compile(r"(\d{4}-\d{2}-\d{2})\.md")
PREFIX = "journal/recaps/"


class NotChecked(Exception):
    """The run can't be judged; the message is the <reason> in `RECAP: not checked (<reason>)`."""


def _invalid(what):
    """NotChecked for a table of the wrong shape: config/holidays.json invalid (<what>)."""
    return NotChecked(f"config/holidays.json invalid ({what})")


def parse_listing(names):
    """(set of recap dates, list of other names). A name is a date only if it is PREFIX + a basename with no
    further `/` that fullmatches NAME and is a real calendar date (date.fromisoformat); all else is other."""
    dates, other = set(), []
    for name in names:
        rest = name[len(PREFIX):] if name.startswith(PREFIX) else None
        m = NAME.fullmatch(rest) if rest is not None and "/" not in rest else None
        d = None
        if m:
            try:
                d = date.fromisoformat(m.group(1))
            except ValueError:
                d = None
        if d is None:
            other.append(name)
        else:
            dates.add(d)
    return dates, other


def due(d, tz):
    """The due time of trading day d's recap: 05:30 in `tz` (America/New_York) on d + 1 day."""
    return datetime.combine(d + timedelta(days=1), time(5, 30), tzinfo=tz)


def recap_status(files, now, table, tz):
    """The recap counts for file dates `files` at aware instant `now` with holiday table `table` (the
    config/holidays.json dict). Raises ValueError for a naive `now`, NotChecked when the window can't be
    computed (no file, start after ET(now), outside the table's covers)."""
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("now must be timezone-aware")
    if not files:
        raise NotChecked("no journal/recaps/<date>.md")
    et_now = now.astimezone(tz).date()
    start = min(files)
    if start > et_now:
        raise NotChecked(f"no recap dated on or before {et_now.isoformat()}")
    lo, hi = (date.fromisoformat(x) for x in table["covers"])
    if start < lo or et_now > hi:
        year = start.year if start < lo else et_now.year
        raise NotChecked(f"holiday table covers {lo.isoformat()}..{hi.isoformat()}; add NYSE dates for {year}")
    candidates = expiries.business_days(start, et_now, table["holidays"])
    expected = [d for d in candidates if now >= due(d, tz)]
    return {
        "start": start,
        "candidates": candidates,
        "expected": expected,
        "present": [d for d in expected if d in files],
        "absent": [d for d in expected if d not in files],
        "not_yet_due": [d for d in candidates if not now >= due(d, tz)],
        "extra": sorted(d for d in files if d not in set(candidates)),
    }


def fmt_utc(dt):
    """`YYYY-MM-DD HH:MM UTC` for an aware datetime."""
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def wd(d):
    """Three-letter English weekday from the WEEKDAYS tuple (never strftime, which follows the locale)."""
    return WEEKDAYS[d.weekday()]


def report_lines(ref, sha, r, files, other, tz):
    """The checked-run output lines, in order: summary, ABSENT (or none), NOT YET DUE, EXTRA, OTHER.
    The summary span is the first..last expected trading day, or `none due`."""
    exp = r["expected"]
    span = f"{exp[0].isoformat()}..{exp[-1].isoformat()}" if exp else "none due"
    lines = [f"RECAP: {ref} @{sha}: expected {len(exp)} ({span}), present {len(r['present'])}, "
             f"absent {len(r['absent'])}"]
    lines += [f"RECAP ABSENT: {d.isoformat()} ({wd(d)}), due {fmt_utc(due(d, tz))}" for d in r["absent"]]
    if not r["absent"]:
        lines.append("RECAP ABSENT: none")
    lines += [f"RECAP NOT YET DUE: {d.isoformat()} ({wd(d)}), due {fmt_utc(due(d, tz))}, "
              f"{'file present' if d in files else 'no file yet'}" for d in r["not_yet_due"]]
    lines += [f"RECAP EXTRA: {d.isoformat()} ({wd(d)})" for d in r["extra"]]
    if other:
        lines.append(f"RECAP OTHER: {len(other)} file(s)")
    return lines


def _git(repo, *args):
    """stdout of `git -C <repo> <args>`; any failure raises NotChecked naming the git subcommand."""
    cmd = args[0]
    try:
        p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
    except OSError as e:   # FileNotFoundError (no git on PATH) is an OSError
        raise NotChecked(f"git {cmd} failed: {type(e).__name__}") from e
    if p.returncode != 0:
        first = next((ln.strip() for ln in p.stderr.splitlines() if ln.strip()), f"exit {p.returncode}")
        raise NotChecked(f"git {cmd} failed: {first}")
    return p.stdout


def _parse_now(text):
    """An aware datetime from `--now`, or None. A trailing `Z` is read as +00:00 (Python 3.10 rejects `Z`)."""
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        now = datetime.fromisoformat(text)
    except ValueError:
        return None
    return now if now.tzinfo is not None and now.utcoffset() is not None else None


def _check(ref, now, repo):
    """The output lines of a checked run; raises NotChecked. holidays are parsed once and the parsed dates
    are what business_days receives; the cached table is never altered. A table of the wrong shape (not an
    object, covers not a list or lo after hi, holidays empty or outside covers, a full covered year with no
    holiday, early_closes not a list or overlapping holidays) is `config/holidays.json invalid (<what>)`."""
    try:
        tz = ZoneInfo(NY)
    except ZoneInfoNotFoundError as e:
        raise NotChecked(f"no tz data for {NY}") from e
    try:
        table = expiries.load_holidays()
        if not isinstance(table, dict):
            raise _invalid("not a JSON object")
        if not isinstance(table["covers"], list):
            raise _invalid("covers is not a list")
        lo, hi = (date.fromisoformat(x) for x in table["covers"])
        if lo > hi:
            raise _invalid(f"covers {lo.isoformat()} after {hi.isoformat()}")
        if not isinstance(table["holidays"], list):
            raise TypeError("holidays is not a list")
        hol = [date.fromisoformat(x) for x in table["holidays"]]
        if not hol:
            raise _invalid("holidays empty")
        for d in hol:
            if not lo <= d <= hi:
                raise _invalid(f"holiday {d.isoformat()} outside covers {lo.isoformat()}..{hi.isoformat()}")
        for y in range(lo.year, hi.year + 1):
            if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):
                raise _invalid(f"no holiday in {y}")
        ec = table["early_closes"]
        if not isinstance(ec, list):
            raise _invalid("early_closes is not a list")
        early = [date.fromisoformat(x) for x in ec]
        holiday_set = set(hol)
        for e in early:
            if e in holiday_set:
                raise _invalid(f"early close {e.isoformat()} is a holiday")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise NotChecked(f"config/holidays.json unreadable ({type(e).__name__})") from e
    sha = _git(repo, "rev-parse", "--short", ref).strip()
    out = _git(repo, "ls-tree", "-r", "-z", "--name-only", "--full-tree", ref, "journal/recaps")
    files, other = parse_listing([n for n in out.split("\0") if n])
    if not files:
        raise NotChecked(f"no journal/recaps/<date>.md on {ref}")
    r = recap_status(files, now, {**table, "holidays": hol}, tz)
    return report_lines(ref, sha, r, files, other, tz)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Recap branch check (item 129).")
    parser.add_argument("--ref", required=True, help="the recap branch ref, e.g. origin/claude/project-thread-f64g3k")
    parser.add_argument("--now", help="ISO time with a UTC offset (default: now, UTC)")
    parser.add_argument("--repo", default=str(REPO), help="git repo root (default: this checkout)")
    try:
        args = parser.parse_args(argv)
        if args.ref.startswith("-"):
            parser.error("--ref must not start with '-'")
    except SystemExit as e:
        return e.code if isinstance(e.code, int) else 2
    if args.now is None:
        now = datetime.now(timezone.utc)
    else:
        now = _parse_now(args.now)
        if now is None:
            print("--now needs a UTC offset", file=sys.stderr)
            return 2
    try:
        lines = _check(args.ref, now, args.repo)
    except NotChecked as e:
        print(f"RECAP: not checked ({e})")
        return 1
    for line in lines:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
