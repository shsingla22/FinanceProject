# Management change — evaluation

*Run 2026-12-17 · window 2025-12-17 → 2026-12-17.* Each check compares the skill's list with something its own detector did not decide. An exception a person has read and explained (`evals/reviewed_exceptions.csv`) is shown with the note.

| Check | Result |
|---|---|
| E1 Coverage — management / takeover filings read | 9,415 of 9,901 (95.1%) |
| E2 Ownership vs NSE shareholding register | 65 major promoter moves; 65 carry a verdict; 2 read as no change (2 not yet reviewed) |
| E3 Open-offer filings | 7 companies; 7 read as a change in the promoters (or the same owner changing vehicle); 0 others not yet reviewed |
| E4 Call rosters | 49 seats whose listed holder changed; 31 reported; 18 not (1 not yet reviewed) |
| E5 Headlines naming a CEO / MD / CFO | 135 company-seats; 94 reported; 41 not (6 not yet reviewed) |
| E6 Management filings whose PDF gave no text | 126 at 84 companies; 1 name a seat in the headline (covered by E5) |
| E7 Hand-labelled filings (48) | mechanical flag: recall 100.0%, precision 45.8% (tp 11, fp 13, fn 0, tn 24); final list: 4 of 4 labelled changes found |
| E8 Names and quotes found in the documents | 165 of 170 MD / CEO changes, 24 of 25 ownership changes (96.9%); 11 incoming owners profiled, 11 with the quote matched; 0 judge failures |
| E9 Ownership timelines vs NSE's register | 23 of 25 read step by step; 23 with three or more dated steps; the last promoter holding the documents state agrees with the register (within two points) at 21, differs at 0 |
| E10 Listed and trading | 168 of 168 reported companies traded on NSE in the 5 sessions to 2026-12-16; 0 left out of the report as not listed; 2 companies with an ownership change have a filing that speaks of delisting (0 not yet reviewed) |
| E11 Final holdings and the route of acquisition | 24 of 25 ownership changes state the final holding of every side; 25 state the route; the new promoter group agrees with NSE's register (within two points) at 17, differs at 1; a route of 'open offer' and an open-offer filing disagree at 3; 0 companies not yet reviewed |
| E12 Share prices beside the timelines | 12 of 452 dated steps carry a price (5 are dates after the last price file, 435 others have none); no second source to compare with; 0 of 0 splits and bonuses borne out by the price on the ex-date; 0 of 25 changes have the announcement and present price (0 companies not yet reviewed) |

**Hard failures:** none.

## E1 — coverage by category

| Category | Read | No text | Failed | Skipped (size) | Other |
|---|---:|---:|---:|---:|---:|
| Acquisition | 10 | 0 | 0 | 0 | 0 |
| Agreements | 2 | 0 | 0 | 0 | 0 |
| Allotment of Securities | 2 | 0 | 0 | 0 | 0 |
| Amalgamation/Merger | 4 | 1 | 0 | 0 | 0 |
| Appointment | 1389 | 2 | 0 | 0 | 0 |
| Awarding of order(s)/contract(s) | 1 | 0 | 0 | 0 | 0 |
| Cessation | 474 | 0 | 0 | 0 | 0 |
| Change in Company Secretary/Compliance Officer | 7 | 0 | 0 | 0 | 0 |
| Change in Director(s) | 780 | 0 | 0 | 0 | 0 |
| Change in Management | 1374 | 1 | 0 | 0 | 0 |
| Corporate Insolvency Resolution Process | 1 | 0 | 0 | 0 | 0 |
| Demise | 1 | 0 | 0 | 0 | 0 |
| Disclosure of material issue | 1 | 0 | 0 | 0 | 0 |
| Disclosure under SEBI Takeover Regulations | 1079 | 360 | 0 | 0 | 0 |
| General Updates | 890 | 3 | 0 | 2 | 0 |
| Incorporation | 1 | 0 | 0 | 0 | 0 |
| Issue of Securities | 2 | 0 | 0 | 0 | 0 |
| News Verification | 0 | 0 | 93 | 0 | 0 |
| Offer for sale | 5 | 0 | 0 | 0 | 0 |
| Open Offer | 2 | 0 | 0 | 1 | 0 |
| Outcome of Board Meeting | 1162 | 8 | 0 | 1 | 0 |
| Press Release | 255 | 0 | 0 | 0 | 0 |
| Public Announcement-Open Offer | 7 | 0 | 1 | 0 | 0 |
| Record Date | 2 | 0 | 0 | 0 | 0 |
| Resignation | 509 | 1 | 0 | 0 | 0 |
| Resignation of Director/KMP/SMP | 594 | 0 | 5 | 0 | 0 |
| Resignation of Independent director | 26 | 0 | 0 | 0 | 0 |
| Retirement | 122 | 0 | 0 | 0 | 0 |
| Scheme of Arrangement | 8 | 0 | 0 | 0 | 0 |
| Shareholders meeting | 164 | 0 | 0 | 1 | 0 |
| Updates | 541 | 4 | 2 | 0 | 0 |

## E2 — every major move in the promoter holding

