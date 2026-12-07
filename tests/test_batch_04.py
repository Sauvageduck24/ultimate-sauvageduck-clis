import json
from urllib.parse import parse_qs, urlsplit

from click.testing import CliRunner
import pytest

from clis.nhtsa import cli as nhtsa
from clis.ev_chargers import cli as ev
from clis.dgt_data import cli as dgt
from clis.boja import cli as boja
from clis.ted import cli as ted
from clis.eu_recalls import cli as recalls
from clis.vehicle_cost import cli as vehicle_cost
from clis.vehicle_history import cli as history
from clis.workshop_invoice import cli as invoice
from clis.tire_compare import cli as tires

def call(command,*args):
    result=CliRunner().invoke(command,[*args,"--json"])
    assert result.exit_code==0, result.output
    return json.loads(result.output)

def csvfile(tmp_path,name,data):
    p=tmp_path/name; p.write_text(data,encoding="utf-8-sig"); return str(p)

def test_nhtsa_decode(monkeypatch):
    def fake(url):
        assert url.startswith("https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVinValuesExtended/")
        assert "modelyear=2018" in url
        return {"Results":[{"Make":"HONDA","Model":"Civic","Empty":"","ErrorCode":"0","ErrorText":"0 - VIN decoded clean"}]}
    monkeypatch.setattr(nhtsa,"public_json",fake)
    data=call(nhtsa.cli,"decode","2HGFC2F59JH000001","--year","2018")
    assert data["decoded"]=={"Make":"HONDA","Model":"Civic"}

def test_nhtsa_rejects_bad_vin():
    result=CliRunner().invoke(nhtsa.cli,["decode","invalid","--json"])
    assert result.exit_code!=0 and "VIN" in result.output

def test_ev_api_key_in_header(monkeypatch):
    def fake(url,*,params,headers):
        assert "key" not in params and headers["X-API-Key"]=="secret"
        assert params["countrycode"]=="ES" and params["maxresults"]==3
        return [{"ID":1}]
    monkeypatch.setattr(ev,"public_json",fake)
    out=call(ev.cli,"search","--api-key","secret","--city","M?laga","--limit","3")
    assert out["count"]==1 and "secret" not in json.dumps(out)

def test_ev_requires_key():
    result=CliRunner().invoke(ev.cli,["search","--json"],env={"OPENCHARGEMAP_API_KEY":""})
    assert result.exit_code!=0 and "OPENCHARGEMAP_API_KEY" in result.output

def test_dgt_search_url():
    out=call(dgt.cli,"search","matriculaciones M?laga")
    parts=urlsplit(out["url"]); assert parts.netloc=="datos.gob.es" and parse_qs(parts.query)["q"]==["DGT matriculaciones M?laga"]

def test_manual_official_portals():
    assert "juntadeandalucia.es" in call(boja.cli,"search","beca")["url"]
    ted_result=call(ted.cli,"search","software contracts")
    assert ted_result["search_mode"]=="manual_en_portal" and "ted.europa.eu" in ted_result["url"]
    gate=call(recalls.cli,"juguetes"); assert gate["query"]=="juguetes" and gate["search_mode"]=="manual_en_portal"

def test_vehicle_cost():
    data=call(vehicle_cost.cli,"--purchase","15000","--resale","3000","--fuel-year","1000","--insurance-year","500","--tax-year","100","--maintenance-year","400","--years","5")
    assert data["depreciation_eur"]=="12000" and data["operating_eur"]=="10000" and data["total_eur"]=="22000"

def test_history(tmp_path):
    f=csvfile(tmp_path,"history.csv","date,odometer_km,description\n2025-01-02,10000,oil\n2026-02-03,15000,tyres\n")
    assert call(history.cli,f)["count"]==2
    bad=csvfile(tmp_path,"bad.csv","date,odometer_km,description\n2025-01-02,15000,oil\n2026-02-03,14000,tyres\n")
    result=CliRunner().invoke(history.cli,[bad,"--json"]); assert result.exit_code!=0 and "must not decrease" in result.output

def test_invoice(tmp_path):
    f=csvfile(tmp_path,"invoice.csv","description,quantity,unit_eur,vat_pct\nmano de obra,2,50,21\npieza,1,100,21\n")
    data=call(invoice.cli,f); assert data["total_eur"]=="242.00"

def test_tire_compare(tmp_path):
    f=csvfile(tmp_path,"tires.csv","size,provider,unit_eur,shipping_eur\n205/55R16,A,70,10\n205/55R16,B,65,30\n195/65R15,C,50,0\n")
    rows=call(tires.cli,f,"--size","205/55R16","--quantity","4")
    assert [r["provider"] for r in rows]==["A","B"] and rows[0]["set_total_eur"]=="290"

def test_all_ten_help():
    for module in (nhtsa,ev,dgt,boja,ted,recalls,vehicle_cost,history,invoice,tires):
        result=CliRunner().invoke(module.cli,["--help"]); assert result.exit_code==0
