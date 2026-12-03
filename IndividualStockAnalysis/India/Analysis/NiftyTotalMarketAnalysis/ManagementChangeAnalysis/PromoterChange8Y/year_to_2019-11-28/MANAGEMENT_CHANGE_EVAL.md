# Management change — evaluation

*Run 2019-11-28 · window 2018-11-28 → 2019-11-28.* Each check compares the skill's list with something its own detector did not decide. An exception a person has read and explained (`evals/reviewed_exceptions.csv`) is shown with the note.

| Check | Result |
|---|---|
| E1 Coverage — management / takeover filings read | 1,774 of 1,783 (99.5%) |
| E2 Ownership vs NSE shareholding register | 1 major promoter moves; 1 carry a verdict; 0 read as no change (0 not yet reviewed) |
| E3 Open-offer filings | 11 companies; 9 read as a change in the promoters (or the same owner changing vehicle); 2 others not yet reviewed |
| E4 Call rosters | 0 seats whose listed holder changed; 0 reported; 0 not (0 not yet reviewed) |
| E5 Headlines naming a CEO / MD / CFO | 1 company-seats; 0 reported; 1 not (1 not yet reviewed) |
| E6 Management filings whose PDF gave no text | 9 at 6 companies; 0 name a seat in the headline (covered by E5) |
| E7 Hand-labelled filings (48) | mechanical flag: recall 0.0%, precision None% (tp 0, fp 0, fn 11, tn 37); final list: 0 of 4 labelled changes found |
| E8 Names and quotes found in the documents | 0 of 0 MD / CEO changes, 24 of 26 ownership changes (92.3%); 8 incoming owners profiled, 8 with the quote matched; 0 judge failures |
| E9 Ownership timelines vs NSE's register | 26 of 26 read step by step; 15 with three or more dated steps; the last promoter holding the documents state agrees with the register (within two points) at 1, differs at 0 |
| E10 Listed and trading | 26 of 26 reported companies traded on NSE in the 5 sessions to 2026-12-01; 0 left out of the report as not listed; 2 companies with an ownership change have a filing that speaks of delisting (0 not yet reviewed) |
| E11 Final holdings and the route of acquisition | 15 of 26 ownership changes state the final holding of every side; 26 state the route; the new promoter group agrees with NSE's register (within two points) at 0, differs at 0; a route of 'open offer' and an open-offer filing disagree at 0; 11 companies not yet reviewed |
| E12 Share prices beside the timelines | 229 of 256 dated steps carry a price (0 are dates after the last price file, 27 others have none); no second source to compare with; 10 of 10 splits and bonuses borne out by the price on the ex-date; 25 of 26 changes have the announcement and present price (0 companies not yet reviewed) |

**Hard failures:** none.

## E1 — coverage by category

