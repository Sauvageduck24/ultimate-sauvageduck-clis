import json,importlib
from click.testing import CliRunner

def test_business_record_exports_summary():
    file='tests/fixtures/business_rows.csv'
    runner=CliRunner()
    for module in ('factusol','contasol','nominasol','a3','sage50','holded','factura_directa','quipu'):
        command=importlib.import_module(f'clis.{module}.cli').cli
        result=runner.invoke(command,['summarize',file,'--amount-column','total_eur','--status-column','status','--json'])
        assert result.exit_code==0,(module,result.output)
        data=json.loads(result.output)
        assert data['row_count']==2 and data['amount_total']=='45.50'
