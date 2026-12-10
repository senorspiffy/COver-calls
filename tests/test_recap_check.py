"""scripts/recap_check.py (item 129, RI-003): a recap is due only for an NYSE trading day, at 05:30
America/New_York the next day; any read failure is `RECAP: not checked (...)`, never `RECAP ABSENT: none`."""
import importlib.util
import json
import os
import re
import shutil
import subprocess
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import pytest

from conftest import REPO

_spec = importlib.util.spec_from_file_location("recap_check", REPO / "scripts" / "recap_check.py")
rc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rc)

NO_GIT = pytest.mark.skipif(shutil.which("git") is None, reason="git not on PATH")

NYT = ZoneInfo("America/New_York")
REF = "origin/claude/project-thread-f64g3k"
D = date.fromisoformat
# The 12 recap dates on the recap branch at 40babdc (05 S1): 2026-11-11..11-27, no 11-26 (holiday).
TWELVE = {D(x) for x in ("2026-11-11", "2026-11-12", "2026-11-13", "2026-11-16", "2026-11-17", "2026-11-18",
                         "2026-11-19", "2026-11-20", "2026-11-23", "2026-11-24", "2026-11-25", "2026-11-27")}
BAD_NAMES = ["README.md", "journal/recaps/2026-02-30.md", "journal/recaps/x2026-11-26.md",
             "journal/recaps/2026-11-26.md.bak", "journal/recaps/sub/2026-11-26.md", "other/2026-11-26.md"]
IDENT = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
         "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}

A1_RECAP = ("   - Recap branch (item 129, RI-003): after `git fetch origin`, run `python3 scripts/recap_check.py "
            "--ref origin/claude/project-thread-f64g3k` and paste its whole output under \"Recap branch\" "
            "(templates/daily-audit.md). A recap is due only for an NYSE trading day (Mon-Fri, not in "
            "config/holidays.json `holidays`; an `early_closes` day is a trading day), at 05:30 America/New_York "
            "the next day (journal/RECAP_INSTRUCTIONS.md on that branch: runs Tue-Sat, covers the previous "
            "trading day). Recompute every day with the script; never carry forward the previous report's list "
            "or type a date's weekday. Only `RECAP ABSENT:` lines go under \"For the person\"; `RECAP NOT YET "
            "DUE:`, `RECAP EXTRA:` and `RECAP OTHER:` are information. `RECAP: not checked (...)` is reported as "
            "not checked, never as none. If a recap says an absent day was a market closure, keep the day "
            "listed, quote the line, and open an item to add the date to config/holidays.json.")
TPL_HEAD = "## Recap branch (item 129)"
TPL_NOTE = ("<!-- Paste the whole output of python3 scripts/recap_check.py --ref "
            "origin/claude/project-thread-f64g3k. \"RECAP: not checked (...)\" is never written as none; only "
            "RECAP ABSENT lines go under \"For the person\". -->")


def _utc(text):
    return datetime.fromisoformat(text).astimezone(timezone.utc)


def _status(files, now):
    return rc.recap_status(set(files), _utc(now), rc.expiries.load_holidays(), NYT)


def _counts_hold(r):
    """RI-006: expected == present + absent, and present/absent split the expected set."""
    assert len(r["expected"]) == len(r["present"]) + len(r["absent"])
    assert sorted(r["present"] + r["absent"]) == r["expected"]


def _names(files, extra=()):
    return [f"journal/recaps/{d.isoformat()}.md" for d in sorted(files)] + list(extra)


def _fake_git(monkeypatch, names, sha="abc1234"):
    """main() with the recap listing `names` and no git run."""
    def fake(repo, *args):
        if args[0] == "rev-parse":
            return sha + "\n"
        assert args[0] == "ls-tree"
        return "".join(n + "\0" for n in names)
    monkeypatch.setattr(rc, "_git", fake)


def _run(capsys, *argv):
    code = rc.main(list(argv))
    cap = capsys.readouterr()
    return code, cap.out.splitlines(), cap.err


