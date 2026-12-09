"""Run record plugin for scripts/mutants.py (item 140). Loaded only as `-p _mutants_rec` from a copy in the
runner's temp dir; writes JSON lines to the file $MUTANTS_RECORD names when pytest_configure runs (read once,
so a test that changes the variable cannot move or break the record); never catches an exception.

Lines: `{"start": true}` (pytest_configure), `{"collected": [<nodeid>, ...]}` (pytest_collection_finish, after
-k/--deselect), `{"memory": <nodeid>, "when": <phase>}` (each report whose exception is a MemoryError, any
phase). Each write opens the file in append mode and closes it, so a later kill loses no buffered line.
"""
import json
import os

import pytest

_PATH = None


def _write(obj):
    with open(_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj) + "\n")


def pytest_configure(config):
    global _PATH
    _PATH = os.environ["MUTANTS_RECORD"]
    _write({"start": True})


def pytest_collection_finish(session):
    _write({"collected": [i.nodeid for i in session.items]})


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_makereport(item, call):
    """Records a MemoryError of any phase; returns None, so the builtin impl still makes the report (C2)."""
    if call.excinfo is not None and isinstance(call.excinfo.value, MemoryError):
        _write({"memory": item.nodeid, "when": call.when})
    return None
