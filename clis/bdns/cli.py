"""Read-only search helper for National Grants Database."""
from clis.parts_portals.shared import make_cli

cli = make_cli("bdns", "National Grants Database", "subvenciones.gob.es", "https://www.infosubvenciones.es/bdnstrans/GE/es/convocatorias")
