# Correct a government record

Find the cabinet ID in `data/<country_code>.json`. Appointment, oath and reshuffle dates are not interchangeable. Do not infer a handover date from a printed duration.

| Estonian records | Evidence |
| --- | --- |
| Cabinets 35–53: IDs, `start_date`, `end_date` | [Government archive](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused), numbered sections and dates in office. Cross-check adjacent handovers. |
| Cabinet 54: ID and open term | [Current cabinet](https://valitsus.ee/peaminister-ministrid/valitsuse-koosseis) at `retrieved_on`. This page changes over time. |
| Cabinet 54: `start_date` | [Riigikogu oath announcement](https://www.riigikogu.ee/pressiteated/valitsus-andis-riigikogu-ees-ametivande-3/) |

Cabinets `ee:government:35` and `ee:government:53` in the [snapshot](../data/ee.json) show record-wide `flags`: the source's duration conflicts with the dates, but neither date alone is known to be wrong. Use `field: "start_date"` or `field: "end_date"` only for a specific date. Each flag needs a nonblank English `comment` and `checked_on` (`YYYY-MM-DD`, last evidence check). An HTTPS `source` is required.

Open an issue with the ID and evidence, or commit a correction on a branch and open a pull request. Cite the source and check date. Check both records if a handover changes. Remove only resolved flags, omitting `flags` when empty. A note alone does not change `retrieved_on`.
