import json,importlib
from click.testing import CliRunner

def test_inspection_fuel_and_parking_portals():
    runner=CliRunner()
    for module in ('applus_itv','tuv_itv','repsol','moeve','bp','ballenoil','petroprix','electromaps','chargemap','telpark','elparking'):
        command=importlib.import_module(f'clis.{module}.cli').cli
        result=runner.invoke(command,['search','nearby stations','--json'])
        assert result.exit_code==0,(module,result.output)
        assert json.loads(result.output)['portal_url'].startswith('https://')

def test_itv_monitor_diff(tmp_path):
    old=tmp_path/'old.csv'; new=tmp_path/'new.csv'
    old.write_text('provider,station,date,time\nApplus,Malaga,2027-01-01,10:00\n',encoding='utf-8')
    new.write_text('provider,station,date,time\nApplus,Malaga,2027-01-01,10:00\nApplus,Malaga,2027-01-02,09:00\n',encoding='utf-8')
    command=importlib.import_module('clis.itv_monitor.cli').cli
    result=CliRunner().invoke(command,['diff',str(old),str(new),'--json'])
    assert result.exit_code==0,result.output
    data=json.loads(result.output)
    assert data['count']==1 and data['new_appointments'][0]['date']=='2027-01-02'
