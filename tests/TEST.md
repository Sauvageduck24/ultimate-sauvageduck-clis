# Test plan and results

## Plan

- Test JSON output and reject invalid filters and malformed local input.
- Test parsers and grouping logic with small controlled fixtures.
- Query official BOE/BORME and public-data services where reasonable.
- Verify Wallapop and AUTODOC produce search links without scraping.
- Exercise local comparisons with synthetic CSV files.
- Do not use personal academic data or write to Moodle. UMA submodules are excluded from this test suite.

## Initial release

- Editable install on Windows with Python 3.11. Six tests passed.
- BOE API returned 213 BOE items and 72 BORME items for 2026-12-04; metadata for BOE-A-2006-20764 was retrieved.
- UMA submodules were checked by their Git references; the main suite ran only the three initial commands.

## Version 0.2.0

- 19 tests passed. Help output was checked for the ten installed commands.
- Live results were verified for INE, Eurostat, datos.gob.es, and BOE auctions.
- The fuel-price service returned HTTP 503; filtering and saved JSON input were checked locally.
- Ovoko, Rastreator, and Idealista used links and local data.

## Version 0.3.0

- 30 tests passed. Help output was checked for ten commands, and all 23 project entry points were inspected.
- Catastro public example data and three real procurement feed entries were verified.
- Vehicle and parts links were checked without opening a browser; comparisons used synthetic data.

## Version 0.4.0

- Test plan: ten new CLIs, including vPIC response parsing, Open Charge Map key handling, public portal links, local cost calculations, and CSV validation.
- Result: `python -m pytest -q` passed 41 tests.
- All ten new installed commands returned help successfully.
- The NHTSA vPIC API returned a successful response for a public sample VIN. The flat response parser was verified against that response.
- Open Charge Map live use requires a user's API key and was not tested without one.
- Manual portal linkers do not claim to fetch or scrape results.
