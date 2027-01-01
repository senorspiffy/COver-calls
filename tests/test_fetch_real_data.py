"""scripts/fetch_real_data.py puts, rates and --verify-puts (item 149). No network: every `get` reply is a
fixture, OUT is on tmp_path and time.sleep is a no-op (04 C3)."""
import csv
import gzip
import importlib.util
import json
import re
import urllib.parse
from pathlib import Path

import pytest

from conftest import REPO
from ccbot import realtest as rt

_spec = importlib.util.spec_from_file_location("fetch_real_data", REPO / "scripts" / "fetch_real_data.py")
fr = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fr)

DATA = REPO / "data" / "real"
CHUNK = ("2024-01-02", "('2024-01-02')")
# The calls query for ticker X and one chunk, copied from scripts/fetch_real_data.py (calls block) as it
# was before item 149 (L137-139 at 75870bc): it must stay byte-identical (v5).
CALLS_Q = ("SELECT * FROM option_chain WHERE date IN ('2024-01-02') AND act_symbol='X' "
           "AND call_put = 'Call' AND expiration >= DATE_ADD(date, INTERVAL 5 DAY) "
           "AND expiration <= DATE_ADD(date, INTERVAL 80 DAY)")
PUTS_Q = CALLS_Q.replace("'Call'", "'Put'")
ORDER = " ORDER BY date, expiration, strike LIMIT 1000 OFFSET 0"


def _no_get(url, tries=6):
    raise AssertionError(f"unexpected get: {url[:120]}")


@pytest.fixture(autouse=True)
def offline(monkeypatch, tmp_path):
    monkeypatch.setattr(fr, "OUT", tmp_path / "real")
    monkeypatch.setattr(fr, "get", _no_get)
    monkeypatch.setattr(fr.time, "sleep", lambda s: None)


def reply(q, rows, status="Success", echo=None):
    return {"query_execution_status": status, "query_execution_message": "", "sql_query": q if echo is None else echo,
            "rows": rows}


class Server:
    """Stands in for fr.get: decodes the query, records it, answers with handler(q) (a reply dict, or bytes)."""

    def __init__(self, handler):
        self.handler, self.qs = handler, []

    def __call__(self, url, tries=6):
        if url == fr.DTB3_URL:
            self.qs.append(url)
            return self.handler(url)
        assert url.startswith(fr.API.format(db="options") + "?q=") or "?q=" in url
        q = urllib.parse.unquote(url.split("?q=", 1)[1])
        self.qs.append(q)
        r = self.handler(q)
        return r if isinstance(r, bytes) else json.dumps(r).encode()


def serve(monkeypatch, handler):
    s = Server(handler)
    monkeypatch.setattr(fr, "get", s)
    return s


# ---------------------------------------------------------------- step 1: strict sql

SHOW = {"query_execution_status": "Success", "query_execution_message": "", "sql_query": "show tables",
        "rows": [{"Tables_in_options": "option_chain"}, {"Tables_in_options": "volatility_history"}]}


def test_strict_echo_show_tables(monkeypatch):
    serve(monkeypatch, lambda q: SHOW)
    with pytest.raises(RuntimeError) as e:
        fr.sql("options", "SELECT 1", strict=True)
    assert str(e.value) == "unexpected response: echo show tables" and type(e.value) is fr.UnexpectedResponse
    assert fr.sql("options", "SELECT 1") == SHOW["rows"]                    # strict=False: unchanged
    for bad in ("abc", [["a"]], [1, 2], "", 0, {}):                           # rows not a list of objects
        serve(monkeypatch, lambda q, bad=bad: reply(q, bad))
        with pytest.raises(RuntimeError, match="^unexpected response: rows not a list of objects$") as e:
            fr.sql("options", "SELECT 1", strict=True)
        assert type(e.value) is fr.UnexpectedResponse


def test_strict_rows_absent_is_empty(monkeypatch):
    """Round 2, A-2: a Success reply that echoes the query with `rows` absent or null is an empty page;
    with a wrong echo or status RowLimit it is still an error."""
    serve(monkeypatch, lambda q: {"query_execution_status": "Success", "query_execution_message": "", "sql_query": q})
    assert fr.sql("options", "SELECT 1", strict=True) == []
    serve(monkeypatch, lambda q: reply(q, None))
    assert fr.sql("options", "SELECT 1", strict=True) == []
    serve(monkeypatch, lambda q: {"query_execution_status": "Success", "query_execution_message": "", "sql_query": "SELECT 2"})
    with pytest.raises(RuntimeError, match="^unexpected response: echo SELECT 2$") as e:
        fr.sql("options", "SELECT 1", strict=True)
    assert type(e.value) is fr.UnexpectedResponse
    serve(monkeypatch, lambda q: {"query_execution_status": "RowLimit", "query_execution_message": "", "sql_query": q})
    with pytest.raises(RuntimeError, match="^unexpected response: status RowLimit$") as e:
        fr.sql("options", "SELECT 1", strict=True)
    assert type(e.value) is fr.UnexpectedResponse