| Category | Read | No text | Failed | Skipped (size) | Other |
|---|---:|---:|---:|---:|---:|
| Acquisition | 27 | 0 | 0 | 0 | 0 |
| Amalgamation/Merger | 70 | 0 | 0 | 0 | 0 |
| Analysts/Institutional Investor Meet/Con. Call Updates | 1 | 0 | 0 | 0 | 0 |
| Appointment | 1 | 0 | 0 | 0 | 0 |
| Bonus | 1 | 0 | 0 | 0 | 0 |
| Buyback | 10 | 0 | 0 | 0 | 0 |
| Change in Director(s) | 1 | 0 | 0 | 0 | 0 |
| Changes in Shareholding | 1 | 0 | 0 | 0 | 0 |
| Clarification | 44 | 0 | 0 | 0 | 0 |
| Committee Meeting Updates | 1 | 0 | 0 | 0 | 0 |
| Conversion | 2 | 0 | 0 | 0 | 0 |
| Corporate Insolvency Resolution Process | 3 | 0 | 0 | 0 | 0 |
| Credit Rating | 3 | 0 | 0 | 0 | 0 |
| Delisting | 1 | 0 | 0 | 0 | 0 |
| Disc. under Reg.30 of SEBI (SAST) Reg.2011 | 755 | 0 | 0 | 0 | 0 |
| Disclosure under SEBI Takeover Regulations | 308 | 0 | 0 | 0 | 0 |
| Diversification/Disinvestment | 2 | 0 | 0 | 0 | 0 |
| GDRs/GDS | 1 | 0 | 0 | 0 | 0 |
| Investor Presentation | 1 | 0 | 0 | 0 | 0 |
| Issue of Securities | 1 | 0 | 0 | 0 | 0 |
| News Clarification | 5 | 0 | 0 | 0 | 0 |
| Offer For Sale-Stock Exchange Mechanism | 4 | 0 | 0 | 0 | 0 |
| Offer for sale | 8 | 0 | 0 | 0 | 0 |
| Open Offer | 69 | 8 | 1 | 0 | 0 |
| Outcome of Board Meeting | 10 | 0 | 0 | 0 | 0 |
| Post Offer Public Announcement | 6 | 0 | 0 | 0 | 0 |
| Preferential issue | 1 | 0 | 0 | 0 | 0 |
| Press Release | 20 | 0 | 0 | 0 | 0 |
| Public Announcement - Delisting | 1 | 0 | 0 | 0 | 0 |
| Public Announcement-Open Offer | 11 | 0 | 0 | 0 | 0 |
| Purchase of Shares | 1 | 0 | 0 | 0 | 0 |
| Raising of Funds | 2 | 0 | 0 | 0 | 0 |
| Reply to Clarification Sought | 38 | 0 | 0 | 0 | 0 |
| Scheme of Arrangement | 88 | 0 | 0 | 0 | 0 |
| Shareholders meeting | 1 | 0 | 0 | 0 | 0 |
| Trading Window | 6 | 0 | 0 | 0 | 0 |
| Updates | 266 | 0 | 0 | 0 | 0 |
| Voluntary Delisting | 3 | 0 | 0 | 0 | 0 |

## E2 — every major move in the promoter holding

| Company | Promoter holding | Change | Crossed | Verdict | What the skill read | Reviewed |
|---|---|---:|---|---|---|---|
| **GODREJPROP** | 70.83% (2019-03-31) → 64.45% (2019-09-30) | -6.38 | — | dilution_only | The promoter-and-group holding fell from 70.83% at 31 March 2019 to 64.45% at 29 June 2019 and stayed there through September 2019. No filing explains the fall. Nothing… | — |

## E3 — open-offer filings not read as a change of control

| Company | Verdict | What the skill read | Reviewed |
|---|---|---|---|
| **LINDEINDIA** | stake_change_no_control_change | Linde AG merged with Praxair under a new holding company, Linde plc, on 31 October 2018, triggering a mandatory open offer. The promoter's delisting attempt failed in January 2019. The open offer clo… | — |
| **SBILIFE** | stake_change_no_control_change | State Bank of India, one of the promoters of SBI Life, informed the exchange of an offer for sale of SBI Life equity shares through the stock exchange mechanism. The size of the sale is not stated. S… | — |

## E4 — a seat whose holder differs between the calls, not reported

None.

## E5 — a headline names a seat, no change reported

| Company | Seat | Date | Headline | The skill | Reviewed |
|---|---|---|---|---|---|
| **CANFINHOME** | CEO/MD | 2019-02-04 | [Can Fin Homes Limited has informed the Exchange regarding Change in Director(s) of the company. This is to inform you t…]() | not a candidate | — |

## E8 — reported changes whose name or quote was not matched

| Company | Seat | Names in documents | Quote in documents | Quote |
|---|---|---|---|---|
| **AUBANK** | ownership | False | True | AU Small Finance Bank Limited has informed the Exchange regarding 'Intimation for approval of reclassification of promoter group by BSE Ltd… |
| **SUDARSCHEM** | ownership | False | True | Sudarshan Chemical Industries Limited has informed the Exchange regarding Outcome of Board Meeting held on February 08, 2019., regarding re… |

## E9 — the ownership timelines

The reading is shown the register's quarter-end figures, so agreement here confirms that each timeline arrives at the exchange's end point; it is not an independent proof of every step. The steps themselves carry their source filing.

