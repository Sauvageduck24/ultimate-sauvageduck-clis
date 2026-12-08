# ultimate-sauvageduck-clis

An open source collection of command-line tools for people and AI agents. Each CLI has its own folder, maintenance instructions, and an update prompt for Codex and Claude.

## Roadmap

- [x] [Wallapop](clis/wallapop): search links, explicit browser opening, and local SQLite saved searches.
- [x] [BOE](clis/boe): official BOE and BORME daily summaries and legislation metadata.
- [x] [AUTODOC](clis/autodoc): OEM search links and local reference normalization.
- [x] [UMA CV](clis/uma) and [UMA CV UNCHAINED](clis/uma_unchained): independent projects included as submodules.
- [x] 308 installable console entry points in this package, plus the independently installed UMA submodule.
- [x] Every proposal in the [CLI catalog](CATALOG.md) has a documented initial implementation.

Every catalog entry is checked and links to its implementation. A checked item means the documented initial scope is implemented; portal helpers use public links and local input where no authorized API is available.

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
- Insurance and travel portals: [ARAG](clis/arag), [RACC](clis/racc), [RACE](clis/race), [Tuio](clis/tuio), [Cleverea](clis/cleverea), [Sanitas](clis/sanitas), [Adeslas](clis/adeslas), [ASISA](clis/asisa), [DKV](clis/dkv), [Heymondo](clis/heymondo).
- Offline diagnostics: [DTC lookup](clis/dtc) and [OBD-II CSV inspection](clis/obd2).
- Parts portals: [Oscaro](clis/oscaro), [Mister-Auto](clis/mister_auto), [Endado](clis/endado), [Recambium](clis/recambium), [Recambioscoches.es](clis/recambioscoches), [Motointegrator](clis/motointegrator), [DAPARTO](clis/daparto), [Spareto](clis/spareto), [Trodo](clis/trodo), and [TecDoc](clis/tecdoc), [7zap](clis/seven_zap), [Catcar](clis/catcar), [Nemiga Parts](clis/nemigaparts), [ILCATS](clis/ilcats), [Amayama](clis/amayama), [RockAuto](clis/rockauto), [Peugeot Service Box](clis/servicebox), [Mercedes-Benz EPC](clis/mercedes_epc), [ETKA](clis/etka), [Fiat ePER](clis/fiat_eper).

- Diagnostic exports and repair references: [VCDS](clis/vcds), [FORScan](clis/forscan), [MultiECUScan](clis/multiecuscan), [Delphi DS Diagnostics](clis/delphi_ds), [Autel](clis/autel), [Launch X431](clis/launch_x431), [OBDeleven](clis/obdeleven), [HaynesPro](clis/haynespro), [Autodata](clis/autodata), [Bosch ESI[tronic]](clis/bosch_esitronic).

- Vehicle records and repair references: [ALLDATA](clis/alldata), [Identifix](clis/identifix), [Vehicle repair](clis/vehicle_repair), [Vehicle manuals](clis/car_manual), [Spanish DGT](clis/dgt), [miDGT](clis/midgt), [CARFAX](clis/carfax), [carVertical](clis/carvertical), [autoDNA](clis/autodna), [VEIASA](clis/veiasa).

- Inspection, fuel, charging, and parking portals: [Applus ITV](clis/applus_itv), [T?V Rheinland ITV](clis/tuv_itv), [Repsol](clis/repsol), [Moeve](clis/moeve), [BP](clis/bp), [Ballenoil](clis/ballenoil), [Petroprix](clis/petroprix), [Electromaps](clis/electromaps), [Chargemap](clis/chargemap), [Telpark](clis/telpark), [ElParking](clis/elparking), [ITV Monitor](clis/itv_monitor).

- Tires, batteries, lighting, and vehicle tax portals: [MuchoNeumatico](clis/muchoneumatico), [Oponeo](clis/oponeo), [Popgom](clis/popgom), [Blackcircles](clis/blackcircles), [Michelin](clis/michelin), [Continental Tires](clis/continental), [Bridgestone](clis/bridgestone), [Pirelli](clis/pirelli), [Norauto](clis/norauto), [Feu Vert](clis/feuvert), [Midas](clis/midas), [Euromaster](clis/euromaster), [OSRAM Automotive](clis/osram), [Philips Automotive](clis/philips_auto), [VARTA Automotive](clis/varta), [Exide](clis/exide), [Vehicle Tax](clis/vehicle_tax).

- Shopping and price tools: [Heymondo](clis/hey_mondo), [Amazon](clis/amazon), [Keepa](clis/keepa), [Idealo](clis/idealo), [Chollometro](clis/chollometro), [PcComponentes](clis/pccomponentes), [MediaMarkt](clis/mediamarkt), [Coolmod](clis/coolmod), [AliExpress](clis/aliexpress), [Alibaba](clis/alibaba), [Banggood](clis/banggood), [DHgate](clis/dhgate), [Back Market](clis/backmarket), [CeX](clis/cex), [Cash Converters](clis/cashconverters), [Vinted](clis/vinted), [StockX](clis/stockx), [BrickLink](clis/bricklink), [Cardmarket](clis/cardmarket), [Chrono24](clis/chrono24), [Catawiki](clis/catawiki), [Price History](clis/pricehistory), [Retail Arbitrage](clis/retail_arbitrage).

