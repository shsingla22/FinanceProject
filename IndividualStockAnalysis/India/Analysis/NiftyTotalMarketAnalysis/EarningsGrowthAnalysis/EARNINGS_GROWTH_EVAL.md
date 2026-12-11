# Earnings growth — evaluation (2026-12-11)

Checks of the financials the skill reads, and of the scan's qualifiers, made apart from the rules themselves. A hard check fails the run (exit code 1) unless a person has read the exception and recorded why it is right (`evals/reviewed_exceptions.csv`).

| Check | What | Result |
|---|---|---|
| E1 coverage | tables on file for each of the 1,254 companies | ✅ pass — missing: quarters 0, annual 0, balance sheet 0 |
| E2 freshness | latest quarter within 200 days | 1,254 fresh, 0 not (the rules mark these, info) |
| E3 margins | OPM % = Operating Profit ÷ Sales (±1.5 pt) | ✅ pass — 0 open, 0 reviewed |
| E4 periods | YoY profit growth here = the source's own line (±2 pt) | ✅ pass — 8,794 quarters checked; 0 open, 0 reviewed |
| E5 four quarters | the quarters add to the year (±5%) | 139 companies differ (info) |
| E6 share count | no jump in profit ÷ EPS across a split, bonus or listing left unrestated | ✅ pass — 0 open, 0 reviewed; 22 companies issued shares (info) |
| E7 restatements | EPS restated for a split/bonus | 27 restatements (info) |
| E9 qualifiers | the scan's qualifiers re-worked from the raw files | ✅ pass — 27 checked, 0 disagree |
| E10 P/E and kind | each P/E re-worked from the price file and the quarters (±0.5%); cyclicals against the source's industries | ✅ pass — 1,127 P/Es and 1,254 kinds checked, 0 disagree |

## E1 — tables the source does not have

New listings whose page has no such table yet (not a gap):

- annual: KWIL

## E2 — no results for over 200 days

The rules judge these on old figures only after saying so (the *latest results* rule fails them).

- none

## E3 — margins that do not agree

The source's OPM % against Operating Profit ÷ Sales.

- none open

## E4 — growth that does not agree with the source's

A difference here would mean a figure sits under the wrong quarter.

- none open

## E6 — jumps in the share count not restated

Profit ÷ EPS jumping across a split, a bonus or the listing date that the skill did not restate for.

- none open

## E6 — shares issued (information)

Jumps in profit ÷ EPS after listing with no split or bonus on the exchange: shares issued in a merger, a preferential or rights issue, a conversion of debt, or an IPO's fresh issue. The EPS is per share as reported, which is what the document asks for; the dilution rule reads these.

