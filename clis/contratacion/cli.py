"""Read the latest Atom page from Spain's public procurement platform."""

from xml.etree import ElementTree

import click
import requests

from clis.boe.cli import normalize
from duck_core import emit, input_file, json_option

FEED = "https://contrataciondelestado.es/sindicacion/sindicacion_643/licitacionesPerfilesContratanteCompleto3.atom"
ATOM = "{http://www.w3.org/2005/Atom}"
MAX_BYTES = 16 * 1024 * 1024


def fetch_atom():
    try:
        with requests.get(FEED, headers={"Accept": "application/atom+xml"}, stream=True, timeout=(5, 25)) as response:
            response.raise_for_status()
            content = bytearray()
            for chunk in response.iter_content(chunk_size=65536):
                if len(content) + len(chunk) > MAX_BYTES:
                    raise click.ClickException("El feed excede el límite de 16 MiB.")
                content.extend(chunk)
            return bytes(content)
    except requests.RequestException as exc:
        raise click.ClickException("No se pudo consultar el feed oficial. Puedes usar una copia Atom con --input.") from exc


def parse_atom(content):
    try:
        text = content.decode("utf-8-sig")
        if "<!DOCTYPE" in text.upper() or "<!ENTITY" in text.upper():
            raise ValueError
        root = ElementTree.fromstring(text)
        if root.tag != f"{ATOM}feed":
            raise ValueError
    except (UnicodeError, ValueError, ElementTree.ParseError) as exc:
        raise click.ClickException("Se esperaba un feed Atom UTF-8 sin declaraciones DTD.") from exc
    for entry in root.findall(f"{ATOM}entry"):
        title = entry.findtext(f"{ATOM}title", "").strip()
        if not title:
            continue
        link = next((node.get("href") for node in entry.findall(f"{ATOM}link")
                     if node.get("rel", "alternate") == "alternate"), None)
        yield {"id": entry.findtext(f"{ATOM}id"), "title": title,
               "updated": entry.findtext(f"{ATOM}updated"), "url": link}


@click.group()
def cli():
    """Explora licitaciones publicadas en PLACSP."""


@cli.command()
@click.option("--contains", help="Filtra por palabras del título, sin distinguir acentos.")
@click.option("--limit", type=click.IntRange(1, 200), default=20, show_default=True)
@click.option("--input", "source_file", type=input_file, help="Lee un archivo Atom de la plataforma.")
@json_option
def notices(contains, limit, source_file, as_json):
    """Consulta una página del feed oficial o una copia local."""
    if source_file:
        try:
            with source_file.open("rb") as stream:
                content = stream.read(MAX_BYTES + 1)
        except OSError as exc:
            raise click.ClickException("No se pudo leer el archivo Atom.") from exc
        if len(content) > MAX_BYTES:
            raise click.ClickException("El archivo excede el límite de 16 MiB.")
    else:
        content = fetch_atom()
    words = normalize(contains or "").split()
    output = []
    for row in parse_atom(content):
        if all(word in normalize(row["title"]) for word in words):
            output.append(row)
            if len(output) >= limit:
                break
    emit(output, as_json)
