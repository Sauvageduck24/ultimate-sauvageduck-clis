import json, importlib
from click.testing import CliRunner

def test_first_batch_vcds_and_forscan_report_inspection(tmp_path):
    runner=CliRunner(); report=tmp_path/'diag.txt'; report.write_text('P0420 catalyst error\n',encoding='utf-8')
    for module in ('vcds','forscan','multiecuscan','delphi_ds','autel','launch_x431','obdeleven'):
        command=importlib.import_module(f'clis.{module}.cli').cli
        result=runner.invoke(command,['inspect',str(report),'--json'])
        assert result.exit_code==0, (module,result.output)
        assert json.loads(result.output)['dtc_codes']==['P0420']

def test_repair_reference_search_links():
    runner=CliRunner()
    for module in ('haynespro','autodata','bosch_esitronic'):
        command=importlib.import_module(f'clis.{module}.cli').cli
        result=runner.invoke(command,['search','brake pad replacement','--json'])
        assert result.exit_code==0, (module,result.output)
        assert json.loads(result.output)['mode']=='manual_domain_search'