def test_twelve_recaps_none_absent(monkeypatch, capsys):
    r = _status(TWELVE, "2026-11-29T12:00+00:00")
    _counts_hold(r)
    assert len(r["expected"]) == 12 and len(r["present"]) == 12
    assert r["absent"] == [] and r["not_yet_due"] == [] and r["extra"] == []
    assert r["start"] == D("2026-11-11") and r["expected"] == sorted(TWELVE)
    _fake_git(monkeypatch, _names(TWELVE))
    code, out, _ = _run(capsys, "--ref", REF, "--now", "2026-11-29T12:00:00+00:00")
    assert code == 0
    assert out == [f"RECAP: {REF} @abc1234: expected 12 (2026-11-11..2026-11-27), present 12, absent 0",
                   "RECAP ABSENT: none"]
    assert not any("NOT YET DUE" in line for line in out)
    assert not any("2026-11-21" in line or "2026-11-26" in line for line in out)


def test_early_close_day_is_due(monkeypatch, capsys):
    files = TWELVE - {D("2026-11-27")}
    r = _status(files, "2026-11-28T23:00+00:00")
    _counts_hold(r)
    assert r["absent"] == [D("2026-11-27")]
    assert (len(r["expected"]), len(r["present"]), len(r["absent"])) == (12, 11, 1)
    _fake_git(monkeypatch, _names(files))
    code, out, _ = _run(capsys, "--ref", REF, "--now", "2026-11-28T23:00:00+00:00")
    assert code == 0
    assert out[0].endswith("expected 12 (2026-11-11..2026-11-27), present 11, absent 1")
    assert "RECAP ABSENT: 2026-11-27 (Fri), due 2026-11-28 10:30 UTC" in out
    assert "RECAP ABSENT: none" not in out


@pytest.mark.parametrize("now,absent,line", [
    ("2026-11-28T10:29:59+00:00", [],
     "RECAP NOT YET DUE: 2026-11-27 (Fri), due 2026-11-28 10:30 UTC, no file yet"),
    ("2026-11-28T10:30:00+00:00", [D("2026-11-27")],
     "RECAP ABSENT: 2026-11-27 (Fri), due 2026-11-28 10:30 UTC"),
], ids=["10:29:59", "10:30:00"])
def test_due_boundary(monkeypatch, capsys, now, absent, line):
    files = TWELVE - {D("2026-11-27")}
    r = _status(files, now)
    _counts_hold(r)
    assert r["absent"] == absent
    assert r["not_yet_due"] == ([] if absent else [D("2026-11-27")])
    _fake_git(monkeypatch, _names(files))
    code, out, _ = _run(capsys, "--ref", REF, "--now", now)
    assert code == 0 and line in out


def test_real_addendum_2026_11_25(monkeypatch, capsys):
    nine = {d for d in TWELVE if d <= D("2026-11-23")}
    assert len(nine) == 9
    now = "2026-11-25T01:40:00+00:00"
    r = _status(nine, now)
    _counts_hold(r)
    assert len(r["expected"]) == 9 and r["absent"] == [] and r["not_yet_due"] == [D("2026-11-24")]
    _fake_git(monkeypatch, _names(nine))
    code, out, _ = _run(capsys, "--ref", REF, "--now", now)
    assert code == 0 and "RECAP ABSENT: none" in out
    assert "RECAP NOT YET DUE: 2026-11-24 (Tue), due 2026-11-25 10:30 UTC, no file yet" in out
    ten = nine | {D("2026-11-24")}
    r = _status(ten, now)
    _counts_hold(r)
    assert len(r["present"]) == 9 and r["absent"] == [] and r["extra"] == []
    _fake_git(monkeypatch, _names(ten))
    code, out, _ = _run(capsys, "--ref", REF, "--now", now)
    assert code == 0
    assert "RECAP NOT YET DUE: 2026-11-24 (Tue), due 2026-11-25 10:30 UTC, file present" in out


def test_dst_due_0930_utc(monkeypatch, capsys):
    r = _status({D("2027-03-12")}, "2027-03-16T09:45+00:00")
    _counts_hold(r)
    assert r["absent"] == [D("2027-03-15")]
    _fake_git(monkeypatch, _names({D("2027-03-12")}))
    code, out, _ = _run(capsys, "--ref", REF, "--now", "2027-03-16T09:45:00+00:00")
    assert code == 0 and "RECAP ABSENT: 2027-03-15 (Mon), due 2027-03-16 09:30 UTC" in out


