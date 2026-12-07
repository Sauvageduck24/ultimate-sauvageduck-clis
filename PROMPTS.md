# Prompts for Codex and Claude

## Update a CLI

> Update CLI **[name]** to achieve **[expected result]**. Read its `AGENTS.md` and `PROMPT.md`. Make the smallest useful change, preserve JSON output, validate the requested case, and update that CLI's documentation. Avoid unrelated folders. If a service blocks or does not authorize the operation, explain the limit and keep the permitted alternative working.

## Build the next CLI

> Implement an initial version of **[idea from CATALOGO.md]**. Read only that catalog entry and the root instructions. Verify a public API, an authorized client, or a local data format. Create `clis/[name]/` with `cli.py`, `README.md`, `AGENTS.md`, `PROMPT.md`, and `SKILL.md`. Add an entry point and focused tests. Start read-only, support `--json`, and provide useful errors. Mark only working capabilities as done and document what remains. Keep the change reviewable as a single commit.
