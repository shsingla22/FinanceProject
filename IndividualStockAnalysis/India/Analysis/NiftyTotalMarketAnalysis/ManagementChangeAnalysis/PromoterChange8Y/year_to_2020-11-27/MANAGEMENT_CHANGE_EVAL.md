# Management change — evaluation

*Run 2020-11-27 · window 2019-11-28 → 2020-11-27.* Each check compares the skill's list with something its own detector did not decide. An exception a person has read and explained (`evals/reviewed_exceptions.csv`) is shown with the note.

| Check | Result |
|---|---|
| E1 Coverage — management / takeover filings read | 1,802 of 1,809 (99.6%) |
| E2 Ownership vs NSE shareholding register | 0 major promoter moves; 0 carry a verdict; 0 read as no change (0 not yet reviewed) |
| E3 Open-offer filings | 7 companies; 5 read as a change in the promoters (or the same owner changing vehicle); 2 others not yet reviewed |
| E4 Call rosters | 0 seats whose listed holder changed; 0 reported; 0 not (0 not yet reviewed) |
| E5 Headlines naming a CEO / MD / CFO | 1 company-seats; 0 reported; 1 not (1 not yet reviewed) |
| E6 Management filings whose PDF gave no text | 7 at 4 companies; 0 name a seat in the headline (covered by E5) |
| E7 Hand-labelled filings (48) | mechanical flag: recall 0.0%, precision None% (tp 0, fp 0, fn 11, tn 37); final list: 0 of 4 labelled changes found |
| E8 Names and quotes found in the documents | 0 of 0 MD / CEO changes, 23 of 26 ownership changes (88.5%); 5 incoming owners profiled, 5 with the quote matched; 0 judge failures |
| E9 Ownership timelines vs NSE's register | 26 of 26 read step by step; 13 with three or more dated steps; the last promoter holding the documents state agrees with the register (within two points) at 1, differs at 0 |
| E10 Listed and trading | 26 of 26 reported companies traded on NSE in the 5 sessions to 2026-12-01; 0 left out of the report as not listed; 3 companies with an ownership change have a filing that speaks of delisting (0 not yet reviewed) |
| E11 Final holdings and the route of acquisition | 12 of 26 ownership changes state the final holding of every side; 26 state the route; the new promoter group agrees with NSE's register (within two points) at 0, differs at 0; a route of 'open offer' and an open-offer filing disagree at 1; 15 companies not yet reviewed |
| E12 Share prices beside the timelines | 219 of 224 dated steps carry a price (0 are dates after the last price file, 5 others have none); no second source to compare with; 6 of 6 splits and bonuses borne out by the price on the ex-date; 26 of 26 changes have the announcement and present price (0 companies not yet reviewed) |

**Hard failures:** E8: only 88.5% of reported changes verified

## E1 — coverage by category

| Category | Read | No text | Failed | Skipped (size) | Other |
|---|---:|---:|---:|---:|---:|
| Acquisition | 21 | 0 | 0 | 0 | 0 |
| Allotment of Securities | 4 | 0 | 0 | 0 | 0 |
| Amalgamation/Merger | 58 | 0 | 0 | 0 | 0 |
| Analysts/Institutional Investor Meet/Con. Call Updates | 6 | 0 | 0 | 0 | 0 |
| Buyback | 2 | 0 | 0 | 0 | 0 |
| Change in Director(s) | 1 | 0 | 0 | 0 | 0 |
| Clarification | 7 | 0 | 0 | 0 | 0 |
| Committee Meeting Updates | 1 | 0 | 0 | 0 | 0 |
| Copy of Newspaper Publication | 4 | 0 | 0 | 0 | 0 |
| Corporate Insolvency Resolution Process | 2 | 0 | 0 | 0 | 0 |
| Corrigendum | 2 | 0 | 0 | 0 | 0 |
| Credit Rating | 1 | 0 | 0 | 0 | 0 |
| Delisting | 2 | 0 | 0 | 0 | 0 |
| Demise | 1 | 0 | 0 | 0 | 0 |
| Disc. under Reg.30 of SEBI (SAST) Reg.2011 | 17 | 0 | 0 | 0 | 0 |
| Disclosure under SEBI (PIT) Reg 2015 | 1 | 0 | 0 | 0 | 0 |
| Disclosure under SEBI Takeover Regulations | 1275 | 0 | 0 | 0 | 0 |
| Dividend | 2 | 0 | 0 | 0 | 0 |
| Loss of Share Certificates | 1 | 0 | 0 | 0 | 0 |
| Memorandum of Understanding/Agreements | 1 | 0 | 0 | 0 | 0 |
| News Clarification | 1 | 0 | 0 | 0 | 0 |
| Offer for sale | 17 | 0 | 0 | 0 | 0 |
| Open Offer | 45 | 6 | 1 | 0 | 0 |
| Outcome of Board Meeting | 2 | 0 | 0 | 0 | 0 |
| Post Offer Public Announcement | 4 | 0 | 0 | 0 | 0 |
| Press Release | 10 | 0 | 0 | 0 | 0 |
| Public Announcement - Delisting | 2 | 0 | 0 | 0 | 0 |
| Public Announcement-Open Offer | 5 | 0 | 0 | 0 | 0 |
| Reply to Clarification Sought | 7 | 0 | 0 | 0 | 0 |
| Scheme of Arrangement | 66 | 0 | 0 | 0 | 0 |
| Shareholders meeting | 1 | 0 | 0 | 0 | 0 |
| Trading Window | 8 | 0 | 0 | 0 | 0 |
| Updates | 223 | 0 | 0 | 0 | 0 |
| Voluntary Delisting | 2 | 0 | 0 | 0 | 0 |

