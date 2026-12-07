"""Query unprotected property attributes from the Spanish Cadastre."""

import re

import click

from duck_core import emit, json_option, public_json, search_url

BASE = "https://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.svc/json/Consulta_DNPRC"


@click.group()
def cli():
    """Consulta datos catastrales públicos por referencia."""


@cli.command()
@click.argument("cadastral_reference")
@json_option
def property(cadastral_reference, as_json):
    """Devuelve uso, superficie construida y año cuando figuran."""
    reference = re.sub(r"\s+", "", cadastral_reference).upper()
    if not re.fullmatch(r"[A-Z0-9]{18}(?:[A-Z0-9]{2})?", reference):
        raise click.BadParameter("usa la referencia del inmueble de 18 o 20 caracteres", param_hint="CADASTRAL_REFERENCE")
    payload = public_json(search_url(BASE, RefCat=reference))
    try:
        details = payload["consulta_dnprcResult"]["bico"]["bi"]["debi"]
        if not isinstance(details, dict):
            raise TypeError
    except (TypeError, KeyError) as exc:
        raise click.ClickException("El Catastro no devolvió datos descriptivos para esa referencia.") from exc
    emit({"reference": reference, "use": details.get("luso"),
          "built_area_m2": details.get("sfc"), "construction_year": details.get("ant")}, as_json)
