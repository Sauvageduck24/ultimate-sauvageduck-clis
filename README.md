# ultimate-sauvageduck-clis

An open source collection of command-line tools for people and AI agents. Each CLI has its own folder, maintenance instructions, and an update prompt for Codex and Claude.

## Roadmap

- [x] [Wallapop](clis/wallapop): search links, explicit browser opening, and local SQLite saved searches.
- [x] [BOE](clis/boe): official BOE and BORME daily summaries and legislation metadata.
- [x] [AUTODOC](clis/autodoc): OEM search links and local reference normalization.
- [x] [UMA CV](clis/uma) and [UMA CV UNCHAINED](clis/uma_unchained): independent projects included as submodules.
- [x] 62 additional CLI entry points for public data, catalogs, vehicle costs, local comparisons, and offline OBD-II diagnostics.
- [ ] Remaining proposals are listed in the [full catalog checklist](CATALOG.md).

The checklist starts with a `Done` section containing implemented first versions, followed by pending ideas grouped by category. A checked item means only the documented initial scope is implemented.

## Getting started

```powershell
git clone https://github.com/Sauvageduck24/ultimate-sauvageduck-clis.git
cd ultimate-sauvageduck-clis
python -m pip install -e .
wallapop search --query "Mercedes 190D" --max-price 3000 --json
boe daily 2026-12-04 --contains "real decreto" --json
nhtsa decode 1HGCM82633A004352 --year 2003 --json
```

Use `--json` for agent-friendly output. `--open` explicitly opens a supported public search page in your browser. Some commands use official APIs; others work with local user-supplied files. Each CLI README describes its scope, data source, and limitations.

Install test dependencies and run the test suite with `python -m pip install -e ".[test]"` and `python -m pytest -q`.

The UMA tools retain their own installation instructions. Initialize their source submodules with `git submodule update --init`.

## Included tools

- Vehicle parts and listings: [Ovoko](clis/ovoko), [PartSouq](clis/partsouq), [RealOEM](clis/realoem), [AUTODOC](clis/autodoc), [Coches.net](clis/cochesnet), [AutoScout24](clis/autoscout24), [mobile.de](clis/mobile_de), and [unified OEM search](clis/automotive_unified).
- Property and public records: [Idealista](clis/idealista), [Catastro](clis/catastro), [BOE auctions](clis/boe_subastas), [BOJA](clis/boja), [TED Europe](clis/ted), and [public procurement](clis/contratacion).
- Official datasets and services: [BOE](clis/boe), [INE](clis/ine), [Eurostat](clis/eurostat), [datos.gob.es](clis/datosgob), [DGT open data catalog](clis/dgt_data), [NHTSA vPIC](clis/nhtsa), [Open Charge Map](clis/ev_chargers), and [EU Safety Gate](clis/eu_recalls).
- Local tools: [fuel prices](clis/fuel_spain), [insurance comparisons](clis/insurance_compare), [renewal dates](clis/insurance_renewal), [academic deadlines](clis/academic_deadlines), [maintenance plans](clis/maintenance), [vehicle costs](clis/vehicle_cost), [vehicle history](clis/vehicle_history), [workshop estimates](clis/workshop_invoice), and [tire quotes](clis/tire_compare).
- Offline diagnostics: [DTC lookup](clis/dtc) and [OBD-II CSV inspection](clis/obd2).
- Parts portals: [Oscaro](clis/oscaro), [Mister-Auto](clis/mister_auto), [Endado](clis/endado), [Recambium](clis/recambium), [Recambioscoches.es](clis/recambioscoches), [Motointegrator](clis/motointegrator), [DAPARTO](clis/daparto), [Spareto](clis/spareto), [Trodo](clis/trodo), and [TecDoc](clis/tecdoc), [7zap](clis/seven_zap), [Catcar](clis/catcar), [Nemiga Parts](clis/nemigaparts), [ILCATS](clis/ilcats), [Amayama](clis/amayama), [RockAuto](clis/rockauto), [Peugeot Service Box](clis/servicebox), [Mercedes-Benz EPC](clis/mercedes_epc), [ETKA](clis/etka), [Fiat ePER](clis/fiat_eper).

## Improve or add a CLI

Anyone can improve an existing CLI or propose a new one. Open an issue describing the operation, or submit a pull request with a focused change, example, and validation result. Each CLI folder contains an `AGENTS.md`, `PROMPT.md`, and `SKILL.md` to make future maintenance easier. [PROMPTS.md](PROMPTS.md) explains how to update or build a CLI with a small context window.

MIT license. Platforms and trademarks remain the property of their respective owners.
