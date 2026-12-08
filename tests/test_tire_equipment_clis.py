import json,importlib
from click.testing import CliRunner

def test_tire_equipment_and_vehicle_tax_portals():
    runner=CliRunner()
    for module in ('muchoneumatico','oponeo','popgom','blackcircles','michelin','continental','bridgestone','pirelli','norauto','feuvert','midas','euromaster','osram','philips_auto','varta','exide','vehicle_tax'):
        command=importlib.import_module(f'clis.{module}.cli').cli
        result=runner.invoke(command,['search','205 55 R16','--json'])
        assert result.exit_code==0,(module,result.output)
        data=json.loads(result.output)
        assert data['mode']=='manual_domain_search' and data['portal_url'].startswith('https://')
