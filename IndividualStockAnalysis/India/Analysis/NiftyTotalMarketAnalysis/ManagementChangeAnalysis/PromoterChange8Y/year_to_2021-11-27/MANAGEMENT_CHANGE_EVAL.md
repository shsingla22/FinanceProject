# Management change — evaluation

*Run 2021-11-27 · window 2020-11-27 → 2021-11-27.* Each check compares the skill's list with something its own detector did not decide. An exception a person has read and explained (`evals/reviewed_exceptions.csv`) is shown with the note.

| Check | Result |
|---|---|
| E1 Coverage — management / takeover filings read | 3,319 of 3,466 (95.8%) |
| E2 Ownership vs NSE shareholding register | 9 major promoter moves; 9 carry a verdict; 1 read as no change (1 not yet reviewed) |
| E3 Open-offer filings | 12 companies; 10 read as a change in the promoters (or the same owner changing vehicle); 2 others not yet reviewed |
| E4 Call rosters | 0 seats whose listed holder changed; 0 reported; 0 not (0 not yet reviewed) |
| E5 Headlines naming a CEO / MD / CFO | 1 company-seats; 0 reported; 1 not (1 not yet reviewed) |
| E6 Management filings whose PDF gave no text | 90 at 56 companies; 2 name a seat in the headline (covered by E5) |
| E7 Hand-labelled filings (48) | mechanical flag: recall 0.0%, precision None% (tp 0, fp 0, fn 11, tn 37); final list: 0 of 4 labelled changes found |
| E8 Names and quotes found in the documents | 0 of 0 MD / CEO changes, 26 of 27 ownership changes (96.3%); 10 incoming owners profiled, 10 with the quote matched; 0 judge failures |
| E9 Ownership timelines vs NSE's register | 27 of 27 read step by step; 27 with three or more dated steps; the last promoter holding the documents state agrees with the register (within two points) at 21, differs at 0 |
| E10 Listed and trading | 27 of 27 reported companies traded on NSE in the 5 sessions to 2026-12-01; 0 left out of the report as not listed; 2 companies with an ownership change have a filing that speaks of delisting (1 not yet reviewed) |
| E11 Final holdings and the route of acquisition | 17 of 27 ownership changes state the final holding of every side; 27 state the route; the new promoter group agrees with NSE's register (within two points) at 14, differs at 2; a route of 'open offer' and an open-offer filing disagree at 0; 12 companies not yet reviewed |
| E12 Share prices beside the timelines | 383 of 403 dated steps carry a price (0 are dates after the last price file, 20 others have none); no second source to compare with; 4 of 4 splits and bonuses borne out by the price on the ex-date; 26 of 27 changes have the announcement and present price (0 companies not yet reviewed) |

**Hard failures:** none.

## E1 — coverage by category

