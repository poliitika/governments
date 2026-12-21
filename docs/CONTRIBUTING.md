# Correct a government record

Find the cabinet ID in `data/<country_code>.json`. Appointment, oath and reshuffle dates are not interchangeable. Do not infer a handover date from a printed duration.

| Estonian records | Evidence |
| --- | --- |
| Cabinets 35–53: IDs, `start_date`, `end_date` | [Government archive](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused), numbered sections and dates in office. Cross-check adjacent handovers. |
| Cabinet 54: ID and open term | [Current cabinet](https://valitsus.ee/peaminister-ministrid/valitsuse-koosseis) at `retrieved_on`. This page changes over time. |
| Cabinet 54: `start_date` | [Riigikogu oath announcement](https://www.riigikogu.ee/pressiteated/valitsus-andis-riigikogu-ees-ametivande-3/) |

Cabinets `ee:government:35` and `ee:government:53` in the [snapshot](../data/ee.json) show record-wide `flags`: the source's duration conflicts with the dates, but neither date alone is known to be wrong. Use `field: "start_date"` or `field: "end_date"` only for a specific date. Each flag needs a nonblank English `comment` and `checked_on` (`YYYY-MM-DD`, last evidence check). An HTTPS `source` is required.

## Coalition changes

Use the effective change in governing partners, not the date of negotiations, a press announcement or a new agreement between unchanged parties. The first period starts with the cabinet. For a party exit, check when its representatives actually left government. Never infer a partner from election results, external parliamentary support or an individual minister's affiliation. Cite each period's evidence in `coalitions[].sources` and the snapshot's `sources`. For a disputed boundary, flag `coalitions` on the cabinet and identify the period and reason in the comment.

Preserve period labels. Link only verified legal entities, including deregistered parties, via the [party directory](https://ariregister.rik.ee/est/political_party). Do not assign an alliance the registration ID of a constituent party. A rename alone does not change coalition membership. Check the registry entry date and earlier names before linking:

- [Mõõdukad and Sotsiaaldemokraatlik Erakond](https://ariregister.rik.ee/est/company/80052459) and [Eestimaa Rahvaliit and EKRE](https://ariregister.rik.ee/est/company/80040344) each share a registration code within their own pair.
- [Isamaaliit](https://ariregister.rik.ee/est/company/80039766) and [Res Publica](https://ariregister.rik.ee/est/company/80131035) are distinct from [Isamaa ja Res Publica Liit, later Isamaa](https://ariregister.rik.ee/est/company/80243584), registered in 2006. Do not backfill the latter ID.

## Submitting a fix

Open an issue with the ID and evidence, or commit a correction on a branch and open a pull request. Cite the source and check date. Check both records if a handover changes. Remove only resolved flags, omitting `flags` when empty. A note alone does not change `retrieved_on`.
