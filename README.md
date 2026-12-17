# National governments

[Production setup and examples: PHP · Node.js · Python](docs/USAGE.md)

`data/<country_code>.json` maps `governments` IDs to cabinet dates. A cabinet is not a coalition or a list of ministers. A reshuffle need not start a new cabinet. [JSON Schema](governments.schema.json)

## Estonia (`ee`)

[Estonian snapshot](data/ee.json) · [Government archive](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused) · [Current cabinet](https://valitsus.ee/peaminister-ministrid/valitsuse-koosseis)

Cabinets 35–54 took office from 1992 onward, including the transitional cabinet 35. The series excludes earlier cabinets and governments in exile. The ID suffix is the official cabinet number, e.g. `ee:government:54`.

- `start_date` is entry into office, not the appointment decree. For example, cabinet 54 [took the oath on 23 July 2024](https://www.riigikogu.ee/pressiteated/valitsus-andis-riigikogu-ees-ametivande-3/).
- `end_date` is the handover date and equals the successor's start in this series. The dates do not specify an hour. `null` means no end was known at retrieval.
- To update, check the archive's `astus ametisse` dates against each successor and verify the latest cabinet separately. Do not copy printed durations: those for cabinets 35 and 53 conflict with their dates. Do not use page modification dates as cabinet dates.

## Corrections

Optional `flags` describe open questions, not confirmed errors. [Report an issue, add a flag or submit a correction](docs/CONTRIBUTING.md).
