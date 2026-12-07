"""Item 048: practice account config (13 stocks, $5,000 each) and its ticker facts."""
import datetime as dt

from ccbot.config import load_config
from ccbot.rules import Day
from ccbot.tickers import enrich, load_facts

ROOT = __import__("pathlib").Path(__file__).resolve().parents[1]


def _cfg(name):
    return load_config(ROOT / "config" / name, {"tickers_file": str(ROOT / "config" / "tickers.json")})


def test_practice_gives_each_stock_5000():
    cfg = _cfg("practice.json")
    n = len(cfg["universe"])
    assert cfg["max_positions"] == n == 13
    per_stock = cfg["max_single_name_frac"] * cfg["cash"]
    assert 5000 <= per_stock < 5000 + 200      # 100 sh up to ~$50 fit, one sleeve each
    assert cfg["cash"] - n * 5000 == cfg["cash_buffer"]


def test_main_paper_account_is_5000_two_stocks():
    cfg = _cfg("paper.json")
    assert cfg["cash"] == 5000 and cfg["max_positions"] == 2 and cfg["max_single_name_frac"] == 0.5


def test_every_universe_ticker_has_sourced_facts():
    facts = load_facts(_cfg("practice.json"))
    for t in _cfg("practice.json")["universe"] + _cfg("paper.json")["universe"]:
        assert t in facts and facts[t]["sources"], t


def _blocked_for_dec_18(day_date):
    cfg = _cfg("practice.json")
    facts = load_facts(cfg)
    day = Day(day_date, 20.0, q=0.0)
    clear = {t for t in cfg["universe"]
             if (d := enrich(day, t, facts, cfg)).earnings_known and d.next_earnings > dt.date(2026, 12, 18)}
    return set(cfg["universe"]) - clear


def test_earnings_known_for_dec_18_on_2026_11_09():
    """PBR reports 2026-11-10, after this day (053): 12 of 13 clear the Dec 18 expiry."""
    assert _blocked_for_dec_18(dt.date(2026, 11, 9)) == {"PBR"}


def test_earnings_known_for_dec_18_on_2026_11_11():
    """053: after PBR's 2026-11-10 report every name clears Dec 18 (PBR estimate 2027-01-19)."""
    assert _blocked_for_dec_18(dt.date(2026, 11, 11)) == set()


def test_weekly_account_gives_each_stock_8000_and_has_facts():
    """Item 054 (trimmed to 7 quality names in 055): $8,000 each, all with sourced facts."""
    cfg = _cfg("weekly.json")
    n = len(cfg["universe"])
    assert n == cfg["max_positions"] == 7
    assert 8000 <= cfg["max_single_name_frac"] * cfg["cash"] < 8000 + 200
    facts = load_facts(cfg)
    assert all(t in facts and facts[t]["sources"] for t in cfg["universe"])
    day = Day(dt.date(2026, 11, 13), 20.0, q=0.0)
    assert all(enrich(day, t, facts, cfg).earnings_known for t in cfg["universe"])


def test_quality_account_14_names_8000_each():
    """Item 055: the 14 names scoring 4/5 or 5/5, $8,000 each, monthly; all with facts."""
    cfg = _cfg("quality.json")
    n = len(cfg["universe"])
    assert n == cfg["max_positions"] == 14
    assert 8000 <= cfg["max_single_name_frac"] * cfg["cash"] < 8000 + 200
    assert set(_cfg("weekly.json")["universe"]) <= set(cfg["universe"])
    facts = load_facts(cfg)
    assert all(t in facts and facts[t]["sources"] for t in cfg["universe"])
    day = Day(dt.date(2026, 11, 13), 20.0, q=0.0)
    assert all(enrich(day, t, facts, cfg).earnings_known for t in cfg["universe"])


def test_plan30k_accounts_total_30000_and_fit_100_share_lots():
    """Real-money plan rehearsal (2026-12-07): monthly core + bench, weekly OXY; $30,000 together."""
    mo, wk = _cfg("plan30k.json"), _cfg("plan30k_weekly.json")
    assert mo["cash"] + wk["cash"] == 30000
    assert mo["universe"][:4] == ["BMY", "VZ", "BAC", "CSX"] and mo["max_positions"] == 4
    assert wk["universe"][0] == "OXY" and wk["max_positions"] == 1
    cap = mo["max_single_name_frac"] * mo["cash"]
    for price in (62.0, 48.0, 50.0, 53.0):          # core names, Dec 2026 closes rounded up
        assert price * 100 <= cap < price * 200     # exactly one lot each
    assert (wk["cash"] - wk["cash_buffer"]) // (56.0 * 100) == 1   # OXY one lot
    facts = load_facts(mo)
    assert all(t in facts and facts[t]["sources"] for t in mo["universe"] + wk["universe"])