def test_strict_status_rowlimit(monkeypatch):
    serve(monkeypatch, lambda q: reply(q, [{"a": "1"}], status="RowLimit"))
    with pytest.raises(RuntimeError) as e:
        fr.sql("options", "SELECT 1", strict=True)
    assert str(e.value) == "unexpected response: status RowLimit" and type(e.value) is fr.UnexpectedResponse
    assert fr.sql("options", "SELECT 1") == [{"a": "1"}]                     # strict=False accepts RowLimit
    serve(monkeypatch, lambda q: reply(q, [], status="Error"))
    with pytest.raises(RuntimeError, match="^unexpected response: status Error$") as e:
        fr.sql("options", "SELECT 1", strict=True)
    assert type(e.value) is fr.UnexpectedResponse


def test_echo_normalisation(monkeypatch):
    for echo in ("SELECT 1;", "  SELECT 1 ", "SELECT 1", " SELECT 1 ; "):
        serve(monkeypatch, lambda q, echo=echo: reply(q, [{"x": "1"}], echo=echo))
        assert fr.sql("options", "SELECT 1", strict=True) == [{"x": "1"}]
    for echo in ("SELECT 1;;", "SELECT 2", ""):
        serve(monkeypatch, lambda q, echo=echo: reply(q, [], echo=echo))
        with pytest.raises(RuntimeError, match="^unexpected response: echo ") as e:
            fr.sql("options", "SELECT 1", strict=True)
        assert type(e.value) is fr.UnexpectedResponse
    serve(monkeypatch, lambda q: {"query_execution_status": "Success", "rows": []})       # no echo at all
    with pytest.raises(RuntimeError, match="^unexpected response: echo None$") as e:
        fr.sql("options", "SELECT 1", strict=True)
    assert type(e.value) is fr.UnexpectedResponse


def test_deadline_retry_unchanged(monkeypatch, capsys):
    """The existing "deadline exceeded" retry (calls path, unchanged by 149): 3 retries with 10/20/30 s waits,
    then the last reply is judged; a later good reply ends the loop. strict=False keeps `rows: null` as []."""
    sleeps = []
    monkeypatch.setattr(fr.time, "sleep", sleeps.append)
    late = {"query_execution_status": "Error", "query_execution_message": "context deadline exceeded"}
    serve(monkeypatch, lambda q: late)
    with pytest.raises(RuntimeError, match="^options: Error context deadline exceeded"):
        fr.sql("options", "SELECT 1")
    assert sleeps == [10, 20, 30]
    assert capsys.readouterr().out.count("server timeout, retry") == 3
    replies = [late, reply("SELECT 1", [{"a": "1"}])]
    sleeps.clear()
    serve(monkeypatch, lambda q: replies.pop(0))
    assert fr.sql("options", "SELECT 1") == [{"a": "1"}] and sleeps == [10, 0.4]
    serve(monkeypatch, lambda q: reply(q, None))
    assert fr.sql("options", "SELECT 1") == []


def test_put_value_matches_realtest():
    assert fr.PUT_VALUE == rt.PUT_VALUE == "Put"


# ---------------------------------------------------------------- step 2: --verify-puts

def groups(call=("10", "0.01", "0.99"), put=("10", "-0.99", "-0.01")):
    out = []
    if call:
        out.append({"call_put": "Call", "n": call[0], "dmin": call[1], "dmax": call[2]})
    if put:
        out.append({"call_put": "Put", "n": put[0], "dmin": put[1], "dmax": put[2]})
    return out


def verify(monkeypatch, capsys, rows, *specs):
    s = serve(monkeypatch, lambda q: reply(q, rows) if isinstance(rows, list) else rows(q))
    code = fr.main([a for sp in (specs or ("X,2024-10-01",)) for a in ("--verify-puts", sp)])
    return code, capsys.readouterr().out.splitlines(), s


