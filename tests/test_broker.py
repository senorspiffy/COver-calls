import datetime as dt

import pandas as pd
import pytest

from conftest import head
from helpers import write_path
from ccbot.backtest import run_backtest
from ccbot.bot import run_daily
import ccbot.broker.sim as sim
from ccbot.broker.base import OptionOrder, OrderRejected, occ_symbol, parse_occ, validate
from ccbot.broker.sim import SimBroker
from ccbot.data import DataError
from ccbot.rules import Short, State
from ccbot.variants import BY_ID

EXP = dt.date(2026, 11, 20)
SETTLE = ("EXPIRED", "ASSIGNED", "EARLY_ASSIGNED")
NON_OPTION_ACTIONS = {"BUY_SHARES", "NONE", "DIVIDEND", "DIVIDEND_UNKNOWN"}


def _state(shares=100, option=None):
    return State(cash=600, ticker="X", shares=shares, option=option)


def _order(**kw):
    base = dict(underlying="X", expiry=EXP, strike=26.0, kind="C", side="SELL_TO_OPEN", qty=1, limit=0.30)
    return OptionOrder(**{**base, **kw})


@pytest.mark.parametrize("kw,reason", [
    ({"order_type": "MARKET"}, "MARKET_NOT_ALLOWED"),
    ({"order_type": "TRAILING_STOP_LOSS"}, "TRAILING_NOT_ALLOWED"),
    ({"tif": "GTC"}, "SELL_GTC_NOT_ALLOWED"),
    ({"limit": 0.475}, "LIMIT_OFF_TICK"),
    ({"qty": 2}, "NAKED_CALL"),
])
def test_order_rules_reject(kw, reason):
    with pytest.raises(OrderRejected) as e:
        validate(_order(**kw), _state(), 600)
    assert e.value.reason == reason


def test_naked_call_without_shares():
    with pytest.raises(OrderRejected, match="NAKED_CALL"):
        validate(_order(), _state(shares=0), 600)


def test_gtc_buy_to_close_accepted():
    held = Short("C", 26.0, EXP, 1, 0.30, dt.date(2026, 10, 19))
    assert validate(_order(side="BUY_TO_CLOSE", tif="GTC", limit=0.15), _state(option=held), 600)


def test_csp_needs_cash():
    with pytest.raises(OrderRejected, match="CSP_CASH"):
        validate(_order(kind="P", strike=22.0), _state(shares=0), 2199.99)
    assert validate(_order(kind="P", strike=22.0), _state(shares=0), 2200)


def test_occ_round_trip():
    assert occ_symbol("SOFI", dt.date(2026, 11, 6), "C", 17.5) == "SOFI261106C00017500"
    assert parse_occ("SOFI261106C00017500") == ("SOFI", dt.date(2026, 11, 6), "C", 17.5)


@pytest.fixture
def flat(tmp_path):
    return write_path(tmp_path / "X.csv", [24] * 40), tmp_path / "ledger.json"


def _buy_and_sell(b, series, cfg):
    d0 = series.df.index[0].date()
    b.advance(d0)
    assert b.buy_shares("X", 100, 24).status == "FILLED"
    syms = [s for s in b.list_option_contracts("X", EXP, EXP, 26, 26) if parse_occ(s)[2] == "C"]
    q = b.get_option_snapshots(syms)[0]
    return d0, q


def test_sim_limits_day_and_gtc(flat, cfg):
    series, ledger = flat
    b = SimBroker(cfg, series=series, ledger_path=ledger)
    d0, q = _buy_and_sell(b, series, cfg)
    assert b.preview(_order(limit=q.bid))["bid"] == q.bid
    assert b.submit(_order(limit=round(q.bid + 0.05, 2))).status == "RESTING"   # above the bid: no fill
    events = b.advance(series.df.index[1].date())
    assert [e["action"] for e in events] == ["CANCELLED"] and b.orders == []    # DAY order gone next day
    b.advance(series.df.index[2].date())
    q = b.get_option_snapshots([q.symbol])[0]
    assert b.submit(_order(limit=q.bid)).status == "FILLED"
    target = round(q.ask * 0.6, 2)
    assert b.submit(_order(side="BUY_TO_CLOSE", tif="GTC", limit=target)).status == "RESTING"
    filled = []
    for d in series.df.index[3:]:
        filled += [e for e in b.advance(d.date()) if e.get("status") == "FILLED"]
        if filled:
            break
    assert filled and b.get_positions().get("X").option is None and filled[0]["fill"] == target


