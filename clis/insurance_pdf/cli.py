"""Extract text from a user-provided insurance policy PDF locally."""
import click
from pypdf import PdfReader
from pypdf.errors import FileNotDecryptedError, PdfReadError

from duck_core import emit, input_file


@click.command()
@click.argument("file", type=input_file)
@click.option("--contains", "terms", multiple=True, help="Return page numbers containing this phrase; repeatable.")
@click.option("--json", "as_json", is_flag=True, help="JSON output.")
def cli(file, terms, as_json):
    """Extract searchable text and metadata from a local PDF (no OCR)."""
    try:
        reader = PdfReader(str(file))
        if reader.is_encrypted:
            try:
                reader.decrypt("")
            except FileNotDecryptedError as exc:
                raise click.ClickException("PDF is encrypted; provide an unlocked local copy.") from exc
            if reader.is_encrypted:
                raise click.ClickException("PDF is encrypted; provide an unlocked local copy.")
        pages = [page.extract_text() or "" for page in reader.pages]
    except click.ClickException:
        raise
    except (OSError, PdfReadError, ValueError) as exc:
        raise click.ClickException("Could not read this PDF. Check that it is valid and not password-protected.") from exc
    matches = []
    for term in terms:
        found = [index + 1 for index, content in enumerate(pages) if term.casefold() in content.casefold()]
        matches.append({"term": term, "pages": found})
    metadata = {str(key).lstrip("/"): str(value) for key, value in (reader.metadata or {}).items() if value is not None}
    emit({"file": file.name, "page_count": len(pages), "metadata": metadata,
          "has_extractable_text": any(pages), "text": "\n\n".join(pages),
          "search_matches": matches,
          "note": "Local text extraction only. Scanned pages need OCR; the PDF is not uploaded."}, as_json)


cli.help = "Extract text and search phrases in a local insurance policy PDF."