def test_verify_pass(monkeypatch, capsys):
    code, out, s = verify(monkeypatch, capsys, groups())
    assert code == 0 and out[-1] == "VERIFY PUTS: PASS (1 pairs)"
    assert out[:2] == ["X 2024-10-01 Call n=10 dmin=0.01 dmax=0.99", "X 2024-10-01 Put n=10 dmin=-0.99 dmax=-0.01"]
    assert s.qs == ["SELECT call_put, COUNT(*) AS n, MIN(delta) AS dmin, MAX(delta) AS dmax FROM option_chain "
                    "WHERE date IN ('2024-10-01') AND act_symbol='X' GROUP BY call_put"]


def test_verify_values(monkeypatch, capsys):
    rows = groups()
    rows[1]["call_put"] = "P"
    code, out, _ = verify(monkeypatch, capsys, rows)
    assert code == 1 and out[-1] == "VERIFY PUTS: FAIL (X 2024-10-01: values ['Call', 'P'])"
    code, out, _ = verify(monkeypatch, capsys, groups(put=None))
    assert code == 1 and out[-1] == "VERIFY PUTS: FAIL (X 2024-10-01: values ['Call'])"
    code, out, _ = verify(monkeypatch, capsys, groups() + [{"call_put": "put", "n": "1", "dmin": "-0.5", "dmax": "-0.5"}])
    assert code == 1 and out[-1] == "VERIFY PUTS: FAIL (X 2024-10-01: values ['Call', 'Put', 'put'])"


def test_verify_put_dmax(monkeypatch, capsys):
    code, out, _ = verify(monkeypatch, capsys, groups(put=("10", "-0.99", "0.02")))
    assert code == 1 and out[-1] == "VERIFY PUTS: FAIL (X 2024-10-01: put dmax 0.02 > 0)"


def test_verify_no_rows(monkeypatch, capsys):
    code, out, _ = verify(monkeypatch, capsys, [])
    assert code == 1 and out == ["VERIFY PUTS: FAIL (X 2024-10-01: no rows)"]
    code, out, _ = verify(monkeypatch, capsys, lambda q: {"query_execution_status": "Success",   # round 2: no rows key
                                                         "query_execution_message": "", "sql_query": q})
    assert code == 1 and out == ["VERIFY PUTS: FAIL (X 2024-10-01: no rows)"]


def test_verify_call_dmin(monkeypatch, capsys):
    code, out, _ = verify(monkeypatch, capsys, groups(call=("10", "-0.01", "0.99")))
    assert code == 1 and out[-1] == "VERIFY PUTS: FAIL (X 2024-10-01: call dmin -0.01 < 0)"


def test_verify_bounds_and_edges(monkeypatch, capsys):
    code, out, _ = verify(monkeypatch, capsys, groups(put=("10", "-1.0001", "-0.01")))
    assert code == 1 and out[-1] == "VERIFY PUTS: FAIL (X 2024-10-01: put dmin -1.0001 < -1)"
    code, out, _ = verify(monkeypatch, capsys, groups(call=("10", "0.01", "1.0001")))
    assert code == 1 and out[-1] == "VERIFY PUTS: FAIL (X 2024-10-01: call dmax 1.0001 > 1)"
    code, out, _ = verify(monkeypatch, capsys, groups(call=("10", "0.0000", "1.0000"), put=("10", "-1.0000", "0.0000")))
    assert code == 0 and out[-1] == "VERIFY PUTS: PASS (1 pairs)"


def test_verify_delta_not_number(monkeypatch, capsys):
    for bad in (None, "abc", "nan", "inf"):
        code, out, _ = verify(monkeypatch, capsys, groups(call=("10", bad, "0.99")))
        assert code == 1 and out[-1] == "VERIFY PUTS: FAIL (X 2024-10-01: call delta not a number)"
        code, out, _ = verify(monkeypatch, capsys, groups(call=("10", "0.01", bad)))
        assert code == 1 and out[-1] == "VERIFY PUTS: FAIL (X 2024-10-01: call delta not a number)"
    code, out, _ = verify(monkeypatch, capsys, groups(put=("10", "-0.5", None)))
    assert code == 1 and out[-1] == "VERIFY PUTS: FAIL (X 2024-10-01: put delta not a number)"


def test_verify_show_tables_fails(monkeypatch, capsys):
    code, out, _ = verify(monkeypatch, capsys, lambda q: SHOW)
    assert code == 1 and out == ["VERIFY PUTS: FAIL (X 2024-10-01: unexpected response: echo show tables)"]
    assert fr.verify_pair("X", "2024-10-01") == (False, [], "unexpected response: echo show tables")


