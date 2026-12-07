import json
from urllib.parse import parse_qs, urlsplit

from click.testing import CliRunner
import pytest

from clis.autoscout24 import cli as autoscout
from clis.automotive_unified import cli as unified
from clis.catastro import cli as catastro
from clis.cochesnet import cli as coches
from clis.contratacion import cli as tenders
from clis.insurance_compare import cli as insurance
from clis.maintenance import cli as maintenance
from clis.mobile_de import cli as mobile
from clis.partsouq import cli as partsouq
from clis.realoem import cli as realoem


def call(module, *args):
    result = CliRunner().invoke(module.cli, [*args, "--json"])
    assert result.exit_code == 0, result.output
    return json.loads(result.output)


def write_csv(tmp_path, text):
    file = tmp_path / "input.csv"
    file.write_text(text, encoding="utf-8-sig")
    return str(file)


@pytest.mark.parametrize(("client", "host", "path"), [
    (partsouq, "partsouq.com", "/en/search/all"),
    (realoem, "www.realoem.com", "/bmw/enUS/partxref"),
])
def test_oem_catalogues(client, host, path):
    url = urlsplit(call(client, "search", "--oem", "09 812-3")["url"])
    assert (url.hostname, url.path) == (host, path)
    assert parse_qs(url.query) == {"q": ["098123"]}


def test_cochesnet(tmp_path):
    url = call(coches, "browse", "Toyota", "Corolla", "--province", "a_coruna")["url"]
    assert url.endswith("/toyota/corolla/segunda-mano/a_coruna/")
    csv = write_csv(tmp_path, "price_eur\n30000\n8000\n12000\n22000\n")
    assert call(coches, "stats", csv) == {
        "count": 4, "min_eur": "8000", "median_eur": "17000", "max_eur": "30000"
    }


def test_autoscout(tmp_path):
    csv = write_csv(tmp_path, "label,country,price_eur\nuno,ES,5000\ndos,DE,6000\ntres,de,5500\n")
    result = call(autoscout, "compare", csv, "--country", "DE")
    assert [row["label"] for row in result] == ["tres", "dos"]
    assert call(autoscout, "browse", "toyota", "corolla")["url"].endswith("/lst/toyota/corolla")


def test_mobile():
    assert call(mobile, "browse")["url"] == "https://www.mobile.de/es"
    assert call(mobile, "estimate", "--price", "1000", "--transport", "99,90", "--fees", "2")["total_eur"] == "1101.90"


def test_unified(tmp_path):
    urls = call(unified, "search", "--oem", "90915-YZZE1", "--provider", "ovoko", "--provider", "partsouq")
    assert [x["provider"] for x in urls] == ["ovoko", "partsouq"]
    csv = write_csv(tmp_path, "provider,oem,part_eur,shipping_eur\nA,123,10,5\nB,123,8,2\nC,124,3,3\n")
    assert [x["provider"] for x in call(unified, "compare", csv, "--oem", "123")] == ["B", "A"]


def test_catastro(monkeypatch):
    def public(url):
        assert parse_qs(urlsplit(url).query)["RefCat"] == ["2749704YJ0624N0001DI"]
        return {"consulta_dnprcResult": {"bico": {"bi": {"debi": {"luso": "Residencial", "sfc": 80, "ant": 2000}}}}}
    monkeypatch.setattr(catastro, "public_json", public)
    assert call(catastro, "property", "2749704yj0624n0001di")["built_area_m2"] == 80


def test_tenders_input(tmp_path, monkeypatch):
    xml = """<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>one</id>
        <title>Servicio de recogida en Málaga</title><link href="https://contrataciondelestado.es/"/>
        </entry><entry><id>two</id><title>Material de oficina</title></entry></feed>"""
    file = tmp_path / "feed.atom"
    file.write_text(xml, encoding="utf-8")
    monkeypatch.setattr(tenders, "fetch_atom", lambda: pytest.fail("No network expected"))
    records = call(tenders, "notices", "--input", str(file), "--contains", "recogida malaga")
    assert [item["id"] for item in records] == ["one"]


def test_tenders_rejects_doctype(tmp_path):
    file = tmp_path / "bad.atom"
    file.write_text('<!DOCTYPE feed><feed xmlns="http://www.w3.org/2005/Atom"/>', encoding="utf-8")
    result = CliRunner().invoke(tenders.cli, ["notices", "--input", str(file)])
    assert result.exit_code == 1 and "DTD" in result.output


def test_maintenance(tmp_path):
    csv = write_csv(tmp_path, "task,due_date,due_km\nKm,,100\nFecha,2026-12-10,\nOtra,2028-01-01,200\n")
    rows = call(maintenance, "plan", csv, "--odometer", "100", "--on", "2026-12-07",
                "--days", "3", "--km-window", "0")
    assert [(row["task"], row["status"]) for row in rows] == [("Km", "due"), ("Fecha", "upcoming")]


def test_insurance(tmp_path):
    csv = write_csv(tmp_path, "provider,annual_eur,deductible_eur,coverage,exclusions\n"
                    "A,200,100,lunas|asistencia,robo\nB,150,0,asistencia,\nC,190,300,lunas,\n")
    rows = call(insurance, "compare", csv, "--require", "Lunas", "--sort", "deductible")
    assert [row["provider"] for row in rows] == ["A", "C"]
    assert rows[0]["exclusions"] == ["robo"]
