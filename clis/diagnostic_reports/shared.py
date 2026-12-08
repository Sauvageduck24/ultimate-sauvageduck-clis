"""Shared local report inspection for licensed diagnostic tools."""
import re

import click

from duck_core import emit

DTC = re.compile(r"\b[PBCU][0-3][0-9A-Fa-f]{3}\b")
FLAG = re.compile(r"\b(error|fault|warning|failed|failure|dtc)\b", re.I)


def make_cli(slug, label):
    @click.group(help=f"Inspect local {label} report exports; no vehicle connection is made.")
    def cli():
        pass

    @cli.command()
    @click.argument("file", type=click.Path(exists=True, dir_okay=False, readable=True))
    @click.option("--json", "as_json", is_flag=True, help="JSON output.")
    def inspect(file, as_json):
        """Summarize DTCs and flagged lines in a local text report."""
        try:
            with open(file, encoding="utf-8-sig") as stream:
                content = stream.read(10_000_001)
        except (OSError, UnicodeError) as exc:
            raise click.ClickException("Could not read the UTF-8 report file.") from exc
        if len(content) > 10_000_000:
            raise click.ClickException("Report is larger than the 10 MB safety limit.")
        codes = sorted({match.group(0).upper() for match in DTC.finditer(content)})
        flagged = [{"line": no, "text": line.strip()[:500]}
                   for no, line in enumerate(content.splitlines(), 1) if FLAG.search(line)][:200]
        emit({"tool": slug, "file": file, "line_count": len(content.splitlines()),
              "dtc_codes": codes, "flagged_line_count": sum(bool(FLAG.search(x)) for x in content.splitlines()),
              "flagged_lines": flagged,
              "note": "Local text parsing only; the export may be incomplete and findings are not a diagnosis."}, as_json)

    cli.help = f"Inspect local {label} report exports."
    return cli