def test_verify_alias_keys(monkeypatch, capsys):
    rows = [{"call_put": "Call", "COUNT(*)": "10", "MIN(delta)": "0.01", "MAX(delta)": "0.99"},
            {"call_put": "Put", "COUNT(*)": "10", "MIN(delta)": "-0.99", "MAX(delta)": "-0.01"}]
    code, out, _ = verify(monkeypatch, capsys, rows)
    assert code == 1 and out[-1] == "VERIFY PUTS: FAIL (X 2024-10-01: unexpected response: keys)"
    rows = groups()
    rows[0]["extra"] = "1"                                                     # a superset is not the set
    code, out, _ = verify(monkeypatch, capsys, rows)
    assert code == 1 and out[-1] == "VERIFY PUTS: FAIL (X 2024-10-01: unexpected response: keys)"


def test_verify_runs_first(monkeypatch, capsys, tmp_path):
    code, out, s = verify(monkeypatch, capsys, groups(), "X,2024-10-01", "Y,2024-10-02")
    assert code == 0 and out[-1] == "VERIFY PUTS: PASS (2 pairs)"
    assert not (tmp_path / "real").exists()                                    # no SCHEMAS, BXM, rates, SOURCES
    assert len(s.qs) == 2 and all(q.startswith("SELECT call_put, COUNT(*) AS n") for q in s.qs)


def _calls_file(tk, dates, header=True):
    p = fr.OUT / "options" / f"{tk}.csv.gz"
    p.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(p, "wt", newline="", encoding="utf-8") as f:
        if header:
            w = csv.writer(f)
            w.writerow(["date", "act_symbol", "call_put"])
            w.writerows([d, tk, "Call"] for d in dates)
    return p


def test_verify_selectors(monkeypatch, capsys):
    _calls_file("X", ["2020-01-06", "2020-01-06", "2020-03-02", "2021-01-04"])
    assert fr._verify_dates("X,yearly") == ("X", ["2020-01-06", "2021-01-04"])
    assert fr._verify_dates("x,last") == ("X", ["2021-01-04"])
    assert fr._verify_dates("X,2024-10-01,2024-10-02") == ("X", ["2024-10-01", "2024-10-02"])
    with pytest.raises(ValueError):
        fr._verify_dates("X,2024-13-01")
    for tk, header in (("H", True), ("G", False)):                            # header only; gzip of nothing
        _calls_file(tk, [], header=header)
        assert fr._verify_dates(f"{tk},yearly") == (tk, f"no calls dates for {tk}")
    assert fr._verify_dates("ABSENT,last") == ("ABSENT", "no calls dates for ABSENT")
    code, out, s = verify(monkeypatch, capsys, groups(), "KGC,last")
    assert code == 1 and out == ["VERIFY PUTS: FAIL (KGC,last: no calls dates for KGC)"] and s.qs == []
    code, out, s = verify(monkeypatch, capsys, groups(), "X,yearly")
    assert code == 0 and out[-1] == "VERIFY PUTS: PASS (2 pairs)" and len(s.qs) == 2


def test_verify_two_pairs_one_fails(monkeypatch, capsys):
    def h(q):
        return reply(q, groups(put=("10", "-0.5", "0.3")) if "2024-10-02" in q else groups())
    code, out, _ = verify(monkeypatch, capsys, h, "X,2024-10-01,2024-10-02")
    assert code == 1 and out[-1] == "VERIFY PUTS: FAIL (X 2024-10-02: put dmax 0.3 > 0)"


def test_verify_request_failed(monkeypatch, capsys):
    def boom(url, tries=6):
        raise RuntimeError("failed after 6 tries: x")
    monkeypatch.setattr(fr, "get", boom)
    code = fr.main(["--verify-puts", "X,2024-10-01"])
    assert code == 1 and capsys.readouterr().out.splitlines() == ["VERIFY PUTS: FAIL (X 2024-10-01: request failed: RuntimeError)"]
    serve(monkeypatch, lambda q: b"not json")
    code = fr.main(["--verify-puts", "X,2024-10-01"])
    assert code == 1 and capsys.readouterr().out.splitlines() == ["VERIFY PUTS: FAIL (X 2024-10-01: request failed: JSONDecodeError)"]
    # round 2, F-2 (item 059, RI-012): the reason is chosen by exception type, never by text
    for exc, name in ((RuntimeError("failed after 6 tries: https://x/?q=unexpected response: x"), "RuntimeError"),  # (a)
                      (RuntimeError("unexpected response: status Success"), "RuntimeError"),                   # (b)
                      (ValueError("unexpected response: x"), "ValueError")):                                   # (c)
        def raiser(url, tries=6, exc=exc):
            raise exc
        monkeypatch.setattr(fr, "get", raiser)
        code = fr.main(["--verify-puts", "X,2024-10-01"])
        assert code == 1 and capsys.readouterr().out.splitlines() == [f"VERIFY PUTS: FAIL (X 2024-10-01: request failed: {name})"]


