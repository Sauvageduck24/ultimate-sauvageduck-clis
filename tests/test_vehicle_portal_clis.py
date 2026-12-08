import json, importlib
from click.testing import CliRunner

def test_vehicle_record_and_repair_cli_searches():
    runner=CliRunner()
    for module in ('alldata','identifix','vehicle_repair','car_manual','dgt','midgt','carfax','carvertical','autodna','veiasa'):
        command=importlib.import_module(f'clis.{module}.cli').cli
        result=runner.invoke(command,['search','vehicle record','--json'])
        assert result.exit_code==0, (module,result.output)
        data=json.loads(result.output)
        assert data['mode']=='manual_domain_search'
        assert data['portal_url'].startswith('https://')