- **ANTELOPUS** — Sep 2024 → Dec 2025: implied shares 1.51 → 3.45 crore (2.29x)
- **ASIANHOTNR** — Dec 2025 → Mar 2026: implied shares 1.93 → 4.27 crore (2.21x)
- **ASTERDM** — Mar 2026 → Sep 2026: implied shares 51.66 → 87.04 crore (1.68x)
- **AURUM** — Sep 2023 → Jun 2026: implied shares 3.91 → 7.27 crore (1.86x)
- **BAJAJHIND** — Sep 2025 → Mar 2026: implied shares 128.05 → 236.97 crore (1.85x)
- **COHANCE** — Mar 2025 → Jun 2025: implied shares 25.37 → 38.28 crore (1.51x)
- **EMBDL** — Sep 2024 → Mar 2025: implied shares 62.96 → 122.64 crore (1.95x)
- **FUSION** — Sep 2025 → Mar 2026: implied shares 10.38 → 16.10 crore (1.55x)
- **HEGAM** — Jun 2026 → Sep 2026: implied shares 19.32 → 33.01 crore (1.71x)
- **HUBTOWN** — Mar 2024 → Dec 2024: implied shares 8.00 → 12.98 crore (1.62x)
- **IBULLSLTD** — Mar 2025 → Mar 2026: implied shares 10.02 → 233.33 crore (23.28x)
- **IDEA** — Mar 2025 → Jun 2025: implied shares 7,167.00 → 10,832.79 crore (1.51x)
- **INDSWFTLAB** — Mar 2025 → Jun 2026: implied shares 6.05 → 8.80 crore (1.45x)
- **KISSHT** — Mar 2026 → Jun 2026: implied shares 11.85 → 16.84 crore (1.42x)
- **NETWORK18** — Sep 2024 → Dec 2024: implied shares 104.35 → 154.14 crore (1.48x)
- **NITCO** — Dec 2024 → Jun 2025: implied shares 7.18 → 23.08 crore (3.21x)
- **PFOCUS** — Jun 2025 → Dec 2025: implied shares 31.00 → 78.02 crore (2.52x)
- **PNGSREVA** — Dec 2025 → Mar 2026: implied shares 2.18 → 3.11 crore (1.43x)
- **RBLBANK** — Mar 2026 → Jun 2026: implied shares 61.77 → 154.97 crore (2.51x)
- **SIGMAADV** — Jun 2025 → Mar 2026: implied shares 7.36 → 17.56 crore (2.39x)
- **TIL** — Dec 2023 → Mar 2024: implied shares 3.70 → 6.80 crore (1.84x)
- **VIYASH** — Sep 2025 → Dec 2025: implied shares 25.23 → 43.18 crore (1.71x)

## E5 — four quarters against the year

Years checked: Mar 2026 (1188), Dec 2025 (15), Sep 2026 (1), Dec 2024 (1), Mar 2020 (1), Sep 2025 (1), Mar 2025 (1), Mar 2023 (1). A difference usually means the company restated earlier quarters (a merger, a new subsidiary) or the year is on a different basis; the quarterly rules compare like with like within the quarterly table.

- **AARTIPHARM** — Mar 2026: net profit: quarters add to 187, the year 175; EPS: quarters add to ₹20.57, the year ₹19.27
- **ABB** — Dec 2025: sales: quarters add to 12503, the year 13203
- **ABSLAMC** — Mar 2026: sales: quarters add to 1844, the year 2056
- **ACC** — Mar 2026: sales: quarters add to 25721, the year 21762; net profit: quarters add to 2136, the year 2402; EPS: quarters add to ₹113.79, the year ₹127.92
- **ADANIENT** — Mar 2026: EPS: quarters add to ₹81.65, the year ₹72.31
- **ADANIGREEN** — Mar 2026: sales: quarters add to 12928, the year 11212; EPS: quarters add to ₹10.09, the year ₹9.12
- **AEROPLANE** — Mar 2026: EPS: quarters add to ₹11.99, the year ₹9.98
- **ALOKINDS** — Mar 2026: net profit: quarters add to -745, the year -816
- **AMBUJACEM** — Mar 2026: sales: quarters add to 40657, the year 35336; net profit: quarters add to 5637, the year 5294; EPS: quarters add to ₹19.08, the year ₹17.47
- **ANANDRATHI** — Mar 2026: sales: quarters add to 1149, the year 1253
- **ANTELOPUS** — Mar 2026: EPS: quarters add to ₹29.68, the year ₹25.48
- **ARTEMISMED** — Mar 2026: EPS: quarters add to ₹7.00, the year ₹6.55
- **ARVINDFASN** — Mar 2026: sales: quarters add to 5267, the year 4620; net profit: quarters add to 183, the year 33; EPS: quarters add to ₹9.17, the year ₹-2.67
- **ASIANHOTNR** — Mar 2026: EPS: quarters add to ₹-61.16, the year ₹-23.99
- **AURUM** — Mar 2026: EPS: quarters add to ₹0.23, the year ₹-1.45
- **AUTOAXLES** — Mar 2026: EPS: quarters add to ₹108.77, the year ₹102.92
- **AXISCADES** — Mar 2026: sales: quarters add to 696, the year 1159
- **AYE** — Mar 2026: EPS: quarters add to ₹9.10, the year ₹7.85
- **BANDHANBNK** — Mar 2026: net profit: quarters add to 1224, the year 2745; EPS: quarters add to ₹7.60, the year ₹17.04
- **BATAINDIA** — Mar 2026: net profit: quarters add to 134, the year 331; EPS: quarters add to ₹10.44, the year ₹25.73
- **BFUTILITIE** — Mar 2026: sales: quarters add to 18.87, the year 837; net profit: quarters add to 2.24, the year 338; EPS: quarters add to ₹0.58, the year ₹38.86
- **BIOCON** — Mar 2026: EPS: quarters add to ₹2.72, the year ₹2.38
- **BLUESTONE** — Mar 2026: net profit: quarters add to 13.18, the year 26; EPS: quarters add to ₹0.70, the year ₹1.71
- **BLUSPRING** — Mar 2026: sales: quarters add to 2311.76, the year 2682; net profit: quarters add to 16.81, the year -156
- **BOSCHLTD** — Mar 2026: sales: quarters add to 21210, the year 18087; net profit: quarters add to 2927, the year 2015; EPS: quarters add to ₹992.45, the year ₹683.27
- **BSE** — Mar 2026: sales: quarters add to 4834, the year 5124
- **CANBK** — Mar 2026: net profit: quarters add to 17878, the year 19712
- **CAPLIPOINT** — Mar 2026: sales: quarters add to 2187, the year 1937; net profit: quarters add to 650, the year 541; EPS: quarters add to ₹84.36, the year ₹70.56
- **CCAVENUE** — Mar 2026: EPS: quarters add to ₹8.69, the year ₹8
- **CELLO** — Mar 2026: EPS: quarters add to ₹14.15, the year ₹15.01
- … and 109 more (in `_eval.json`)

