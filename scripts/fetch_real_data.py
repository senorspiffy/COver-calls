"""Download free historical data for the real-quote covered-call test (item 061).

Sources (all free, no login, no API key):
  * DoltHub post-no-preference/options  - option_chain (bid/ask/IV/delta per strike) and
    volatility_history (IV and historical vol per day)
  * DoltHub post-no-preference/stocks   - ohlcv (unadjusted daily prices), dividend, split
  * DoltHub post-no-preference/earnings - earnings_calendar
  * Cboe                                 - BXM index daily history

  * FRED                                 - DTB3, 3-month T-bill rate (secondary market, discount basis)

Stdlib only. Run from the repo root (output paths are relative to it):
    python scripts/fetch_real_data.py                 # every ticker, resumes where it stopped
    python scripts/fetch_real_data.py --tickers F,T   # a subset
    python scripts/fetch_real_data.py --verify-puts BAC,yearly --verify-puts PFE,last
Writes data/real/<kind>/<TICKER>.csv(.gz) plus data/real/SOURCES.json. Safe to re-run:
a finished file is skipped unless --force.
  * data/real/options/T.csv.gz  calls (call_put 'Call'), 5-80 days to expiry
  * data/real/puts/T.csv.gz     puts (call_put PUT_VALUE), the same 5-80 day window and paging, in a
    job with its own exists-check (item 149). Each 20-day chunk must match its COUNT(*), and every
    put query is strict (see sql). A 0-row puts file is never written: 0 puts while the calls file
    has rows puts the ticker in FAILED (check PUT_VALUE); 0 puts with 0 calls rows prints
    `<T>: puts: 0 rows (calls 0)` and is not a failure. A later run fetches the puts again.
  * data/real/rates/DTB3.csv    date,value from DTB3_URL. The first line must be DTB3_HEADER; an
    empty or "." value is a day with no rate and is not written (counted as blank skipped); any
    other non-numeric or non-finite value, a bad or out-of-order date or 0 written rows is an
    error: DTB3 in FAILED and no file.
--verify-puts SPEC (repeatable) runs first, fetches nothing else, writes nothing and exits 0
(PASS) or 1 (FAIL). SPEC is T,YYYY-MM-DD[,YYYY-MM-DD...], T,yearly (the first date of each
calendar year in data/real/options/T.csv.gz) or T,last (its last date). Each (T, date) passes
only if the reply has exactly the groups 'Call' and PUT_VALUE, both deltas are numbers, call
deltas are in [0, 1] and put deltas in [-1, 0]. A malformed SPEC is a FAIL `<SPEC>: bad spec`.
A strict Success reply that echoes the query with no `rows` (absent or null) is an empty page, which
must match COUNT(*) (0); a COUNT(*) reply must have exactly one row.
"""
import argparse
import csv
import gzip
import json
import math
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, timedelta
from pathlib import Path

API = "https://www.dolthub.com/api/v1alpha1/post-no-preference/{db}/master"
BXM_URL = "https://cdn.cboe.com/api/global/us_indices/daily_prices/BXM_History.csv"
TICKERS = ["F", "VALE", "AAL", "T", "VZ", "PFE", "KMI", "CMCSA", "KEY", "HBAN", "PBR",
           "ITUB", "KGC", "OXY", "CSX", "BMY", "USB", "PYPL", "MO", "MDLZ", "BAC", "SPY"]
PAGE = 1000           # DoltHub returns at most 1000 rows per query
OUT = Path("data/real")
UA = {"User-Agent": "ccbot-research/0.1"}
# call_put value of a put row in option_chain: read from DoltHub on 2026-12-10 (work/149 B1:
# BAC 2024-10-01 has the values Call and Put); every run checks it again with --verify-puts.
PUT_VALUE = "Put"
DTB3_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTB3"
DTB3_HEADER = "observation_date,DTB3"
UNEXPECTED = "unexpected response: "
VERIFY_KEYS = {"call_put", "n", "dmin", "dmax"}


