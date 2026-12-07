"""Read-only search and quote comparison for Mercedes-Benz EPC."""
from clis.parts_portals.shared import make_cli

cli = make_cli('mercedes_epc', 'Mercedes-Benz EPC', 'b2bconnect.mercedes-benz.com', 'https://b2bconnect.mercedes-benz.com/', 'EPC features may require a registered Mercedes-Benz trade account. Do not attempt to bypass access restrictions.')
