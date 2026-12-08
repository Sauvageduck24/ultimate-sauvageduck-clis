"""Read-only search and local quote comparison for CHECK24."""
from clis.parts_portals.shared import make_cli

cli = make_cli('check24', 'CHECK24', 'check24.es', 'https://www.check24.es/comparadores')