| Company | Promoter holding | Change | Crossed | Verdict | What the skill read | Reviewed |
|---|---|---:|---|---|---|---|
| **RBLBANK** | 0.0% (2025-09-30) → 59.88% (2026-09-30) | +59.88 | above 50%, above 25%, from nil | change_of_control | Before the deal, RBL Bank had no promoter and was widely held. On 18 June 2026, Emirates NBD Bank was allotted 60% of the bank in a preferential issue at ₹280 per share… | — |
| **SAMMAANCAP** | 0.0% (2025-09-30) → 33.32% (2026-10-30) | +33.32 | above 25%, from nil | change_of_control | Sammaan Capital had no promoter. Abu Dhabi's International Holding Company, through Avenir Investment RSC, subscribed to new shares and warrants at ₹139 and then complet… | — |
| **RBA** | 11.27% (2025-09-30) → 41.73% (2026-09-30) | +30.46 | above 25% | change_of_control | Everstone-backed QSR Asia sold its entire 9.22% stake to Inspira Global, led by the Agrawal family. Inspira Global also subscribed to new shares and warrants and ran an… | — |
| **EPL** | 26.4% (2025-09-30) → 0.0% (2026-09-30) | -26.40 | below 25%, to nil | promoter_exit | EPL's only promoter, Epsilon Bidco Pte. Ltd., sold its entire 26.37% stake through on-market trades on 1 September 2026. It then asked to be reclassified as public. The… | — |
| **SAGILITY** | 67.38% (2025-09-30) → 50.95% (2026-09-30) | -16.43 | — | stake_change_no_control_change | The promoter Sagility B.V. sold 11.96% of the company on the open market on 2026-11-19. Its holding fell from 50.95% to 38.99%. It remains the promoter, and no new promo… | — |
| **TENNIND** | 74.79% (2025-11-18) → 59.79% (2026-09-30) | -15.00 | — | stake_change_no_control_change | Tenneco's two Mauritius holding companies, the promoters, sold 15.0% of the company on the open market, disclosed on 18 August 2026. Promoter holding fell from 74.79% to… | — |
| **VMM** | 54.11% (2025-09-30) → 40.02% (2026-09-30) | -14.09 | below 50% | stake_change_no_control_change | Promoter Samayat Services LLP sold 13.97% of the company, which cut the promoter holding from 54.09% to 40.12%. It is still the promoter, and no new promoter came in. | — |
| **ASTERDM** | 40.39% (2025-09-30) → 53.79% (2026-09-30) | +13.40 | above 50% | new_co_promoter | Quality Care India Limited merged into Aster DM Healthcare under a scheme that took effect on 1 July 2026. Blackstone's BCP Asia II Topco IV received shares and became a… | — |
| **AXISCADES** | 58.08% (2025-09-30) → 44.82% (2026-09-30) | -13.26 | below 50% | stake_change_no_control_change | Jupiter Capital, the promoter holding company, sold 2.35% of the capital in July 2026 and another 10.86% in October 2026. Its stake fell from about 52.50% to 39.29%. It… | — |
| **VIYASH** | 61.43% (2025-12-16) → 49.24% (2026-09-30) | -12.19 | below 50% | stake_change_no_control_change | Two promoter entities, CA Harbor Investments and CA Hull Investments, sold 10.83% of the capital on the open market around 1 September 2026. Together they still hold 46.… | — |
| **ACMESOLAR** | 83.41% (2025-09-30) → 71.4% (2026-09-30) | -12.01 | — | stake_change_no_control_change | The promoter group's holding fell from 83.29% at 31 March 2026 to 71.48% at 4 June 2026, then 71.4% at 30 June. The filings do not say whether this was a sale or dilutio… | — |
| **BELRISE** | 73.01% (2025-09-30) → 61.15% (2026-09-30) | -11.86 | — | stake_change_no_control_change | Sumedh Tools Private Limited, a promoter-group company, sold its whole 6.56% stake in a block deal on 23 December 2025. SBI Mutual Fund bought about 5.76%. The existing… | — |
| **GABRIEL** | 55.0% (2025-09-30) → 66.29% (2026-09-30) | +11.29 | — | stake_change_no_control_change | The ANAND Group stayed in control and raised its stake from 55.0% to 66.29%. Asia Investments' automotive undertaking was demerged into Gabriel, with new shares going to… | — |
| **WHIRLPOOL** | 51.0% (2025-09-30) → 39.76% (2026-09-30) | -11.24 | below 50% | none | The promoter group's holding fell from 51.0% to 39.76% in the December 2025 quarter. Promoters filed no Reg 29 sale disclosures in the window, so the sale probably came… | — |
| **AADHARHFC** | 75.32% (2025-09-30) → 64.51% (2026-09-30) | -10.81 | — | same_owner_different_vehicle | Blackstone moved its controlling stake in Aadhar Housing Finance from its older vehicle, BCP Topco VII, to BCP Asia II Holdco VII, a Blackstone Capital Partners Asia II… | — |
| **DIACABS** | 84.02% (2025-09-30) → 74.03% (2026-09-30) | -9.99 | — | dilution_only | The company raised Rs.1,613.97 crore through a Qualified Institutions Placement. The new shares cut the promoter group's holding from 84.02% to 74.03%, which meets the m… | — |
| **THYROCARE** | 60.93% (2025-12-01) → 51.02% (2026-09-30) | -9.91 | — | same_owner_different_vehicle | Docon Technologies, Thyrocare's promoter, sold about 9.9% of the capital in August 2026. Docon was then amalgamated into its group company API Holdings under an NCLT sch… | — |
| **BIOCON** | 54.45% (2025-09-30) → 44.68% (2026-09-30) | -9.77 | below 50% | dilution_only | Biocon issued 17.13 crore new shares on a preferential basis to Mylan, Serum Institute Life Sciences, Tata Capital Growth Fund II and Activ Pine. These were paid for wit… | — |
| **JSWINFRA** | 83.62% (2025-09-30) → 73.93% (2026-09-30) | -9.69 | — | stake_change_no_control_change | JSW Infrastructure ran a qualified institutions placement to meet the minimum public shareholding rule. It combined a fresh issue of shares with an offer for sale by the… | — |
| **MPHASIS** | 40.1% (2025-09-30) → 30.53% (2026-09-30) | -9.57 | — | stake_change_no_control_change | In December 2025 the promoter, Blackstone's BCP Topco IX, sold about 9.5% of Mphasis. The holding fell from 40.1% to about 30.6%. Blackstone remains the sole promoter. I… | — |
| **PRIVISCL** | 69.89% (2025-09-30) → 60.6% (2026-09-30) | -9.29 | — | stake_change_no_control_change | Promoter Vivira Investment & Trading sold 9.29% of Privi on the open market, cutting its stake to 29.74%. SBI Mutual Fund bought 5.73% at about the same time. The promot… | — |
| **LLOYDSENGG** | 49.26% (2025-09-30) → 40.0% (2026-09-30) | -9.26 | — | stake_change_no_control_change | Three Lloyds group promoter entities sold about 7.15% of the company on the open market in February 2026. Thriveni Earthmovers, which is not a promoter, bought 7.14%. Th… | — |
| **POONAWALLA** | 63.96% (2025-09-30) → 55.09% (2026-12-04) | -8.87 | — | dilution_only | The promoter group's stake fell from 63.95% to 55.09% in two steps, in April 2026 and by December 2026. The promoters disclosed no sales or purchases, so new share issue… | — |
| **KFINTECH** | 22.89% (2025-09-30) → 14.06% (2026-09-30) | -8.83 | — | stake_change_no_control_change | General Atlantic, KFin's sole promoter, sold 8.76% of the capital on 2026-08-25. Its stake fell from about 22.8% to about 14%. It remains the promoter. Two General Atlan… | — |
| **RUBICON** | 59.99% (2025-10-15) → 51.25% (2026-09-30) | -8.74 | — | stake_change_no_control_change | On 2026-09-01 General Atlantic Singapore RR Pte. Ltd., a promoter, sold 8.45% of Rubicon Research. It kept 27.34% and remains a promoter. The promoter group's holding fe… | — |
| **JSWDULUX** | 69.76% (2025-09-30) → 61.2% (2026-09-30) | -8.56 | — | change_of_control | JSW Paints bought 60.76% from AkzoNobel's two subsidiaries under a share purchase agreement and 0.44% in an open offer, taking 61.2%. It became the sole promoter on 10 D… | — |
| **ELECTCAST** | 46.21% (2025-09-30) → 54.53% (2026-09-30) | +8.32 | above 50% | stake_change_no_control_change | The existing promoter group bought more shares on the open market. Electrosteel Thermal Coal bought 3.32% in a bulk deal in March 2026, and Wilcox Merchants with persons… | — |
| **CENTRALBK** | 89.27% (2025-09-30) → 81.19% (2026-09-30) | -8.08 | — | stake_change_no_control_change | The Government of India, the bank's only promoter, cut its stake from 89.27% to 81.19%, a fall of 8.08 points. Its Reg 29 disclosures call this a sale and give the route… | — |
| **RELIGARE** | 25.83% (2025-09-30) → 33.55% (2026-11-24) | +7.72 | — | stake_change_no_control_change | The Burman family, which became Religare's promoter in February 2025, raised its stake from 26.27% to 33.55%. It did this by converting preferential warrants at ₹235 and… | — |
| **TORNTPHARM** | 68.31% (2025-09-30) → 60.78% (2026-09-30) | -7.53 | — | dilution_only | The promoter group's holding fell from 68.31% to 60.78% in a shareholding pattern dated 2026-07-20, filed outside the normal quarter-end cycle. That points to new shares… | — |
| **VIPIND** | 49.73% (2025-09-30) → 42.35% (2026-09-30) | -7.38 | — | new_co_promoter | Multiples Private Equity took control of V.I.P. Industries from the Piramal family. It bought shares from the Piramal promoter entities and made an open offer. The last… | — |
| **AWL** | 63.94% (2025-09-30) → 56.94% (2026-09-30) | -7.00 | — | promoter_exit | The Adani Group, which had jointly controlled AWL with Wilmar, sold its entire 20% stake. It sold 13% to Wilmar's Lence and 7% in a bulk deal, then asked to be reclassif… | — |
| **DOMS** | 70.39% (2025-09-30) → 63.39% (2026-09-30) | -7.00 | — | stake_change_no_control_change | Co-promoter F.I.L.A. Fabbrica Italiana Lapis Ed Affini S.p.A. sold 7% of DOMS on 2026-06-22, cutting its stake to 19.01%. It remains a promoter, and the promoter group s… | — |
| **NETWEB** | 71.0% (2025-09-30) → 64.16% (2026-09-30) | -6.84 | — | stake_change_no_control_change | In February 2026 the four Lodha family promoters sold about 3.65% of Netweb on the open market. Promoter group holding fell from 71.0% to 66.98%, and to 64.16% by Septem… | — |
| **BLUEJET** | 79.81% (2025-09-30) → 73.15% (2026-09-30) | -6.66 | — | stake_change_no_control_change | The promoter group's holding fell from 79.81% to 73.15% in the shareholding pattern dated 2026-07-09. No filing explains the reduction. No promoter left or arrived, and… | — |
| **LICI** | 96.5% (2025-09-30) → 90.0% (2026-09-30) | -6.50 | — | stake_change_no_control_change | The President of India, acting through the Ministry of Finance, sold 6.5% of LIC's capital. The Government's holding fell from 96.5% to 90.0%. The Government remains the… | — |
| **PNGJL** | 83.11% (2025-09-30) → 76.62% (2026-09-30) | -6.49 | — | dilution_only | The promoter group's holding fell from 83.11% to 76.62% between 30 June and 4 August 2026. The off-quarter shareholding filing suggests new shares were issued, likely a… | — |
| **MANAPPURAM** | 35.25% (2025-09-30) → 41.66% (2026-09-30) | +6.41 | — | new_co_promoter | Bain Capital affiliates subscribed to new shares and warrants at ₹236 and made a mandatory open offer, in which no shares were tendered. On 21 April 2026 they became pro… | — |
| **CRAFTSMAN** | 48.7% (2025-09-30) → 42.41% (2026-09-30) | -6.29 | — | stake_change_no_control_change | Promoter, Chairman and Managing Director Srinivasan Ravi sold 2.01% on the open market in June 2026 and kept 38.14%. The 4.27% held by S. Murali, a promoter-group member… | — |
| **GLAND** | 51.83% (2025-09-30) → 45.75% (2026-09-30) | -6.08 | below 50% | stake_change_no_control_change | Fosun Pharma Industrial Pte. Ltd., the promoter, sold 6% of Gland Pharma on the open market in September 2026. It still holds about 45.76% and remains the promoter. No n… | — |
| **NHPC** | 67.4% (2025-09-30) → 61.39% (2026-09-30) | -6.01 | — | stake_change_no_control_change | The Government of India, through the President of India and the Ministry of Power, sold about 6.01% of NHPC. Its holding fell from 67.4% to 61.39%. The Government remain… | — |
| **HINDCOPPER** | 66.14% (2025-09-30) → 60.14% (2026-09-30) | -6.00 | — | stake_change_no_control_change | The promoter's stake fell from 66.14% to 60.14% between 30 June and 30 September 2026. The filings do not say how. No promoter left and none arrived, so the Government s… | — |
| **SKYGOLD** | 51.74% (2025-09-30) → 45.79% (2026-12-08) | -5.95 | below 50% | stake_change_no_control_change | The promoter group's holding fell from 51.74% to 45.79% in the shareholding pattern dated 8 December 2026. The total share count did not change, so the promoters sold sh… | — |
| **YATHARTH** | 61.64% (2025-09-30) → 55.8% (2026-09-30) | -5.84 | — | none | No ownership change is shown in the window. Promoter holding stayed at 55.8% from December 2025 to September 2026. The earlier fall from 61.64% came by 31 December 2025,… | — |
| **PREMIERENE** | 63.94% (2025-09-30) → 58.49% (2026-09-30) | -5.45 | — | stake_change_no_control_change | Promoter Surenderpal Singh Saluja sold 5.33% of the capital on the open market in May 2026. The promoter group's holding fell from 63.94% to 58.49%. The same promoters s… | — |
| **HOMEFIRST** | 12.39% (2025-09-30) → 6.97% (2026-09-30) | -5.42 | — | stake_change_no_control_change | The two promoters, Aether (Mauritius) Ltd and True North Fund V LLP, sold 5.34% of the capital on the open market in March 2026. Both are still listed as promoters, and… | — |
| **CPPLUS** | 77.12% (2025-09-30) → 71.8% (2026-09-30) | -5.32 | — | within_promoter_family | Promoter Aditya Khemka moved 13.62% of the company's capital to the Aditya Khemka Business Family Trust and to family members by inter-se transfer. Separately, other fam… | — |
| **IIFLCAPS** | 30.98% (2025-09-30) → 25.8% (2026-11-04) | -5.18 | — | new_co_promoter | Fairfax, already a 27.18% non-promoter shareholder through FIH Mauritius, bought new shares, made an open offer and bought shares from the existing promoters. It took co… | — |
| **JAMNAAUTO** | 49.94% (2025-09-30) → 44.81% (2026-09-30) | -5.13 | — | stake_change_no_control_change | Two Jauhar family promoters, Ranadeep Singh Jauhar and Pradeep Singh Jauhar, each sold 2.49% of the capital on 2026-09-25. The promoter group's holding fell from 49.84%… | Read 2026-12-03 (year to 2022-11-27): the Jauhar family held about 50% throughout; a gift inside the family and a pending transmission. |
| **KRN** | 70.79% (2025-09-30) → 65.69% (2026-09-30) | -5.10 | — | stake_change_no_control_change | KRN issued 33,01,886 shares in a QIP at ₹1,060, which diluted the promoter group from 70.79% to 67.22%. The promoters then sold about 1.5% after saying they would sell u… | — |
| **SHRIRAMFIN** | 25.39% (2025-09-30) → 20.3% (2026-09-30) | -5.09 | below 25% | dilution_only | Shriram Finance issued new shares to MUFG Bank through a preferential allotment, giving MUFG 20.02%. MUFG is not classified as a promoter. The promoters sold nothing, an… | — |
| **BHEL** | 63.17% (2025-09-30) → 58.17% (2026-09-30) | -5.00 | — | stake_change_no_control_change | The Government of India, through the Ministry of Heavy Industries, sold 5% of BHEL's capital. Its stake fell from 63.17% to 58.17%. It remains the sole promoter and stil… | — |
| **GICRE** | 82.4% (2025-09-30) → 77.4% (2026-09-30) | -5.00 | — | stake_change_no_control_change | The Government of India, the promoter, sold 5% of GICRE's capital, as disclosed on 2026-06-19. Its holding fell from 82.4% to 77.4%. It remains the sole promoter and the… | — |
| **JSFB** | 21.87% (2025-09-30) → 16.87% (2026-09-30) | -5.00 | — | stake_change_no_control_change | Promoter Jana Holdings agreed on 18 May 2026 to sell about 4.9% of the bank to TVS Motor Company under a share purchase agreement. The sale completed by June 2026. Jana… | — |
| **SKIPPER** | 66.48% (2025-09-30) → 61.48% (2026-09-30) | -5.00 | — | dilution_only | Skipper issued 92,23,402 new shares by preferential allotment. The promoter group's share of the capital fell from 66.5% to 61.48% while it held the same number of share… | — |
| **CAPILLARY** | 52.16% (2025-11-20) → 47.23% (2026-09-30) | -4.93 | below 50% | stake_change_no_control_change | The promoter Capillary Technologies International Pte Ltd sold 4.14% of the capital in August 2026 and kept 44.78%. The promoter group's holding fell from 51.45% to 47.2… | — |
| **GODREJPROP** | 47.05% (2025-09-30) → 51.66% (2026-09-30) | +4.61 | above 50% | stake_change_no_control_change | The promoter group's holding rose from 47.17% to 51.66% in the March 2026 quarter. Part of the rise came from open-market purchases by Anamudi Real Estates LLP. No promo… | — |
| **GMRP&UI** | 50.56% (2025-09-30) → 46.53% (2026-09-30) | -4.03 | below 50% | same_owner_different_vehicle | GMR Enterprises Private Limited, a promoter, moved 7,45,56,604 shares, about 9.55% of the capital, to its subsidiary GMR Estate Management Private Limited by an inter-se… | — |
| **JIOFIN** | 47.12% (2025-09-30) → 50.98% (2026-10-30) | +3.86 | above 50% | stake_change_no_control_change | Two existing promoter-group companies, Jamnagar Utilities & Power and Sikka Ports & Terminals, received more shares in April and again in October–November 2026, the seco… | — |
| **JKPAPER** | 49.63% (2025-09-30) → 52.94% (2026-09-30) | +3.31 | above 50% | within_promoter_family | Singhania family entities moved stakes among themselves. JK Credit took 5.54% and Accurate Finman 1.03% in March 2026, and promoter holding rose to 52.94%. Pranav Hari S… | — |
| **KPIGREEN** | 48.67% (2025-09-30) → 51.86% (2026-12-02) | +3.19 | above 50% | stake_change_no_control_change | The promoter group's holding rose from 49.25% to 51.86% over the year. One promoter entity, Quyosh Energia, filed an acquisition disclosure. No promoter left and no new… | — |
| **NEOGEN** | 51.23% (2025-09-30) → 48.31% (2026-09-30) | -2.92 | below 50% | same_owner_different_vehicle | On 31 December 2025, with a SEBI exemption, Kanani promoters gifted 31.9% of the company to three Kanani family trusts. In April 2026, Cadamba, a company owned by Dr. Ha… | — |
| **APOLLO** | 52.41% (2025-11-26) → 49.98% (2026-09-30) | -2.43 | below 50% | dilution_only | The promoter group's stake slipped from 52.41% to 49.98% as Apollo converted warrants and planned a preferential issue. The Baddam promoter family stayed in control. Apo… | — |
| **BLACKBUCK** | 27.19% (2025-09-30) → 24.99% (2026-09-30) | -2.20 | below 25% | stake_change_no_control_change | Co-founders Rajesh Kumar Naidu Yabaji and Ramasubramanian Balasubramaniam sold small stakes on the open market in December 2025. Promoter-group holding fell from 27.19%… | — |
| **ALKEM** | 51.2% (2025-09-30) → 49.7% (2026-09-30) | -1.50 | below 50% | stake_change_no_control_change | Two promoter-group holders, Jayanti Sinha and the Samprada & Nanhamati Singh Family Trust, sold shares in bulk deals. The promoter group's holding fell from 51.2% to 49.… | — |

