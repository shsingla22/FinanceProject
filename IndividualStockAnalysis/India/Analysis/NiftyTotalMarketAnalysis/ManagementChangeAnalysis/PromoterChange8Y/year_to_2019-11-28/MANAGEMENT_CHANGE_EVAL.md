# Management change — evaluation

*Run 2019-11-28 · window 2018-11-28 → 2019-11-28.* Each check compares the skill's list with something its own detector did not decide. An exception a person has read and explained (`evals/reviewed_exceptions.csv`) is shown with the note.

| Check | Result |
|---|---|
| E1 Coverage — management / takeover filings read | 1,873 of 1,882 (99.5%) |
| E2 Ownership vs NSE shareholding register | 1 major promoter moves; 1 carry a verdict; 0 read as no change (0 not yet reviewed) |
| E3 Open-offer filings | 11 companies; 9 read as a change in the promoters (or the same owner changing vehicle); 2 others not yet reviewed |
| E4 Call rosters | 0 seats whose listed holder changed; 0 reported; 0 not (0 not yet reviewed) |
| E5 Headlines naming a CEO / MD / CFO | 1 company-seats; 0 reported; 1 not (1 not yet reviewed) |
| E6 Management filings whose PDF gave no text | 9 at 6 companies; 0 name a seat in the headline (covered by E5) |
| E7 Hand-labelled filings (48) | mechanical flag: recall 0.0%, precision None% (tp 0, fp 0, fn 11, tn 37); final list: 0 of 4 labelled changes found |
| E8 Names and quotes found in the documents | 0 of 0 MD / CEO changes, 23 of 23 ownership changes (100.0%); 9 incoming owners profiled, 9 with the quote matched; 0 judge failures |
| E9 Ownership timelines vs NSE's register | 23 of 23 read step by step; 17 with three or more dated steps; the last promoter holding the documents state agrees with the register (within two points) at 2, differs at 0 |
| E10 Listed and trading | 23 of 23 reported companies traded on NSE in the 5 sessions to 2026-12-01; 0 left out of the report as not listed; 3 companies with an ownership change have a filing that speaks of delisting (0 not yet reviewed) |
| E11 Final holdings and the route of acquisition | 14 of 23 ownership changes state the final holding of every side; 23 state the route; the new promoter group agrees with NSE's register (within two points) at 0, differs at 1; a route of 'open offer' and an open-offer filing disagree at 0; 10 companies not yet reviewed |
| E12 Share prices beside the timelines | 241 of 265 dated steps carry a price (0 are dates after the last price file, 24 others have none); no second source to compare with; 8 of 8 splits and bonuses borne out by the price on the ex-date; 22 of 23 changes have the announcement and present price (0 companies not yet reviewed) |

**Hard failures:** none.

## E1 — coverage by category

| Category | Read | No text | Failed | Skipped (size) | Other |
|---|---:|---:|---:|---:|---:|
| Acquisition | 30 | 0 | 0 | 0 | 0 |
| Allotment of Securities | 35 | 0 | 0 | 0 | 0 |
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
| Diversification/Disinvestment | 4 | 0 | 0 | 0 | 0 |
| GDRs/GDS | 1 | 0 | 0 | 0 | 0 |
| Interest Rates Updates | 1 | 0 | 0 | 0 | 0 |
| Investor Presentation | 1 | 0 | 0 | 0 | 0 |
| Issue of Securities | 1 | 0 | 0 | 0 | 0 |
| Memorandum of Understanding/Agreements | 1 | 0 | 0 | 0 | 0 |
| News Clarification | 7 | 0 | 0 | 0 | 0 |
| Offer For Sale-Stock Exchange Mechanism | 4 | 0 | 0 | 0 | 0 |
| Offer for sale | 8 | 0 | 0 | 0 | 0 |
| Open Offer | 69 | 8 | 1 | 0 | 0 |
| Outcome of Board Meeting | 13 | 0 | 0 | 0 | 0 |
| Post Offer Public Announcement | 6 | 0 | 0 | 0 | 0 |
| Preferential issue | 12 | 0 | 0 | 0 | 0 |
| Press Release | 27 | 0 | 0 | 0 | 0 |
| Public Announcement - Delisting | 1 | 0 | 0 | 0 | 0 |
| Public Announcement-Open Offer | 11 | 0 | 0 | 0 | 0 |
| Purchase of Shares | 1 | 0 | 0 | 0 | 0 |
| Raising of Funds | 5 | 0 | 0 | 0 | 0 |
| Reply to Clarification Sought | 38 | 0 | 0 | 0 | 0 |
| Scheme of Arrangement | 88 | 0 | 0 | 0 | 0 |
| Shareholders meeting | 3 | 0 | 0 | 0 | 0 |
| Trading Window | 6 | 0 | 0 | 0 | 0 |
| Updates | 295 | 0 | 0 | 0 | 0 |
| Voluntary Delisting | 3 | 0 | 0 | 0 | 0 |

