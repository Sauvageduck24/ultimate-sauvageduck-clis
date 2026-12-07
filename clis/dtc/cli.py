"""Look up common OBD-II diagnostic trouble codes offline."""
import re

import click

from duck_core import emit, json_option

KNOWN = {
    "P0101": "Mass or volume air flow circuit range/performance",
    "P0171": "System too lean, bank 1",
    "P0172": "System too rich, bank 1",
    "P0300": "Random or multiple cylinder misfire detected",
    "P0301": "Cylinder 1 misfire detected",
    "P0420": "Catalyst system efficiency below threshold, bank 1",
    "P0442": "EVAP system small leak detected",
    "P0455": "EVAP system large leak detected",
    "P0500": "Vehicle speed sensor malfunction",
    "P0700": "Transmission control system malfunction indicator",
}


@click.command()
@click.argument("code")
@json_option
def cli(code, as_json):
    """Explain a common OBD-II DTC and identify its code family."""
    value = code.strip().upper()
    if not re.fullmatch(r"[PBCU][0-3][0-9A-F]{3}", value):
        raise click.ClickException("DTC must use the standard format, for example P0300.")
    family = {"P": "Powertrain", "B": "Body", "C": "Chassis", "U": "Network"}[value[0]]
    data = {"code": value, "family": family, "description": KNOWN.get(value),
            "known": value in KNOWN,
            "note": "A DTC is a diagnostic lead, not a confirmed repair diagnosis."}
    emit(data, as_json)


cli.help = "Look up common OBD-II diagnostic trouble codes offline."