## E2 — every major move in the promoter holding

| Company | Promoter holding | Change | Crossed | Verdict | What the skill read | Reviewed |
|---|---|---:|---|---|---|---|

## E3 — open-offer filings not read as a change of control

| Company | Verdict | What the skill read | Reviewed |
|---|---|---|---|
| **AVL** | stake_change_no_control_change | A company buyback lifted the existing promoters' holding from 56.80% to 66.63%, which triggered a mandatory open offer by promoter Yashovardhan Sinha. He acquired a further 6.55% at ₹24, taking promo… | — |
| **OLECTRA** | none | Trinity Infraventures, an existing shareholder, completed a long-pending open offer first announced in 2008. Only 628 shares (0.001%) were tendered and accepted at ₹80.10. Its holding stayed at about… | — |

## E4 — a seat whose holder differs between the calls, not reported

None.

## E5 — a headline names a seat, no change reported

| Company | Seat | Date | Headline | The skill | Reviewed |
|---|---|---|---|---|---|
| **MASTEK** | CEO/MD | 2020-11-09 | [Mastek Limited has informed the Exchange regarding Demise of Mr Sudhakar Ram, Managing Director of the company on Novem…]() | not a candidate | — |

## E8 — reported changes whose name or quote was not matched

| Company | Seat | Names in documents | Quote in documents | Quote |
|---|---|---|---|---|
| **AARTIIND** | ownership | False | True | Aarti Industries Limited has informed the Exchange regarding 'Intimation regarding receipt of a Request from the Promoters/ Promoter Group… |
| **ALOKINDS** | ownership | False | True | With reconstitution of the Board, Monitoring Committee stands dissolved. |
| **CGPOWER** | ownership | False | True | CG Power and Industrial Solutions Limited has informed the Exchange regarding 'SEBI Letter dated September 4, 2020 granting relaxation in r… |

## E9 — the ownership timelines

The reading is shown the register's quarter-end figures, so agreement here confirms that each timeline arrives at the exchange's end point; it is not an independent proof of every step. The steps themselves carry their source filing.

| Company | Legs | Dated steps read | Shown in the report | Exchange rows | Last promoter holding in the documents | NSE register (latest) | Gap | Reviewed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **AARTIIND** | 1 | 2 | 2 | 0 | — | — | — | — |
| **ALKEM** | 1 | 1 | 1 | 0 | — | — | — | — |
| **ALOKINDS** | 1 | 2 | 1 | 0 | — | — | — | — |
| **ARE&M** | 1 | 1 | 1 | 0 | — | — | — | — |
| **ARVIND** | 1 | 1 | 1 | 0 | — | — | — | — |
| **ATGL** | 4 | 17 | 7 | 0 | 74.8% | — | — | — |
| **BSOFT** | 1 | 2 | 1 | 0 | — | — | — | — |
| **CEATLTD** | 1 | 2 | 2 | 0 | — | — | — | — |
| **CGPOWER** | 1 | 2 | 2 | 0 | — | — | — | — |
| **COFORGE** | 5 | 51 | 28 | 0 | 70.05% | — | — | — |
| **ELGIEQUIP** | 1 | 2 | 2 | 0 | — | — | — | — |
| **EPL** | 1 | 4 | 3 | 0 | — | — | — | — |
| **GESHIP** | 1 | 3 | 2 | 1 | 30.07% | 30.07% | 0.0 | — |
| **HCG** | 6 | 30 | 8 | 0 | — | — | — | — |
| **HEGAM** | 1 | 2 | 2 | 0 | — | — | — | — |
| **JWL** | 1 | 1 | 1 | 0 | — | — | — | — |
| **KPITTECH** | 3 | 11 | 7 | 0 | 38.6% | — | — | — |
| **LAURUSLABS** | 1 | 5 | 5 | 0 | — | — | — | — |
| **MRF** | 1 | 1 | 1 | 0 | — | — | — | — |
| **NAM-INDIA** | 2 | 8 | 6 | 0 | — | — | — | — |
| **POWERINDIA** | 4 | 26 | 9 | 0 | 75% | — | — | — |
| **TRIDENT** | 1 | 1 | 1 | 0 | — | — | — | — |
| **VIYASH** | 9 | 30 | 13 | 0 | 56.15% | — | — | — |
| **WELCORP** | 1 | 9 | 8 | 0 | — | — | — | — |
| **WELENT** | 1 | 5 | 5 | 0 | — | — | — | — |
| **YESBANK** | 1 | 4 | 4 | 0 | — | — | — | — |