def test_verify_bad_spec(monkeypatch, capsys):
    """Round 2, A-3: a malformed SPEC is a named FAIL; the other specs still run."""
    code, out, s = verify(monkeypatch, capsys, groups(), "X", "Y,2024-13-01", "Z,2024-10-01")
    assert code == 1
    assert out == ["Z 2024-10-01 Call n=10 dmin=0.01 dmax=0.99", "Z 2024-10-01 Put n=10 dmin=-0.99 dmax=-0.01",
                   "VERIFY PUTS: FAIL (X: bad spec; Y,2024-13-01: bad spec)"]
    assert len(s.qs) == 1 and "act_symbol='Z'" in s.qs[0]


# ---------------------------------------------------------------- step 3: puts job

def _seed(tk="X", calls=None, puts=False):
    """Every other file present, so only the jobs under test run; calls: dates for the calls file or None."""
    for kind in ("prices", "dividends", "splits", "earnings", "volhist"):
        (fr.OUT / kind).mkdir(parents=True, exist_ok=True)
        (fr.OUT / kind / f"{tk}.csv").write_text("x\n")
    fr.OUT.mkdir(parents=True, exist_ok=True)
    (fr.OUT / "SCHEMAS.json").write_text("{}")
    (fr.OUT / "BXM_History.csv").write_text("x\n")
    (fr.OUT / "rates").mkdir(exist_ok=True)
    (fr.OUT / "rates" / "DTB3.csv").write_text("date,value\n")
    if calls is not None:
        _calls_file(tk, calls)
    if puts:
        (fr.OUT / "puts").mkdir(exist_ok=True)
        (fr.OUT / "puts" / f"{tk}.csv.gz").write_bytes(b"")


def put_row(i):
    return {"date": "2024-01-02", "act_symbol": "X", "expiration": "2024-02-16", "strike": str(10 + i),
            "call_put": "Put", "bid": "0.10", "ask": "0.12", "vol": "0.3", "delta": "-0.2"}


def options_server(monkeypatch, puts=(), count=None, put_status="Success"):
    def h(q):
        if q.startswith("SELECT COUNT(*) AS n"):
            return reply(q, [{"n": str(len(puts) if count is None else count)}])
        if "'Put'" in q:
            return reply(q, list(puts), status=put_status)
        return reply(q, [{"date": "2024-01-02", "act_symbol": "X", "call_put": "Call", "delta": "0.3"}])
    return serve(monkeypatch, h)


def run_main(capsys):
    code = fr.main(["--tickers", "X"])
    return code, capsys.readouterr().out, json.loads((fr.OUT / "SOURCES.json").read_text())


@pytest.fixture
def one_chunk(monkeypatch):
    monkeypatch.setattr(fr, "date_chunks", lambda start, end, n: iter([CHUNK]))


def test_calls_query_unchanged(monkeypatch, capsys, one_chunk):
    _seed()
    s = options_server(monkeypatch, puts=[put_row(0)])
    code, out, src = run_main(capsys)
    assert code == 0 and src["failed"] == [] and out.splitlines()[-1] == "ALL OK"
    assert s.qs == [CALLS_Q + ORDER, PUTS_Q + ORDER, PUTS_Q.replace("SELECT *", "SELECT COUNT(*) AS n")]
    assert "X: puts 2024-01-02 (+1, total 1)" in out
    with gzip.open(fr.OUT / "puts" / "X.csv.gz", "rt") as f:
        assert list(csv.DictReader(f)) == [put_row(0)]


def test_zero_puts_with_calls_fails(monkeypatch, capsys, one_chunk):
    _seed(calls=["2024-01-02", "2024-01-03"])
    options_server(monkeypatch)
    code, out, src = run_main(capsys)
    assert code == 1 and src["failed"] == ["X"] and out.splitlines()[-1] == "FAILED: X"
    assert "X: FAILED puts: 0 rows while calls file has 2 rows (check PUT_VALUE)" in out
    assert not (fr.OUT / "puts" / "X.csv.gz").exists()