- Property, asset, and local investment analysis: [Fotocasa](clis/fotocasa), [Pisos.com](clis/pisoscom), [Habitaclia](clis/habitaclia), [Yaencontre](clis/yaencontre), [Kyero](clis/kyero), [Solvia](clis/solvia), [Servihabitat](clis/servihabitat), [Aliseda](clis/aliseda), [Altamira](clis/altamira), [Haya Real Estate](clis/haya), [Escrapalia](clis/escrapalia), [Surplex](clis/surplex), [Troostwijk Auctions](clis/troostwijk), [Machineseeker](clis/machineseeker), [Malaga Official Gazette](clis/bop_malaga), [Real Estate ROI](clis/realestate_roi).

- Grants, business records, IP, and tenders: [National Grants Database](clis/bdns), [CDTI](clis/cdti), [ENISA](clis/enisa), [Red.es](clis/redes), [Informa](clis/informa), [eInforma](clis/einforma), [Axesor](clis/axesor), [OpenCorporates](clis/opencorporates), [EUIPO](clis/euipo), [Spanish Patent and Trademark Office](clis/oepm), [Espacenet](clis/espacenet), [Tenders Agent](clis/tenders_agent).

- Business and accounting exports: [Factusol](clis/factusol), [Contasol](clis/contasol), [NominaSOL](clis/nominasol), [Wolters Kluwer A3](clis/a3), [Sage 50](clis/sage50), [Holded](clis/holded), [FacturaDirecta](clis/factura_directa), [Quipu](clis/quipu).

- Engineering and business software inventories: [Presto](clis/presto), [CYPE](clis/cype), [AutoCAD](clis/autocad), [Revit](clis/revit), [SOLIDWORKS](clis/solidworks), [CATIA](clis/catia), [Autodesk Inventor](clis/inventor), [Autodesk Fusion](clis/fusion360), [DIALux](clis/dialux), [NI LabVIEW](clis/labview), [OriginPro](clis/originpro), [IBM SPSS](clis/spss), [Primavera P6](clis/primavera), [Microsoft Project](clis/msproject), [Siemens TIA Portal](clis/tia_portal), [EPLAN](clis/eplan), [Proteus](clis/proteus), [Altium Designer](clis/altium), [LTspice](clis/ltspice), [NI Multisim](clis/multisim), [SAP GUI](clis/sap_gui), [Microsoft Dynamics](clis/dynamics).

- Security, compliance, and model tools: [Burp Suite](clis/burpsuite), [Ghidra](clis/ghidra), [IDA Pro](clis/ida), [Binary Ninja](clis/binaryninja), [Cutter](clis/cutter), [Code Graph](clis/cobalt_graph), [Tenable Nessus](clis/nessus), [Maltego](clis/maltego), [Shodan](clis/shodan_cli_agent), [Censys](clis/censys_cli_agent), [VirusTotal](clis/virustotal_cli), [Hybrid Analysis](clis/hybridanalysis), [Common Criteria](clis/commoncriteria), [sec-certs](clis/sec_certs), [ISO 27001](clis/iso27001), [IEC 62443](clis/iec62443), [Cyber Resilience Act](clis/cra_compliance), [MITRE ATT&CK](clis/mitre_attack), [CVE Correlator](clis/cve_correlator), [LLM Benchmark](clis/llm_benchmark), [Agent Benchmark](clis/agent_benchmark), [Hugging Face Model Selector](clis/hf_model_selector), [GPU Fit](clis/gpu_fit).

- Education and research tools: [Blackboard](clis/blackboard), [Canvas LMS](clis/canvas_lms), [Studocu](clis/studocu), [Wuolah](clis/wuolah), [Dialnet](clis/dialnet), [Google Scholar](clis/google_scholar), [Scopus](clis/scopus), [Web of Science](clis/webofscience), [IEEE Xplore](clis/ieee_xplore), [ResearchGate](clis/researchgate), [Coursera](clis/coursera), [Udemy](clis/udemy), [Moodle Agent](clis/moodle_agent), [UMA DUMA](clis/uma_duma).

## Improve or add a CLI

Anyone can improve an existing CLI or propose a new one. Open an issue describing the operation, or submit a pull request with a focused change, example, and validation result. Each CLI folder contains an `AGENTS.md`, `PROMPT.md`, and `SKILL.md` to make future maintenance easier. [PROMPTS.md](PROMPTS.md) explains how to update or build a CLI with a small context window.

MIT license. Platforms and trademarks remain the property of their respective owners.

- Additional insurance and finance portals: [IATI](clis/iati), [InterMundial](clis/intermundial), [Acierto](clis/acierto), [Kelisto](clis/kelisto), [CHECK24](clis/check24), [Roams](clis/roams), [Seguros.es](clis/seguroses), [iSalud](clis/isalud), [Selectra](clis/selectra), [HelpMyCash](clis/helpmycash).

- Local document and diagnostics tools: [insurance PDF text](clis/insurance_pdf), [claim checklist](clis/insurance_claims), [XENTRY](clis/xentry), [Mercedes WIS](clis/mercedes_wis), [Mercedes ASRA](clis/mercedes_asra), [Diagbox](clis/diagbox), [BMW ISTA](clis/ista), and [Volkswagen ODIS](clis/odis).
