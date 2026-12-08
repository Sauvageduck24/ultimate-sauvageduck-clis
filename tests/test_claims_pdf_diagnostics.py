import json
from urllib.parse import parse_qs, urlsplit
from click.testing import CliRunner
from clis.iahorro.cli import cli as iahorro
from clis.seguro_match.cli import cli as seguro_match
from clis.insurance_claims.cli import cli as claims
from clis.insurance_pdf.cli import cli as policy_pdf
from clis.xentry.cli import cli as xentry

def test_finance_portal_searches_are_explicitly_manual():
    runner = CliRunner()
    for command in (iahorro, seguro_match):
        result = runner.invoke(command, ["search", "mortgage", "--json"])
        assert result.exit_code == 0, result.output
        data = json.loads(result.output)
        assert data["mode"] == "manual_domain_search"
        assert parse_qs(urlsplit(data["search_url"]).query)["q"][0].startswith("site:")

def test_claim_template_and_validation(tmp_path):
    runner = CliRunner()
    template = runner.invoke(claims, ["template", "--json"])
    assert template.exit_code == 0, template.output
    rows = json.loads(template.output)["rows"]
    assert len(rows) >= 5
    file = tmp_path / "claim.csv"
    file.write_text("claim_id,document,status\nC1,policy,received\n", encoding="utf-8")
    result = runner.invoke(claims, ["validate", str(file), "--json"])
    assert result.exit_code == 0, result.output
    data = json.loads(result.output)
    assert data["valid"] is True
    assert "incident_report" in data["missing_suggested_documents"]

def test_policy_pdf_reads_local_pdf(tmp_path):
    from pypdf import PdfWriter
    file = tmp_path / "policy.pdf"
    writer = PdfWriter()
    writer.add_blank_page(width=72, height=72)
    with file.open("wb") as stream:
        writer.write(stream)
    result = CliRunner().invoke(policy_pdf, [str(file), "--json"])
    assert result.exit_code == 0, result.output
    data = json.loads(result.output)
    assert data["page_count"] == 1
    assert data["has_extractable_text"] is False

def test_local_diagnostic_reports_extract_codes(tmp_path):
    report = tmp_path / "report.txt"
    report.write_text("P0300\nU0100 communication error\n", encoding="utf-8")
    result = CliRunner().invoke(xentry, ["inspect", str(report), "--json"])
    assert result.exit_code == 0, result.output
    data = json.loads(result.output)
    assert data["dtc_codes"] == ["P0300", "U0100"]
    assert data["flagged_line_count"] == 1