def test_zero_puts_calls_zero(monkeypatch, capsys, one_chunk):
    for header in (True, False):                                               # header only; gzip of nothing
        _seed(calls=None)
        _calls_file("X", [], header=header)
        options_server(monkeypatch)
        code, out, src = run_main(capsys)
        assert code == 0 and src["failed"] == [] and "X: puts: 0 rows (calls 0)" in out
        assert not (fr.OUT / "puts" / "X.csv.gz").exists()


def test_puts_own_exists_check(monkeypatch, capsys, one_chunk):
    _seed(calls=["2024-01-02"])
    s = options_server(monkeypatch, puts=[put_row(0)])
    code, _, _ = run_main(capsys)                                              # v13a: calls file there
    assert code == 0 and s.qs and all("'Call'" not in q for q in s.qs) and all("'Put'" in q for q in s.qs)
    assert (fr.OUT / "puts" / "X.csv.gz").exists()
    s = options_server(monkeypatch, puts=[put_row(0)])
    code, _, _ = run_main(capsys)                                              # v13b: both there
    assert code == 0 and s.qs == []
    s = options_server(monkeypatch, puts=[put_row(1)])
    fr.fetch_puts("X", "X", fr.date(2024, 1, 2), True)                         # --force refetches the puts
    assert len(s.qs) == 2 and all("'Put'" in q for q in s.qs)
    with gzip.open(fr.OUT / "puts" / "X.csv.gz", "rt") as f:
        assert list(csv.DictReader(f)) == [put_row(1)]


@pytest.mark.parametrize("count", [4, 2])
def test_chunk_count_mismatch(monkeypatch, capsys, one_chunk, count):
    _seed(calls=["2024-01-02"])
    options_server(monkeypatch, puts=[put_row(i) for i in range(3)], count=count)
    code, out, src = run_main(capsys)
    assert code == 1 and src["failed"] == ["X"] and f"X: FAILED puts: 2024-01-02 chunk has 3 rows, COUNT {count}" in out
    assert not (fr.OUT / "puts" / "X.csv.gz").exists()


def test_puts_rowlimit_fails(monkeypatch, capsys, one_chunk):
    _seed(calls=["2024-01-02"])
    options_server(monkeypatch, puts=[put_row(0)], put_status="RowLimit")
    code, out, src = run_main(capsys)
    assert code == 1 and src["failed"] == ["X"] and "X: FAILED unexpected response: status RowLimit" in out


def test_puts_paged_with_count(monkeypatch, capsys, one_chunk):
    """1,000 + 437 rows over two pages, COUNT 1437 (03 Self-check chunk row)."""
    _seed(calls=["2024-01-02"])
    rows = [put_row(i) for i in range(1437)]

    def h(q):
        if q.startswith("SELECT COUNT(*) AS n"):
            return reply(q, [{"n": "1437"}])
        off = int(re.search(r"OFFSET (\d+)$", q).group(1))
        return reply(q, rows[off:off + fr.PAGE])
    serve(monkeypatch, h)
    code, out, _ = run_main(capsys)
    assert code == 0 and "X: puts 2024-01-02 (+1437, total 1437)" in out and "(1437 rows)" in out


def test_rerun_after_zero_retries(monkeypatch, capsys, one_chunk):
    _seed(calls=["2024-01-02"])
    options_server(monkeypatch)
    assert run_main(capsys)[0] == 1
    s = options_server(monkeypatch, puts=[put_row(0)])
    code, _, src = run_main(capsys)
    assert code == 0 and src["failed"] == [] and any("'Put'" in q for q in s.qs)


