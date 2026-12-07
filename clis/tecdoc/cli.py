"""Read-only search and quote comparison for TecDoc."""
from clis.parts_portals.shared import make_cli

cli = make_cli('tecdoc', 'TecDoc', 'tecalliance.net', 'https://www.tecalliance.net/tecdoc-catalogue/', 'TecDoc product access may require a subscription; this CLI does not access the licensed catalog.')
