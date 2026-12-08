"""Read-only local security, compliance, and model utilities."""
import csv,hashlib,json,re,statistics,xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import quote_plus
from decimal import Decimal,InvalidOperation
import click,requests
from duck_core import emit
MAX_BYTES=10_000_000
CVE=re.compile(r"\bCVE-\d{4}-\d{4,8}\b",re.I)

def make_cli(slug,label,domain,mode):
 @click.group(help=f"Read-only {label} helpers; security actions are not executed.")
 def cli():pass
 @cli.command()
 @click.argument("query")
 @click.option("--json","as_json",is_flag=True,help="JSON output.")
 def search(query,as_json):
  """Prepare a public vendor-domain search."""
  emit({"tool":slug,"query":query,"mode":"manual_documentation_search","search_url":"https://www.google.com/search?q="+quote_plus(f"site:{domain} {query}")},as_json)
 if mode=="report":
  @cli.command()
  @click.argument("file",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
  @click.option("--json","as_json",is_flag=True,help="JSON output.")
  def inspect(file,as_json):
   """Summarize a local JSON, CSV, or XML report without echoing raw records."""
   try:
    if file.stat().st_size>MAX_BYTES:raise click.ClickException("Report exceeds the 10 MB limit.")
    raw=file.read_text(encoding="utf-8-sig")
   except click.ClickException:raise
   except (OSError,UnicodeError) as exc:raise click.ClickException("Could not read the UTF-8 report.") from exc
   fmt=file.suffix.lower();records=[]
   try:
    if fmt==".json":
     obj=json.loads(raw); records=obj if isinstance(obj,list) else [obj]
    elif fmt==".csv":
     import io;records=list(csv.DictReader(io.StringIO(raw)))
    elif fmt in {".xml",".nessus"}:
     records=[{elem.tag.split("}")[-1]:elem.text or "" for elem in node.iter()} for node in ET.fromstring(raw).iter()]
    else: raise click.ClickException("Use a JSON, CSV, or XML report file.")
   except (json.JSONDecodeError,csv.Error,ET.ParseError) as exc:raise click.ClickException("Report format is invalid.") from exc
   text=raw.casefold();severities={key:len(re.findall(rf"(?<![a-z]){key}(?![a-z])",text)) for key in ("critical","high","medium","low")}
   emit({"tool":slug,"file":file.name,"format":fmt,"record_count":len(records),"severity_mentions":severities,"cve_ids":sorted(set(x.upper() for x in CVE.findall(raw))),"note":"Local report summary only; no target was contacted."},as_json)
 if mode=="artifact":
  @cli.command()
  @click.argument("file",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
  @click.option("--json","as_json",is_flag=True,help="JSON output.")
  def identify(file,as_json):
   """Calculate SHA-256 and size for a local binary; never executes it."""
   h=hashlib.sha256()
   try:
    with file.open("rb") as stream:
     for block in iter(lambda:stream.read(1024*1024),b""):h.update(block)
    size=file.stat().st_size
   except OSError as exc:raise click.ClickException("Could not read the artifact.") from exc
   emit({"tool":slug,"file":file.name,"size_bytes":size,"sha256":h.hexdigest(),"executed":False},as_json)
 if mode=="graph":
  @cli.command()
  @click.argument("file",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
  @click.option("--json","as_json",is_flag=True,help="JSON output.")
  def analyze(file,as_json):
   """Summarize local edge CSV with source,target columns."""
   try:
    with file.open(encoding="utf-8-sig",newline="") as stream:
     reader=csv.DictReader(stream)
     if not {"source","target"}.issubset(reader.fieldnames or []):raise click.ClickException("CSV requires source,target columns.")
     edges=[(r["source"].strip(),r["target"].strip()) for r in reader]
   except click.ClickException:raise
   except (OSError,UnicodeError,csv.Error) as exc:raise click.ClickException("Could not read UTF-8 edge CSV.") from exc
   nodes={n for edge in edges for n in edge if n}; degree={n:sum(n in edge for edge in edges) for n in nodes}
   emit({"node_count":len(nodes),"edge_count":len(edges),"top_degree":[{"node":n,"degree":d} for n,d in sorted(degree.items(),key=lambda x:(-x[1],x[0]))[:20]],"note":"Local edge summary only; no external entities are queried."},as_json)
 if mode=="evidence":
  @cli.command()
  @click.argument("file",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
  @click.option("--json","as_json",is_flag=True,help="JSON output.")
  def validate(file,as_json):
   """Validate local control evidence CSV (control_id,status,evidence_path)."""
   allowed={"not_started","in_progress","implemented","not_applicable"}
   try:
    with file.open(encoding="utf-8-sig",newline="") as stream:
     reader=csv.DictReader(stream)
     if not {"control_id","status","evidence_path"}.issubset(reader.fieldnames or []):raise click.ClickException("CSV requires control_id,status,evidence_path columns.")
     rows=list(reader)
   except click.ClickException:raise
   except (OSError,UnicodeError,csv.Error) as exc:raise click.ClickException("Could not read UTF-8 evidence CSV.") from exc
   issues=[]
   for i,r in enumerate(rows,2):
    if not (r.get("control_id") or "").strip():issues.append({"row":i,"issue":"empty control_id"})
    if (r.get("status") or "").strip().casefold() not in allowed:issues.append({"row":i,"issue":"unknown status"})
    if (r.get("status") or "").strip().casefold()=="implemented" and not (r.get("evidence_path") or "").strip():issues.append({"row":i,"issue":"implemented control has no evidence path"})
   emit({"row_count":len(rows),"valid":not issues,"issues":issues,"note":"Local evidence tracker only; no certification or compliance conclusion is implied."},as_json)
 if mode=="benchmark":
  @cli.command()
  @click.argument("file",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
  @click.option("--json","as_json",is_flag=True,help="JSON output.")
  def summarize(file,as_json):
   """Aggregate local benchmark CSV (model,latency_ms,throughput,passed)."""
   try:
    with file.open(encoding="utf-8-sig",newline="") as stream:
     reader=csv.DictReader(stream)
     if not {"model","latency_ms","throughput","passed"}.issubset(reader.fieldnames or []):raise click.ClickException("CSV requires model,latency_ms,throughput,passed columns.")
     rows=list(reader)
    latency=[float(r["latency_ms"]) for r in rows];throughput=[float(r["throughput"]) for r in rows]
    if any(v<0 for v in latency+throughput):raise ValueError
   except click.ClickException:raise
   except (OSError,UnicodeError,csv.Error,ValueError) as exc:raise click.ClickException("Could not read valid benchmark CSV.") from exc
   emit({"sample_count":len(rows),"mean_latency_ms":statistics.mean(latency) if latency else None,"mean_throughput":statistics.mean(throughput) if throughput else None,"passed_count":sum(r["passed"].strip().casefold() in {"true","yes","1"} for r in rows)},as_json)
 if mode=="gpu":
  @cli.command()
  @click.argument("parameters_b",type=click.FloatRange(min=0, min_open=True))
  @click.option("--bits",type=click.IntRange(2,16),default=16,show_default=True)
  @click.option("--context-gb",type=click.FloatRange(min=0),default=1.0,show_default=True)
  @click.option("--json","as_json",is_flag=True,help="JSON output.")
  def estimate(parameters_b,bits,context_gb,as_json):
   """Estimate model weight memory with a configurable overhead factor."""
   weights=parameters_b*bits/8;total=weights*1.2+context_gb
   emit({"parameters_billions":parameters_b,"bits":bits,"weight_memory_gb":round(weights,2),"estimated_total_gb":round(total,2),"context_gb":context_gb,"note":"Approximation excludes architecture-specific cache, runtime, batch size, and quantization overhead."},as_json)
 if mode=="mitre":
  @cli.command()
  @click.argument("file",type=click.Path(exists=True,dir_okay=False,readable=True,path_type=Path))
  @click.argument("query")
  @click.option("--json","as_json",is_flag=True,help="JSON output.")
  def lookup(file,query,as_json):
   """Search a locally downloaded ATT&CK STIX JSON bundle by name or ID."""
   try:obj=json.loads(file.read_text(encoding="utf-8-sig"));objects=obj.get("objects",[])
   except (OSError,UnicodeError,json.JSONDecodeError,AttributeError) as exc:raise click.ClickException("Could not read a valid local STIX JSON bundle.") from exc
   q=query.casefold();matches=[{"id":o.get("id"),"name":o.get("name"),"external_references":o.get("external_references",[])} for o in objects if q in json.dumps(o,ensure_ascii=False).casefold()]
   emit({"query":query,"matches":matches[:100],"count":len(matches),"source":str(file)},as_json)
 if mode=="cve":
  @cli.command()
  @click.argument("cve_id")
  @click.option("--json","as_json",is_flag=True,help="JSON output.")
  def lookup(cve_id,as_json):
   """Look up one CVE through the public NVD API."""
   if not CVE.fullmatch(cve_id):raise click.BadParameter("Expected an ID such as CVE-2024-12345.")
   try:
    response=requests.get("https://services.nvd.nist.gov/rest/json/cves/2.0",params={"cveId":cve_id.upper()},timeout=(5,20));response.raise_for_status();data=response.json()
   except (requests.RequestException,ValueError) as exc:raise click.ClickException("NVD request failed; retry later or check connectivity.") from exc
   emit({"source":"NVD","cve_id":cve_id.upper(),"results":data.get("vulnerabilities",[])},as_json)
 if mode=="hf":
  @cli.command()
  @click.argument("query")
  @click.option("--limit",type=click.IntRange(1,20),default=10,show_default=True)
  @click.option("--json","as_json",is_flag=True,help="JSON output.")
  def list_models(query,limit,as_json):
   """Search public Hugging Face model metadata through its Hub API."""
   try:
    response=requests.get("https://huggingface.co/api/models",params={"search":query,"limit":limit,"sort":"downloads","direction":"-1"},timeout=(5,20));response.raise_for_status();items=response.json()
   except (requests.RequestException,ValueError) as exc:raise click.ClickException("Hugging Face Hub request failed.") from exc
   results=[{"id":x.get("id"),"downloads":x.get("downloads"),"likes":x.get("likes"),"pipeline_tag":x.get("pipeline_tag")} for x in items]
   emit({"query":query,"models":results,"count":len(results),"source":"Hugging Face public Hub API"},as_json)
 cli.help=f"Read-only {label} helpers."
 return cli