| Company | Legs | Dated steps read | Shown in the report | Exchange rows | Last promoter holding in the documents | NSE register (latest) | Gap | Reviewed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **AIIL** | 2 | 17 | 6 | 0 | — | — | — | — |
| **ASTRAMICRO** | 1 | 4 | 4 | 0 | — | — | — | — |
| **ATGL** | 3 | 16 | 6 | 0 | — | — | — | — |
| **AUBANK** | 1 | 1 | 1 | 0 | — | — | — | — |
| **COFORGE** | 6 | 46 | 33 | 0 | 70.05% | — | — | — |
| **EPL** | 3 | 17 | 7 | 0 | — | — | — | — |
| **FORTIS** | 3 | 23 | 12 | 0 | 31.1% | — | — | — |
| **GABRIEL** | 1 | 3 | 1 | 0 | — | — | — | — |
| **GESHIP** | 1 | 4 | 3 | 1 | 30.07% | 30.07% | 0.0 | — |
| **GOKEX** | 1 | 1 | 1 | 0 | — | — | — | — |
| **IDBI** | 5 | 34 | 6 | 0 | 79.5% | — | — | — |
| **KARURVYSYA** | 1 | 1 | 1 | 0 | — | — | — | — |
| **KPITTECH** | 4 | 22 | 9 | 0 | — | — | — | — |
| **MRF** | 1 | 1 | 1 | 0 | — | — | — | — |
| **NAM-INDIA** | 5 | 19 | 11 | 0 | — | — | — | — |
| **NAVINFLUOR** | 1 | 1 | 1 | 0 | — | — | — | — |
| **OLECTRA** | 5 | 23 | 9 | 0 | 26.04% | — | — | — |
| **RECLTD** | 2 | 2 | 1 | 1 | — | 60.64% | — | — |
| **REDINGTON** | 1 | 2 | 1 | 0 | — | — | — | — |
| **REFEX** | 1 | 2 | 2 | 0 | — | — | — | — |
| **RENUKA** | 2 | 4 | 3 | 0 | — | — | — | — |
| **SARDAEN** | 1 | 2 | 2 | 0 | — | — | — | — |
| **SONATSOFTW** | 1 | 1 | 1 | 0 | — | — | — | — |
| **SUDARSCHEM** | 1 | 3 | 3 | 0 | — | — | — | — |
| **WELCORP** | 1 | 3 | 3 | 0 | — | — | — | — |
| **WELENT** | 1 | 2 | 2 | 0 | — | — | — | — |

## E10 — listed and trading

The report lists only companies still listed and trading. The test is the exchange's own daily price files — a share with no trade in the last sessions (under its own symbol or the one its ISIN carries now) is left out — and the ownership documents, when the change itself takes the company off the exchange. Below, independently of that reading, every company with an ownership change whose filings speak of delisting: the passage is very often about ANOTHER company (a parent in insolvency, a subsidiary), which is why each is read.

**Left out of the report:** none.

| Company | Filings | Read as | In the report | Latest passage | Reviewed |
|---|---:|---|---|---|---|
| **COFORGE** | 2 | stays listed | yes | inesses of the Target Company through arrangement / reconstruction, restructuring, buybacks, merger, demerger/delisting of the Equity Shares of the Target Company from the Stock Exchanges and/or sale of assets or undertakings, at a later date. The board of directors of | — |
| **EPL** | 1 | stays listed | yes | inesses of the Target Company through arrangement/ reconstruction, restructuring, buybacks, merger, demerger/ delisting of the Equity Shares of the Target Company from the Stock Exchanges and/ or sale of assets or undertakings, at a later date. The Acquirer and/or PACs | — |

## E11 — final holdings and the route of acquisition

Each ownership change states what the outgoing and the new promoter hold at the end and how the stake was acquired. Checked here against two things the reading did not decide: NSE's shareholding register (the arriving and staying promoters together should come to the promoter-and-group figure of the latest quarter, once the change is completed) and the exchange's filing categories (a route of 'open offer' should have an open-offer filing, and the reverse). A gap is expected where the latest quarter on file ends before completion.

