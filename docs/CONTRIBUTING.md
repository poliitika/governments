# Correct a government record

Find the cabinet ID in `data/<country_code>.json`. Appointment, oath and reshuffle dates are not interchangeable. Do not infer a handover date from a printed duration.

| Estonian records | Evidence |
| --- | --- |
| Cabinets 1–27 and 35–53: IDs, `start_date`, `end_date` | Use the numbered sections and dates in office. Cross-check adjacent handovers. Cabinet 6 resigned during the sitting that approved it. [Government archive](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused) · [28 July 1920 sitting](https://dea.digar.ee/?a=is&oid=tallinnateataja19200729&type=staticpdf#page=2) |
| Cabinet 10 entry and cabinet 15 handover | Use 21 November 1922 and 4 March 1927, respectively. See the date flags for the conflicting archive entries. [Riigi Teataja, 24 November 1922, PDF p. 4](https://dea.digar.ee/?a=is&oid=AKriigiteataja19221124&type=staticpdf#page=4) · [Postimees, 5 March 1927, PDF p. 7](https://dea.digar.ee/?a=is&oid=postimeesew19270305&type=staticpdf#page=7) |
| Cabinet 54: ID and open term | [Current cabinet](https://valitsus.ee/peaminister-ministrid/valitsuse-koosseis) at `retrieved_on`. This page changes over time. |
| Cabinet 54: `start_date` | [Riigikogu oath announcement](https://www.riigikogu.ee/pressiteated/valitsus-andis-riigikogu-ees-ametivande-3/) |

Cabinets `ee:government:35` and `ee:government:53` in the [snapshot](../data/ee.json) show record-wide `flags`: the source's duration conflicts with the dates, but neither date alone is known to be wrong. Use `field: "start_date"` or `field: "end_date"` only for a specific date. Each flag needs a nonblank English `comment` and `checked_on` (`YYYY-MM-DD`, last evidence check). An HTTPS `source` is required.

## Coalition changes

Use the effective change in governing partners, not the date of negotiations, a press announcement or a new agreement between unchanged parties. The first period starts with the cabinet. For a party exit, check when its representatives actually left government. Never infer a partner from election results, external parliamentary support or an individual minister's affiliation. Cite each period's evidence in `coalitions[].sources` and the snapshot's `sources`. For a disputed boundary, flag `coalitions` on the cabinet and identify the period and reason in the comment.

Preserve period labels. Link only verified legal entities, including deregistered parties, via the [party directory](https://ariregister.rik.ee/est/political_party). Do not assign an alliance the registration ID of a constituent party. A rename alone does not change coalition membership. Check the registry entry date and earlier names before linking:

- [Mõõdukad and Sotsiaaldemokraatlik Erakond](https://ariregister.rik.ee/est/company/80052459) and [Eestimaa Rahvaliit and EKRE](https://ariregister.rik.ee/est/company/80040344) each share a registration code within their own pair.
- [Isamaaliit](https://ariregister.rik.ee/est/company/80039766) and [Res Publica](https://ariregister.rik.ee/est/company/80131035) are distinct from [Isamaa ja Res Publica Liit, later Isamaa](https://ariregister.rik.ee/est/company/80243584), registered in 2006. Do not backfill the latter ID.

## Estonian evidence and conventions

For cabinets 35–53 start with *Valitsuskoalitsiooni moodustasid* in the [archive](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused). Cabinet 54 began under the [2024 agreement](https://valitsus.ee/en/coalition-agreement-2024-2027). For cabinets 35–40 retain historical labels without inferring registration codes. The 1994 formation of Reformierakond does not prove that it took over ELDP's role in cabinet 37. In 38–40 group the factions from the Koonderakond ja Maarahva Ühendus list as one bloc (KMÜ), not one legal party. For cabinet 41 the [parliamentary debate](https://stenogrammid.riigikogu.ee/et/199903221500) clarifies the archive's shorthand *Isamaa* as *Isamaaliit*.

| Cabinet | Effective changes within the cabinet |
| --- | --- |
| 39 | [Parliamentary statistics, pp. 250–252](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=250): Reformierakond participation ended 1996-12-01. The text separately identifies the Arengupartei faction's involvement. Use 1996-12-09 (oath), not 1996-12-04 (appointment), for its representation. The political agreement date remains uncertain. For cabinet 40 the same source explicitly identifies the KMÜ factions as partners; a retained portfolio alone does not establish a continuing faction agreement. |
| 45 | The archive dates SDE's exit to 2009-05-21; the [XI Riigikogu overview](https://www.riigikogu.ee/tutvustus-ja-ajalugu/riigikogu-ajalugu/xi-riigikogu-koosseis/ulevaade/) confirms the two continuing partners. |
| 51 | [Dismissal on 2022-06-03](https://president.ee/uudised/vabariigi-president-vabastas-peaministri-ettepanekul-ametist-keskerakonna-ministrid) left [Reformierakond governing alone](https://valitsus.ee/en/news/reform-party-government-resigns) until cabinet 52 took office. |
| 54 | [Dismissal on 2025-03-11](https://president.ee/uudised/president-alar-karis-vabastas-ametist-neli-ministrit) ended SDE representation. The [later ministerial oath](https://valitsus.ee/uudised/uued-ministrid-astusid-ametisse) confirms the two governing parties and the unchanged cabinet number. |

## Submitting a fix

Open an issue with the ID and evidence, or commit a correction on a branch and open a pull request. Cite the source and check date. Check both records if a handover changes. Remove only resolved flags, omitting `flags` when empty. A note alone does not change `retrieved_on`.

## Licensing

By contributing, you agree to license your original work under [MITNC-1.0](../LICENSE). For third-party material, verify redistribution rights, cite the source and preserve its license and required notices.
