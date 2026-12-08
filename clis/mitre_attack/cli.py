"""Read-only local security tooling for MITRE ATT&CK."""
from clis.security_tools.shared import make_cli

cli=make_cli("mitre-attack","MITRE ATT&CK","attack.mitre.org","mitre")