| Category | Read | No text | Failed | Skipped (size) | Other |
|---|---:|---:|---:|---:|---:|
| Acquisition | 56 | 0 | 0 | 0 | 0 |
| Allotment of Securities | 72 | 0 | 0 | 0 | 0 |
| Amalgamation/Merger | 47 | 0 | 0 | 0 | 0 |
| Analysts/Institutional Investor Meet/Con. Call Updates | 6 | 0 | 0 | 0 | 0 |
| Change in Management | 3 | 0 | 0 | 0 | 0 |
| Clarification | 9 | 0 | 42 | 0 | 0 |
| Copy of Newspaper Publication | 1 | 0 | 0 | 0 | 0 |
| Daily Buy-Back of equity shares | 1 | 0 | 0 | 0 | 0 |
| Disc. under Reg.30 of SEBI (SAST) Reg.2011 | 2 | 0 | 0 | 0 | 0 |
| Disclosure under SEBI (PIT) Reg 2015 | 3 | 0 | 0 | 0 | 0 |
| Disclosure under SEBI Takeover Regulations | 1236 | 57 | 0 | 0 | 0 |
| Dividend | 1 | 0 | 0 | 0 | 0 |
| ESOP/ESOS/ESPS | 1 | 0 | 0 | 0 | 0 |
| Investor Presentation | 3 | 0 | 0 | 0 | 0 |
| Loss of Share Certificates | 1 | 0 | 0 | 0 | 0 |
| Memorandum of Understanding/Agreements | 1 | 0 | 0 | 0 | 0 |
| News Verification | 16 | 1 | 18 | 0 | 0 |
| Offer for sale | 19 | 2 | 0 | 0 | 0 |
| Open Offer | 61 | 7 | 1 | 0 | 0 |
| Outcome of Board Meeting | 210 | 7 | 0 | 0 | 0 |
| Post Offer Public Announcement | 2 | 0 | 0 | 0 | 0 |
| Preferential issue | 14 | 1 | 0 | 0 | 0 |
| Press Release | 272 | 0 | 0 | 0 | 0 |
| Press Release (Revised) | 1 | 0 | 0 | 0 | 0 |
| Public Announcement-Open Offer | 19 | 1 | 0 | 0 | 0 |
| Registrar & Share Transfer Agent Update | 1 | 0 | 0 | 0 | 0 |
| Reply to Clarification Sought | 8 | 0 | 0 | 0 | 0 |
| Scheme of Arrangement | 55 | 0 | 0 | 0 | 0 |
| Shareholders meeting | 348 | 3 | 0 | 0 | 0 |
| Statement of deviation(s) or variation(s) under Reg. 32 | 1 | 0 | 0 | 0 | 0 |
| Trading Window | 2 | 0 | 0 | 0 | 0 |
| Updates | 845 | 7 | 0 | 0 | 0 |
| Voluntary Delisting | 2 | 0 | 0 | 0 | 0 |

## E2 — every major move in the promoter holding

| Company | Promoter holding | Change | Crossed | Verdict | What the skill read | Reviewed |
|---|---|---:|---|---|---|---|
| **TEJASNET** | 0.0% (2021-09-30) → 37.37% (2021-10-29) | +37.37 | above 25%, from nil | change_of_control | Tejas Networks had no promoter. Tata Sons, through its subsidiary Panatone Finvest, bought 24.8% in block deals, was allotted new shares and warrants at ₹258, and made a… | — |
| **JAYNECOIND** | 70.98% (2020-09-30) → 49.48% (2021-10-28) | -21.50 | below 50% | dilution_only | On 28 October 2021 the company allotted 33,23,65,181 new shares at ₹28.80 to seven promoter-group companies and eleven ACRE trusts. The promoter group's holding fell fro… | — |
| **NMDC** | 80.0% (2015-12-31) → 60.79% (2021-09-30) | -19.21 | — | stake_change_no_control_change | The Government of India, the promoter acting through the Ministry of Steel, sold 7.49% of NMDC's capital, disclosed in July 2021. It still holds 60.79% and remains the p… | — |
| **GOKEX** | 32.72% (2021-09-30) → 24.14% (2021-10-07) | -8.58 | below 25% | dilution_only | The promoter group's holding fell from 32.72% on 30 September 2021 to 24.14% on 7 October 2021, while promoters reported selling 0.0%. SBI Mutual Fund and Nippon Life In… | — |
| **RECLTD** | 60.64% (2015-12-31) → 52.63% (2021-09-30) | -8.01 | — | none | The record shows no change in REC's ownership during the window. The promoter group held 52.63% at 30 September 2021. The only ownership-related filing is a routine annu… | — |
| **LODHA** | 88.5% (2021-09-30) → 82.22% (2021-11-18) | -6.28 | — | dilution_only | Promoter-and-group holding fell from 88.5% on 30 September 2021 to 82.22% on 18 November 2021. This coincided with a fund-raising under the SEBI ICDR Regulations, descri… | — |
| **GODREJPROP** | 64.44% (2020-09-30) → 58.43% (2021-09-30) | -6.01 | — | dilution_only | The promoter group's holding fell from 64.44% to 58.44% when the company issued shares in a qualified institutional placement in March 2021. In July 2021 six Godrej fami… | — |
| **DEEPAKFERT** | 53.06% (2021-09-30) → 47.58% (2021-10-22) | -5.48 | below 50% | dilution_only | The promoter group's holding fell from 53.06% on 30 September 2021 to 47.58% on 22 October 2021. Promoters sold and bought 0.0% in the window, so the fall points to new… | — |
| **RELIGARE** | 0.88% (2019-12-31) → 0.0% (2021-09-30) | -0.88 | to nil | promoter_exit | The stock exchanges approved the re-classification of Religare's Promoters and Promoter Group into the public category on 11 and 12 June 2021. The company became a liste… | — |

