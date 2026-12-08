"""Generate a minimal Click CLI package scaffold."""
import re
from pathlib import Path
import click
from duck_core import emit


@click.command()
@click.argument("name")
@click.option("--output", type=click.Path(file_okay=False, path_type=Path), default=Path.cwd, show_default="current directory")
@click.option("--json", "as_json", is_flag=True, help="JSON output.")
def cli(name, output, as_json):
    """Create a new, non-overwriting Click CLI scaffold under OUTPUT."""
    slug = name.casefold().replace("_", "-")
    if not re.fullmatch(r"[a-z][a-z0-9-]{1,39}", slug):
        raise click.BadParameter("use 2-40 letters, numbers, or hyphens; start with a letter")
    module = slug.replace("-", "_")
    target = output / module
    if target.exists():
        raise click.ClickException(f"Target already exists: {target}")
    files = {
        "__init__.py": "",
        "cli.py": f'''"""Read-only Click commands for {slug}."""
import click

@click.group()
def cli():
    """{slug} command line interface."""

@cli.command()
@click.option("--json", "as_json", is_flag=True, help="JSON output.")
def status(as_json):
    """Return a basic status response."""
    if as_json:
        click.echo('{{"status":"ok"}}')
    else:
        click.echo("Ready")
''',
        "README.md": f"# {slug}\n\nDocument commands, data sources, limitations, and examples here.\n",
        "AGENTS.md": f"# {slug} maintenance\n\nKeep this CLI focused, documented, and tested.\n",
        "PROMPT.md": f"Update {slug}. Read README.md and AGENTS.md first. Preserve existing behavior and add tests for changes.\n",
        "SKILL.md": f"# {slug} skill\n\nDescribe when and how an AI agent should call this CLI.\n",
        "test_cli.py": f"from click.testing import CliRunner\nfrom cli import cli\n\ndef test_status():\n    result = CliRunner().invoke(cli, ['status', '--json'])\n    assert result.exit_code == 0\n    assert result.output.strip() == '{{\"status\":\"ok\"}}'\n",
    }
    try:
        target.mkdir(parents=True)
        for filename, content in files.items():
            (target / filename).write_text(content, encoding="utf-8")
    except OSError as exc:
        raise click.ClickException("Could not create the CLI scaffold.") from exc
    emit({"name": slug, "directory": str(target), "files": sorted(files)}, as_json)


cli.help = "Generate a minimal, non-overwriting Click CLI scaffold."
