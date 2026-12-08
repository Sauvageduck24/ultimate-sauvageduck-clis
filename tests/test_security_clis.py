import json,importlib
from click.testing import CliRunner

def test_local_security_and_compliance_clis(tmp_path):
    runner=CliRunner()
    report=tmp_path/'report.json';report.write_text('{"severity":"high","id":"CVE-2024-12345"}',encoding='utf-8')
    artifact=tmp_path/'sample.bin';artifact.write_bytes(b'not executed')
    evidence=tmp_path/'controls.csv';evidence.write_text('control_id,status,evidence_path\nA.1,implemented,proof.pdf\n',encoding='utf-8')
    edges=tmp_path/'edges.csv';edges.write_text('source,target\na,b\nb,c\n',encoding='utf-8')
    modes={'burpsuite':'report','ghidra':'artifact','ida':'artifact','binaryninja':'artifact','cutter':'artifact','cobalt_graph':'graph','nessus':'report','maltego':'graph','shodan_cli_agent':'report','censys_cli_agent':'report','virustotal_cli':'report','hybridanalysis':'report','commoncriteria':'evidence','sec_certs':'report','iso27001':'evidence','iec62443':'evidence','cra_compliance':'evidence'}
    for module,mode in modes.items():
        command=importlib.import_module(f'clis.{module}.cli').cli
        args={'report':['inspect',str(report),'--json'],'artifact':['identify',str(artifact),'--json'],'graph':['analyze',str(edges),'--json'],'evidence':['validate',str(evidence),'--json']}[mode]
        result=runner.invoke(command,args)
        assert result.exit_code==0,(module,result.output)
        assert json.loads(result.output)

def test_gpu_fit_cli_estimate():
    command=importlib.import_module('clis.gpu_fit.cli').cli
    result=CliRunner().invoke(command,['estimate','7','--bits','4','--context-gb','2','--json'])
    assert result.exit_code==0,result.output
    assert json.loads(result.output)['estimated_total_gb']==6.2

def test_cve_cli_validates_before_network():
    command=importlib.import_module('clis.cve_correlator.cli').cli
    result=CliRunner().invoke(command,['lookup','not-a-cve','--json'])
    assert result.exit_code!=0 and 'CVE-' in result.output