class UnexpectedResponse(RuntimeError):
    """A strict reply that does not answer the query (item 149); its text starts with UNEXPECTED.
    Sorted by type, never by text (RI-012)."""


def get(url, tries=6):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            wait = 2 ** i * 2
            print(f"  retry {i + 1}/{tries} in {wait}s: {e}", flush=True)
            time.sleep(wait)
    raise RuntimeError(f"failed after {tries} tries: {url[:200]}")


def _norm_sql(q):
    """Query text as compared with the reply's sql_query echo: strip, one trailing ';' off, strip."""
    return q.strip().removesuffix(";").strip()


def sql(db, q, tries=4, strict=False):
    """Rows of one DoltHub query. strict=True (puts and --verify-puts, item 149): the status must be
    Success (RowLimit is an error), the reply must echo this query (a dropped query comes back as
    Success with other rows, work/149 B8) and rows must be a list of objects; else UnexpectedResponse
    'unexpected response: <what>'. Absent or null rows on a Success reply that echoes this query is an
    empty page ([]); fetch_puts checks it against COUNT(*). strict=False keeps the calls path as it was."""
    url = API.format(db=db) + "?q=" + urllib.parse.quote(q)
    for i in range(tries):
        d = json.loads(get(url))
        if "deadline exceeded" not in str(d.get("query_execution_message")) or i == tries - 1:
            break
        print(f"  server timeout, retry {i + 1}/{tries - 1}", flush=True)
        time.sleep(10 * (i + 1))
    if strict:
        st, echo, rows = d.get("query_execution_status"), str(d.get("sql_query")), d.get("rows")
        if st != "Success":
            raise UnexpectedResponse(f"{UNEXPECTED}status {st}")
        if _norm_sql(echo) != _norm_sql(q):
            raise UnexpectedResponse(f"{UNEXPECTED}echo {echo[:80]}")
        # absent or null rows on a Success reply that echoes this query: an empty page; fetch_puts
        # checks it against COUNT(*) (item 149 round 2, A-2)
        if rows is not None and not (isinstance(rows, list) and all(isinstance(r, dict) for r in rows)):
            raise UnexpectedResponse(f"{UNEXPECTED}rows not a list of objects")
    if d.get("query_execution_status") not in ("Success", "RowLimit"):
        raise RuntimeError(f"{db}: {d.get('query_execution_status')} {d.get('query_execution_message')}\n{q}")
    time.sleep(0.4)
    return d.get("rows", []) or []


def paged(db, q_base, order, strict=False):
    rows, off = [], 0
    while True:
        part = sql(db, f"{q_base} ORDER BY {order} LIMIT {PAGE} OFFSET {off}", strict=strict)
        rows += part
        if len(part) < PAGE:
            return rows
        off += PAGE


def write(path, rows, gz=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".part")
    opener = gzip.open if gz else open
    with opener(tmp, "wt", newline="", encoding="utf-8") as f:
        if rows:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    tmp.replace(path)
    print(f"  wrote {path} ({len(rows)} rows)", flush=True)


def schemas():
    out = {}
    for db, tables in {"options": ["option_chain", "volatility_history"],
                       "stocks": ["ohlcv", "dividend", "split"],
                       "earnings": ["earnings_calendar"]}.items():
        for t in tables:
            out[f"{db}.{t}"] = sql(db, f"DESCRIBE `{t}`")
    return out


def date_chunks(start, end, n):
    """Weekdays from start to end as SQL IN-lists of n dates. DoltHub times out on
    date range scans (PK is date-first but ranges are not index-optimised); IN-lists are fast."""
    days, d = [], start
    while d <= end:
        if d.weekday() < 5:
            days.append(d.isoformat())
        d += timedelta(days=1)
    for i in range(0, len(days), n):
        part = days[i:i + n]
        yield part[0], "(" + ",".join(f"'{x}'" for x in part) + ")"


