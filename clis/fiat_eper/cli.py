"""Read-only search and quote comparison for Fiat ePER."""
from clis.parts_portals.shared import make_cli

cli = make_cli('fiat_eper', 'Fiat ePER', 'technicalinformation.fiat.com', 'https://www.technicalinformation.fiat.com/tech-info-web/web/easyAccess.do', 'ePER access and spare-parts subscriptions are managed through the official Stellantis portal.')