## E7 — EPS restated by the skill

- **ELLEN** — annual EPS before the listing on 2025-07-01 put on the listed share count (14.07 crore, the first two listed quarters): the source's Mar 2015–Mar 2024 EPS is on 0.62, 0.64, 0.65, 0.68 crore shares
- **HEXT** — quarterly EPS before the listing on 2025-02-19 put on the listed share count (60.78 crore, the first two listed quarters): the source's Sep 2020–Mar 2024 EPS is on 30.06, 30.07, 30.08 crore shares
- **HEXT** — annual EPS before the listing on 2025-02-19 put on the listed share count (60.78 crore, the first two listed quarters): the source's Dec 2014–Dec 2023 EPS is on 29.71, 29.83, 30.03, 30.04, 30.06, 30.08, 30.14, 30.19 crore shares
- **ICICIAMC** — quarterly EPS before the listing on 2025-12-19 put on the listed share count (49.43 crore, the first two listed quarters): the source's Dec 2024–Sep 2025 EPS is on 17.65, 17.66 crore shares
- **ICICIAMC** — annual EPS before the listing on 2025-12-19 put on the listed share count (49.43 crore, the first two listed quarters): the source's Mar 2021–Mar 2025 EPS is on 17.65 crore shares
- **PIRAMALFIN** — quarterly EPS before the listing on 2025-11-07 put on the listed share count (22.67 crore, the first two listed quarters): the source's Dec 2022–Jun 2025 EPS is on 1,950.00, 2,136.67, 2,138.57, 2,139.39, 2,328.57, 2,350.00, 2,509.09, 2,550.00 crore shares
- **PIRAMALFIN** — annual EPS before the listing on 2025-11-07 put on the listed share count (22.67 crore, the first two listed quarters): the source's Mar 2022–Mar 2025 EPS is on 2,139.02, 2,160.00, 2,323.53, 2,552.63 crore shares
- **PWL** — annual EPS before the listing on 2025-11-18 put on the listed share count (288.57 crore, the first two listed quarters): the source's Mar 2022–Mar 2025 EPS is on 3,253.12, 3,266.67, 53.47 crore shares
- **SKFINDUS** — quarterly EPS before the listing on 2025-12-05 put on the listed share count (4.94 crore, the first two listed quarters): the source's Mar 2025–Sep 2025 EPS is on 0.0010 crore shares
- **SKFINDUS** — annual EPS before the listing on 2025-12-05 put on the listed share count (4.94 crore, the first two listed quarters): the source's Mar 2025 EPS is on 0.0010 crore shares
- **APOLLOPIPE** — quarterly EPS before the listing on 2019-11-11 put on the listed share count (3.93 crore, the first two listed quarters): the source's Mar 2017–Jun 2017 EPS is on 1.50 crore shares
- **APOLLOPIPE** — annual EPS before the listing on 2019-11-11 put on the listed share count (3.93 crore, the first two listed quarters): the source's Mar 2015–Mar 2017 EPS is on 1.50, 1.52, 1.55 crore shares
- **BUILDPRO** — quarterly EPS before the listing on 2026-01-09 put on the listed share count (12.02 crore, the first two listed quarters): the source's Sep 2024–Jun 2025 EPS is on 0.0098, 0.0099, 0.0100 crore shares
- **BUILDPRO** — annual EPS before the listing on 2026-01-09 put on the listed share count (12.02 crore, the first two listed quarters): the source's Mar 2024–Mar 2025 EPS is on 0.0100 crore shares
- **JAYKAY** — annual EPS before the listing on 2025-12-03 put on the listed share count (13.96 crore, the first two listed quarters): the source's Mar 2016–Mar 2018 EPS is on 6.73 crore shares
- **KWIL** — quarterly EPS before the listing on 2026-02-16 put on the listed share count (232.61 crore, the first two listed quarters): the source's Jun 2025–Sep 2025 EPS is on 4.99, 5.05 crore shares
- **MARSONS** — annual EPS before the listing on 2026-03-13 put on the listed share count (17.27 crore, the first two listed quarters): the source's Mar 2011–Mar 2025 EPS is on 2.42, 5.53 crore shares
- **MOSCHIP** — annual EPS before the listing on 2025-02-05 put on the listed share count (19.57 crore, the first two listed quarters): the source's Mar 2015–Mar 2017 EPS is on 4.61 crore shares
- **ROSSTECH** — quarterly EPS before the listing on 2024-12-09 put on the listed share count (3.62 crore, the first two listed quarters): the source's Sep 2023–Sep 2024 EPS is on 0.0049 crore shares
- **SGMART** — annual EPS before the listing on 2025-09-12 put on the listed share count (12.80 crore, the first two listed quarters): the source's Mar 2016–Mar 2018 EPS is on 1.95 crore shares
- **STLNETWORK** — quarterly EPS before the listing on 2025-09-04 put on the listed share count (48.22 crore, the first two listed quarters): the source's Jun 2024–Dec 2024 EPS is on 0.0300 crore shares
- **STLNETWORK** — annual EPS before the listing on 2025-09-04 put on the listed share count (48.22 crore, the first two listed quarters): the source's Mar 2024 EPS is on 0.0289 crore shares
- **SWANDEF** — quarterly EPS before the listing on 2025-01-20 put on the listed share count (5.30 crore, the first two listed quarters): the source's Jun 2020 EPS is on 73.80 crore shares
- **SWANDEF** — annual EPS before the listing on 2025-01-20 put on the listed share count (5.30 crore, the first two listed quarters): the source's Mar 2015–Mar 2023 EPS is on 73.54, 73.60, 73.76, 73.77 crore shares
- **VAML** — quarterly EPS before the listing on 2026-06-15 put on the listed share count (391.17 crore, the first two listed quarters): the source's Jun 2025–Mar 2026 EPS is on 0.0100 crore shares
- **VISL** — quarterly EPS before the listing on 2026-06-15 put on the listed share count (393.55 crore, the first two listed quarters): the source's Jun 2025–Mar 2026 EPS is on 0.0100 crore shares
- **VOGL** — quarterly EPS before the listing on 2026-06-15 put on the listed share count (390.50 crore, the first two listed quarters): the source's Jun 2025–Mar 2026 EPS is on 4.67 crore shares