def chunked(db, q_fmt, order, start, n):
    rows = []
    for first, inl in date_chunks(start, date.today(), n):
        rows += paged(db, q_fmt.format(dates=inl), order)
    return rows


def fetch_ticker(tk, start, force):
    s = tk.replace("'", "")
    jobs = {
        OUT / "prices" / f"{tk}.csv": ("stocks", f"SELECT * FROM ohlcv WHERE date IN {{dates}} AND act_symbol='{s}'", "date"),
        OUT / "dividends" / f"{tk}.csv": ("stocks", f"SELECT * FROM dividend WHERE act_symbol='{s}'", "ex_date"),
        OUT / "splits" / f"{tk}.csv": ("stocks", f"SELECT * FROM split WHERE act_symbol='{s}'", "ex_date"),
        OUT / "earnings" / f"{tk}.csv": ("earnings", f"SELECT * FROM earnings_calendar WHERE act_symbol='{s}'", "date"),
        OUT / "volhist" / f"{tk}.csv": ("options", f"SELECT * FROM volatility_history WHERE date IN {{dates}} AND act_symbol='{s}'", "date"),
    }
    for path, (db, q, order) in jobs.items():
        if path.exists() and not force:
            continue
        print(f"{tk}: {path.parent.name}", flush=True)
        write(path, chunked(db, q, order, start, 120) if "{dates}" in q else paged(db, q, order))
    # Calls only, 5-80 days to expiry: everything a 1-week to 2-month covered call can use.
    opath = OUT / "options" / f"{tk}.csv.gz"
    if not (opath.exists() and not force):
        rows = []
        for first, inl in date_chunks(start, date.today(), 20):
            q = (f"SELECT * FROM option_chain WHERE date IN {inl} AND act_symbol='{s}' "
                 f"AND call_put = 'Call' AND expiration >= DATE_ADD(date, INTERVAL 5 DAY) "
                 f"AND expiration <= DATE_ADD(date, INTERVAL 80 DAY)")
            part = paged("options", q, "date, expiration, strike")
            rows += part
            print(f"{tk}: options {first} (+{len(part)}, total {len(rows)})", flush=True)
        write(opath, rows, gz=True)
    fetch_puts(tk, s, start, force)


def _calls_rows(path):
    """Data rows (header excluded) in a gzipped calls file; a gzip of nothing has 0."""
    with gzip.open(path, "rt", newline="", encoding="utf-8") as f:
        return len(list(csv.reader(f))[1:])


def fetch_puts(tk, s, start, force):
    """Puts, 5-80 days to expiry, the calls query with PUT_VALUE (item 149). Own exists-check;
    strict pages plus a COUNT(*) per chunk; never writes a 0-row file (see the module docstring)."""
    ppath = OUT / "puts" / f"{tk}.csv.gz"
    if ppath.exists() and not force:
        return
    rows = []
    for first, inl in date_chunks(start, date.today(), 20):
        where = (f"WHERE date IN {inl} AND act_symbol='{s}' "
                 f"AND call_put = '{PUT_VALUE}' AND expiration >= DATE_ADD(date, INTERVAL 5 DAY) "
                 f"AND expiration <= DATE_ADD(date, INTERVAL 80 DAY)")
        part = paged("options", f"SELECT * FROM option_chain {where}", "date, expiration, strike", strict=True)
        cnt = sql("options", f"SELECT COUNT(*) AS n FROM option_chain {where}", strict=True)
        if len(cnt) != 1:
            raise UnexpectedResponse(f"{UNEXPECTED}count rows {len(cnt)}")
        n = int(cnt[0]["n"])
        if n != len(part):
            raise RuntimeError(f"puts: {first} chunk has {len(part)} rows, COUNT {n}")
        rows += part
        print(f"{tk}: puts {first} (+{len(part)}, total {len(rows)})", flush=True)
    if rows:
        write(ppath, rows, gz=True)
        return
    calls = _calls_rows(OUT / "options" / f"{tk}.csv.gz")
    if calls > 0:
        raise RuntimeError(f"puts: 0 rows while calls file has {calls} rows (check PUT_VALUE)")
    print(f"{tk}: puts: 0 rows (calls 0)", flush=True)


