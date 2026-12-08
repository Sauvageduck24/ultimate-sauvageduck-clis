"""Read-only search and local quote comparison for Copart."""
from clis.parts_portals.shared import make_cli

cli = make_cli('copart', 'Copart', 'copart.es', 'https://www.copart.es/en/vehicleFinder', 'Auction participation may require registration and eligibility. This CLI does not place bids.')
