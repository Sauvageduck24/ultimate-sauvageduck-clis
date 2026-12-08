import json
import importlib
from click.testing import CliRunner


def test_education_bibliography_and_search(tmp_path):
    file = tmp_path / "refs.bib"
    file.write_text('@article{sample,\n title={Short Paper},\n year={2026},\n author={A. Student}\n}\n', encoding="utf-8")
    command = importlib.import_module("clis.google_scholar.cli").cli
    result = CliRunner().invoke(command, ["bibliography", str(file), "--json"])
    assert result.exit_code == 0, result.output
    data = json.loads(result.output)
    assert data["count"] == 1 and data["references"][0]["title"] == "Short Paper"
    result = CliRunner().invoke(command, ["search", "UMA Moodle", "--json"])
    assert result.exit_code == 0 and "scholar.google.com" in json.loads(result.output)["search_url"]


def test_moodle_wrapper_rejects_non_read_only_operations(monkeypatch):
    command = importlib.import_module("clis.moodle_agent.cli").cli
    monkeypatch.setattr("clis.moodle_agent.cli.shutil.which", lambda _: "uma.exe")
    result = CliRunner().invoke(command, ["run", "submit"])
    assert result.exit_code != 0 and "read-only allowlist" in result.output


def test_university_deadline_import(tmp_path):
    from datetime import date, timedelta
    due = (date.today() + timedelta(days=4)).isoformat()
    file = tmp_path / "deadlines.csv"
    file.write_text(f"title,due_date,course\nLab,{due},Networks\n", encoding="utf-8")
    command = importlib.import_module("clis.university.cli").cli
    result = CliRunner().invoke(command, ["deadlines", str(file), "--json"])
    assert result.exit_code == 0, result.output
    assert json.loads(result.output)[0]["title"] == "Lab"


def test_procurement_quote_comparison(tmp_path):
    file = tmp_path / "quotes.csv"
    file.write_text("item,supplier,price_eur,shipping_eur,availability\nSSD,A,50,5,in stock\nSSD,B,49,10,backorder\n", encoding="utf-8")
    command = importlib.import_module("clis.procurement.cli").cli
    result = CliRunner().invoke(command, [str(file), "--json"])
    assert result.exit_code == 0, result.output
    assert json.loads(result.output)["offers"][0]["landed_cost_eur"] == "55"


def test_marketplace_unified_links():
    command = importlib.import_module("clis.marketplace_unified.cli").cli
    result = CliRunner().invoke(command, ["bike", "--max-price", "100", "--json"])
    assert result.exit_code == 0, result.output
    assert {row["marketplace"] for row in json.loads(result.output)["searches"]} == {"Wallapop", "eBay", "Milanuncios"}


def test_cli_generator_writes_non_overwriting_scaffold(tmp_path):
    command = importlib.import_module("clis.cli_generator.cli").cli
    result = CliRunner().invoke(command, ["sample-tool", "--output", str(tmp_path), "--json"])
    assert result.exit_code == 0, result.output
    target = tmp_path / "sample_tool"
    assert (target / "cli.py").is_file() and (target / "test_cli.py").is_file()
    result = CliRunner().invoke(command, ["sample-tool", "--output", str(tmp_path)])
    assert result.exit_code != 0 and "already exists" in result.output


def test_wallapop_alert_matches_saved_search(tmp_path):
    from clis.wallapop.cli import cli
    db = tmp_path / "wallapop.sqlite3"
    snapshot = tmp_path / "items.csv"
    snapshot.write_text("id,title,price_eur,url\n1,RTX 5090,400,https://es.wallapop.com/item/rtx-1\n", encoding="utf-8")
    runner = CliRunner()
    result = runner.invoke(cli, ["watch", "--db", str(db), "save", "gpu", "--query", "RTX", "--max-price", "500"])
    assert result.exit_code == 0, result.output
    result = runner.invoke(cli, ["watch", "--db", str(db), "alert", str(snapshot), "--json"])
    assert result.exit_code == 0, result.output
    assert json.loads(result.output)["new_count"] == 1
    result = runner.invoke(cli, ["watch", "--db", str(db), "alert", str(snapshot), "--json"])
    assert result.exit_code == 0, result.output
    assert json.loads(result.output)["count"] == 0
    snapshot.write_text("id,title,price_eur,url\n1,RTX 5090,350,https://es.wallapop.com/item/rtx-1\n", encoding="utf-8")
    result = runner.invoke(cli, ["watch", "--db", str(db), "alert", str(snapshot), "--json"])
    assert result.exit_code == 0, result.output
    assert json.loads(result.output)["modified_count"] == 1


def test_autodoc_vehicle_search_is_explicitly_manual():
    command = importlib.import_module("clis.autodoc.cli").cli
    result = CliRunner().invoke(command, ["vehicle-search", "--make", "Seat", "--model", "Ibiza", "--year", "2018", "--json"])
    assert result.exit_code == 0, result.output
    assert json.loads(result.output)["mode"] == "manual_vehicle_search"


def test_boe_date_range_filters_official_results(monkeypatch):
    from datetime import date
    command_module = importlib.import_module("clis.boe.cli")
    monkeypatch.setattr(command_module, "daily_records", lambda day, gazette: [{"id": day.isoformat(), "title": "Example decree"}])
    monkeypatch.setattr("time.sleep", lambda _: None)
    result = CliRunner().invoke(command_module.cli, ["range", "2026-01-01", "2026-01-02", "--contains", "decree", "--json"])
    assert result.exit_code == 0, result.output
    assert len(json.loads(result.output)) == 2
    result = CliRunner().invoke(command_module.cli, ["range", "2026-01-01", "2026-02-05", "--json"])
    assert result.exit_code != 0