def test_holiday_file_is_extra(monkeypatch, capsys):
    now = "2026-11-29T12:00:00+00:00"
    files = TWELVE | {D("2026-11-26")}
    r = _status(files, now)
    _counts_hold(r)
    assert len(r["present"]) == 12 and r["absent"] == [] and r["extra"] == [D("2026-11-26")]
    _fake_git(monkeypatch, _names(files))
    code, out, _ = _run(capsys, "--ref", REF, "--now", now)
    assert code == 0 and "RECAP EXTRA: 2026-11-26 (Thu)" in out and "RECAP ABSENT: none" in out
    assert out[0].endswith("present 12, absent 0")
    future = TWELVE | {D("2026-12-02")}
    r = _status(future, now)
    _counts_hold(r)
    assert r["extra"] == [D("2026-12-02")] and r["absent"] == [] and len(r["present"]) == 12
    _fake_git(monkeypatch, _names(future))
    code, out, _ = _run(capsys, "--ref", REF, "--now", now)
    assert code == 0 and "RECAP EXTRA: 2026-12-02 (Wed)" in out


def test_parse_listing_names(monkeypatch, capsys):
    dates, other = rc.parse_listing(BAD_NAMES)
    assert dates == set() and other == BAD_NAMES
    dates, other = rc.parse_listing(["journal/recaps/2026-11-26.md"])
    assert dates == {D("2026-11-26")} and other == []
    files = TWELVE - {D("2026-11-27")}
    _fake_git(monkeypatch, _names(files, BAD_NAMES))
    code, out, _ = _run(capsys, "--ref", REF, "--now", "2026-11-29T12:00:00+00:00")
    assert code == 0
    assert "RECAP OTHER: 6 file(s)" in out
    assert "RECAP ABSENT: 2026-11-27 (Fri), due 2026-11-28 10:30 UTC" in out
    assert not any("2026-11-26" in line or "2026-02-30" in line for line in out)


def _repo(path, files, branch="main"):
    """A git repo at `path` with `files` (relative names) committed on `branch`."""
    env = {**os.environ, **IDENT}
    subprocess.run(["git", "init", "-q", "-b", branch, str(path)], check=True, env=env)
    for name in files:
        (path / name).parent.mkdir(parents=True, exist_ok=True)
        (path / name).write_text("x\n", encoding="utf-8")
    subprocess.run(["git", "-C", str(path), "add", "-A"], check=True, env=env)
    subprocess.run(["git", "-C", str(path), "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q",
                    "--allow-empty", "-m", "c"], check=True, env=env)
    return env


@NO_GIT
@pytest.mark.parametrize("leg", ["missing-ref", "no-git-on-path"])
def test_git_failure_not_checked(tmp_path, monkeypatch, capsys, leg):
    _repo(tmp_path, _names(TWELVE))
    if leg == "no-git-on-path":
        def boom(*a, **k):
            raise FileNotFoundError("git")
        monkeypatch.setattr(rc.subprocess, "run", boom)
        ref = "main"
    else:
        ref = "origin/nosuch"
    code, out, _ = _run(capsys, "--ref", ref, "--now", "2026-11-29T12:00:00+00:00", "--repo", str(tmp_path))
    assert code == 1 and len(out) == 1
    assert out[0].startswith("RECAP: not checked (git rev-parse failed: ") and out[0].endswith(")")
    if leg == "no-git-on-path":
        assert out[0] == "RECAP: not checked (git rev-parse failed: FileNotFoundError)"
    assert not any("RECAP ABSENT" in line for line in out)


@NO_GIT
def test_single_branch_ref_not_checked(tmp_path, capsys):
    src = tmp_path / "src"
    env = _repo(src, _names(TWELVE))
    subprocess.run(["git", "-C", str(src), "branch", "second"], check=True, env=env)
    clone = tmp_path / "clone"
    subprocess.run(["git", "clone", "-q", "--single-branch", "--branch", "main", str(src), str(clone)],
                   check=True, env=env)
    code, out, _ = _run(capsys, "--ref", "origin/main", "--now", "2026-11-29T12:00:00+00:00", "--repo", str(clone))
    assert code == 0 and out[-1] == "RECAP ABSENT: none"      # the fetched branch is read
    code, out, _ = _run(capsys, "--ref", "origin/second", "--now", "2026-11-29T12:00:00+00:00",
                        "--repo", str(clone))
    assert code == 1 and len(out) == 1 and out[0].startswith("RECAP: not checked (git rev-parse failed: ")


