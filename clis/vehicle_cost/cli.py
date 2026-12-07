"""Estimate vehicle ownership cost from user-provided figures."""
from decimal import Decimal, InvalidOperation
import click
from duck_core import emit, json_option

def amount(value):
    try: result=Decimal(value.replace(",","."))
    except (InvalidOperation,AttributeError) as exc: raise click.BadParameter("usa una cantidad decimal no negativa") from exc
    if not result.is_finite() or result<0: raise click.BadParameter("la cantidad debe ser finita y no negativa")
    return result
@click.command()
@click.option("--purchase", callback=lambda c,p,v:amount(v), required=True)
@click.option("--resale", callback=lambda c,p,v:amount(v), default="0", show_default=True)
@click.option("--fuel-year", callback=lambda c,p,v:amount(v), default="0", show_default=True)
@click.option("--insurance-year", callback=lambda c,p,v:amount(v), default="0", show_default=True)
@click.option("--tax-year", callback=lambda c,p,v:amount(v), default="0", show_default=True)
@click.option("--maintenance-year", callback=lambda c,p,v:amount(v), default="0", show_default=True)
@click.option("--years", type=click.IntRange(1,60), required=True)
@json_option
def cli(purchase,resale,fuel_year,insurance_year,tax_year,maintenance_year,years,as_json):
    """Calcula coste neto seg?n cifras aportadas; no estima impuestos ni costes legales."""
    fixed=purchase-resale
    operating=(fuel_year+insurance_year+tax_year+maintenance_year)*years
    emit({"years":years,"depreciation_eur":str(fixed),"operating_eur":str(operating),"total_eur":str(fixed+operating),"inputs_are_user_estimates":True},as_json)
cli.help="Estima el coste de uso con importes introducidos por el usuario."
