# Correct a government record

Find the cabinet ID in `data/<country_code>.json`. Appointment, oath and reshuffle dates are not interchangeable. Do not infer a handover date from a printed duration.

| Estonian records | Evidence |
| --- | --- |
| Cabinets 1–27 and 35–53: IDs, `start_date`, `end_date` | Use the numbered sections and dates in office. Cross-check adjacent handovers. The snapshot omits cabinet 6 and records the 30 July 1920 handover from cabinet 5 to cabinet 7. [Government Office archive](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused) · [July 1920 handover](#july-1920-handover) |
| Cabinet 10 entry and cabinet 15 handover | See [Interwar appointments](#interwar-appointments) for the parliamentary and gazette records behind the date flags. |
| Cabinet 54: ID and open term | [Current cabinet](https://valitsus.ee/peaminister-ministrid/valitsuse-koosseis) at `retrieved_on`. This page changes over time. |
| Cabinet 54: `start_date` | [Riigikogu oath announcement](https://www.riigikogu.ee/pressiteated/valitsus-andis-riigikogu-ees-ametivande-3/) |

Cabinets `ee:government:35` and `ee:government:53` in the [snapshot](../data/ee.json) show record-wide `flags`: the source's duration conflicts with the dates, but neither date alone is known to be wrong. Use `field: "start_date"` or `field: "end_date"` only for a specific date. Each flag needs a nonblank English `comment` and `checked_on` (`YYYY-MM-DD`, last evidence check). An HTTPS `source` is required.

## July 1920 handover

The temporary governance order of 4 June 1919 governed the Constituent Assembly’s choice of cabinet. The July sittings preceded publication of the Constitution’s implementation act on 9 August. [Temporary order, §§ 18–19, p. 347](https://dea.digar.ee/?a=is&oid=AKriigiteataja19190709&type=staticpdf#page=3) · [Implementation act, art. 244, §§ 1, 5](https://dea.digar.ee/?a=d&d=AKriigiteataja19200809.2.4)

- **28 July 1920.** The Constituent Assembly approved cabinet 6. The **28–18** division in protocol 151 (32) was on a preceding procedural question. For cabinet approval, *Päevaleht* of 29 July reported **18 for and 5 against**, with abstentions. A communication dated 28 July and read into the next sitting’s record recalled **18 for and 3 against**. The opposing tally remains unresolved. [Protocol 151, cols. 1399–1400](https://www.digar.ee/arhiiv/et/download/22849#page=2) · [Cols. 1401–1402](https://www.digar.ee/arhiiv/et/download/22849#page=3) · [Päevaleht, 29 July](https://dea.digar.ee/?a=d&d=paevalehtew19200729.2.4) · [Protocol 152, cols. 1469–1470](https://www.digar.ee/arhiiv/et/download/22850#page=19)
- **29 July 1920.** Protocol 152 (33) records communications dated 29 and 28 July concerning the withdrawal and assumption of duties. Contemporary press accounts describe cabinet 6 declining to take office and cabinet 5 continuing pending a successor. The precise timing and formal acceptance of the withdrawal remain unverified. [Protocol 152, cols. 1469–1470](https://www.digar.ee/arhiiv/et/download/22850#page=19) · [Päevaleht, 29 July](https://dea.digar.ee/?a=d&d=paevalehtew19200729.2.4) · [Postimees, 30 July](https://dea.digar.ee/?a=d&d=postimeesew19200730.2.3)
- **30 July 1920.** The Assembly elected cabinet 7 by a visible majority. Protocol 153 (34) records **34–24** on an earlier motion. The gazette published the cabinet’s composition on 6 August and dated its election to 30 July. The exact transfer time remains unverified. [Protocol 153, cols. 1483–1484](https://www.digar.ee/arhiiv/et/download/22851#page=2) · [Cols. 1485–1486](https://www.digar.ee/arhiiv/et/download/22851#page=3) · [Päevaleht, 31 July](https://dea.digar.ee/?a=d&d=paevalehtew19200731.2.3) · [Riigi Teataja nos. 111–112, p. 884, PDF p. 4](https://dea.digar.ee/?a=is&oid=AKriigiteataja19200806&type=staticpdf#page=4)

The Government Office archive dates cabinet 6 to **28–30 July** and lists cabinet 5 through **30 July**, so the entries overlap. The records above leave a separate period of exercised authority for cabinet 6 unverified. [Government Office archive](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused)

## Interwar appointments

Section 59 of the 1920 Constitution assigned appointment and release of the government to the Riigikogu. [Riigi Teataja no. 113/114, 9 August 1920, art. 243, PDF p. 4](https://dea.digar.ee/?a=is&oid=AKriigiteataja19200809&type=staticpdf#page=4)

The I Riigikogu appointed cabinet 10 on **21 November 1922** by **35 votes to 21**. The notice published on **24 November** gives the same appointment date. The Government Office archive prints **21 October 1922**. [I Riigikogu, protocol 171 (29), item 4, cols. 1075–1076](https://www.digar.ee/arhiiv/et/download/112003#page=4) · [Riigi Teataja no. 143, printed p. 712](https://dea.digar.ee/?a=is&oid=AKriigiteataja19221124&type=staticpdf#page=4) · [Government Office archive, cabinet 10](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused)

The III Riigikogu recorded cabinet 15's decision to leave office on **22 February 1927**. It appointed cabinet 16 on **4 March 1927** by **51 votes to 35**. *Postimees* reported the appointment on **5 March**, and the official gazette published the 4 March decision on **11 March**. The Government Office archive prints **4 March 1928** for cabinet 15's end and **4 March 1927** for cabinet 16's entry. A separate release instrument, collective oath, and time of administrative transfer remain unverified. [III Riigikogu, protocol 45 (11), cols. 501–502](https://www.digar.ee/arhiiv/et/download/115663#page=19) · [Protocol 50 (16), item 1, cols. 707–708](https://www.digar.ee/arhiiv/et/download/115668#page=2) · [Postimees, 5 March, p. 7](https://dea.digar.ee/?a=is&oid=postimeesew19270305&type=staticpdf#page=7) · [Riigi Teataja no. 22, art. 111, printed p. 320](https://dea.digar.ee/?a=is&oid=AKriigiteataja19270311&type=staticpdf#page=20) · [Government Office archive, cabinets 15–16](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused)

## Cabinet 28 and constitutional continuity

Presidential Order No. 1 appointed cabinet 28 on 18 September 1944. The State Chancellery dates its Tallinn meetings to 19–21 September, and the last documented domestic sitting took place at Põgari-Sassi on 22 September. Section 51 of the Constitution provided for entry into office upon a solemn pledge. The gazette records appointment. A September pledge date remains unverified. [Appointment order, Riigi Teataja, 20 September 1944](https://dea.digar.ee/?a=is&oid=AKriigiteataja19440920&type=staticpdf#page=1) · [Constitution, §§ 46 and 50–51](https://dea.digar.ee/?a=is&oid=AKriigiteataja19370903&type=staticpdf#page=7) · [Tallinn meetings](https://riigikantselei.ee/node/1064) · [Põgari-Sassi sitting](https://riigikantselei.ee/node/3396)

The numbered government archive dates cabinet 28 from 18 September 1944 to 12 January 1953. On the latter date it starts cabinet 29, the first formal government in exile. That boundary records numbered succession. The extent of cabinet 28's collective activity after its last domestic sitting remains unverified. [Government archive, cabinets 28–29](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused) · [State Chancellery, governments in exile](https://riigikantselei.ee/node/3006) · [Exile government submissions, ERA.4969.1.5](https://ais.ra.ee/et/description-unit/view?id=111701789416)

The working snapshot uses the Government Office archive intervals for cabinets 28–33. Only the five governments in exile, cabinets 29–33, carry `in_exile: true`. [Government archive, cabinets 28–33](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused)

| Cabinet | Archive start | Archive end |
| --- | --- | --- |
| 29 | 1953-01-12 | 1962-01-01 |
| 30 | 1962-01-01 | 1963-03-29 |
| 31 | 1964-03-01 | 1971-05-08 |
| 32 | 1971-05-08 | 1990-06-20 |
| 33 | 1990-06-20 | 1992-10-07 |

The Government Office archive dates cabinet 30's end to 29 March 1963, when its head assumed presidential duties, and lists an acting deputy prime minister from 2 April 1963 in cabinet 30's roster. The National Archives inventory for orders on assuming presidential duties begins on 30 March 1963. The Government Office archive starts cabinet 31 on 1 March 1964, and the National Archives catalogue describes Order No. 1 of that date as appointing the new cabinet. Collective cabinet activity during the interval and the legal handover remain unverified, so the snapshot preserves the gap. [Government archive, cabinet 30](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused#30-valitsuse-liikme) · [National Archives, ERA.4969.1.4](https://ais.ra.ee/et/description-unit/view?id=111701789413) · [Government archive, cabinet 31](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused#31-valitsuse-liikme) · [National Archives, ERA.4941.1.11](https://ais.ra.ee/et/description-unit/view?id=110700671625)

Cabinet 32 overlaps cabinet 34 from 13 April to 20 June 1990 using the snapshot's dates, or from 3 April using the archive's start for cabinet 34. Cabinet 33 overlaps cabinet 34 from 20 June 1990 to 30 January 1992 and cabinet 35 from 30 January to 7 October 1992. On 7 October the Riigikogu heard the announcement ending the exile government's activity. The snapshot uses that date as cabinet 33's exclusive end. Cabinet 35 continued until the domestic handover on 22 October. [Government archive, cabinets 32–36](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused) · [Working snapshot](../data/ee.json) · [VII Riigikogu, 7 October 1992, item 5](https://stenogrammid.riigikogu.ee/et/199210071000)

Preserve overlapping domestic and exile intervals when correcting dates. The domestic partners lookup skips cabinets with `in_exile: true` regardless of record order. [Lookup by date](USAGE.md#look-up-partners-by-date-working-snapshot)

## Cabinet 34 and the restoration of independence

Cabinet 34 uses 13 April 1990 as its working `start_date`. Two contemporary reports date the first collective sitting to that day. *Päevaleht* reports that ten confirmed ministers allowed the cabinet to begin work. A statutory minimum remains unverified. This convention applies only to cabinet 34. Its legal accession date as a body remains unverified. [Päevaleht, 14 April 1990, p. 1](https://dea.digar.ee/?a=d&d=paevaleht19900414.2.12) · [Rahva Hääl, 14 April 1990, p. 1](https://dea.digar.ee/?a=d&d=rahvahaal19900414.2.4)

The government archive dates cabinet 34 from 3 April 1990 to 30 January 1992 and prints a duration of 639 days. Those dates are 667 days apart, or 668 days inclusive. The Supreme Council appointed the head of government on 3 April. Its statistical compendium dates the cabinet's formation to April–May 1990 and cites individual ministerial appointments on 10, 11, 17, 24 and 25 April and 7 May. Counting back 639 days from the handover yields 1 May, after the documented first sitting. [Government archive, cabinet 34](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused) · [Supreme Council, 3 April 1990, eighth sitting, item 1](https://stenogrammid.riigikogu.ee/et/199004031600) · [Supreme Council statistics, § 6.1.2, pp. 239–240](https://www.riigikogu.ee/wp-content/uploads/2015/02/Eesti_NSV_Eesti_Vabariigi_Ulemnoukogu_XII_koosseis_29.03.199029.09.19921.pdf#page=239)

In the original 1978 texts, Article 116 of the Constitution and § 4 of the Council of Ministers Act assign formation of the cabinet to the Supreme Council. Section 16 of the Act specifies matters for decision at cabinet sittings. The texts as amended and any quorum rules applicable in April 1990 remain unverified. On 16 May the Supreme Council debate described the cabinet as formed under the previous Constitution. The transitional governance act set out an appointment procedure that took effect on 16 May. [1978 Constitution, art. 116, Rahva Hääl, 15 April 1978, p. 3](https://dea.digar.ee/?a=d&d=rahvahaal19780415.1.3) · [Council of Ministers Act, §§ 4 and 16, Rahva Hääl, 17 December 1978, p. 2](https://dea.digar.ee/?a=d&d=rahvahaal19781217.1.2) · [Supreme Council, 16 May 1990, morning sitting, items 2–3](https://stenogrammid.riigikogu.ee/et/199005161000) · [Transitional governance act, §§ 7 and 11, Rahva Hääl, 18 May 1990](https://dea.digar.ee/?a=d&d=rahvahaal19900518.2.8)

On 25 April the Supreme Council heard that the outgoing cabinet had set a deadline of 1 June inclusive for transferring powers to the new ministers. The archive files for orders 97–136, original orders 1–211 and minutes 14–15 are leads for locating the transfer decision and first sitting record. Their scans were unavailable through Saaga. The transfer decision and a collective cabinet oath remain unverified. [Supreme Council, 25 April 1990, morning sitting, item 2](https://stenogrammid.riigikogu.ee/et/199004251000) · [Orders, ERA.R-1.3.4360](https://ais.ra.ee/et/description-unit/view?id=110702429401) · [Original orders, ERA.R-1.3.4356](https://ais.ra.ee/et/description-unit/view?id=110702429396) · [Minutes, ERA.R-1.3.4377](https://ais.ra.ee/et/description-unit/view?id=110702429432)

On 23 January 1992 the outgoing government announced its resignation and the Supreme Council recorded that its powers would end when a successor was appointed. The Council appointed cabinet 35 on 30 January (RT 1992, 4/5, 63). The statistical compendium lists 29 January as cabinet 34's last day in office. The snapshot uses the handover on 30 January as `end_date`. [Supreme Council, 23 January, fourth sitting, item 2](https://stenogrammid.riigikogu.ee/et/199201231000) · [30 January, fourth sitting, item 4](https://stenogrammid.riigikogu.ee/et/199201301000) · [Supreme Council statistics, § 6.1.2, pp. 239–241](https://www.riigikogu.ee/wp-content/uploads/2015/02/Eesti_NSV_Eesti_Vabariigi_Ulemnoukogu_XII_koosseis_29.03.199029.09.19921.pdf#page=241)

The government archive records cabinet 34 on both sides of the Supreme Council's 20 August 1991 decision restoring Estonian independence. Its dates for the parallel government in exile, cabinet 33, run from 20 June 1990 to 7 October 1992. The Riigikogu heard the exile government's announcement that it was ending its activity on 7 October. Keep that event separate from the domestic handover in January. [Supreme Council, 20 August 1991, third sitting, item 3](https://stenogrammid.riigikogu.ee/et/199108201800) · [Government archive, cabinets 33–35](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused) · [VII Riigikogu, 7 October 1992, item 5](https://stenogrammid.riigikogu.ee/et/199210071000)

## Archive durations for cabinets 35 and 53

The archive prints the durations below alongside the dates used in the snapshot. Its counting method for either figure remains unverified. [Government Office archive, cabinets 35 and 53](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused)

| Cabinet | Archive dates | Printed days | Elapsed days, end excluded | Days including both dates |
| --- | --- | ---: | ---: | ---: |
| 35 | 1992-01-30 to 1992-10-22 | 668 | 266 | 267 |
| 53 | 2023-04-17 to 2024-07-23 | 454 | 463 | 464 |

Cabinet 35's appointment on **30 January 1992** is recorded in the Supreme Council proceedings and cited in its statistical compendium (RT 1992, 4/5, 63). A separate gazette copy and a collective entry oath remain unverified. The VII Riigikogu recorded the cabinet's resignation on **5 October**. Presidential Decision No. 1 appointed cabinet 36 on **21 October** (RT 1992, 51, 638), and its oath on **22 October** marks the handover. [Supreme Council, 30 January, item 4](https://stenogrammid.riigikogu.ee/et/199201301000) · [Supreme Council statistical compendium, p. 241](https://www.riigikogu.ee/wp-content/uploads/2015/02/Eesti_NSV_Eesti_Vabariigi_Ulemnoukogu_XII_koosseis_29.03.199029.09.19921.pdf#page=241) · [VII Riigikogu, 5 October, item 7](https://stenogrammid.riigikogu.ee/et/199210051100) · [Riigikogu statistical review, p. 247](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=247) · [VII Riigikogu, 22 October, item 3](https://stenogrammid.riigikogu.ee/et/199210221000)

Cabinet 53 took its oath on **17 April 2023**. The later presidential release decision (No. 448) identifies the appointment date as 17 April. A separate copy of the appointment instrument remains unverified. The prime minister submitted the resignation on **15 July 2024**, and cabinet 53 remained in office through the appointment of cabinet 54 on **22 July** by Decision No. 447. Cabinet 54's oath and the release of cabinet 53 under Decision No. 448 mark the **23 July** handover. [XV Riigikogu, 17 April, item 1](https://stenogrammid.riigikogu.ee/et/202304171500) · [ERR, 15 July](https://www.err.ee/1609397191) · [XV Riigikogu, 23 July, item 2](https://stenogrammid.riigikogu.ee/et/202407231000)

## Coalition changes

Use the effective change in governing partners, not the date of negotiations, a press announcement or a new agreement between unchanged parties. The first period starts with the cabinet. For a party exit, check when its representatives actually left government. Never infer a partner from election results, external parliamentary support or an individual minister's affiliation. Cite each period's evidence in `coalitions[].sources` and the snapshot's `sources`. For a disputed boundary, flag `coalitions` on the cabinet and identify the period and reason in the comment.

Preserve period labels. Link only verified legal entities, including deregistered parties, via the [party directory](https://ariregister.rik.ee/est/political_party). Do not assign an alliance the registration ID of a constituent party. A rename alone does not change coalition membership. Check the registry entry date and earlier names before linking:

- [Mõõdukad and Sotsiaaldemokraatlik Erakond](https://ariregister.rik.ee/est/company/80052459) and [Eestimaa Rahvaliit and EKRE](https://ariregister.rik.ee/est/company/80040344) each share a registration code within their own pair.
- [Isamaaliit](https://ariregister.rik.ee/est/company/80039766) and [Res Publica](https://ariregister.rik.ee/est/company/80131035) are distinct from [Isamaa ja Res Publica Liit, later Isamaa](https://ariregister.rik.ee/est/company/80243584), registered in 2006. Do not backfill the latter ID.

## Estonian evidence and conventions

For cabinets 35–53 start with *Valitsuskoalitsiooni moodustasid* in the [archive](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused). Cabinet 54 began under the [2024 agreement](https://valitsus.ee/en/coalition-agreement-2024-2027). For cabinets 35–40 retain historical labels without inferring registration codes. In 38–40 group the factions from the Koonderakond ja Maarahva Ühendus list as one bloc (KMÜ), not one legal party. For cabinet 41 the [parliamentary debate](https://stenogrammid.riigikogu.ee/et/199903221500) clarifies the archive's shorthand *Isamaa* as *Isamaaliit*.

| Cabinet | Effective changes within the cabinet |
| --- | --- |
| 39 | See [Cabinet 39 and Arengupartei](#cabinet-39-and-arengupartei) for the December boundaries and the evidence on faction participation. |
| 45 | The archive dates SDE's exit to 2009-05-21; the [XI Riigikogu overview](https://www.riigikogu.ee/tutvustus-ja-ajalugu/riigikogu-ajalugu/xi-riigikogu-koosseis/ulevaade/) confirms the two continuing partners. |
| 51 | [Dismissal on 2022-06-03](https://president.ee/uudised/vabariigi-president-vabastas-peaministri-ettepanekul-ametist-keskerakonna-ministrid) left [Reformierakond governing alone](https://valitsus.ee/en/news/reform-party-government-resigns) until cabinet 52 took office. |
| 54 | [Dismissal on 2025-03-11](https://president.ee/uudised/president-alar-karis-vabastas-ametist-neli-ministrit) ended SDE representation. The [later ministerial oath](https://valitsus.ee/uudised/uued-ministrid-astusid-ametisse) confirms the two governing parties and the unchanged cabinet number. |

### Cabinet 37 and the ELDP–Reformierakond merger

The VII Riigikogu authorized government formation on **27 October 1994** by 63 votes to 1, with 15 abstentions. Presidential Decision No. 416 appointed the cabinet on **4 November**, and the Riigikogu recorded the oath on **8 November**. The snapshot uses the Government Office archive's term of 8 November 1994 to 17 April 1995. [VII Riigikogu, 27 October, item 2](https://stenogrammid.riigikogu.ee/et/199410271000) · [VII Riigikogu, 8 November, item 2](https://stenogrammid.riigikogu.ee/et/199411081000) · [Riigikogu statistical review, p. 248](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=248) · [Government Office archive, cabinet 37](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused)

The archive lists **Mõõdukad, Isamaa, ERSP, VKRE and ELDP**. The Riigikogu statistical review records ELDP ministerial affiliation and Liberal faction representation and disputes the classification of cabinet 37 as a coalition government. The snapshot retains the archive's five labels and flags that difference. [Government Office archive, cabinet 37](https://valitsus.ee/peaminister-ministrid/varasemad-valitsused) · [Riigikogu statistical review, p. 249](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=249)

Reformierakond was founded on **13 November 1994**. The 19 November issue of *Eesti Sõnumid* reports that the parties signed a merger decision on **18 November**. The Riigikogu's faction history dates Reformierakond's parliamentary representation from the March 1995 election. Any transfer of ELDP's governing role to Reformierakond during cabinet 37 remains unverified. [Eesti Sõnumid, 14 November, p. 1](https://dea.digar.ee/?a=d&d=eestisonumid19941114.2.5) · [19 November, p. 1](https://dea.digar.ee/?a=d&d=eestisonumid19941119.2.4) · [Riigikogu faction history](https://www.riigikogu.ee/riigikogu/fraktsioonid/eesti-reformierakonna-fraktsioon/tutvustus/)

### Cabinet 39 and Arengupartei

The Riigikogu statistical review dates the end of Reformierakond's coalition participation to **1 December 1996**. By 28 November, *Sõnumileht* reported that Koonderakond had opted for a KMÜ minority government. Koonderakond and Arengupartei already had a bilateral cooperation agreement covering parliamentary activity. [Riigikogu statistical review, pp. 250–251](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=250) · [Sõnumileht, 28 November, p. 1](https://dea.digar.ee/?a=d&d=sonumilehtsl19961128.2.2) · [Eesti Päevaleht, 20 November, p. 3](https://dea.digar.ee/?a=d&d=eestipaevaleht19961120.2.8.4)

The review records **4 December** as the appointment date and **9 December** as the oath date for the Arengupartei-affiliated minister. It describes involvement by the Arengupartei faction. *Sõnumileht* describes the appointment as being in a personal capacity and still treats Arengupartei as a cooperation partner in its 9 December coverage. The snapshot retains the faction label from the review and uses the oath date as its boundary. Whether the faction formally joined the coalition, and when any decision took effect, remain unverified. [Riigikogu statistical review, p. 251](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=251) · [VIII Riigikogu, 9 December, item 2](https://stenogrammid.riigikogu.ee/et/199612091500) · [Sõnumileht, 3 December, p. 1](https://dea.digar.ee/?a=d&d=sonumilehtsl19961203.2.2) · [9 December, pp. 1–2](https://dea.digar.ee/?a=d&d=sonumilehtsl19961209.2.2)

Cabinet 40 was appointed on 15 March 1997 and took the oath on 17 March. The review identifies the KMÜ factions as its coalition partners and separately records the continued presence of an Arengupartei-affiliated minister. [Riigikogu statistical review, pp. 251–252](https://www.riigikogu.ee/wp-content/uploads/2014/11/VII_VIII_IXstatistikakogumik.pdf#page=251) · [VIII Riigikogu, 17 March, item 1](https://stenogrammid.riigikogu.ee/et/199703171500)

## Submitting a fix

Open an issue with the ID and evidence, or commit a correction on a branch and open a pull request. Cite the source and check date. Check both records if a handover changes. Remove only resolved flags, omitting `flags` when empty. A note alone does not change `retrieved_on`.

## Licensing

By contributing, you agree to license your original work under [MITNC-1.0](../LICENSE). For third-party material, verify redistribution rights, cite the source and preserve its license and required notices.