## E3 — open-offer filings not read as a change of control

None.

## E4 — a seat whose holder differs between the calls, not reported

| Company | Seat | Earlier call lists | Later call lists | Calls | The skill | Reviewed |
|---|---|---|---|---|---|---|
| **AVALON** | MD | kunhamed bicha | bicha for the initial remarks | Nov 2025 → May 2026 | dropped: not a change: re-appointment | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **AXISCADES** | MD | s rn | sampath ravinarayanan | Jun 2026 → Jun 2026 | judge read, no change | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **EXIDEIND** | CEO | pravin saraf | from exide industries, manoj kumar agarwal | Feb 2026 → May 2026 | dropped: not a change: division or subsidiary seat | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **EXIDEIND** | MD | pravin saraf | from exide industries, manoj kumar agarwal | Feb 2026 → May 2026 | dropped: not a change: division or subsidiary seat | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **FORTIS** | CEO | anand k, ashutosh raghuvanshi | from agilus, vivek goyal from agilus | Nov 2025 → May 2026 | dropped: not a change: re-appointment | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **FORTIS** | MD | ashutosh raghuvanshi | anand k | Nov 2025 → May 2026 | dropped: not a change: re-appointment | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **KIMS** | CEO | d r nitish shetty, hospital d r nitish shetty, nitish shetty | abhinay bollineni | Feb 2026 → May 2026 | dropped: not a change: re-appointment | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **LEMONTREE** | CEO | neelendra singh | saurabh shatdal | Nov 2025 → Jun 2026 | dropped: not a change: not the chief executive: Neelendra Singh has been Managing Director since 2025-10-01 (filing of 2025-09-26). Keswani's move from executive to non-executive Chairman was announced in the period but takes effect on 2027-04-01, and it leaves the MD seat unchanged | Read 2026-11-26: Kapil Sharma signs as Executive Director & CFO in filings of September to November 2026; the roster picked another person. |
| **LODHA** | CEO | abhishek lodha, sanjay chauhan, tikam jain | prashant bindal | Nov 2025 → Jul 2026 | judge read, no change | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **NH** | MD | anesh shetty | emmanuel rupert | Nov 2025 → Feb 2026 | dropped: not a change: other: the same person, Emmanuel Rupert, holds the seat in every filing from 2026-02-13 to 2026-11-04. The only resolution about him revises his pay for the remaining tenure; it does not appoint, re-designate or replace him. The call-transcript cross-check (MD: anesh shetty in the Nov 2025 call, emmanuel rupert in the Feb 2026 call) is not supported by any filing here. None of these documents states an appointment or a departure in the seat. | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **PCBL** | MD | kaushik roy | nilesh koul | Oct 2025 → May 2026 | dropped: not a change: other: outside the period. The resignation and the appointment both took effect on 2025-11-03, and shareholders approved the appointment on 2025-12-11. Both dates are before 2025-12-17. No CEO/MD or CFO change is filed between 2025-12-17 and 2026-12-17. | Read 2026-11-26: the Managing Director changed on 3 November 2025 (filing of that date), before the window; the December 2025 filing is the shareholders' approval of it. |
| **PPLPHARMA** | CEO | jagdeep mallareddy, jairam sridharan, yesh nadkarni | peter deyoung | Oct 2025 → Jul 2026 | dropped: not a change: re-appointment | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **PRAJIND** | MD | ashish gaikwad | sachin raole | Mar 2026 → Jun 2026 | dropped: not a change: deputy or joint seat | Read 2026-11-26: the CFO was made Joint Managing Director & CFO; the Managing Director continues. |
| **REDINGTON** | CEO | v s hariharan | cem borhan, ramesh natarajan | Nov 2025 → Jun 2026 | dropped: not a change: division or subsidiary seat | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **SBIN** | MD | rana ashutosh kumar singh, vinay m tonse | ram a mohan rao amara, ravi ranjan | Nov 2025 → May 2026 | dropped: not a change: re-appointment | Read 2026-11-26: one of several Managing Directors under the Chairman. |
| **SUBROS** | CEO | from sub | parmod kumar duggal | Nov 2025 → May 2026 | judge read, no change | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **TRIVENI** | CEO | rajiv rajpal | sameer sinha, suresh taneja | Nov 2025 → Jun 2026 | dropped: not a change: not this company | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **VIYASH** | MD | rajaram narayanan | hari babu, haribabu b | Nov 2025 → Jun 2026 | dropped: not a change: other: took effect 2025-12-16, one day before the period begins (2025-12-17); the postal ballot passed on 2026-03-12 only gave shareholder approval to an appointment already in effect, and the 2026 AGM item is a retire-by-rotation re-appointment | — |