def test_puts_rows_absent(monkeypatch, capsys, one_chunk):
    """Round 2, A-2: a strict page with no `rows` key is an empty page, trusted only against COUNT(*)."""
    def server(count_reply, page_rows=None):
        def h(q):
            if q.startswith("SELECT COUNT(*) AS n"):
                return count_reply(q)
            if "'Put'" in q:
                r = {"query_execution_status": "Success", "query_execution_message": "", "sql_query": q}
                if page_rows is not None:
                    r["rows"] = page_rows
                return r
            return reply(q, [])
        return serve(monkeypatch, h)
    no_rows = lambda q: {"query_execution_status": "Success", "query_execution_message": "", "sql_query": q}
    # (i) page with no rows, COUNT 0, calls file has 1 row: the 0-row rule fails the ticker, no file
    _seed(calls=["2024-01-02"])
    server(lambda q: reply(q, [{"n": "0"}]))
    code, out, src = run_main(capsys)
    assert code == 1 and src["failed"] == ["X"]
    assert "X: FAILED puts: 0 rows while calls file has 1 rows (check PUT_VALUE)" in out
    assert not (fr.OUT / "puts" / "X.csv.gz").exists()
    # (ii) the same with a calls file of 0 rows: not a failure, no file
    _calls_file("X", [])
    server(lambda q: reply(q, [{"n": "0"}]))
    code, out, src = run_main(capsys)
    assert code == 0 and src["failed"] == [] and "X: puts: 0 rows (calls 0)" in out
    assert not (fr.OUT / "puts" / "X.csv.gz").exists()
    # (iii) page with no rows but COUNT 5: a mismatch
    _calls_file("X", ["2024-01-02"])
    server(lambda q: reply(q, [{"n": "5"}]))
    code, out, src = run_main(capsys)
    assert code == 1 and src["failed"] == ["X"] and "X: FAILED puts: 2024-01-02 chunk has 0 rows, COUNT 5" in out
    # (iv) the COUNT reply has no rows: a named error, not an IndexError
    server(no_rows, page_rows=[put_row(0)])
    code, out, src = run_main(capsys)
    assert code == 1 and src["failed"] == ["X"] and "X: FAILED unexpected response: count rows 0" in out
    assert not (fr.OUT / "puts" / "X.csv.gz").exists()
    # (v) a COUNT reply with 2 rows is the same named error (I2 round 2: kills `len(cnt) != 1` -> `<`)
    server(lambda q: reply(q, [{"n": "1"}, {"n": "1"}]), page_rows=[put_row(0)])
    code, out, src = run_main(capsys)
    assert code == 1 and src["failed"] == ["X"] and "X: FAILED unexpected response: count rows 2" in out
    assert not (fr.OUT / "puts" / "X.csv.gz").exists()


# ---------------------------------------------------------------- step 4: rates

def rates_server(monkeypatch, body):
    return serve(monkeypatch, lambda url: body.encode())


def run_rates(monkeypatch, capsys, body):
    _seed(tk="X", calls=["2024-01-02"], puts=True)
    (fr.OUT / "rates" / "DTB3.csv").unlink()
    rates_server(monkeypatch, body)
    code, out, src = run_main(capsys)
    return code, out, src, fr.OUT / "rates" / "DTB3.csv"


def test_dtb3_skip_rule(monkeypatch, capsys):
    body = "observation_date,DTB3\r\n1954-01-19,.\r\n2026-11-25,4.16\r\n2026-11-26,\r\n2026-11-27,4.17\r\n"
    code, out, src, p = run_rates(monkeypatch, capsys, body)
    assert code == 0 and src["failed"] == []
    assert p.read_text().splitlines() == ["date,value", "2026-11-25,4.16", "2026-11-27,4.17"]
    assert "rates: DTB3 2026-11-25..2026-11-27, 2 rows, 2 blank skipped" in out
    assert fr.parse_dtb3(body) == ([("2026-11-25", "4.16"), ("2026-11-27", "4.17")], 2)


@pytest.mark.parametrize("body, why", [
    ("DATE,VALUE\n2026-11-25,4.16\n", "dtb3: header DATE,VALUE"),
    ("observation_date,DTB3,x\n2026-11-25,4.16\n", "dtb3: header observation_date,DTB3,x"),
    ("", "dtb3: header "),
    ("DATE,DTB3\n2026-11-25,4.16\n", "dtb3: header DATE,DTB3"),               # 02's DATE header has no source (03)
])
def test_dtb3_header(monkeypatch, capsys, body, why):
    with pytest.raises(ValueError, match=f"^{re.escape(why)}$"):
        fr.parse_dtb3(body)
    code, out, src, p = run_rates(monkeypatch, capsys, body)
    assert code == 1 and src["failed"] == ["DTB3"] and f"DTB3: FAILED {why}" in out and not p.exists()


def test_dtb3_abc(monkeypatch, capsys):
    code, out, src, p = run_rates(monkeypatch, capsys, "observation_date,DTB3\n2026-11-25,abc\n")
    assert code == 1 and src["failed"] == ["DTB3"] and "DTB3: FAILED dtb3: 2026-11-25 value abc" in out
    assert not p.exists()
    with pytest.raises(ValueError, match="^dtb3: line 2026-11-25,4.1,6$"):
        fr.parse_dtb3("observation_date,DTB3\n2026-11-25,4.1,6\n")
    with pytest.raises(ValueError, match="^dtb3: line 2026-11-25$"):
        fr.parse_dtb3("observation_date,DTB3\n2026-11-25\n")