@NO_GIT
@pytest.mark.parametrize("files", [["journal/recaps/README.md"], ["notes.md"]], ids=["readme-only", "no-journal"])
def test_no_dated_file_not_checked(tmp_path, capsys, files):
    _repo(tmp_path, files)
    code, out, _ = _run(capsys, "--ref", "main", "--now", "2026-11-29T12:00:00+00:00", "--repo", str(tmp_path))
    assert code == 1 and out == ["RECAP: not checked (no journal/recaps/<date>.md on main)"]
    with pytest.raises(rc.NotChecked, match=r"^no journal/recaps/<date>\.md$"):
        _status(set(), "2026-11-29T12:00:00+00:00")


@pytest.mark.parametrize("files,now,line", [
    ({D("2025-12-31"), D("2026-01-02")}, "2026-01-05T12:00:00+00:00",
     "RECAP: not checked (holiday table covers 2026-01-01..2028-12-31; add NYSE dates for 2025)"),
    ({D("2028-12-28")}, "2029-01-01T04:59:00+00:00", None),
    ({D("2028-12-28")}, "2029-01-01T05:00:00+00:00",
     "RECAP: not checked (holiday table covers 2026-01-01..2028-12-31; add NYSE dates for 2029)"),
    ({D("2026-11-30")}, "2026-11-29T12:00:00+00:00",
     "RECAP: not checked (no recap dated on or before 2026-11-29)"),
], ids=["start-2025", "now-0459", "now-0500", "start-after-now"])
def test_covers_edges_and_tz(monkeypatch, capsys, files, now, line):
    _fake_git(monkeypatch, _names(files))
    code, out, _ = _run(capsys, "--ref", REF, "--now", now)
    if line is None:
        assert code == 0
        assert out == [f"RECAP: {REF} @abc1234: expected 2 (2028-12-28..2028-12-29), present 1, absent 1",
                       "RECAP ABSENT: 2028-12-29 (Fri), due 2028-12-30 10:30 UTC"]
    else:
        assert code == 1 and out == [line]


def test_covers_tz_missing_not_checked(monkeypatch, capsys):
    def no_tz(key):
        raise ZoneInfoNotFoundError(key)
    monkeypatch.setattr(rc, "ZoneInfo", no_tz)
    _fake_git(monkeypatch, _names(TWELVE))
    code, out, _ = _run(capsys, "--ref", REF, "--now", "2026-11-29T12:00:00+00:00")
    assert code == 1 and out == ["RECAP: not checked (no tz data for America/New_York)"]


def test_recap_rule_texts():
    a1 = (REPO / ".claude" / "agents" / "a1-auditor.md").read_text(encoding="utf-8")
    assert a1.count(A1_RECAP) == 1
    lines = a1.splitlines()
    i = lines.index(A1_RECAP)
    assert lines[i - 1].startswith("   - Run `python3 scripts/check_pipeline.py` after `git fetch origin`.")
    assert lines[i + 1].startswith("   - Open pull requests (item 034, RI-009)")
    tpl = (REPO / "templates" / "daily-audit.md").read_text(encoding="utf-8")
    assert tpl.count(TPL_HEAD) == 1 and tpl.count(TPL_NOTE) == 1
    lines = tpl.splitlines()
    j = next(k for k, line in enumerate(lines) if line.startswith("## Log integrity"))
    assert lines[j + 1:j + 3] == [TPL_HEAD, TPL_NOTE]


@pytest.mark.parametrize("argv,code,err", [
    (["--ref", REF, "--now", "2026-11-29T12:00:00"], 2, "--now needs a UTC offset"),
    (["--ref", REF, "--now", "yesterday"], 2, "--now needs a UTC offset"),
    (["--ref", "-x"], 2, None),
    (["--ref=-x"], 2, "--ref must not start with '-'"),
    (["--now", "2026-11-29T12:00:00+00:00"], 2, None),
], ids=["naive", "unparsable", "ref-dash", "ref-eq-dash", "no-ref"])
def test_usage_errors(monkeypatch, capsys, argv, code, err):
    _fake_git(monkeypatch, _names(TWELVE))
    got, out, stderr = _run(capsys, *argv)
    assert got == code and out == []
    if err:
        assert err in stderr


