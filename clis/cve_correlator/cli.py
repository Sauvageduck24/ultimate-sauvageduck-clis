"""Read-only local security tooling for CVE Correlator."""
from clis.security_tools.shared import make_cli

cli=make_cli("cve-correlator","CVE Correlator","nvd.nist.gov","cve")