## E8 — basis of the quarterly table

consolidated: 1,053, standalone: 201.

| Why | Companies |
|---|---:|
| 13:Sep 2023..Sep 2026 | 1,070 |
| 5:Jun 2025..Sep 2026 | 40 |
| 10:Jun 2024..Sep 2026 | 34 |
| 9:Sep 2024..Sep 2026 | 25 |
| 8:Dec 2024..Sep 2026 | 20 |
| 12:Dec 2023..Sep 2026 | 16 |
| 11:Mar 2024..Sep 2026 | 6 |
| 7:Mar 2025..Sep 2026 | 6 |
| 13:Jun 2023..Jun 2026 | 4 |
| 4:Jun 2025..Sep 2026 | 3 |
| 10:Mar 2024..Sep 2026 | 2 |
| 13:Mar 2019..Sep 2026 | 2 |
| 13:Dec 2022..Sep 2026 | 2 |
| 12:Sep 2023..Sep 2026 | 2 |
| 13:Sep 2021..Sep 2026 | 2 |
| 13:Dec 2020..Sep 2026 | 2 |
| 6:Jun 2025..Sep 2026 | 2 |
| 13:Jun 2023..Sep 2026 | 2 |
| 13:Mar 2021..Mar 2024 | 1 |
| 13:Jun 2019..Sep 2026 | 1 |
| 13:Mar 2023..Sep 2026 | 1 |
| 13:Dec 2021..Sep 2026 | 1 |
| 13:Jun 2016..Sep 2026 | 1 |
| 13:Sep 2020..Sep 2026 | 1 |
| 13:Dec 2014..Sep 2026 | 1 |
| 13:Sep 2018..Sep 2026 | 1 |
| 11:Jun 2023..Sep 2026 | 1 |
| 13:Mar 2017..Sep 2026 | 1 |
| 13:Sep 2022..Sep 2026 | 1 |
| 13:Jun 2020..Sep 2026 | 1 |
| 13:Mar 2022..Sep 2026 | 1 |
| 6:Jun 2024..Sep 2026 | 1 |

