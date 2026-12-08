import json
import importlib
from click.testing import CliRunner


def test_business_and_ip_search_clis():
    runner = CliRunner()
    for module in ('bdns', 'cdti', 'enisa', 'redes', 'informa', 'einforma', 'axesor', 'opencorporates', 'euipo', 'oepm', 'espacenet'):
        command = importlib.import_module(f'clis.{module}.cli').cli
        result = runner.invoke(command, ['search', 'innovation grant', '--json'])
        assert result.exit_code == 0, (module, result.output)
        assert json.loads(result.output)['mode'] == 'manual_domain_search'


def test_tender_local_filter_and_rank(tmp_path):
    from datetime import date, timedelta
    path = tmp_path / 'tenders.csv'
    future = (date.today() + timedelta(days=30)).isoformat()
    path.write_text(
        'tender_id,title,deadline,estimated_value_eur,keywords,eligibility_confirmed\n'
        f'T1,Software project,{future},1000,IT,yes\n',
        encoding='utf-8',
    )
    command = importlib.import_module('clis.tenders_agent.cli').cli
    result = CliRunner().invoke(command, [str(path), '--keyword', 'software', '--json'])
    assert result.exit_code == 0, result.output
    data = json.loads(result.output)
    assert data['count'] == 1 and data['opportunities'][0]['keyword_score'] == 3
