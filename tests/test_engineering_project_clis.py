import json,importlib
from click.testing import CliRunner

def test_engineering_project_inventories(tmp_path):
    from pathlib import Path
    sample=tmp_path/'design.dwg';sample.write_bytes(b'local sample')
    runner=CliRunner()
    for module in ('presto','cype','autocad','revit','solidworks','catia','inventor','fusion360','dialux','labview','originpro','spss','primavera','msproject','tia_portal','eplan','proteus','altium','ltspice','multisim','sap_gui','dynamics'):
        command=importlib.import_module(f'clis.{module}.cli').cli
        result=runner.invoke(command,['files',str(tmp_path),'--json'])
        assert result.exit_code==0,(module,result.output)
        assert json.loads(result.output)['file_count']==1
