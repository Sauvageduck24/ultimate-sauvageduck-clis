"""Read-only project file inventory shared by engineering software CLIs."""
from pathlib import Path
from urllib.parse import quote_plus
from collections import Counter
import click
from duck_core import emit

MAX_FILES=10000

def make_cli(slug,label,domain):
 @click.group(help=f"Inventory local {label} project files and search public documentation.")
 def cli(): pass
 @cli.command()
 @click.argument("query")
 @click.option("--json","as_json",is_flag=True,help="JSON output.")
 def search(query,as_json):
  """Prepare a public vendor-domain documentation search."""
  emit({"tool":slug,"query":query,"mode":"manual_documentation_search","search_url":"https://www.google.com/search?q="+quote_plus(f"site:{domain} {query}")},as_json)
 @cli.command("files")
 @click.argument("directory",type=click.Path(exists=True,file_okay=False,readable=True,path_type=Path))
 @click.option("--recursive/--top-level",default=True,help="Include nested folders.")
 @click.option("--json","as_json",is_flag=True,help="JSON output.")
 def files(directory,recursive,as_json):
  """Count local files and total size by extension without reading contents."""
  try:
   iterator=directory.rglob("*") if recursive else directory.iterdir()
   counts=Counter();sizes=Counter();total=0;number=0
   for item in iterator:
    if item.is_symlink() or not item.is_file():continue
    number+=1
    if number>MAX_FILES:raise click.ClickException("Directory exceeds the 10,000-file safety limit.")
    size=item.stat().st_size;ext=item.suffix.lower() or "(no extension)";counts[ext]+=1;sizes[ext]+=size;total+=size
  except click.ClickException:raise
  except OSError as exc:raise click.ClickException("Could not inventory this directory.") from exc
  emit({"tool":slug,"directory":str(directory),"file_count":number,"total_bytes":total,"extensions":[{"extension":ext,"count":counts[ext],"bytes":sizes[ext]} for ext in sorted(counts)],"note":"Local file metadata only; file contents are not read or modified."},as_json)
 @cli.command()
 @click.argument("file",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
 @click.option("--json","as_json",is_flag=True,help="JSON output.")
 def info(file,as_json):
  """Show metadata for one local project file."""
  try:stat=file.stat()
  except OSError as exc:raise click.ClickException("Could not read file metadata.") from exc
  emit({"tool":slug,"name":file.name,"extension":file.suffix.lower(),"size_bytes":stat.st_size,"modified_time":stat.st_mtime,"note":"Metadata only; the file is not opened or changed."},as_json)
 cli.help=f"Read-only file inventory and public documentation search for {label}."
 return cli
