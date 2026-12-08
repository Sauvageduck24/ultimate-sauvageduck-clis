import json
import importlib
from urllib.parse import parse_qs, urlsplit

from click.testing import CliRunner

from clis.daparto.cli import cli as daparto
from clis.endado.cli import cli as endado
from clis.mister_auto.cli import cli as mister_auto
from clis.motointegrator.cli import cli as motointegrator
from clis.oscaro.cli import cli as oscaro
from clis.recambioscoches.cli import cli as recambioscoches
from clis.recambium.cli import cli as recambium
from clis.spareto.cli import cli as spareto
from clis.tecdoc.cli import cli as tecdoc
from clis.trodo.cli import cli as trodo


def test_search_links_are_domain_restricted():
    commands = [daparto, endado, mister_auto, motointegrator, oscaro,
                recambioscoches, recambium, spareto, tecdoc, trodo]
    runner = CliRunner()
    for command in commands:
        result = runner.invoke(command, ["search", "Bosch 0986424512", "--json"])
        assert result.exit_code == 0, result.output
        data = json.loads(result.output)
        assert data["mode"] == "manual_domain_search"
        assert parse_qs(urlsplit(data["search_url"]).query)["q"][0].startswith("site:")
        assert data["portal_url"].startswith("https://")


def test_quote_comparison_uses_local_csv(tmp_path):
    file = tmp_path / "quotes.csv"
    file.write_text(
        "reference,seller,price_eur,shipping_eur\n"
        "OEM1,Store A,50,5\nOEM1,Store B,49,10\nOEM2,Store C,1,1\n",
        encoding="utf-8",
    )
    result = CliRunner().invoke(oscaro, ["compare", str(file), "--reference", "OEM1", "--json"])
    assert result.exit_code == 0, result.output
    data = json.loads(result.output)
    assert data["count"] == 2
    assert [offer["seller"] for offer in data["offers"]] == ["Store A", "Store B"]


def test_second_batch_search_links():
    modules = ["seven_zap", "catcar", "nemigaparts", "ilcats", "amayama",
               "rockauto", "servicebox", "mercedes_epc", "etka", "fiat_eper"]
    runner = CliRunner()
    for module in modules:
        command = importlib.import_module(f"clis.{module}.cli").cli
        result = runner.invoke(command, ["search", "OEM123", "--json"])
        assert result.exit_code == 0, result.output
        data = json.loads(result.output)
        assert data["mode"] == "manual_domain_search"
        assert parse_qs(urlsplit(data["search_url"]).query)["q"][0].startswith("site:")


def test_manufacturer_catalog_search_links():
    modules = ["microcat", "mannfilter", "mahle", "bosch_parts", "febi",
               "brembo", "ngk", "liquimoly", "motul", "castrol"]
    runner = CliRunner()
    for module in modules:
        command = importlib.import_module(f"clis.{module}.cli").cli
        result = runner.invoke(command, ["search", "oil filter", "--json"])
        assert result.exit_code == 0, result.output
        data = json.loads(result.output)
        assert data["mode"] == "manual_domain_search"
        assert data["portal_url"].startswith("https://")


def test_salvage_marketplace_search_links():
    modules = ["recambioverde", "desguaceslatorre", "desguacesmelli", "rodes",
               "bparts", "opisto", "proxyparts", "autoparts24", "milanuncios", "ebay_motors"]
    runner = CliRunner()
    for module in modules:
        command = importlib.import_module(f"clis.{module}.cli").cli
        result = runner.invoke(command, ["search", "W124 headlight", "--json"])
        assert result.exit_code == 0, result.output
        data = json.loads(result.output)
        assert data["mode"] == "manual_domain_search"
        assert data["portal_url"].startswith("https://")


def test_vehicle_and_auction_portal_search_links():
    modules = ["autocasion", "motorflash", "flexicar", "ocasionplus", "clicars",
               "compramostucoche", "copart", "iaai", "bca", "autorola"]
    runner = CliRunner()
    for module in modules:
        command = importlib.import_module(f"clis.{module}.cli").cli
        result = runner.invoke(command, ["search", "vehicle search", "--json"])
        assert result.exit_code == 0, result.output
        data = json.loads(result.output)
        assert data["mode"] == "manual_domain_search"
        assert data["portal_url"].startswith("https://")


def test_insurer_portal_search_links():
    modules = ["mapfre", "mutua", "lineadirecta", "axa", "allianz", "allianzdirect",
               "verti", "directseguros", "reale", "generali"]
    runner = CliRunner()
    for module in modules:
        command = importlib.import_module(f"clis.{module}.cli").cli
        result = runner.invoke(command, ["search", "coverage options", "--json"])
        assert result.exit_code == 0, result.output
        data = json.loads(result.output)
        assert data["mode"] == "manual_domain_search"
        assert data["portal_url"].startswith("https://")


def test_second_insurer_batch_search_links():
    modules = ["zurich", "occident", "pelayo", "balumba", "qualitasauto", "prima",
               "santalucia", "caser", "helvetia", "fiatc"]
    runner = CliRunner()
    for module in modules:
        command = importlib.import_module(f"clis.{module}.cli").cli
        result = runner.invoke(command, ["search", "vehicle policy", "--json"])
        assert result.exit_code == 0, result.output
        data = json.loads(result.output)
        assert data["mode"] == "manual_domain_search"
        assert data["portal_url"].startswith("https://")


def test_specialty_insurer_portal_search_links():
    modules = ["arag", "racc", "race", "tuio", "cleverea", "sanitas", "adeslas",
               "asisa", "dkv", "heymondo"]
    runner = CliRunner()
    for module in modules:
        command = importlib.import_module(f"clis.{module}.cli").cli
        result = runner.invoke(command, ["search", "coverage options", "--json"])
        assert result.exit_code == 0, result.output
        data = json.loads(result.output)
        assert data["mode"] == "manual_domain_search"
        assert data["portal_url"].startswith("https://")


def test_comparison_portal_search_links():
    modules = ["iati", "intermundial", "acierto", "kelisto", "check24", "roams",
               "seguroses", "isalud", "selectra", "helpmycash"]
    runner = CliRunner()
    for module in modules:
        command = importlib.import_module(f"clis.{module}.cli").cli
        result = runner.invoke(command, ["search", "insurance comparison", "--json"])
        assert result.exit_code == 0, result.output
        data = json.loads(result.output)
        assert data["mode"] == "manual_domain_search"
        assert data["portal_url"].startswith("https://")
