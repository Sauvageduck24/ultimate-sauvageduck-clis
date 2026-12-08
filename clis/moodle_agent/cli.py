"""Delegate safe read-only Moodle operations to the separately installed UMA CLI."""
import shutil,subprocess,sys
import click
READ_ONLY={"status","courses","discover","sections","resources","materials","download","sync","changes","assignments","submission","grades","forums","topics","discussion","announcements","calendar","search"}
@click.group()
def cli(): """Forward read-only Moodle queries to the official CLI-CV-UMA package."""
@cli.command("run",context_settings={"ignore_unknown_options":True,"allow_extra_args":True})
@click.argument("operation")
@click.argument("args",nargs=-1,type=click.UNPROCESSED)
def run(operation,args):
    """Run one allowlisted read-only command through the installed `uma` CLI."""
    executable=shutil.which("uma")
    if not executable: raise click.ClickException("Install CLI-CV-UMA from clis/uma/upstream/agent-harness first; see its README.")
    if operation not in READ_ONLY: raise click.ClickException("Operation is not in the read-only allowlist.")
    completed=subprocess.run([executable,"--json",operation,*args],capture_output=True,text=True,encoding="utf-8",errors="replace",check=False)
    if completed.stdout: click.echo(completed.stdout,end="" if completed.stdout.endswith("\n") else "\n")
    if completed.stderr: click.echo(completed.stderr.rstrip(),err=True)
    if completed.returncode: raise click.exceptions.Exit(completed.returncode)
cli.help="Forward documented read-only Moodle operations to CLI-CV-UMA."
