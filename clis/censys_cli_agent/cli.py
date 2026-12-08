"""Read-only local security tooling for Censys."""
from clis.security_tools.shared import make_cli

cli=make_cli("censys-cli-agent","Censys","censys.com","report")