## E2 — every major move in the promoter holding

| Company | Promoter holding | Change | Crossed | Verdict | What the skill read | Reviewed |
|---|---|---:|---|---|---|---|
| **GODREJPROP** | 70.83% (2019-03-31) → 64.45% (2019-09-30) | -6.38 | — | dilution_only | The promoter group's holding fell from 70.83% to 64.45% because the company allotted 2,26,29,310 new shares to qualified institutional buyers at ₹928 on 29 June 2019, ra… | — |

## E3 — open-offer filings not read as a change of control

| Company | Verdict | What the skill read | Reviewed |
|---|---|---|---|
| **KPITTECH** | stake_change_no_control_change | The KPIT Promoter Group (Proficient Finstock LLP, Kishor Patil and persons acting in concert) agreed to buy 25.50% from co-promoters National Engineering Industries and Central India Industries at ₹4… | — |
| **SBILIFE** | stake_change_no_control_change | Two promoters sold blocks through stock-exchange offers for sale. BNP Paribas Cardif offered up to 2.5 crore shares in June 2019 and State Bank of India offered up to 3.5 crore shares in September 20… | — |

## E4 — a seat whose holder differs between the calls, not reported

None.

## E5 — a headline names a seat, no change reported

| Company | Seat | Date | Headline | The skill | Reviewed |
|---|---|---|---|---|---|
| **CANFINHOME** | CEO/MD | 2019-02-04 | [Can Fin Homes Limited has informed the Exchange regarding Change in Director(s) of the company. This is to inform you t…]() | not a candidate | — |

## E8 — reported changes whose name or quote was not matched

None.

## E9 — the ownership timelines

The reading is shown the register's quarter-end figures, so agreement here confirms that each timeline arrives at the exchange's end point; it is not an independent proof of every step. The steps themselves carry their source filing.

| Company | Legs | Dated steps read | Shown in the report | Exchange rows | Last promoter holding in the documents | NSE register (latest) | Gap | Reviewed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **AIIL** | 2 | 17 | 6 | 0 | — | — | — | — |
| **ASTRAMICRO** | 1 | 4 | 4 | 0 | — | — | — | — |
| **ATGL** | 3 | 11 | 4 | 0 | — | — | — | — |
| **AUBANK** | 1 | 1 | 1 | 0 | — | — | — | — |
| **COFORGE** | 6 | 48 | 33 | 0 | 30.2% | — | — | — |
| **EPL** | 3 | 16 | 6 | 0 | — | — | — | — |
| **FORTIS** | 3 | 19 | 11 | 0 | — | — | — | — |
| **GABRIEL** | 1 | 4 | 4 | 0 | — | — | — | — |
| **GESHIP** | 1 | 4 | 3 | 1 | 30.07% | 30.07% | 0.0 | — |
| **IDBI** | 5 | 32 | 7 | 0 | 79.5% | — | — | — |
| **KARURVYSYA** | 1 | 1 | 1 | 0 | — | — | — | — |
| **LINDEINDIA** | 3 | 42 | 5 | 0 | 75.03% | — | — | — |
| **MRF** | 1 | 1 | 1 | 0 | — | — | — | — |
| **NAM-INDIA** | 4 | 22 | 13 | 0 | — | — | — | — |
| **NAVINFLUOR** | 1 | 1 | 1 | 0 | — | — | — | — |
| **OLECTRA** | 5 | 20 | 9 | 0 | 26.04% | — | — | — |
| **RECLTD** | 1 | 4 | 1 | 1 | 60.64% | 60.64% | 0.0 | — |
| **REDINGTON** | 1 | 2 | 1 | 0 | — | — | — | — |
| **REFEX** | 1 | 3 | 3 | 0 | — | — | — | — |
| **RENUKA** | 1 | 3 | 3 | 0 | — | — | — | — |
| **SARDAEN** | 1 | 2 | 2 | 0 | — | — | — | — |
| **SUDARSCHEM** | 1 | 3 | 3 | 0 | — | — | — | — |
| **WELCORP** | 1 | 3 | 3 | 0 | — | — | — | — |

## E10 — listed and trading

