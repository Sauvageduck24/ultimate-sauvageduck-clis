from datetime import date
import json
from urllib.parse import parse_qs, urlsplit

from click.testing import CliRunner

from clis.autodoc import cli as auto
from clis.boe import cli as boe
from clis.wallapop import cli as wallapop


def result(cli, *args):
    response = CliRunner().invoke(cli, args)
    assert response.exit_code == 0, response.output
    return json.loads(response.output)


def test_wallapop_search():
    output = result(wallapop.cli, "search", "--query", "piezas C++", "--max-price", "50", "--json")
    params = parse_qs(urlsplit(output["url"]).query)
    assert params == {"keywords": ["piezas C++"], "max_sale_price": ["50.0"]}
    invalid = CliRunner().invoke(wallapop.cli, ["search", "--query", "filtro", "--max-price", "nan"])
    assert invalid.exit_code == 2


def test_wallapop_item():
    output = result(wallapop.cli, "item", "https://es.wallapop.com/item/example-3?campaign=x", "--json")
    assert output["url"] == "https://es.wallapop.com/item/example-3"


def test_wallapop_watch(tmp_path):
    opts = ("watch", "--db", str(tmp_path / "watch.sqlite3"))
    assert result(wallapop.cli, *opts, "list", "--json") == []
    saved = result(wallapop.cli, *opts, "save", "piezas", "--query", "RTX", "--json")
    assert result(wallapop.cli, *opts, "list", "--json") == [saved]


def test_autodoc_search_and_normalize():
    output = result(auto.cli, "search", "--oem", "98 155-245-80", "--json")
    assert parse_qs(urlsplit(output["url"]).query) == {"keyword": ["9815524580"]}
    rows = result(auto.cli, "normalize", "AB-1", "ab1", "--json")
    assert rows == [{"oem": "AB1", "inputs": ["AB-1", "ab1"]}]


def test_daily_filter(monkeypatch):
    def payload(url):
        assert url.endswith(f"/borme/sumario/{date(2026, 12, 4):%Y%m%d}")
        return {"data": {"sumario": {"diario": [{"item": [
            {"identificador": "A", "titulo": "Sociedad anónima", "url_html": "public"},
            {"identificador": "B", "titulo": "Otros avisos"},
        ]}]}}}
    monkeypatch.setattr(boe, "public_json", payload)
    rows = result(boe.cli, "daily", "2026-12-04", "--gazette", "borme", "--contains", "anonima", "--json")
    assert rows == [{"id": "A", "title": "Sociedad anónima", "url": "public"}]


def test_law_metadata(monkeypatch):
    source = {"identificador": "BOE-A-2006-20764", "titulo": "Una norma"}
    monkeypatch.setattr(boe, "public_json", lambda url: {"data": [source]})
    assert result(boe.cli, "law", "boe-a-2006-20764", "--json") == source
