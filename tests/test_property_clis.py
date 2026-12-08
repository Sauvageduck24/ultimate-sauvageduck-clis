import json,importlib
from click.testing import CliRunner

def test_property_and_auction_portal_searches():
    runner=CliRunner()
    for module in ('fotocasa','pisoscom','habitaclia','yaencontre','kyero','solvia','servihabitat','aliseda','altamira','haya','escrapalia','surplex','troostwijk','machineseeker','bop_malaga'):
        command=importlib.import_module(f'clis.{module}.cli').cli
        result=runner.invoke(command,['search','industrial property','--json'])
        assert result.exit_code==0,(module,result.output)
        assert json.loads(result.output)['mode']=='manual_domain_search'

def test_realestate_roi_calculator(tmp_path):
    file=tmp_path/'properties.csv'; file.write_text('property,purchase_price_eur,monthly_rent_eur,vacancy_percent,monthly_expenses_eur,annual_maintenance_eur,annual_tax_eur\nFlat,100000,1000,5,100,500,300\n',encoding='utf-8')
    command=importlib.import_module('clis.realestate_roi.cli').cli; result=CliRunner().invoke(command,[str(file),'--json'])
    assert result.exit_code==0,result.output
    data=json.loads(result.output)['properties'][0]
    assert data['gross_yield_percent']=='12.00' and data['estimated_annual_net_eur']=='9400.00'