## E5 — a headline names a seat, no change reported

| Company | Seat | Date | Headline | The skill | Reviewed |
|---|---|---|---|---|---|
| **ABFRL** | CEO/MD | 2026-03-24 | [Aditya Birla Fashion and Retail Limited has informed the Exchange regarding Appointment of Mr Suraj Bahirwani as CEO (D…](https://nsearchives.nseindia.com/corporate/ABFRL_24032026131435_ABFRL_SE_Change_in_Management.pdf) | CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **AFFLE** | CEO/MD | 2026-01-02 | [Affle 3i Limited has informed the Exchange regarding Appointment of Mr Sameer Sondhi as as Chief Executive Officer, Nor…](https://nsearchives.nseindia.com/corporate/AFFLE_02012026110310_Appointment_as_senior_management_Sameer_Sondhi.pdf) | CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **AMBUJACEM** | CEO/MD | 2026-01-30 | [Ambuja Cements Limited has informed the Exchange regarding Cessation of Mr. Ajay Kapur as Managing Director of the Comp…](https://nsearchives.nseindia.com/corporate/AMBUJACEM_30012026144049_ACL_Outcome.pdf) | CFO: before the window (2025-11-22); MD: not a change: other: Ajay Kapur held the Managing Director title, but the company's chief executive is Vinod… | — |
| **ASHAPURMIN** | CEO/MD | 2026-02-05 | [Ashapura Minechem Limited has informed the Exchange regarding Appointment of Mr HEMUL SHAH as Executive Director & CEO…](https://nsearchives.nseindia.com/corporate/ASHAPURMIN_05022026203138_Outcome05022026.pdf) | CEO: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **ASKAUTOLTD** | CEO/MD | 2026-12-11 | [Please find enclosed intimation of appointment of Mr. Umesh Arora as Chief of Staff to the office of Chairman and Manag…](https://nsearchives.nseindia.in/corporate/8448091598_11122026142146_stxintimation11122026sd.pdf) | CMD: not a change: other senior management | — |
| **BAJAJELEC** | CEO/MD | 2026-10-28 | [Bajaj Electricals Limited has informed the Exchange regarding Appointment of Mr. Sanjay Sachdeva as Managing Director &…](https://nsearchives.nseindia.com/corporate/BAJAJELEC_28102026145908_SEIntimationOutcome.pdf) | Executive Chairman: not a change: not the chief executive; MD & CEO: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **BERGEPAINT** | CEO/MD | 2026-08-12 | [Berger Paints (I) Limited has informed the Exchange regarding Appointment of Mr Abhijit Roy as Managing Director & CEO…](https://nsearchives.nseindia.com/corporate/PAINTBERGE_12082026201424_Re-appointmentofMrRoy.pdf) | MD & CEO: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **BLS** | CEO/MD | 2026-08-07 | [BLS International Services Limited has informed the Exchange regarding Appointment of Mr Shikhar Aggarwal as Managing D…](https://nsearchives.nseindia.com/corporate/BLS_07082026195810_Final_Outcome_07082026_signed.pdf) | MD: not a change: deputy or joint seat | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **BRITANNIA** | CEO/MD | 2026-02-12 | [Pursuant to Regulation 30 read with Clause 12 of Para A of Part A of Schedule III of the SEBI Listing Regulations, 2015…](https://nsearchives.nseindia.com/corporate/BRITANNIA1_12022026002614_Intimation_Signed.pdf) | CFO: not a change: re-appointment; MD & CEO: not a change: deputy or joint seat; MD & CEO: not a change: other: Rakshit Hargave took the seat on 2025… | — |
| **CAMS** | CEO/MD | 2026-02-25 | [Computer Age Management Services Limited has informed the Exchange regarding a press release dated February 25, 2026, t…](https://nsearchives.nseindia.com/corporate/Jaiganesh_25022026164318_CAMS_Press_Release.pdf) | CEO: not a change: division or subsidiary seat; CEO: not a change: not this company; MD: not a change: re-appointment | Read 2026-11-26: a press release about MF Central, a joint venture — not the company's own seat. |
| **COALINDIA** | CEO/MD | 2025-12-26 | [Coal India Limited has informed the Exchange regarding Appointment of Mr B.Sairam as Chief Executive Officer of the com…](https://nsearchives.nseindia.com/corporate/COALINDIA_26122025141308_NSECEO.pdf) | CEO: not a change: same person, new title; CMD: not a change: other: shareholders at the 2026-08-31 AGM approved the appointment B. Sairam already he… | — |
| **CRISIL** | CEO/MD | 2026-02-13 | [CRISIL Limited has informed the Exchange regarding Appointment of Mr. Amish Mehta as Managing Director of the company w…](https://nsearchives.nseindia.com/corporate/CRISIL_13022026184248_SignedBSENSE_V1.pdf) | MD & CEO: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **EICHERMOT** | CEO/MD | 2026-03-10 | [Eicher Motors Limited has informed the Exchange about General Updates on VE Commercial Vehicles Ltd appoints B Srinivas…](https://nsearchives.nseindia.com/corporate/rahulrathore_royalenfield_com_10032026181624_EML_VECV_Intimation_Final_Signed.pdf) | Executive Chairman: not a change: not the chief executive; MD & CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is at VE Commercial Vehicles, a joint venture. |
| **FORTIS** | CEO/MD | 2026-07-08 | [Fortis Healthcare Limited has informed the Exchange regarding Appointment of Dr. Ashutosh Raghuvanshi as Managing Direc…](https://nsearchives.nseindia.com/corporate/FORTIS_08072026144456_OUTCOMEOFBM.pdf) | MD & CEO: not a change: division or subsidiary seat; MD & CEO: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **GRASIM** | CEO/MD | 2026-01-16 | [Appointment of Mr. Sachin Sahay as Chief Executive Officer of Birla Opus Paints, and as Senior Management Personnel of…](https://nsearchives.nseindia.com/corporate/GRASIM_16012026112645_SEIntimation_ChangeinSMP_16012026.pdf) | CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **HDFCLIFE** | CEO/MD | 2026-04-21 | [HDFC Life Insurance Company Limited has informed the Exchange regarding Appointment of Ms Vibha Padalkar as Managing Di…](https://nsearchives.nseindia.com/corporate/PRASAD_21042026195755_BMoutcome.pdf) | MD & CEO: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **JUBLPHARMA** | CEO/MD | 2026-05-22 | [Jubilant Pharmova Limited has informed the Exchange regarding Appointment of Mr. Priyavrat Bhartia as Managing Director…](https://nsearchives.nseindia.com/corporate/JUBLPHARMA_22052026145717_MDJMDSIGNED.pdf) | MD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **KFINTECH** | CEO/MD | 2026-02-25 | [KFin Technologies Limited has informed the Exchange regarding a press release dated February 25, 2026, titled "MF Centr…](https://nsearchives.nseindia.com/corporate/KFINTECHNSE_25022026160728_Intimation.pdf) | CEO: not a change: not the chief executive; CEO: not a change: not this company | Read 2026-11-26: a press release about MF Central, a joint venture — not the company's own seat. |
| **KIRLOSBROS** | CEO/MD | 2026-12-09 | [Kirloskar Brothers Limited has informed the Exchange regarding Appointment of Mr Sanjay C. Kirloskar as Chairman & Mana…](https://nsearchives.nseindia.in/corporate/KIRLOSBROS_09122026215839_Outcome_of_BM-Re-appointment_of_SCK_as_MD_signed.pdf) | MD: not a change: deputy or joint seat | — |
| **LICI** | CEO/MD | 2025-12-31 | [Life Insurance Corporation of India has informed the Exchange about Superannuation of Shri Sat Pal Bhanoo, Managing Dir…](https://nsearchives.nseindia.com/corporate/LIC_BOARD_31122025161345_Cessation_MD.pdf) | MD & CEO: not a change: division or subsidiary seat; MD: not a change: not the chief executive | Read 2026-11-26: one of several Managing Directors serving under the chief executive (LIC's CEO & MD, SBI's Chairman). |
| **LTF** | CEO/MD | 2026-11-28 | [L&T Finance Limited has informed the Exchange regarding Cessation of Mr. Jinesh Shah as Chief Executive Urban Secured A…](https://nsearchives.nseindia.in/corporate/ltfinance_28112026120351_NSEBSEINTIMATION.pdf) | CFO: not a change: same person, new title | — |
| **MANYAVAR** | CEO/MD | 2026-07-25 | [Vedant Fashions Limited has informed the Exchange regarding Appointment of Mr. Ravi Modi as Chairman & Managing Directo…](https://nsearchives.nseindia.com/corporate/MANYAVAR_25072026190133_OutcomeofBM25072026FinalSigned.pdf) | CMD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **OSWALPUMPS** | CEO/MD | 2026-08-08 | [Oswal Pumps Limited has informed the Exchange regarding Appointment of Mr Vivek Gupta as Chairman & Managing Director o…](https://nsearchives.nseindia.com/corporate/OSWALPUMPS_08082026194624_SELetterReAppVGAppCFOOPL08082026.pdf) | CMD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **PARADEEP** | CEO/MD | 2026-02-02 | [Paradeep Phosphates Limited has informed the Exchange regarding Appointment of Mr N Suresh Krishnan as Managing Directo…](https://nsearchives.nseindia.com/corporate/PPLTD_02022026190907_Outcome02022026.pdf) | MD: not a change: deputy or joint seat; MD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **PRICOLLTD** | CEO/MD | 2026-05-14 | [Pricol Limited has informed the Exchange regarding Appointment of Mr.Vikram Mohan as Chairman & Managing Director of th…](https://nsearchives.nseindia.com/corporate/PRICOLLTD_14052026201017_sedisclosure.pdf) | CMD: not a change: same person, new title | Read 2026-11-26: the Managing Director became Chairman & Managing Director; he already held the MD seat. |
| **PRSMJOHNSN** | CEO/MD | 2026-03-02 | [Prism Johnson Limited has informed the Exchange regarding appointment of Mr. Sanjaykumar Shivajee Roy as an Additional…](https://nsearchives.nseindia.com/corporate/PRSMJOHNSN_02032026082607_SEIntimationApptOfSanjayRoy.pdf) | CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **PURVA** | CEO/MD | 2026-02-12 | [Puravankara Limited has informed the Exchange regarding Appointment of Mr Ashish Ravi Puravankara as Managing Director…](https://nsearchives.nseindia.com/corporate/PURVA_12022026183646_SEINTIMATIONsd.pdf) | MD: not a change: re-appointment | Read 2026-11-26: two headlines: (1) re-appointment of the same Managing Director; (2) the headline says Chief Financial Officer but the filing text appoints Mr. Amit Narain Ahuja as Chief Risk Officer — the exchange headline is wrong. |
| **RATEGAIN** | CEO/MD | 2026-07-31 | [Rategain Travel Technologies Limited has informed the Exchange regarding Appointment of Mr. Bhanu Chopra as Chairman &…](https://nsearchives.nseindia.com/corporate/RATEGAIN_31072026112239_RG_Outcome_Reappointment.pdf) | judge read, no change | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **RAYMOND** | CEO/MD | 2026-07-06 | [Raymond Limited has informed the Exchange regarding a press release dated July 06, 2026, titled "Raymond Limited Appoin…](https://nsearchives.nseindia.in/corporate/RAYMOND_06072026113315_RLSEintimationPRsigned.pdf) | CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **RELAXO** | CEO/MD | 2026-03-26 | [Relaxo Footwears Limited has informed the Exchange regarding Outcome of Board Meeting - Appointment of Co-Chief Executi…](https://nsearchives.nseindia.com/corporate/RELAXO_26032026180044_Signed_STX_Intimation_-_Restructuring.pdf) | CEO: not a change: deputy or joint seat | Read 2026-12-02: two promoter-family executives were re-designated Co-Chief Executive Officers from 1 April 2026; a joint seat, no outgoing chief executive named; the report lists a company's single chief executive. |
| **RKFORGE** | CEO/MD | 2026-05-01 | [Ramkrishna Forgings Limited has informed the Exchange regarding Appointment of Mr Mr. Naresh Jalan as Managing Director…](https://nsearchives.nseindia.com/corporate/RKFORGE_01052026175232_BMOutcom1May26.pdf) | MD: not a change: deputy or joint seat; MD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **SAFARI** | CEO/MD | 2026-02-10 | [Safari Industries (India) Limited has informed the Exchange regarding Appointment of Mr. Sudhir Jatia as Chairman & Man…](https://nsearchives.nseindia.com/corporate/SAFARI_10022026143542_BMOUTCOMEOTHERMATTERS.pdf) | CMD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **SANOFI** | CEO/MD | 2026-04-02 | [Sanofi India Limited has informed the Exchange regarding 'Intimation Regarding Receipt Of Central Government Approval F…](https://nsearchives.nseindia.in/corporate/COSECSANOFI_02042026195933_Intimation_-Approval_Signed.pdf) | MD: not a change: other: Deepak Arora took the seat on 2025-10-27, before the period; the 2026-04-02 filing only reports the Central Government's app… | Read 2026-11-26: the filing only reports government approval for an appointment that took effect before the window. |
| **SBIN** | CEO/MD | 2026-01-28 | [State Bank of India has informed the Exchange about Assumption of Charge by Shri Ashwini Kumar Tewari, Managing Directo…](https://nsearchives.nseindia.com/corporate/SBIN_28012026113842_BSE_NSE_AKT_28012026.pdf) | MD: not a change: re-appointment | Read 2026-11-26: one of several Managing Directors serving under the chief executive (LIC's CEO & MD, SBI's Chairman). |
| **SOBHA** | CEO/MD | 2026-05-04 | [Sobha Limited has informed the Exchange regarding Appointment of Mr. Jagadish Nangineni as Managing Director of the com…](https://nsearchives.nseindia.com/corporate/SOBHA_04052026175724_SOBHA_Outcome_of_BM_Q4_FY2026.pdf) | MD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **STLTECH** | CEO/MD | 2026-04-29 | [Sterlite Technologies Limited has informed the Exchange regarding Appointment of Mr Ankit Agarwal as Managing Director…](https://nsearchives.nseindia.com/corporate/STLTECH_29042026140807_SEintimationAppointmentsigned.pdf) | MD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **UNOMINDA** | CEO/MD | 2026-04-19 | [UNO Minda Limited has informed the Exchange regarding Appointment of Mr Vivek Shripad Joshi as CEO-LPS Domain of the co…](https://nsearchives.nseindia.com/corporate/MINDAIND1_19042026150053_Outcome_SMP_App_VivekJoshi.pdf) | CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **V2RETAIL** | CEO/MD | 2026-05-28 | [V2 Retail Limited has informed the Exchange regarding Appointment of Mr Ram Chandra Agarwal as Chairman & Managing Dire…](https://nsearchives.nseindia.com/corporate/V2RETAIL_28052026190338_Covering_MD_Appointment.pdf) | CMD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **VGUARD** | CEO/MD | 2026-07-29 | [V-Guard Industries Limited has informed the Exchange regarding Appointment of Mr Mithun K Chittilappilly as Chairman &…](https://nsearchives.nseindia.com/corporate/VGUARD4321_29072026133228_OutcomeIntimation.pdf) | CMD: not a change: same person, new title; MD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **WELENT** | CEO/MD | 2026-05-14 | [Welspun Enterprises Limited has informed the Exchange regarding Appointment of Mr Sandeep Garg as Managing Director of…](https://nsearchives.nseindia.com/corporate/WELENT_14052026204256_Upload.pdf) | CFO: not a change: division or subsidiary seat; MD: not a change: same person, new title | Read 2026-11-26: the same Managing Director given an added interim role; the other seats named are divisions. |
| **WIPRO** | CEO/MD | 2026-04-01 | [Wipro Limited has informed the Exchange regarding Resignation of Ms Suzanne Dann as Chief Executive Officer for America…](https://nsearchives.nseindia.com/corporate/Wipro_Secretarial_01042026174222_Reg30SEIntimation.pdf) | CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |

## E8 — reported changes whose name or quote was not matched

| Company | Seat | Names in documents | Quote in documents | Quote |
|---|---|---|---|---|
| **IGL** | MD | True | True | This is inform that Shri Kumar Shanker (DIN: 09533240) has been nominated by Promoter Company i.e. GAIL (India) Limited (GAIL) as Managing… |
| **SBFC** | MD & CEO | True | True | The Board of Directors has named Mr. Mahesh Dayani, currently the Executive Director, as the next MD & CEO with effect from April 01, 2026. |
| **STARCEMENT** | MD & CEO | True | True | In terms of recommendation of the Nomination & Remuneration Committee, the Board of Directors of the Company, has approved the change in de… |
| **SUMICHEM** | MD | True | True | At the Meeting of the Board of Directors of the Company held today i.e. on 26th May, 2026, the Board has decided to promote Dr. Suresh Rama… |
| **TRANSRAILL** | MD & CEO | True | True | Mr. Randeep Narang (DIN: 07269818) will complete his tenure as Managing Director & CEO of the Company with effect from close of business ho… |
| **JPPOWER** | ownership | True | False | 24% voting right earlier held by JAL shall stand transferred to APL. |

## E9 — the ownership timelines

The reading is shown the register's quarter-end figures, so agreement here confirms that each timeline arrives at the exchange's end point; it is not an independent proof of every step. The steps themselves carry their source filing.

| Company | Legs | Dated steps read | Shown in the report | Exchange rows | Last promoter holding in the documents | NSE register (latest) | Gap | Reviewed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **ANTHEM** | 0 | 0 | 0 | 3 | — | 71.4% | — | — |
| **APLAPOLLO** | 5 | 11 | 7 | 3 | — | 28.18% | — | — |
| **ASTERDM** | 1 | 7 | 4 | 4 | 53.79% | 53.79% | 0.0 | — |
| **AVALON** | 2 | 5 | 2 | 5 | 40.35% | 40.35% | 0.0 | — |
| **AWL** | 3 | 11 | 6 | 6 | 56.94% | 56.94% | 0.0 | — |
| **CASTROLIND** | 3 | 16 | 6 | 3 | 51% | 51% | 0.0 | — |
| **EDELWEISS** | 2 | 7 | 3 | 9 | 31.54% | 31.54% | 0.0 | — |
| **EPL** | 2 | 5 | 3 | 7 | 0% | 0% | 0.0 | — |
| **IIFLCAPS** | 5 | 25 | 13 | 12 | 25.8% | 25.8% | 0.0 | — |
| **INDIASHLTR** | 2 | 15 | 7 | 5 | 45.91% | 45.91% | 0.0 | — |
| **INFY** | 1 | 9 | 6 | 4 | 13.9% | 13.9% | 0.0 | — |
| **JPPOWER** | 1 | 7 | 6 | 2 | 24% | 24% | 0.0 | — |
| **JSWDULUX** | 5 | 24 | 12 | 2 | 61.2% | 61.2% | 0.0 | — |
| **KPITTECH** | 1 | 8 | 5 | 3 | 38.6% | 38.6% | 0.0 | — |
| **MANAPPURAM** | 3 | 34 | 7 | 3 | 41.66% | 41.66% | 0.0 | — |
| **RBA** | 5 | 26 | 12 | 4 | 41.73% | 41.73% | 0.0 | — |
| **RBLBANK** | 3 | 25 | 13 | 5 | 59.88% | 59.88% | 0.0 | — |
| **RKFORGE** | 2 | 15 | 7 | 8 | 40.93% | 40.93% | 0.0 | — |
| **SAMMAANCAP** | 4 | 29 | 13 | 5 | 33.32% | 33.32% | 0.0 | — |
| **SHAILY** | 0 | 0 | 0 | 6 | — | 41.09% | — | — |
| **SHILPAMED** | 2 | 9 | 3 | 2 | 40.13% | 40.13% | 0.0 | — |
| **SIEMENS** | 3 | 3 | 2 | 3 | 75% | 75% | 0.0 | — |
| **STARCEMENT** | 1 | 3 | 1 | 4 | — | 58.11% | — | — |
| **SUNPHARMA** | 1 | 10 | 5 | 2 | 52.68% | 52.68% | 0.0 | — |
| **VIPIND** | 4 | 23 | 10 | 13 | 42.35% | 42.35% | 0.0 | — |

## E10 — listed and trading

The report lists only companies still listed and trading. The test is the exchange's own daily price files — a share with no trade in the last sessions (under its own symbol or the one its ISIN carries now) is left out — and the ownership documents, when the change itself takes the company off the exchange. Below, independently of that reading, every company with an ownership change whose filings speak of delisting: the passage is very often about ANOTHER company (a parent in insolvency, a subsidiary), which is why each is read.

**Left out of the report:** none.

| Company | Filings | Read as | In the report | Latest passage | Reviewed |
|---|---:|---|---|---|---|
| **JPPOWER** | 1 | not stated | yes | llows: i. As an integral part of the Approved Resolution Plan, the securities of the Corporate Debtor shall stand delisted from the relevant stock exchanges in accordance with applicable law, pursuant to NCLT Approval (“Delisting”). ii. In | Read 2026-12-02: the passage is from the resolution plan of Jaiprakash Associates, the former parent ('the Corporate Debtor shall stand delisted'); it is not about Jaiprakash Power Ventures, whose shares traded on NSE on 1 December 2026 (close 13.21). |
| **SUNPHARMA** | 1 | stays listed | yes | ition, Organon common stock will cease trading on the New York Stock Exchange under the ticker symbol OGN and will be delisted from the NYSE. About Sun Pharma Sun Pharma is a top 25 global pharmaceutical company, serving needs of patients and customers acr | — |

## E11 — final holdings and the route of acquisition

Each ownership change states what the outgoing and the new promoter hold at the end and how the stake was acquired. Checked here against two things the reading did not decide: NSE's shareholding register (the arriving and staying promoters together should come to the promoter-and-group figure of the latest quarter, once the change is completed) and the exchange's filing categories (a route of 'open offer' should have an open-offer filing, and the reverse). A gap is expected where the latest quarter on file ends before completion.

| Company | Status | Outgoing — final | New promoter — final | Staying — final | New promoter group | NSE register (quarter) | Gap | Figure in the record | Route | Open-offer filing | Reviewed |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| **ANTHEM** | completed | 0% | — | 71.4% | 71.4% | 71.4% (2026-09-30) | 0.0 | yes | Market sale / OFS | no | — |
| **APLAPOLLO** | in progress | — | 16.47% | 9.91% | 26.38% | 28.18% (2026-09-30) | — | yes | Block / bulk deal + Share purchase (buyout) + Open offer | yes | Read 2026-12-02: in progress; the 1.58% left with the other promoter-group members is 28.18% less the 26.38% being sold, worked out by the reading and marked so in the report; the register cannot show the change yet. |
| **ASTERDM** | completed | — | 29.71% | 24.01% | 53.72% | 53.79% (2026-09-30) | 0.07 | yes | Merger / scheme | no | — |
| **AVALON** | in progress | 9.42% | — | 28.97% | 28.97% | 40.35% (2026-09-30) | — | yes | Block / bulk deal + Reclassification | no | — |
| **AWL** | completed | 0% | — | 56.94% | 56.94% | 56.94% (2026-09-30) | 0.0 | yes | Share purchase (buyout) + Block / bulk deal + Reclassification | no | — |
| **CASTROLIND** | in progress | 0% | 51% | — | 51% | 51.0% (2026-09-30) | — | yes | Parent acquired (indirect) + Open offer | yes | — |
| **EDELWEISS** | in progress | not stated | — | not stated | — | 31.54% (2026-09-30) | — | — | Block / bulk deal + Reclassification | no | Read 2026-12-02: the filings on the reclassification request do not give the two leaving promoters' holdings; the report says 'not stated'. |
| **EPL** | in progress | 0% | — | — | — | 0.0% (2026-09-30) | — | yes | Block / bulk deal + Reclassification | no | — |
| **IIFLCAPS** | completed | — | 53.09% | 14% | 67.09% | 25.8% (2026-11-04) | 41.29 | **no** | Preferential issue + Open offer + Share purchase (buyout) | yes | Read 2026-12-02: 51% is what Fairfax holds on completion of the purchase from the promoters (38.04% on 19 November 2026); the register row of 4 November 2026 still shows the earlier promoters alone (25.8%). |
| **INDIASHLTR** | completed | 1.44% | — | 45.91% | 45.91% | 45.91% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **INFY** | completed | 0.56% | — | 13.9% | 13.9% | 13.9% (2026-09-30) | 0.0 | yes | Market sale / OFS + Reclassification | no | — |
| **JPPOWER** | completed | 0% | 24% | — | 24% | 24.0% (2026-09-30) | 0.0 | yes | Insolvency resolution + Share purchase (buyout) | no | — |
| **JSWDULUX** | completed | 0% | 61.2% | — | 61.2% | 61.2% (2026-09-30) | 0.0 | yes | Open offer + Share purchase (buyout) | no ≠ route | Read 2026-12-02: the open offer was made in 2025, before the window whose filings are read; the documents of the window state its result (about 0.44% tendered). |
| **KPITTECH** | completed | 0.82% | — | 38.6% | 38.6% | 38.6% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **MANAPPURAM** | completed | — | 9.89% | 31.77% | 41.66% | 41.66% (2026-09-30) | 0.0 | yes | Preferential issue + Open offer + Warrants / convertibles | no ≠ route | Read 2026-12-02: the open offer followed the March 2025 agreement, before the window; the new promoter group agrees with the register (41.66%). |
| **RBA** | completed | 0% | 41.78% | — | 41.78% | 41.73% (2026-09-30) | 0.05 | yes | Preferential issue + Open offer + Share purchase (buyout) | yes | — |
| **RBLBANK** | completed | — | 60% | — | 60% | 59.88% (2026-09-30) | 0.12 | yes | Open offer + Preferential issue | yes | — |
| **RKFORGE** | completed | 3.57% | — | 40.93% | 40.93% | 40.93% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **SAMMAANCAP** | completed | — | 33.32% | — | 33.32% | 33.32% (2026-10-30) | 0.0 | yes | Preferential issue + Open offer + Warrants / convertibles | yes | — |
| **SHAILY** | completed | 0% | — | 41.09% | 41.09% | 41.09% (2026-09-30) | 0.0 | yes | Market sale / OFS | no | — |
| **SHILPAMED** | completed | 4.09% | — | 40.13% | 40.13% | 40.13% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **SIEMENS** | in progress | 0.93% | — | 73.07% | 73.07% | 75.0% (2026-09-30) | — | yes | Share purchase (buyout) + Reclassification | no | — |
| **STARCEMENT** | in progress | 6.05% | — | 52.06% | 52.06% | 58.11% (2026-09-30) | — | yes | Reclassification | no | — |
| **SUNPHARMA** | completed | 1.8% | — | 52.68% | 52.68% | 52.68% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **VIPIND** | completed | — | 22.92% | 19.43% | 42.35% | 42.35% (2026-09-30) | 0.0 | yes | Share purchase (buyout) + Open offer | no ≠ route | Read 2026-12-02: the open offer followed the July 2025 agreement, before the window; the 2.32-point gap to the register is other promoter-group holders outside the two named (42.35% in total, as the basis line says). |

## E12 — the share prices beside the timelines

The price beside each step is the NSE close from the exchange's own daily price file, read under the symbol the company carried on that day. It is compared here with a second, independent source where that source has the same session — Yahoo's daily bars, fetched for the volume skill. A difference usually means a split or bonus after the second source was fetched (it restates earlier prices; the exchange file does not).

Nothing to compare.
