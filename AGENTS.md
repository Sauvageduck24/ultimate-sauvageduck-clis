# ultimate-sauvageduck-clis

When asked to update CLI X, read only `clis/X/AGENTS.md`, `clis/X/PROMPT.md`, affected files, and related tests. Read root instructions or shared services only when the change requires them. Avoid redesigns and new dependencies for a local change.

Preserve existing commands and JSON contracts. Validate locally and use documented, authorized interfaces only. Check terms, licenses, and rate limits before adding automation. If authorization for an interface is unclear, keep manual navigation or use user-provided data. Never commit credentials, private data, or third-party dumps. Mark only implemented capabilities as done in `CATALOG.md`.

When reporting a change, state what changed, what you validated, and any dependency on permissions or external services.
