"""Every test runs offline: socket connects raise."""
import os
import socket
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
SAMPLE = REPO / "data" / "sample"


def _blocked(*args, **kwargs):
    raise RuntimeError("network disabled in tests")


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    monkeypatch.setattr(socket.socket, "connect", _blocked)
    monkeypatch.setattr(socket.socket, "connect_ex", _blocked)
    monkeypatch.setattr(socket, "getaddrinfo", _blocked)


def child_env(**extra):
    """os.environ plus extra, with PYTHONDONTWRITEBYTECODE=1 set last so extra cannot unset it (item 141)."""
    return {**os.environ, **extra, "PYTHONDONTWRITEBYTECODE": "1"}


# 137 (RI-015): every child Python a test starts with env=None or an os.environ copy gets
# PYTHONDONTWRITEBYTECODE=1, so it writes no .pyc on import (the parent's -B is not passed on).
# A child started with -I or -E ignores it. It only stops writing: an existing pyc is still read
# (RI-015; tests/test_stale_bytecode.py). A session/module/class/package fixture runs before this function fixture,
# so a child it starts must use env=child_env() (static test in tests/test_stale_bytecode.py). That test sees direct
# calls in the fixture body only, not a helper that spawns (item 141). It accepts only argv
# [sys.executable, <str literals>] with no shell=, executable= or ** keyword, and it does not read what that child
# program runs (item 141 round 2).
@pytest.fixture(autouse=True)
def no_child_bytecode(monkeypatch):
    monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")


@pytest.fixture
def cfg():
    from ccbot.config import load_config
    return load_config(REPO / "config" / "default.json")


@pytest.fixture(scope="session")
def runs(synth_a):
    """Every registry variant on SYNTH_A with the shipped config (run once)."""
    from ccbot.backtest import run_backtest
    from ccbot.config import load_config
    from ccbot.variants import REGISTRY
    cfg = load_config(REPO / "config" / "default.json")
    return {v.id: run_backtest(synth_a, v, cfg) for v in REGISTRY}


def head(series, n):
    from dataclasses import replace
    return replace(series, df=series.df.iloc[:n], vol=series.vol.iloc[:n])


@pytest.fixture(scope="session")
def synth_a():
    from ccbot.data import load_prices
    return load_prices(SAMPLE / "SYNTH_A.csv")
