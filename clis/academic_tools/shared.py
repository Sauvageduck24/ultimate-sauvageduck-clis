"""Public education discovery and local BibTeX inventory."""
from pathlib import Path
from urllib.parse import quote_plus
import re
import click
from duck_core import emit
ENTRY=re.compile(r"@(?P<kind>\w+)\s*[{(](?P<key>[^,]+),(?P<body>.*?)[})]\s*(?=@|$)",re.S)
FIELD=re.compile(r'(?im)^\s*(title|author|year|doi)\s*=\s*[{"](.+?)[}"]\s*,?\s*$')

def make_cli(slug,label,domain):
 @click.group(help=f"Search {label} publicly and inspect a local bibliography export.")
 def cli():pass
 @cli.command()
 @click.argument("query")
 @click.option("--json","as_json",is_flag=True,help="JSON output.")
 def search(query,as_json):
  """Prepare a manual search restricted to the service domain."""
  emit({"tool":slug,"query":query,"mode":"manual_public_search","search_url":"https://www.google.com/search?q="+quote_plus(f"site:{domain} {query}")},as_json)
 @cli.command()
 @click.argument("file",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
 @click.option("--json","as_json",is_flag=True,help="JSON output.")
 def bibliography(file,as_json):
  """List basic fields from a local BibTeX file without altering it."""
  try:text=file.read_text(encoding="utf-8-sig")
  except (OSError,UnicodeError) as exc:raise click.ClickException("Could not read UTF-8 BibTeX file.") from exc
  refs=[]
  for match in ENTRY.finditer(text):
   fields={key.lower():re.sub(r"\s+"," ",value).strip() for key,value in FIELD.findall(match.group("body"))}
   refs.append({"type":match.group("kind"),"key":match.group("key").strip(),**fields})
  emit({"file":file.name,"references":refs,"count":len(refs),"note":"Local bibliography inventory only; no source is accessed or modified."},as_json)
 cli.help=f"Read-only search and bibliography tools for {label}."
 return cli