The report lists only companies still listed and trading. The test is the exchange's own daily price files — a share with no trade in the last sessions (under its own symbol or the one its ISIN carries now) is left out — and the ownership documents, when the change itself takes the company off the exchange. Below, independently of that reading, every company with an ownership change whose filings speak of delisting: the passage is very often about ANOTHER company (a parent in insolvency, a subsidiary), which is why each is read.

**Left out of the report:** none.

| Company | Filings | Read as | In the report | Latest passage | Reviewed |
|---|---:|---|---|---|---|
| **COFORGE** | 2 | stays listed | yes | inesses of the Target Company through arrangement / reconstruction, restructuring, buybacks, merger, demerger/delisting of the Equity Shares of the Target Company from the Stock Exchanges and/or sale of assets or undertakings, at a later date. The board of directors of | — |
| **EPL** | 1 | stays listed | yes | inesses of the Target Company through arrangement/ reconstruction, restructuring, buybacks, merger, demerger/ delisting of the Equity Shares of the Target Company from the Stock Exchanges and/ or sale of assets or undertakings, at a later date. The Acquirer and/or PACs | — |
| **LINDEINDIA** | 16 | stays listed | yes | Regulations and as disclosed in the Letter of Offer, the shareholders who had tendered their equity shares in Delisting Offer had been provided a period to withdraw their bid shares from January 30, 2019 to February 12, 2019. After February 12, 2019, bein | — |

## E11 — final holdings and the route of acquisition

Each ownership change states what the outgoing and the new promoter hold at the end and how the stake was acquired. Checked here against two things the reading did not decide: NSE's shareholding register (the arriving and staying promoters together should come to the promoter-and-group figure of the latest quarter, once the change is completed) and the exchange's filing categories (a route of 'open offer' should have an open-offer filing, and the reverse). A gap is expected where the latest quarter on file ends before completion.

| Company | Status | Outgoing — final | New promoter — final | Staying — final | New promoter group | NSE register (quarter) | Gap | Figure in the record | Route | Open-offer filing | Reviewed |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| **AIIL** | completed | — | 74.74% | — | 74.74% | — | — | yes | Block / bulk deal + Open offer | yes | — |
| **ASTRAMICRO** | completed | 2.93% | — | — | — | — | — | yes | Reclassification | no | — |
| **ATGL** | in progress | — | 37.4% | 37.4% | 74.8% | — | — | yes | Open offer + Share purchase (buyout) | yes | — |
| **AUBANK** | completed | — | — | — | — | — | — | — | Reclassification | no | — |
| **COFORGE** | completed | 0% | 70.05% | — | 70.05% | — | — | yes | Share purchase (buyout) + Block / bulk deal + Open offer | yes | — |
| **EPL** | completed | 5.61% | 51% | — | 51% | — | — | yes | Share purchase (buyout) + Open offer | yes | — |
| **FORTIS** | completed | not stated | 31.1% | — | 31.1% | — | — | yes | Preferential issue + Open offer | yes | — |
| **GABRIEL** | completed | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **GESHIP** | in progress | not stated | — | not stated | — | 30.07% (2019-09-30) | — | — | Reclassification | no | — |
| **IDBI** | completed | — | 51% | 46.46% | 97.46% | — | — | yes | Preferential issue + Open offer | yes | — |
| **KARURVYSYA** | in progress | — | — | not stated | — | — | — | — | Reclassification | no | — |
| **LINDEINDIA** | completed | — | 75.03% | 75.03% | 150.06% | — | — | yes | Parent acquired (indirect) + Open offer | yes | — |
| **MRF** | in progress | — | — | not stated | — | — | — | — | Reclassification | no | — |
| **NAM-INDIA** | completed | not stated | — | 75% | 75% | — | — | — | Market sale / OFS + Open offer + Share purchase (buyout) | yes | — |
| **NAVINFLUOR** | completed | — | — | not stated | — | — | — | — | Reclassification | no | — |
| **OLECTRA** | completed | 15.08% | 50.01% | — | 50.01% | — | — | yes | Share purchase (buyout) + Preferential issue + Open offer | yes | — |
| **RECLTD** | completed | 0% | 52.63% | — | 52.63% | 60.64% (2015-12-31) | 8.01 | yes | Share purchase (buyout) | no | — |
| **REDINGTON** | completed | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **REFEX** | completed | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **RENUKA** | in progress | — | — | not stated | — | — | — | — | Reclassification | no | — |
| **SARDAEN** | in progress | not stated | — | not stated | — | — | — | — | Reclassification | no | — |
| **SUDARSCHEM** | in progress | not stated | — | not stated | — | — | — | — | Reclassification | no | — |
| **WELCORP** | in progress | not stated | — | not stated | — | — | — | — | Reclassification | no | — |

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
