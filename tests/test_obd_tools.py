import json

from click.testing import CliRunner

from clis.dtc.cli import cli as dtc
from clis.obd2.cli import cli as obd2


def test_dtc_known_and_unknown_codes():
    runner = CliRunner()
    known = runner.invoke(dtc, ["p0300", "--json"])
    assert known.exit_code == 0
    assert json.loads(known.output)["description"] == "Random or multiple cylinder misfire detected"
    unknown = json.loads(runner.invoke(dtc, ["P1234", "--json"]).output)
    assert unknown["known"] is False and unknown["description"] is None
    assert runner.invoke(dtc, ["bad", "--json"]).exit_code != 0


def test_obd2_inspects_local_csv(tmp_path):
    file = tmp_path / "scan.csv"
    file.write_text("time,code\n10:00,P0300\n10:01,P0420\n", encoding="utf-8")
    result = CliRunner().invoke(obd2, [str(file), "--json"])
    assert result.exit_code == 0, result.output
    data = json.loads(result.output)
    assert data["row_count"] == 2
    assert data["dtc_codes"] == ["P0300", "P0420"]
