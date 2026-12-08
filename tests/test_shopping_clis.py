import json,importlib
from click.testing import CliRunner

def test_shopping_and_marketplace_search_tools():
    runner=CliRunner()
    for module in ('hey_mondo','amazon','keepa','idealo','chollometro','pccomponentes','mediamarkt','coolmod','aliexpress','alibaba','banggood','dhgate','backmarket','cex','cashconverters','vinted','stockx','bricklink','cardmarket','chrono24','catawiki'):
        command=importlib.import_module(f'clis.{module}.cli').cli
        result=runner.invoke(command,['search','wireless headphones','--json'])
        assert result.exit_code==0,(module,result.output)
        assert json.loads(result.output)['mode']=='manual_domain_search'

def test_price_history_record_and_show(tmp_path):
    command=importlib.import_module('clis.pricehistory.cli').cli; file=tmp_path/'prices.csv'; runner=CliRunner()
    result=runner.invoke(command,['record',str(file),'GPU','Store', '499.90','--date','2026-10-01']); assert result.exit_code==0,result.output
    result=runner.invoke(command,['show',str(file),'GPU','--json']); assert result.exit_code==0,result.output
    assert json.loads(result.output)['count']==1

def test_retail_arbitrage_calculation(tmp_path):
    file=tmp_path/'costs.csv'; file.write_text('item,buy_price_eur,shipping_in_eur,sell_price_eur,shipping_out_eur,fee_percent\nGPU,100,5,150,6,10\n',encoding='utf-8')
    command=importlib.import_module('clis.retail_arbitrage.cli').cli; result=CliRunner().invoke(command,[str(file),'--json'])
    assert result.exit_code==0,result.output
    assert json.loads(result.output)['items'][0]['net_profit_eur']=='24.00'
