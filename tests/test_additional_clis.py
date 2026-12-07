import json
from urllib.parse import parse_qs, urlsplit

from click.testing import CliRunner
import pytest

from clis.academic_deadlines import cli as academic
from clis.boe_subastas import cli as auctions
from clis.datosgob import cli as datos
from clis.eurostat import cli as eurostat
from clis.fuel_spain import cli as fuel
from clis.idealista import cli as idealista
from clis.ine import cli as ine
from clis.insurance_renewal import cli as renewal
from clis.ovoko import cli as ovoko
from clis.rastreator import cli as rastreator


def result(module, *args):
    response = CliRunner().invoke(module.cli, [*args, "--json"])
    assert response.exit_code == 0, response.output
    return json.loads(response.output)


def csv_file(tmp_path, text, name="data.csv"):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8-sig")
    return str(path)


def test_ovoko():
    row = result(ovoko, "search", "--oem", "98-15 5245-80")
    assert parse_qs(urlsplit(row["url"]).query) == {"q": ["9815524580"], "exact": ["1"]}


def test_rastreator(tmp_path):
    file = csv_file(tmp_path, 'provider,annual_eur,coverage\nA,"39,90",total\nB,9.98,basic\n')
    rows = result(rastreator, "compare", file)
    assert [row["provider"] for row in rows] == ["B", "A"]
    assert rows[-1]["coverage"] == "total"
    assert result(rastreator, "browse", "coche")["url"].endswith("/seguros-de-coche")


def test_idealista(tmp_path):
    file = csv_file(tmp_path, "label,price_eur,area_m2\nuno,100000,100\ndos,80000,50\n")
    assert result(idealista, "compare", file)[0]["price_eur_per_m2"] == "1000.00"
    assert result(idealista, "compare", file, "--sort", "price")[0]["label"] == "dos"
    assert result(idealista, "browse", "alquiler", "malaga-malaga")["url"].endswith("/alquiler-viviendas/malaga-malaga/")


def test_idealista_rejects_zero_area(tmp_path):
    file = csv_file(tmp_path, "label,price_eur,area_m2\nuno,100000,0\n")
    response = CliRunner().invoke(idealista.cli, ["compare", file])
    assert response.exit_code == 1
    assert "area_m2" in response.output


def test_auctions(monkeypatch):
    monkeypatch.setattr(auctions, "daily_records", lambda *args: iter([
        {"title": "Anuncio de subasta pública en Málaga"},
        {"title": "Anuncio de subasta pública en Cádiz"},
        {"title": "Anuncio de Málaga"},
    ]))
    assert result(auctions, "daily", "2026-12-04", "--contains", "malaga") == [
        {"title": "Anuncio de subasta pública en Málaga"}
    ]


def test_ine(monkeypatch):
    def public(url):
        assert url.endswith("DATOS_TABLA/50902?nult=2")
        return [{"Nombre": "uno"}, {"Nombre": "dos"}]
    monkeypatch.setattr(ine, "public_json", public)
    assert result(ine, "table", "50902", "--latest", "2", "--limit", "1") == {
        "table_id": 50902, "total_series": 2, "series": [{"Nombre": "uno"}]
    }


def test_eurostat(monkeypatch):
    def public(url):
        params = parse_qs(urlsplit(url).query)
        assert params["geo"] == ["ES"] and params["time"] == ["2024"]
        assert params["age"] == ["TOTAL", "Y18"]
        return {"class": "dataset", "value": {"0": 100}}
    monkeypatch.setattr(eurostat, "public_json", public)
    row = result(eurostat, "data", "demo_pjan", "--geo", "es", "--time", "2024",
                 "--dimension", "age", "TOTAL", "--dimension", "age", "Y18")
    assert row["value"] == {"0": 100}


def test_datosgob(monkeypatch):
    def public(url):
        assert "/keyword/energ%C3%ADa.json?" in url
        assert parse_qs(urlsplit(url).query)["_page"] == ["0"]
        return {"result": {"items": [{"identifier": "i", "title": "Dataset", "_about": "public"}]}}
    monkeypatch.setattr(datos, "public_json", public)
    assert result(datos, "datasets", "--keyword", "energía")["datasets"][0]["id"] == "i"


def test_fuel(monkeypatch):
    def public(url):
        assert url.endswith("FiltroProvincia/04")
        return {"Fecha": "example", "ListaEESSPrecio": [
            {"Municipio": "MÁLAGA", "Precio Gasoleo A": "1,8"},
            {"Municipio": "MÁLAGA", "Precio Gasoleo A": "1,13"},
            {"Municipio": "MÁLAGA", "Precio Gasoleo A": ""},
            {"Municipio": "CÁDIZ", "Precio Gasoleo A": "1,10"},
        ]}
    monkeypatch.setattr(fuel, "public_json", public)
    rows = result(fuel, "prices", "--province", "4", "--municipality", "malaga", "--fuel", "diesel")
    assert [row["euros_per_litre"] for row in rows["stations"]] == ["1.13", "1.8"]


def test_fuel_saved_file(tmp_path, monkeypatch):
    def offline(url):
        pytest.fail("A local snapshot must not make HTTP requests")
    monkeypatch.setattr(fuel, "public_json", offline)
    path = tmp_path / "fuel.json"
    path.write_text(json.dumps({"Fecha": "example", "ListaEESSPrecio": [
        {"IDProvincia": "29", "Rótulo": "Selected", "Precio Gasoleo A": "1,55"},
        {"IDProvincia": "04", "Rótulo": "Other", "Precio Gasoleo A": "1,05"},
    ]}), encoding="utf-8")
    result_data = result(fuel, "prices", "--province", "29", "--fuel", "diesel", "--input", str(path))
    assert result_data["published_at"] == "example"
    assert [row["station"] for row in result_data["stations"]] == ["Selected"]


@pytest.mark.parametrize(("kind", "date_key"), [("renewal", "renewal_date"), ("notice", "notice_date")])
def test_renewal(tmp_path, kind, date_key):
    file = csv_file(tmp_path, f"policy,{date_key}\nx,2026-12-09\ny,2026-12-10\n")
    assert result(renewal, "upcoming", file, "--kind", kind, "--from", "2026-12-07", "--days", "2") == [
        {"policy": "x", date_key: "2026-12-09"}
    ]


def test_academic_combines_csv(tmp_path):
    one = csv_file(tmp_path, "title,due_date,course\nLab,2026-12-09,SEM\n", "a.csv")
    two = csv_file(tmp_path, "title,due_date,course\nLab,2026-12-09,SEM\nLab,2026-12-09,IA\n", "b.csv")
    rows = result(academic, "upcoming", one, two, "--from", "2026-12-07")
    assert len(rows) == 2 and [row["course"] for row in rows] == ["IA", "SEM"]