def parse_dtb3(text):
    """(rows [(date, value)], blank skipped) from FRED's DTB3 CSV; ValueError 'dtb3: ...' on anything
    else (see the module docstring)."""
    lines = [ln.removesuffix("\r") for ln in text.split("\n")]
    if lines[0] != DTB3_HEADER:
        raise ValueError(f"dtb3: header {lines[0][:80]}")
    rows, blank, prev = [], 0, date.min
    for ln in lines[1:]:
        if not ln:
            continue
        f = ln.split(",")
        if len(f) != 2:
            raise ValueError(f"dtb3: line {ln[:80]}")
        try:
            d = date.fromisoformat(f[0])
        except ValueError:
            raise ValueError(f"dtb3: date {f[0][:20]}") from None
        if not d > prev:
            raise ValueError(f"dtb3: {d} not after {prev}")
        prev = d
        if f[1] in ("", "."):
            blank += 1
            continue
        try:
            ok = math.isfinite(float(f[1]))
        except ValueError:
            ok = False
        if not ok:
            raise ValueError(f"dtb3: {d} value {f[1][:20]}")
        rows.append((d.isoformat(), f[1]))
    if not rows:
        raise ValueError("dtb3: 0 rows")
    return rows, blank


def fetch_rates(force):
    rpath = OUT / "rates" / "DTB3.csv"
    if rpath.exists() and not force:
        return
    rows, blank = parse_dtb3(get(DTB3_URL).decode("utf-8"))
    write(rpath, [{"date": d, "value": v} for d, v in rows])
    print(f"rates: DTB3 {rows[0][0]}..{rows[-1][0]}, {len(rows)} rows, {blank} blank skipped", flush=True)


def _calls_dates(tk):
    """Sorted dates in OUT/options/<tk>.csv.gz; [] when the file is absent or has no data rows."""
    p = OUT / "options" / f"{tk}.csv.gz"
    if not p.exists():
        return []
    with gzip.open(p, "rt", newline="", encoding="utf-8") as f:
        return sorted({r["date"] for r in csv.DictReader(f)})


def _verify_dates(spec):
    """(T, [dates]) or (T, reason) for one --verify-puts SPEC. A malformed date raises ValueError."""
    tk, _, rest = spec.partition(",")
    tk = tk.strip().upper()
    if rest in ("yearly", "last"):
        ds = _calls_dates(tk)
        if not ds:
            return tk, f"no calls dates for {tk}"
        return tk, (ds[-1:] if rest == "last" else sorted({d[:4]: d for d in reversed(ds)}.values()))
    return tk, [date.fromisoformat(x.strip()).isoformat() for x in rest.split(",")]