def test_usage_z_suffix_same_as_offset(monkeypatch, capsys):
    _fake_git(monkeypatch, _names(TWELVE))
    a = _run(capsys, "--ref", REF, "--now", "2026-11-29T12:00:00Z")
    b = _run(capsys, "--ref", REF, "--now", "2026-11-29T12:00:00+00:00")
    assert a[0] == 0 and a == b
    assert rc._parse_now("2026-11-29T12:00Z") == datetime(2026, 11, 29, 12, 0, tzinfo=timezone.utc)
    with pytest.raises(ValueError):
        rc.recap_status(TWELVE, datetime(2026, 11, 29, 12, 0), rc.expiries.load_holidays(), NYT)


def test_trading_day_counts_match_nyse_pdf():
    hol = rc.expiries.load_holidays()["holidays"]
    years = {y: len(rc.expiries.business_days(date(y, 1, 1), date(y, 12, 31), hol)) for y in (2026, 2027, 2028)}
    assert years == {2026: 251, 2027: 251, 2028: 251} and sum(years.values()) == 753
    ends = {11: (11, 30), 12: (12, 31)}
    months = {(y, m): len(rc.expiries.business_days(date(y, m, 1), date(y, *ends[m]), hol))
              for y in (2026, 2027, 2028) for m in (11, 12)}
    assert months == {(2026, 11): 20, (2026, 12): 22, (2027, 11): 21, (2027, 12): 22,
                      (2028, 11): 21, (2028, 12): 20}
    window = rc.expiries.business_days(D("2026-11-11"), D("2026-11-27"), hol)
    assert len(window) == 12 and set(window) == TWELVE


def test_due_is_next_day_0530_new_york():
    for k, wday in enumerate(("Tue", "Wed", "Thu", "Fri", "Sat")):
        d = D("2026-11-16") + timedelta(days=k)
        t = rc.due(d, NYT)
        assert rc.wd(d) == ("Mon", "Tue", "Wed", "Thu", "Fri")[k]
        assert t.date() == d + timedelta(days=1) and rc.wd(t.date()) == wday
        assert (t.hour, t.minute) == (5, 30) and t.tzinfo is NYT
        assert rc.fmt_utc(t) == f"{(d + timedelta(days=1)).isoformat()} 10:30 UTC"


@pytest.mark.parametrize("exc", [OSError("gone"), json.JSONDecodeError("bad", "", 0)], ids=["oserror", "json"])
def test_holidays_unreadable_not_checked(monkeypatch, capsys, exc):
    def broken():
        raise exc
    monkeypatch.setattr(rc.expiries, "load_holidays", broken)
    _fake_git(monkeypatch, _names(TWELVE))
    code, out, _ = _run(capsys, "--ref", REF, "--now", "2026-11-29T12:00:00+00:00")
    assert code == 1
    assert out == [f"RECAP: not checked (config/holidays.json unreadable ({type(exc).__name__}))"]


NOV30 = "2026-11-30T15:00:00+00:00"
SPAN = re.compile(r"\((\d{4}-\d{2}-\d{2})\.\.(\d{4}-\d{2}-\d{2})\)")


def test_span_starts_at_first_expected_weekend(monkeypatch, capsys):
    files = {D("2026-11-21"), D("2026-11-27")}
    r = _status(files, NOV30)
    _counts_hold(r)
    assert r["expected"][0] == D("2026-11-23") and D("2026-11-21") in r["extra"]
    _fake_git(monkeypatch, _names(files))
    code, out, _ = _run(capsys, "--ref", REF, "--now", NOV30)
    assert code == 0
    assert out == [f"RECAP: {REF} @abc1234: expected 4 (2026-11-23..2026-11-27), present 1, absent 3",
                   "RECAP ABSENT: 2026-11-23 (Mon), due 2026-11-24 10:30 UTC",
                   "RECAP ABSENT: 2026-11-24 (Tue), due 2026-11-25 10:30 UTC",
                   "RECAP ABSENT: 2026-11-25 (Wed), due 2026-11-26 10:30 UTC",
                   "RECAP NOT YET DUE: 2026-11-30 (Mon), due 2026-12-01 10:30 UTC, no file yet",
                   "RECAP EXTRA: 2026-11-21 (Sat)"]