| Company | Status | Outgoing — final | New promoter — final | Staying — final | New promoter group | NSE register (quarter) | Gap | Figure in the record | Route | Open-offer filing | Reviewed |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| **AIIL** | completed | — | 74.74% | — | 74.74% | — | — | yes | Block / bulk deal + Open offer | yes | — |
| **ASTRAMICRO** | completed | 2.93% | — | — | — | — | — | yes | Reclassification | no | — |
| **ATGL** | in progress | — | 37.4% | 37.4% | 74.8% | — | — | yes | Open offer + Share purchase (buyout) | yes | — |
| **AUBANK** | completed | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **COFORGE** | completed | 0% | 70.05% | — | 70.05% | — | — | yes | Share purchase (buyout) + Block / bulk deal + Open offer | yes | — |
| **EPL** | completed | 5.61% | 51% | — | 51% | — | — | yes | Share purchase (buyout) + Open offer | yes | — |
| **FORTIS** | completed | not stated | 31.1% | — | 31.1% | — | — | yes | Preferential issue + Reclassification + Open offer | yes | — |
| **GABRIEL** | completed | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **GESHIP** | in progress | not stated | — | 30.07% | 30.07% | 30.07% (2019-09-30) | — | — | Reclassification | no | — |
| **GOKEX** | completed | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **IDBI** | completed | — | 51% | 46.46% | 97.46% | — | — | yes | Preferential issue + Open offer | yes | — |
| **KARURVYSYA** | in progress | — | — | — | — | — | — | — | Reclassification | no | — |
| **KPITTECH** | in progress | 3% | — | 38.6% | 38.6% | — | — | yes | Share purchase (buyout) + Open offer | yes | — |
| **MRF** | in progress | — | — | — | — | — | — | — | Reclassification | no | — |
| **NAM-INDIA** | in progress | 10.59% | — | 75% | 75% | — | — | yes | Market sale / OFS + Share purchase (buyout) + Open offer | yes | — |
| **NAVINFLUOR** | completed | — | — | — | — | — | — | — | Reclassification | no | — |
| **OLECTRA** | completed | 15.08% | 50.01% | — | 50.01% | — | — | yes | Share purchase (buyout) + Preferential issue + Open offer | yes | — |
| **RECLTD** | in progress | — | not stated | — | — | 60.64% (2015-12-31) | — | — | Other | no | — |
| **REDINGTON** | completed | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **REFEX** | completed | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **RENUKA** | in progress | — | — | not stated | — | — | — | — | Reclassification | no | — |
| **SARDAEN** | in progress | not stated | — | not stated | — | — | — | — | Reclassification | no | — |
| **SONATSOFTW** | completed | — | — | — | — | — | — | — | Reclassification | no | — |
| **SUDARSCHEM** | in progress | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **WELCORP** | in progress | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **WELENT** | in progress | — | — | — | — | — | — | — | Reclassification | no | — |

## E12 — the share prices beside the timelines

The price beside each step is the NSE close from the exchange's own daily price file, read under the symbol the company carried on that day. It is compared here with a second, independent source where that source has the same session — Yahoo's daily bars, fetched for the volume skill. A difference usually means a split or bonus after the second source was fetched (it restates earlier prices; the exchange file does not).

Nothing to compare.

## E7 — labelled changes missed

| Filing | Company | Kind | Note |
|---|---|---|---|
| 106493886 | DMART | mechanical miss | MD & CEO term ends; CEO designate appointed |
| 106493886 | DMART | final miss | MD & CEO term ends; CEO designate appointed |
| 106845279 | GMMPFAUDLR | mechanical miss | Group CFO resigned |
| 106481535 | GNFC | mechanical miss | new MD nominated by the state government |
| 106481535 | GNFC | final miss | new MD nominated by the state government |
| 106556628 | GREAVESCOT | mechanical miss | CFO resigned; new Group CFO |
| 106688626 | HINDPETRO | mechanical miss | Director (Finance) appointed CFO |
| 106837545 | IREDA | mechanical miss | new CMD assumed charge |
| 106837545 | IREDA | final miss | new CMD assumed charge |
| 106748308 | POWERGRID | mechanical miss | Director (Finance) assumed charge |
| 106723783 | SAFARI | mechanical miss | new CFO appointed (redesignation) |
| 106528926 | TATACOMM | mechanical miss | CFO appointed |
| 106798987 | TRIDENT | mechanical miss | Group CEO resigned |
| 106798987 | TRIDENT | final miss | Group CEO resigned |
| 106579463 | ZAGGLE | mechanical miss | CFO resigned, interim CFO appointed |
