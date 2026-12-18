"""Catalog bulk "Set release year" action - file writers are stubbed, so the
real overrides.py is never touched."""

import json

import pytest

from admin import create_app, file_ops


@pytest.fixture
def calls(monkeypatch):
    recorded = []
    monkeypatch.setattr(file_ops, "list_overrides", lambda: {"a": {}, "b": {}})
    monkeypatch.setattr(file_ops, "apply_override", lambda eid, fields: recorded.append(("set", eid, fields)))
    monkeypatch.setattr(file_ops, "remove_override_fields", lambda eid, fields: recorded.append(("clear", eid, fields)))
    return recorded


def _post(year):
    client = create_app().test_client()
    return client.post("/catalog/bulk", data={
        "entry_ids": json.dumps(["a", "b", "unknown"]), "action": "set_release_year", "source_release_year": year,
    })


def test_bulk_sets_release_year_on_known_rows(calls):
    assert _post("1975").status_code == 302
    assert calls == [("set", "a", {"source_release_year": 1975}), ("set", "b", {"source_release_year": 1975})]


def test_bulk_blank_year_clears_it(calls):
    _post("")
    assert calls == [("clear", "a", ("source_release_year",)), ("clear", "b", ("source_release_year",))]


@pytest.mark.parametrize("year", ["abc", "1200", "3000"])
def test_bulk_rejects_implausible_year(calls, year):
    _post(year)
    assert calls == []