## E3 — open-offer filings not read as a change of control

| Company | Verdict | What the skill read | Reviewed |
|---|---|---|---|
| **PFOCUS** | stake_change_no_control_change | The Malhotra promoters, through A2R Holdings, agreed to buy 33.12% from Credit Suisse's debenture trustee, shares pledged by Reliance Mediaworks Financial Services, and made a mandatory open offer. P… | — |
| **VEDL** | stake_change_no_control_change | Vedanta Resources and its subsidiaries, already the promoters, made a voluntary open offer at ₹235 and bought 10.07% from public shareholders. Promoter group holding rose from 55.11% to 65.18%. A fur… | — |

## E4 — a seat whose holder differs between the calls, not reported

None.

## E5 — a headline names a seat, no change reported

| Company | Seat | Date | Headline | The skill | Reviewed |
|---|---|---|---|---|---|
| **J&KBANK** | CEO/MD | 2021-10-27 | [The Jammu & Kashmir Bank Limited has informed the Exchange regarding 'Appointment of Managing Director and Chief Execut…](https://nsearchives.nseindia.in/corporate/J&KBANK_27102021111127_Appointment_MD_CEO.pdf) | not a candidate | — |

## E8 — reported changes whose name or quote was not matched

| Company | Seat | Names in documents | Quote in documents | Quote |
|---|---|---|---|---|
| **CGPOWER** | ownership | False | True | CG Power and Industrial Solutions Limited has informed the Exchange regarding allotment of 817757010 securities pursuant to Preferential Is… |

## E9 — the ownership timelines

The reading is shown the register's quarter-end figures, so agreement here confirms that each timeline arrives at the exchange's end point; it is not an independent proof of every step. The steps themselves carry their source filing.

| Company | Legs | Dated steps read | Shown in the report | Exchange rows | Last promoter holding in the documents | NSE register (latest) | Gap | Reviewed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **AARTIIND** | 1 | 3 | 2 | 1 | 44.21% | 44.21% | 0.0 | — |
| **ALOKINDS** | 4 | 4 | 3 | 1 | — | 75% | — | — |
| **AXISBANK** | 3 | 7 | 6 | 1 | 11.64% | 11.64% | 0.0 | — |
| **BSOFT** | 1 | 3 | 2 | 1 | 40.66% | 40.66% | 0.0 | — |
| **CEATLTD** | 1 | 4 | 3 | 1 | 46.82% | 46.82% | 0.0 | — |
| **CGPOWER** | 2 | 3 | 3 | 1 | — | 52.7% | — | — |
| **ELGIEQUIP** | 1 | 4 | 3 | 1 | 31.91% | 31.91% | 0.0 | — |
| **ERIS** | 1 | 10 | 2 | 4 | — | 52.68% | — | — |
| **ESCORTS** | 4 | 27 | 12 | 1 | 36.59% | 36.59% | 0.0 | — |
| **HCG** | 6 | 31 | 8 | 1 | 68.41% | 68.41% | 0.0 | — |
| **HEGAM** | 1 | 5 | 4 | 1 | 55.13% | 55.13% | 0.0 | — |
| **JKCEMENT** | 3 | 12 | 5 | 1 | 57.62% | 57.62% | 0.0 | — |
| **JUSTDIAL** | 4 | 22 | 11 | 5 | 51.68% | 51.68% | 0.0 | — |
| **LLOYDSENGG** | 2 | 20 | 7 | 1 | 53.41% | 53.41% | 0.0 | — |
| **LLOYDSME** | 3 | 19 | 9 | 0 | — | — | — | — |
| **OLECTRA** | 4 | 10 | 7 | 5 | 51.74% | 51.74% | 0.0 | — |
| **PNBHOUSING** | 5 | 20 | 6 | 2 | 32.58% | 32.58% | 0.0 | — |
| **POONAWALLA** | 6 | 30 | 10 | 5 | 72.52% | 72.52% | 0.0 | — |
| **PRIVISCL** | 2 | 4 | 2 | 1 | 74.06% | 74.06% | 0.0 | — |
| **RELIGARE** | 1 | 3 | 3 | 2 | 0% | 0% | 0.0 | — |
| **STAR** | 3 | 5 | 5 | 1 | 29.6% | 29.6% | 0.0 | — |
| **SWSOLAR** | 5 | 23 | 6 | 5 | — | 69.36% | — | — |
| **TATACOMM** | 2 | 3 | 1 | 1 | 58.86% | 58.86% | 0.0 | — |
| **TEJASNET** | 8 | 24 | 12 | 5 | 37.37% | 37.37% | 0.0 | — |
| **THYROCARE** | 3 | 18 | 6 | 12 | 71.22% | 71.22% | 0.0 | — |
| **VIYASH** | 7 | 22 | 12 | 1 | — | 53.52% | — | — |
| **VMART** | 4 | 5 | 3 | 1 | 46.44% | 46.44% | 0.0 | — |

## E10 — listed and trading

The report lists only companies still listed and trading. The test is the exchange's own daily price files — a share with no trade in the last sessions (under its own symbol or the one its ISIN carries now) is left out — and the ownership documents, when the change itself takes the company off the exchange. Below, independently of that reading, every company with an ownership change whose filings speak of delisting: the passage is very often about ANOTHER company (a parent in insolvency, a subsidiary), which is why each is read.

**Left out of the report:** none.

| Company | Filings | Read as | In the report | Latest passage | Reviewed |
|---|---:|---|---|---|---|
| **THYROCARE** | 2 | stays listed | yes | usinesses of the Target Company through arrangement/reconstruction, restructuring, buybacks, merger, demerger/delisting of the Equity Shares of the Target Company from the Stock Exchanges and/or sale of assets or undertakings, at a later date. The Acquirer and/or PAC ma | — |
| **VMART** | 1 | not stated | yes | DENSILK : Record Date Garden Silk Mills Limited has informed the Exchange that Record date for the purpose of delisting of Equity Shares from BSE and NSE is 28-Jan-2021. | — |

## E11 — final holdings and the route of acquisition

Each ownership change states what the outgoing and the new promoter hold at the end and how the stake was acquired. Checked here against two things the reading did not decide: NSE's shareholding register (the arriving and staying promoters together should come to the promoter-and-group figure of the latest quarter, once the change is completed) and the exchange's filing categories (a route of 'open offer' should have an open-offer filing, and the reverse). A gap is expected where the latest quarter on file ends before completion.

| Company | Status | Outgoing — final | New promoter — final | Staying — final | New promoter group | NSE register (quarter) | Gap | Figure in the record | Route | Open-offer filing | Reviewed |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| **AARTIIND** | completed | not stated | — | 44.21% | 44.21% | 44.21% (2021-09-30) | 0.0 | — | Reclassification | no | — |
| **ALOKINDS** | completed | not stated | — | 75% | 75% | 75.0% (2021-09-30) | 0.0 | — | Reclassification | no | — |
| **AXISBANK** | completed | not stated | — | 11.64% | 11.64% | 11.64% (2021-09-30) | 0.0 | — | Market sale / OFS + Reclassification | no | — |
| **BSOFT** | completed | not stated | — | 40.66% | 40.66% | 40.66% (2021-09-30) | 0.0 | — | Reclassification | no | — |
| **CEATLTD** | completed | not stated | — | 46.82% | 46.82% | 46.82% (2021-09-30) | 0.0 | — | Reclassification | no | — |
| **CGPOWER** | completed | not stated | 52.7% | — | 52.7% | 52.7% (2021-09-30) | 0.0 | yes | Preferential issue | no | — |
| **ELGIEQUIP** | in progress | not stated | — | 31.91% | 31.91% | 31.91% (2021-09-30) | — | — | Reclassification | no | — |
| **ERIS** | in progress | not stated | — | not stated | — | 52.68% (2021-09-30) | — | — | Reclassification | no | — |
| **ESCORTS** | in progress | — | 14.99% | 34.21% | 49.2% | 36.59% (2021-09-30) | — | yes | Preferential issue + Open offer | yes | — |
| **HCG** | completed | not stated | — | 68.41% | 68.41% | 68.41% (2021-09-30) | 0.0 | — | Reclassification | no | — |
| **HEGAM** | completed | 4.49% | — | 55.13% | 55.13% | 55.13% (2021-09-30) | 0.0 | yes | Reclassification | no | — |
| **JKCEMENT** | in progress | not stated | — | 57.62% | 57.62% | 57.62% (2021-09-30) | — | — | Reclassification | no | — |
| **JUSTDIAL** | completed | — | 67% | 10.7% | 77.7% | 51.68% (2021-09-30) | 26.02 | yes | Share purchase (buyout) + Preferential issue + Open offer | yes | — |
| **LLOYDSENGG** | completed | 0% | 53.41% | — | 53.41% | 53.41% (2021-09-30) | 0.0 | yes | Share purchase (buyout) + Open offer | yes | — |
| **LLOYDSME** | completed | — | 22.49% | 52.14% | 74.63% | — | — | yes | Preferential issue + Open offer | yes | — |
| **OLECTRA** | in progress | 1.8% | — | 48.72% | 48.72% | 51.74% (2021-09-30) | — | yes | Share purchase (buyout) + Market sale / OFS + Reclassification | no | — |
| **PNBHOUSING** | in progress | — | 50.1% | not stated | — | 32.58% (2021-09-30) | — | yes | Preferential issue + Warrants / convertibles + Open offer | yes | — |
| **POONAWALLA** | completed | 6.73% | 59.89% | — | 59.89% | 72.52% (2021-09-30) | 12.63 | yes | Preferential issue + Open offer | yes | — |
| **PRIVISCL** | completed | 0% | — | 74.06% | 74.06% | 74.06% (2021-09-30) | 0.0 | yes | Share purchase (buyout) + Reclassification | no | — |
| **RELIGARE** | completed | 0% | — | — | — | 0.0% (2021-09-30) | — | yes | Reclassification | no | — |
| **STAR** | in progress | 3.08% | — | 26.36% | 26.36% | 29.6% (2021-09-30) | — | yes | Reclassification | no | — |
| **SWSOLAR** | in progress | — | 40% | 34.1% | 74.1% | 69.36% (2021-09-30) | — | yes | Preferential issue + Share purchase (buyout) + Open offer | yes | — |
| **TATACOMM** | completed | 0% | — | 58.86% | 58.86% | 58.86% (2021-09-30) | 0.0 | yes | Market sale / OFS + Other | no | — |
| **TEJASNET** | completed | — | 37.37% | — | 37.37% | 37.37% (2021-10-29) | 0.0 | yes | Block / bulk deal + Preferential issue + Open offer | yes | — |
| **THYROCARE** | completed | 0% | 71.22% | — | 71.22% | 71.22% (2021-09-30) | 0.0 | yes | Open offer + Share purchase (buyout) | yes | — |
| **VIYASH** | completed | 0.5% | — | 53.02% | 53.02% | 53.52% (2021-09-30) | 0.5 | yes | Reclassification | no | — |
| **VMART** | in progress | 2.17% | — | not stated | — | 46.44% (2021-09-30) | — | yes | Reclassification | no | — |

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
