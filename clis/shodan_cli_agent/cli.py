"""Read-only local security tooling for Shodan."""
from clis.security_tools.shared import make_cli

cli=make_cli("shodan-cli-agent","Shodan","shodan.io","report")