def test_span_starts_at_first_expected_holiday(monkeypatch, capsys):
    _fake_git(monkeypatch, _names({D("2026-11-26"), D("2026-11-27")}))
    code, out, _ = _run(capsys, "--ref", REF, "--now", NOV30)
    assert code == 0
    assert out == [f"RECAP: {REF} @abc1234: expected 1 (2026-11-27..2026-11-27), present 1, absent 0",
                   "RECAP ABSENT: none",
                   "RECAP NOT YET DUE: 2026-11-30 (Mon), due 2026-12-01 10:30 UTC, no file yet",
                   "RECAP EXTRA: 2026-11-26 (Thu)"]


def test_span_sweep_november_2026(monkeypatch, capsys):
    hol = rc.expiries.load_holidays()["holidays"]
    moved = 0
    starts = [D("2026-11-01") + timedelta(days=k) for k in range(27)]
    assert starts[-1] == D("2026-11-27")
    for s in starts:
        files = {s, D("2026-11-27")}
        r = _status(files, NOV30)
        _fake_git(monkeypatch, _names(files))
        code, out, _ = _run(capsys, "--ref", REF, "--now", NOV30)
        assert code == 0
        m = SPAN.search(out[0])
        first, last = D(m.group(1)), D(m.group(2))
        assert first == min(r["expected"])
        assert first.weekday() < 5 and first.isoformat() not in hol
        assert last == D("2026-11-27")
        moved += first != s
    assert moved == 8


def test_span_none_due(monkeypatch, capsys):
    _fake_git(monkeypatch, _names({D("2026-11-30")}))
    code, out, _ = _run(capsys, "--ref", REF, "--now", NOV30)
    assert code == 0
    assert out == [f"RECAP: {REF} @abc1234: expected 0 (none due), present 0, absent 0",
                   "RECAP ABSENT: none",
                   "RECAP NOT YET DUE: 2026-11-30 (Mon), due 2026-12-01 10:30 UTC, file present"]


def _bad_table(leg):
    tbl = json.loads((REPO / "config" / "holidays.json").read_text(encoding="utf-8"))
    hol = tbl["holidays"]
    if leg == "holiday-month-13":
        hol[hol.index("2026-11-26")] = "2026-13-01"
    elif leg == "holiday-int":
        hol[hol.index("2026-11-26")] = 20261126
    elif leg == "holidays-str":
        tbl["holidays"] = "2026-11-26"
    elif leg == "holidays-empty-str":
        tbl["holidays"] = ""
    elif leg == "holidays-null":
        tbl["holidays"] = None
    elif leg == "no-holidays-key":
        del tbl["holidays"]
    elif leg == "covers-int":
        tbl["covers"] = [1, 2]
    elif leg == "covers-3":
        tbl["covers"] = ["2026-01-01", "2027-12-31", "2028-12-31"]
    elif leg == "covers-1":
        tbl["covers"] = ["2026-01-01"]
    elif leg == "no-covers-key":
        del tbl["covers"]
    elif leg == "table-list":
        return []
    elif leg == "table-empty-dict":
        return {}
    elif leg == "holiday-first-month-13":
        hol[0] = "2026-13-01"
    elif leg == "holiday-last-month-13":
        hol[-1] = "2028-13-25"
    elif leg == "holidays-dict":
        tbl["holidays"] = {}
    elif leg == "holidays-empty-list":
        tbl["holidays"] = []
    elif leg == "covers-dict":
        tbl["covers"] = {"2026-01-01": 0, "2028-12-31": 0}
    elif leg == "covers-reversed":
        tbl["covers"] = ["2028-12-31", "2026-01-01"]
    elif leg == "covers-one-day":
        tbl["covers"] = ["2026-11-26", "2026-11-26"]
        tbl["holidays"] = ["2026-11-26"]
    elif leg == "covers-hi-last-holiday":
        tbl["covers"] = ["2026-01-01", "2028-12-25"]
    elif leg == "holiday-after-covers":
        hol.append("2029-01-01")
    elif leg in ("no-2026", "no-2027", "no-2028"):
        tbl["holidays"] = [h for h in hol if not h.startswith(leg[3:] + "-")]
    elif leg == "partial-2028":
        tbl["covers"] = ["2026-01-01", "2028-01-10"]
        tbl["holidays"] = [h for h in hol if not h.startswith("2028-")]
    elif leg == "partial-2026":
        tbl["covers"] = ["2026-12-26", "2028-12-31"]
        tbl["holidays"] = [h for h in hol if not h.startswith("2026-")]
    elif leg == "early-closes-str":
        tbl["early_closes"] = "2026-12-24"
    elif leg == "early-close-month-13":
        ec = tbl["early_closes"]
        ec[ec.index("2026-12-24")] = "2026-13-24"
    elif leg == "early-close-int":
        ec = tbl["early_closes"]
        ec[ec.index("2026-12-24")] = 20261224
    elif leg == "early-close-holiday":
        tbl["early_closes"].append("2026-11-26")
    elif leg == "no-early-closes-key":
        del tbl["early_closes"]
    else:
        raise AssertionError(leg)
    return tbl


