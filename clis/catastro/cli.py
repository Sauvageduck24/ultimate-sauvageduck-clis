"""Query unprotected property attributes from the Spanish Cadastre."""

import re

import click

from duck_core import emit, json_option, public_json, search_url

BASE = "https://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.svc/json/Consulta_DNPRC"


@click.group()
def cli():
    """Query public property data by reference."""


@cli.command()
@click.argument("cadastral_reference")
@json_option
def property(cadastral_reference, as_json):
    """Return property use, built area, and year when available."""
    reference = re.sub(r"\s+", "", cadastral_reference).upper()
    if not re.fullmatch(r"[A-Z0-9]{18}(?:[A-Z0-9]{2})?", reference):
        raise click.BadParameter("usa la referencia del inmueble de 18 o 20 caracteres", param_hint="CADASTRAL_REFERENCE")
    payload = public_json(search_url(BASE, RefCat=reference))
    try:
        details = payload["consulta_dnprcResult"]["bico"]["bi"]["debi"]
        if not isinstance(details, dict):
            raise TypeError
    except (TypeError, KeyError) as exc:
        raise click.ClickException("The public property service returned no descriptive data for that reference.") from exc
    emit({"reference": reference, "use": details.get("luso"),
          "built_area_m2": details.get("sfc"), "construction_year": details.get("ant")}, as_json)