@pytest.mark.parametrize("v", ["nan", "inf", "-inf", "NaN"])
def test_dtb3_nan_inf(monkeypatch, capsys, v):
    code, out, src, p = run_rates(monkeypatch, capsys, f"observation_date,DTB3\n2026-11-24,4.1\n2026-11-25,{v}\n")
    assert code == 1 and src["failed"] == ["DTB3"] and f"dtb3: 2026-11-25 value {v}" in out and not p.exists()


def test_dtb3_zero_rows(monkeypatch, capsys):
    for body in ("observation_date,DTB3\n2026-11-26,\n2026-11-27,.\n", "observation_date,DTB3\n"):
        code, out, src, p = run_rates(monkeypatch, capsys, body)
        assert code == 1 and src["failed"] == ["DTB3"] and "dtb3: 0 rows" in out and not p.exists()


@pytest.mark.parametrize("body, why", [
    ("observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,4.15\n", "dtb3: 2026-11-24 not after 2026-11-25"),
    ("observation_date,DTB3\n2026-11-25,4.16\n2026-11-25,4.16\n", "dtb3: 2026-11-25 not after 2026-11-25"),
    ("observation_date,DTB3\n2026-11-25,4.16\n2026-11-24,\n", "dtb3: 2026-11-24 not after 2026-11-25"),
    ("observation_date,DTB3\n11/25/2026,4.16\n", "dtb3: date 11/25/2026"),
])
def test_dtb3_order(monkeypatch, capsys, body, why):
    code, out, src, p = run_rates(monkeypatch, capsys, body)
    assert code == 1 and src["failed"] == ["DTB3"] and f"DTB3: FAILED {why}" in out and not p.exists()


def test_sources_has_dtb3(monkeypatch, capsys):
    code, _, src, p = run_rates(monkeypatch, capsys, "observation_date,DTB3\n2026-11-25,4.16\n")
    assert code == 0 and src["dtb3"] == fr.DTB3_URL == "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTB3"
    assert p.exists()
    s = rates_server(monkeypatch, "never read")
    assert run_main(capsys)[0] == 0 and s.qs == []                             # rates file there: skipped


# ---------------------------------------------------------------- C4: real data pin

def test_real_bac_yearly_selector(monkeypatch):
    """Measured by I2 for 149 on 2026-12-10 from data/real (fetched 2026-11-13): BAC's calls file holds
    DoltHub's 2019-05-10 snapshot, so `BAC,yearly` gives 8 dates (03 expected 7, or 8 with a 2019 row)."""
    monkeypatch.setattr(fr, "OUT", DATA)
    tk, ds = fr._verify_dates("BAC,yearly")
    assert ds == ["2019-05-10", "2020-01-06", "2021-01-01", "2022-01-03", "2023-01-02", "2024-01-01",
                  "2025-01-01", "2026-01-01"]
    assert fr._verify_dates("BAC,last") == ("BAC", ["2026-11-12"])
    assert fr._verify_dates("KGC,last") == ("KGC", "no calls dates for KGC")


# ---------------------------------------------------------------- main(): unchanged jobs around the new ones

def test_main_bxm_and_tickers(monkeypatch, capsys):
    """Unchanged lines of main() that 149's conjunct rows reach: BXM fetched when absent or --force, kept
    otherwise; --tickers is stripped and upper-cased and blank entries are dropped."""
    _seed(calls=["2024-01-02"], puts=True)
    (fr.OUT / "BXM_History.csv").unlink()
    body = {fr.BXM_URL: b"Cboe BXM\n", fr.DTB3_URL: b"observation_date,DTB3\n2026-11-25,4.16\n"}
    got = []
    monkeypatch.setattr(fr, "get", lambda url, tries=6: got.append(url) or body[url])
    assert fr.main(["--tickers", " x , "]) == 0 and got == [fr.BXM_URL]
    assert (fr.OUT / "BXM_History.csv").read_bytes() == b"Cboe BXM\n"
    got.clear()
    assert fr.main(["--tickers", "X"]) == 0 and got == []                      # present: kept
    assert fr.main(["--tickers", "", "--force"]) == 0 and got == [fr.BXM_URL, fr.DTB3_URL]
    assert json.loads((fr.OUT / "SOURCES.json").read_text())["failed"] == []