## E10 — listed and trading

The report lists only companies still listed and trading. The test is the exchange's own daily price files — a share with no trade in the last sessions (under its own symbol or the one its ISIN carries now) is left out — and the ownership documents, when the change itself takes the company off the exchange. Below, independently of that reading, every company with an ownership change whose filings speak of delisting: the passage is very often about ANOTHER company (a parent in insolvency, a subsidiary), which is why each is read.

**Left out of the report:** none.

| Company | Filings | Read as | In the report | Latest passage | Reviewed |
|---|---:|---|---|---|---|
| **HCG** | 1 | stays listed | yes | es of the Target Company through arrangements, reconstructions, restructurings, buybacks, mergers, demergers, delisting of the Equity Shares of the Target Company from the Stock Exchanges, sale of assets or undertakings and / or re-negotiation or termination of existing | — |
| **POWERINDIA** | 2 | stays listed | yes | imum permissible non-public shareholding, then neither the Acquirers nor the PACs shall be eligible to make a voluntary delisting offer under the Securities and Exchange Board of India (Delisting of Equity Shares) Regulations, 2009, as amended, unless a perio | — |
| **VIYASH** | 1 | stays listed | yes | sinesses of the Target Company through arrangement/reconstruction, restructuring, buybacks, merger, demerger/ delisting of the Equity Shares of the Target Company from the Stock Exchanges and/ or sale of assets or undertakings, after completion of the Open Offer. The Ac | — |

## E11 — final holdings and the route of acquisition

Each ownership change states what the outgoing and the new promoter hold at the end and how the stake was acquired. Checked here against two things the reading did not decide: NSE's shareholding register (the arriving and staying promoters together should come to the promoter-and-group figure of the latest quarter, once the change is completed) and the exchange's filing categories (a route of 'open offer' should have an open-offer filing, and the reverse). A gap is expected where the latest quarter on file ends before completion.

| Company | Status | Outgoing — final | New promoter — final | Staying — final | New promoter group | NSE register (quarter) | Gap | Figure in the record | Route | Open-offer filing | Reviewed |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| **AARTIIND** | in progress | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **ALKEM** | completed | — | — | — | — | — | — | — | Reclassification | no | — |
| **ALOKINDS** | completed | not stated | not stated | — | — | — | — | — | Insolvency resolution | no | — |
| **ARE&M** | completed | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **ARVIND** | in progress | — | — | — | — | — | — | — | Reclassification | no | — |
| **ATGL** | in progress | — | 37.4% | 37.4% | 74.8% | — | — | yes | Open offer + Share purchase (buyout) | yes | — |
| **BSOFT** | in progress | — | — | — | — | — | — | — | Reclassification | no | — |
| **CEATLTD** | in progress | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **CGPOWER** | in progress | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **COFORGE** | completed | 0% | — | 70.05% | 70.05% | — | — | yes | Reclassification | yes ≠ route | — |
| **ELGIEQUIP** | in progress | — | — | — | — | — | — | — | Reclassification | no | — |
| **EPL** | completed | — | — | — | — | — | — | — | Reclassification | no | — |
| **GESHIP** | completed | not stated | — | not stated | — | 30.07% (2019-09-30) | — | — | Reclassification | no | — |
| **HCG** | completed | not stated | 29.16% | not stated | — | — | — | yes | Preferential issue + Warrants / convertibles + Open offer | yes | — |
| **HEGAM** | in progress | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **JWL** | completed | — | — | — | — | — | — | — | Reclassification | no | — |
| **KPITTECH** | completed | — | — | not stated | — | — | — | — | Reclassification | no | — |
| **LAURUSLABS** | completed | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **MRF** | in progress | — | — | — | — | — | — | — | Reclassification | no | — |
| **NAM-INDIA** | in progress | not stated | — | 53.46% | 53.46% | — | — | — | Reclassification | no | — |
| **POWERINDIA** | completed | 0% | 75% | — | 75% | — | — | yes | Parent acquired (indirect) + Open offer | yes | — |
| **TRIDENT** | in progress | — | — | — | — | — | — | — | Reclassification | no | — |
| **VIYASH** | in progress | not stated | 74% | — | 74% | — | — | yes | Share purchase (buyout) + Open offer | yes | — |
| **WELCORP** | completed | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **WELENT** | completed | not stated | — | — | — | — | — | — | Reclassification | no | — |
| **YESBANK** | in progress | not stated | — | — | — | — | — | — | Reclassification | no | — |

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