def verify_pair(tk, d):
    """(ok, group lines, reason or None) for one ticker-date: one strict GROUP BY query."""
    q = (f"SELECT call_put, COUNT(*) AS n, MIN(delta) AS dmin, MAX(delta) AS dmax FROM option_chain "
         f"WHERE date IN ('{d}') AND act_symbol='{tk}' GROUP BY call_put")
    try:
        rows = sql("options", q, strict=True)
    except UnexpectedResponse as e:
        return False, [], str(e)
    except Exception as e:  # every other failure is a FAIL with a reason, never a pass
        return False, [], f"request failed: {type(e).__name__}"
    lines = [f"{tk} {d} {r.get('call_put')} n={r.get('n')} dmin={r.get('dmin')} dmax={r.get('dmax')}" for r in rows]
    if not rows:
        return False, lines, "no rows"
    if any(set(r) != VERIFY_KEYS for r in rows):
        return False, lines, f"{UNEXPECTED}keys"
    g = {r["call_put"]: r for r in rows}
    if set(g) != {"Call", PUT_VALUE}:
        return False, lines, f"values {sorted(map(str, g))}"
    num = {}
    for cp in ("Call", PUT_VALUE):
        try:
            lo, hi = float(g[cp]["dmin"]), float(g[cp]["dmax"])
            ok = math.isfinite(lo) and math.isfinite(hi)
        except (TypeError, ValueError):
            ok = False
        if not ok:
            return False, lines, f"{cp.lower()} delta not a number"
        num[cp] = (lo, hi)
    (clo, chi), (plo, phi) = num["Call"], num[PUT_VALUE]
    if clo < 0:
        return False, lines, f"call dmin {g['Call']['dmin']} < 0"
    if chi > 1:
        return False, lines, f"call dmax {g['Call']['dmax']} > 1"
    if phi > 0:
        return False, lines, f"put dmax {g[PUT_VALUE]['dmax']} > 0"
    if plo < -1:
        return False, lines, f"put dmin {g[PUT_VALUE]['dmin']} < -1"
    return True, lines, None


def verify_puts(specs):
    """Prints one line per group and a final VERIFY PUTS line; returns 0 (PASS) or 1 (FAIL)."""
    fails, k = [], 0
    for spec in specs:
        try:
            tk, ds = _verify_dates(spec)
        except ValueError:
            fails.append(f"{spec}: bad spec")
            continue
        if isinstance(ds, str):
            fails.append(f"{spec}: {ds}")
            continue
        for d in ds:
            k += 1
            ok, lines, why = verify_pair(tk, d)
            for ln in lines:
                print(ln, flush=True)
            if not ok:
                fails.append(f"{tk} {d}: {why}")
    if fails:
        print("VERIFY PUTS: FAIL (" + "; ".join(fails) + ")", flush=True)
        return 1
    print(f"VERIFY PUTS: PASS ({k} pairs)", flush=True)
    return 0


def run_fetch(a):
    """Everything after argument parsing (item 149 round 2: own name, so conjuncts keys do not share
    realtest main's `main/` prefix)."""
    if a.verify_puts:
        return verify_puts(a.verify_puts)
    start = date.fromisoformat(a.start)
    OUT.mkdir(parents=True, exist_ok=True)
    sch = OUT / "SCHEMAS.json"
    if not sch.exists():
        sch.write_text(json.dumps(schemas(), indent=1), encoding="utf-8")
    bxm = OUT / "BXM_History.csv"
    if not bxm.exists() or a.force:
        bxm.write_bytes(get(BXM_URL))
        print(f"  wrote {bxm}", flush=True)
    failed = []
    for tk in [t.strip().upper() for t in a.tickers.split(",") if t.strip()]:
        try:
            fetch_ticker(tk, start, a.force)
        except Exception as e:  # keep going; report at the end
            print(f"{tk}: FAILED {e}", flush=True)
            failed.append(tk)
    try:
        fetch_rates(a.force)
    except Exception as e:  # keep going; report at the end
        print(f"DTB3: FAILED {e}", flush=True)
        failed.append("DTB3")
    (OUT / "SOURCES.json").write_text(json.dumps({
        "fetched": date.today().isoformat(),
        "dolthub": "https://www.dolthub.com/repositories/post-no-preference (options, stocks, earnings)",
        "bxm": BXM_URL, "dtb3": DTB3_URL, "start": a.start, "failed": failed}, indent=1), encoding="utf-8")
    print("FAILED: " + ",".join(failed) if failed else "ALL OK")
    return 1 if failed else 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tickers", default=",".join(TICKERS))
    ap.add_argument("--start", default="2019-01-01")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--verify-puts", action="append", metavar="SPEC",
                    help="T,YYYY-MM-DD[,...] | T,yearly | T,last; repeatable; runs alone and exits")
    return run_fetch(ap.parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
