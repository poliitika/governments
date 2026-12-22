# National governments

[Production setup and examples: PHP · Node.js · Python](docs/USAGE.md)

`data/<country_code>.json` maps `governments` IDs to cabinet dates. A cabinet is not a coalition or a list of ministers. A reshuffle need not start a new cabinet. [JSON Schema](governments.schema.json)

## Estonia (`ee`)

[Estonian snapshot](data/ee.json) · [Government archive](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused) · [Current cabinet](https://valitsus.ee/peaminister-ministrid/valitsuse-koosseis)

The working snapshot contains 53 Estonian cabinets, numbered 1–54 with cabinet 6 omitted. The ID suffix is the official cabinet number, as in `ee:government:54`.

The Constituent Assembly approved cabinet 6 on 28 July 1920, and the 29 July proceedings record communications about its withdrawal. The snapshot records the 30 July handover from cabinet 5 to cabinet 7. A separate period of executive authority for cabinet 6 remains unverified. [29 July proceedings, cols. 1469–1470](https://www.digar.ee/arhiiv/et/download/22850#page=19) · [July 1920 handover](docs/CONTRIBUTING.md#july-1920-handover)

- `start_date` ordinarily records entry into office. Cabinet 54 took the oath on 23 July 2024. [Riigikogu oath announcement](https://www.riigikogu.ee/pressiteated/valitsus-andis-riigikogu-ees-ametivande-3/)
- The snapshot has a gap from cabinet 27's end on 21 June 1940 to cabinet 28's appointment on 18 September 1944. Cabinet 28's pledge date remains unverified. Its last documented domestic sitting was on 22 September 1944, and its archive interval ends with numbered succession on 12 January 1953. [Source note for cabinets 28–33](docs/CONTRIBUTING.md#cabinet-28-and-constitutional-continuity)
- Cabinets 29–33 use the Government Office archive dates and carry `in_exile: true`. The gap between cabinets 30 and 31 remains unresolved. Cabinets 32 and 33 overlap domestic cabinets 34 and 35. The exile series ends on 7 October 1992 with the announcement that it was ceasing activity. [Source note for cabinets 28–33](docs/CONTRIBUTING.md#cabinet-28-and-constitutional-continuity)
- The next recorded domestic interval after cabinet 28 starts with cabinet 34 on 13 April 1990, the date of its first documented collective sitting. The archive starts the term on 3 April, when the Supreme Council appointed the head of government, and prints 639 days for dates 667 elapsed days apart. The Council appointed ministers in stages from 10 April to 7 May. The cabinet's legal accession date remains unverified. [Cabinet 34 source note](docs/CONTRIBUTING.md#cabinet-34-and-the-restoration-of-independence)
- `end_date` is the exclusive end of the recorded interval. It usually marks a handover and can also mark an archive boundary or cessation. Gaps and overlaps are possible, and a recorded interval can extend beyond documented activity. Dates have day precision. `null` means no end was known at retrieval.
- To update, check the archive's `astus ametisse` dates against each successor and verify the latest cabinet separately. Do not copy printed durations: those for cabinets 35 and 53 conflict with their dates. Do not use page modification dates as cabinet dates.

## Governing partners

The optional `coalitions` array records the full set of governing partners at cabinet entry and each subsequent change. A single partner may represent one party or a historical bloc. Absence of `coalitions` means no verified history here. A reshuffle or a new agreement with unchanged partners does not start a new period.

Each period starts on `start_date` and runs up to, but not including, the next period's start or the cabinet's `end_date`. For an open cabinet, the snapshot says nothing beyond `retrieved_on`. Use `partners[].name` for the historical label and `party_id`, when present, for a [legal entity](https://github.com/poliitika/parties). A missing ID does not imply a modern successor. Order has no political meaning. Participation does not establish a parliamentary majority or any individual's membership.

The Estonian snapshot records 25 coalition periods for cabinets 35–54. Cabinets 35–40 use historical labels. Cabinets 41–54 link to registry entries. See `flags` for the uncertain 1994 and 1996 transitions. [Look up the partners on a given date](docs/USAGE.md#look-up-partners-by-date-working-snapshot).

Run `python3 -B -m unittest discover -s tools` to check dates, sources and partner changes. The party link check runs when `parties` is checked out alongside this repository.

## Corrections

Optional `flags` describe open questions, not confirmed errors. [Report an issue, add a flag or submit a correction](docs/CONTRIBUTING.md).

## License

[![License: MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-blue)](LICENSE)

The [MIT + NO CLAUDE License](LICENSE) covers original contributions to this repository, including the selection and arrangement of data where protected. It does not restrict reuse of public-domain facts or change the terms of third-party material. See `sources` in each country file for the original sources.