BAD_LEGS = [("holiday-month-13", "ValueError"), ("holiday-int", "TypeError"), ("holidays-str", "TypeError"),
            ("holidays-empty-str", "TypeError"), ("holidays-null", "TypeError"), ("no-holidays-key", "KeyError"),
            ("covers-int", "TypeError"), ("covers-3", "ValueError"), ("covers-1", "ValueError"),
            ("no-covers-key", "KeyError"),
            ("holiday-first-month-13", "ValueError"), ("holiday-last-month-13", "ValueError"),
            ("holidays-dict", "TypeError"), ("table-empty-dict", "KeyError"), ("early-close-month-13", "ValueError"),
            ("early-close-int", "TypeError"), ("no-early-closes-key", "KeyError")]


@pytest.mark.parametrize("leg,name", BAD_LEGS, ids=[leg for leg, _ in BAD_LEGS])
def test_holidays_table_bad_not_checked(monkeypatch, capsys, leg, name):
    tbl = _bad_table(leg)
    monkeypatch.setattr(rc.expiries, "load_holidays", lambda: tbl)
    _fake_git(monkeypatch, _names(TWELVE))
    code, out, _ = _run(capsys, "--ref", REF, "--now", "2026-11-29T12:00:00+00:00")
    assert code == 1
    assert out == [f"RECAP: not checked (config/holidays.json unreadable ({name}))"]


INV = "RECAP: not checked (config/holidays.json invalid ({}))"
INVALID_LEGS = [
    ("table-list", INV.format("not a JSON object")),
    ("covers-dict", INV.format("covers is not a list")),
    ("covers-reversed", INV.format("covers 2028-12-31 after 2026-01-01")),
    ("covers-one-day", "RECAP: not checked (holiday table covers 2026-11-26..2026-11-26; add NYSE dates for 2026)"),
    ("holidays-empty-list", INV.format("holidays empty")),
    ("holiday-after-covers", INV.format("holiday 2029-01-01 outside covers 2026-01-01..2028-12-31")),
    ("covers-hi-last-holiday", None),
    ("no-2026", INV.format("no holiday in 2026")),
    ("no-2027", INV.format("no holiday in 2027")),
    ("no-2028", INV.format("no holiday in 2028")),
    ("partial-2028", None),
    ("partial-2026", "RECAP: not checked (holiday table covers 2026-12-26..2028-12-31; add NYSE dates for 2026)"),
    ("early-closes-str", INV.format("early_closes is not a list")),
    ("early-close-holiday", INV.format("early close 2026-11-26 is a holiday")),
]


@pytest.mark.parametrize("leg,line", INVALID_LEGS, ids=[leg for leg, _ in INVALID_LEGS])
def test_holidays_table_invalid_not_checked(monkeypatch, capsys, leg, line):
    """Item 145: a table of the wrong shape is one named `invalid (<what>)` line, exit 1; line None = checked."""
    tbl = _bad_table(leg)
    monkeypatch.setattr(rc.expiries, "load_holidays", lambda: tbl)
    _fake_git(monkeypatch, _names(TWELVE))
    code, out, _ = _run(capsys, "--ref", REF, "--now", "2026-11-29T12:00:00+00:00")
    if line is None:
        assert code == 0
        assert out == [f"RECAP: {REF} @abc1234: expected 12 (2026-11-11..2026-11-27), present 12, absent 0",
                       "RECAP ABSENT: none"]
    else:
        assert code == 1
        assert out == [line]


PINNED = "fixture pinned to the 2026-2028 table; update with the 2029 dates (RI-003)"


def _trading_days(first, last):
    hol = set(rc.expiries.load_holidays()["holidays"])
    days, d = set(), first
    while d <= last:
        if d.weekday() < 5 and d.isoformat() not in hol:
            days.add(d)
        d += timedelta(days=1)
    return days