def test_ledger_survives_restart(flat, cfg):
    series, ledger = flat
    b = SimBroker(cfg, series=series, ledger_path=ledger)
    _, q = _buy_and_sell(b, series, cfg)
    b.submit(_order(limit=q.bid))
    again = SimBroker(cfg, series=series, ledger_path=ledger)
    assert again.get_positions() == b.get_positions() and again.get_cash() == b.get_cash()
    assert again.date == b.date


def test_bot_on_simbroker_matches_backtest_v0(synth_a, cfg, tmp_path):
    series = head(synth_a, 300)
    bt = run_backtest(series, BY_ID["V0"], cfg).trades
    want = [(r["date"], r["action"], r["strike"] if r["action"] != "BUY_SHARES" else None,
             r["expiry"] if r["action"] != "BUY_SHARES" else None, round(r["price"], 4))
            for _, r in bt[bt["action"].isin(["SELL_CALL", "BUY_SHARES"])].iterrows()]
    broker = SimBroker(cfg, series=series, ledger_path=tmp_path / "state" / "sim_ledger.json")
    got, got_s = [], []
    for d in series.df.index:
        scan = run_daily(d.date(), broker, cfg, "V0", state_dir=tmp_path / "state", reports_dir=tmp_path / "r")
        for r in scan["decisions"]:
            if r["action"] in ("SELL_CALL", "BUY_SHARES") and r["status"] == "FILLED":
                strike = expiry = None
                if r["action"] == "SELL_CALL":
                    _, expiry, _, strike = parse_occ(r["contract"])
                got.append((d.date(), r["action"], strike, expiry, round(r["fill"], 4)))
            if r["action"] in SETTLE:
                und, expiry, _, strike = parse_occ(r["contract"])
                assert und == "SYNTH_A"
                got_s.append((d.date(), r["action"], strike, expiry))
    assert len(want) > 5 and got == want
    want_s = [(r["date"], r["action"], r["strike"], r["expiry"])
              for _, r in bt[bt["action"].isin(SETTLE)].iterrows()]
    assert got_s == want_s and len(want_s) >= 1
    # 150 (ii): every option-action row in the paper log names a contract on its own ticker
    trades = pd.read_csv(tmp_path / "state" / "paper_trades.csv", dtype=str, keep_default_na=False)
    bad = [(r["date"], r["action"], r["ticker"], r["contract"]) for _, r in trades.iterrows()
           if r["action"] not in NON_OPTION_ACTIONS
           and (r["contract"] == "" or parse_occ(r["contract"])[0] != r["ticker"])]
    assert bad == []


SOLD = "X261120C00026000"


def _sold(tmp_path, cfg, closes, dividends=None):
    """Buy 100 X and sell the 2026-11-20 26C on 2026-10-19."""
    series = write_path(tmp_path / "X.csv", closes, dividends=dividends)
    b = SimBroker(cfg, series=series, ledger_path=tmp_path / "state" / "sim_ledger.json")
    _, q = _buy_and_sell(b, series, cfg)
    assert b.submit(_order(limit=q.bid)).status == "FILLED"
    assert q.symbol == SOLD
    return b, series, q


def _advance_through(b, series, last):
    events = []
    for d in series.df.index:
        if dt.date(2026, 10, 19) < d.date() <= last:
            events += b.advance(d.date())
    return events


def _daily(b, cfg, tmp_path, date):
    return run_daily(date, b, cfg, "V0", state_dir=tmp_path / "state", reports_dir=tmp_path / "r")


def _trades(tmp_path):
    return pd.read_csv(tmp_path / "state" / "paper_trades.csv", dtype=str, keep_default_na=False)


