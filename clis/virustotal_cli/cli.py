"""Read-only local security tooling for VirusTotal."""
from clis.security_tools.shared import make_cli

cli=make_cli("virustotal-cli","VirusTotal","virustotal.com","report")