def test_year_end_span(monkeypatch, capsys):
    """Item 145 (03 S1): 2026-12-25 and 2027-01-01 are not candidates; 12-24 (early close) is due."""
    hol = rc.expiries.load_holidays()["holidays"]
    assert "2026-12-25" in hol and "2027-01-01" in hol, PINNED
    files = _trading_days(D("2026-12-21"), D("2027-01-04"))
    assert len(files) == 9
    _fake_git(monkeypatch, _names(files))
    code, out, _ = _run(capsys, "--ref", REF, "--now", "2027-01-05T12:00:00+00:00")
    assert code == 0
    assert out == [f"RECAP: {REF} @abc1234: expected 9 (2026-12-21..2027-01-04), present 9, absent 0",
                   "RECAP ABSENT: none",
                   "RECAP NOT YET DUE: 2027-01-05 (Tue), due 2027-01-06 10:30 UTC, no file yet"]


def test_first_holiday_is_extra(monkeypatch, capsys):
    """Item 145 (03 S2): start == covers lo is checked, and the first holiday (2026-01-01) is EXTRA."""
    assert rc.expiries.load_holidays()["holidays"][0] == "2026-01-01", PINNED
    _fake_git(monkeypatch, _names({D("2026-01-01"), D("2026-01-02")}))
    code, out, _ = _run(capsys, "--ref", REF, "--now", "2026-01-05T12:00:00+00:00")
    assert code == 0
    assert out == [f"RECAP: {REF} @abc1234: expected 1 (2026-01-02..2026-01-02), present 1, absent 0",
                   "RECAP ABSENT: none",
                   "RECAP NOT YET DUE: 2026-01-05 (Mon), due 2026-01-06 10:30 UTC, no file yet",
                   "RECAP EXTRA: 2026-01-01 (Thu)"]


def test_last_holiday_not_due(monkeypatch, capsys):
    """Item 145 (03 S3): the last holiday (2028-12-25) is not a candidate, so it is never absent."""
    assert rc.expiries.load_holidays()["holidays"][-1] == "2028-12-25", PINNED
    _fake_git(monkeypatch, _names({D("2028-12-22"), D("2028-12-26")}))
    code, out, _ = _run(capsys, "--ref", REF, "--now", "2028-12-27T12:00:00+00:00")
    assert code == 0
    assert out == [f"RECAP: {REF} @abc1234: expected 2 (2028-12-22..2028-12-26), present 2, absent 0",
                   "RECAP ABSENT: none",
                   "RECAP NOT YET DUE: 2028-12-27 (Wed), due 2028-12-28 10:30 UTC, no file yet"]


def test_shipped_table_passes_145_checks(monkeypatch, capsys):
    """Item 145 (RI-001, 03 S6, measured 2026-12-09): the shipped table passes every new check (0 refusals)."""
    tbl = json.loads((REPO / "config" / "holidays.json").read_text(encoding="utf-8"))
    assert isinstance(tbl["covers"], list) and len(tbl["covers"]) == 2
    lo, hi = (D(x) for x in tbl["covers"])
    assert lo < hi
    hol = [D(x) for x in tbl["holidays"]]
    assert {y: sum(d.year == y for d in hol) for y in {d.year for d in hol}} == {2026: 10, 2027: 10, 2028: 9}
    assert len(hol) == 29 and sum(lo <= d <= hi for d in hol) == 29
    early = [D(x) for x in tbl["early_closes"]]
    assert len(early) == 5
    assert sum(e in set(hol) for e in early) == 0
    _fake_git(monkeypatch, _names(TWELVE))
    code, out, _ = _run(capsys, "--ref", REF, "--now", "2026-11-29T12:00:00+00:00")
    assert code == 0


def test_holidays_cache_not_altered(monkeypatch, capsys):
    before = rc.expiries.load_holidays()
    _fake_git(monkeypatch, _names(TWELVE))
    code, out, _ = _run(capsys, "--ref", REF, "--now", "2026-11-29T12:00:00+00:00")
    assert code == 0
    assert out == [f"RECAP: {REF} @abc1234: expected 12 (2026-11-11..2026-11-27), present 12, absent 0",
                   "RECAP ABSENT: none"]
    assert rc.expiries.load_holidays() is before
    assert before == json.loads((REPO / "config" / "holidays.json").read_text(encoding="utf-8"))
    assert all(isinstance(x, str) for x in before["holidays"])