## E9 — the qualifiers, re-worked

Scan of 2026-12-11: APOLLOHOSP, BSE, EMMVEE, GVT&D, HEROMOTOCO, HUDCO, KALYANKJIL, LLOYDSME, LUMAXTECH, NETWEB, PNGJL, QPOWER, RRKABEL, RUBICON, SIGNATURE, SKYGOLD, SOLARINDS, TDPOWERSYS, TVSMOTOR, VIJAYA, ADVAIT, EBGNG, MACPOWER, SHRINGARMS, SPECTRUM, SSRETAIL, TVSHLTD.

- every qualifier re-works to a pass

## E10 — the P/E and the kind, re-worked

Kinds in the scan: other 583, growth 271, cyclical 255, turnaround 145.

- every P/E re-works to the scan's, and every cyclical is in a listed industry

## Reviewed exceptions

- **E6 ASTERDM** — Read 2026-12-09: the merger of Quality Care India took effect on 1 July 2026; 35.36 crore new shares were allotted to QCIL's holders on 13 July 2026 (977 for 1,000), taking the count from about 51.8 to 87.2 crore — the 1.68x jump in profit ÷ EPS between Mar and Sep 2026. Shares issued, not a split: EPS per share is right as given, and the dilution is real (the no-dilution rule should and does see it).
- **E6 COHANCE** — Read 2026-12-09: Suven Pharmaceuticals merged with Cohance Lifesciences from 1 May 2025 (record date 8 May 2025, 11 Suven shares for 295 Cohance) and took its name; the issue to Cohance's holders is the 1.51x jump between Mar and Jun 2025. Shares issued, not a split: EPS per share is right as given.