@pytest.mark.parametrize("closes,action", [([24] * 40, "EXPIRED"), ([24] * 10 + [30] * 30, "ASSIGNED")],
                         ids=["expired", "assigned"])
def test_settlement_row_names_sold_contract(tmp_path, cfg, closes, action):
    b, series, q = _sold(tmp_path, cfg, closes)
    _advance_through(b, series, dt.date(2026, 11, 19))
    scan = _daily(b, cfg, tmp_path, EXP)
    rows = _trades(tmp_path)
    hit = rows[rows["action"] == action]
    assert len(hit) == 1
    assert hit.iloc[0]["contract"] == SOLD == q.symbol and hit.iloc[0]["ticker"] == "X"
    assert [r["contract"] for r in scan["decisions"] if r["action"] == action] == [SOLD]


def test_settlement_row_early_assigned(tmp_path, cfg):
    b, series, _ = _sold(tmp_path, cfg, [24] * 10 + [30] * 30, dividends={dt.date(2026, 11, 13): 0.50})
    _advance_through(b, series, dt.date(2026, 11, 11))
    _daily(b, cfg, tmp_path, dt.date(2026, 11, 12))
    rows = _trades(tmp_path)
    hit = rows[rows["action"] == "EARLY_ASSIGNED"]
    assert len(hit) == 1 and hit.iloc[0]["contract"] == SOLD


def test_check_na_event_names_contract(tmp_path, cfg, monkeypatch):
    b, _, _ = _sold(tmp_path, cfg, [24] * 40)
    monkeypatch.setattr(sim, "settle_day", lambda st, day, cfg: [
        {"action": "EARLY_ASSIGN_CHECK_NA", "kind": "C", "strike": 26.0, "expiry": EXP, "qty": 1,
         "price": None, "fees": 0.0, "detail": "x"}])
    events = b.advance(dt.date(2026, 10, 20))
    assert len(events) == 1
    assert events[0]["contract"] == SOLD and events[0]["ticker"] == "X"


@pytest.mark.parametrize("case,field", [("all", "kind"), ("kind", "kind"), ("strike", "strike"),
                                        ("expiry", "expiry"), ("strike_nan", "strike")],
                         ids=["all", "kind", "strike", "expiry", "strike_nan"])
def test_settlement_event_without_fields_raises(tmp_path, cfg, monkeypatch, case, field):
    b, series, _ = _sold(tmp_path, cfg, [24] * 40)
    event = {"action": "EXPIRED", "kind": "C", "strike": 26.0, "expiry": EXP, "qty": 1, "price": 0.0, "fees": 0.0}
    if case == "all":
        for k in ("kind", "strike", "expiry"):
            del event[k]
    elif case == "strike_nan":
        event["strike"] = float("nan")
    else:
        event[case] = None
    monkeypatch.setattr(sim, "settle_day", lambda st, day, cfg: [dict(event)])
    with pytest.raises(DataError, match=rf"SETTLEMENT_CONTRACT_UNKNOWN: EXPIRED for X has no .*{field}"):
        _daily(b, cfg, tmp_path, dt.date(2026, 10, 20))
    assert not (tmp_path / "state" / "paper_trades.csv").exists()
    again = SimBroker(cfg, series=series, ledger_path=tmp_path / "state" / "sim_ledger.json")
    assert again.date == dt.date(2026, 10, 19)


def test_dividend_event_has_no_contract(tmp_path, cfg):
    series = write_path(tmp_path / "X.csv", [24] * 40, dividends={dt.date(2026, 10, 26): 0.10})
    b = SimBroker(cfg, series=series, ledger_path=tmp_path / "state" / "sim_ledger.json")
    b.advance(dt.date(2026, 10, 19))
    assert b.buy_shares("X", 100, 24).status == "FILLED"
    events = _advance_through(b, series, dt.date(2026, 10, 26))
    div = [e for e in events if e["action"] == "DIVIDEND"]
    assert len(div) == 1
    assert "contract" not in div[0] and div[0]["ticker"] == "X"
