# Management change — evaluation

*Run 2024-11-26 · window 2023-11-27 → 2024-11-26.* Each check compares the skill's list with something its own detector did not decide. An exception a person has read and explained (`evals/reviewed_exceptions.csv`) is shown with the note.

| Check | Result |
|---|---|
| E1 Coverage — management / takeover filings read | 4,500 of 5,293 (85.0%) |
| E2 Ownership vs NSE shareholding register | 80 major promoter moves; 80 carry a verdict; 1 read as no change (0 not yet reviewed) |
| E3 Open-offer filings | 8 companies; 8 read as a change in the promoters (or the same owner changing vehicle); 0 others not yet reviewed |
| E4 Call rosters | 46 seats whose listed holder changed; 0 reported; 46 not (43 not yet reviewed) |
| E5 Headlines naming a CEO / MD / CFO | 26 company-seats; 0 reported; 26 not (24 not yet reviewed) |
| E6 Management filings whose PDF gave no text | 116 at 66 companies; 1 name a seat in the headline (covered by E5) |
| E7 Hand-labelled filings (48) | mechanical flag: recall 0.0%, precision None% (tp 0, fp 0, fn 11, tn 37); final list: 0 of 4 labelled changes found |
| E8 Names and quotes found in the documents | 0 of 0 MD / CEO changes, 26 of 27 ownership changes (96.3%); 9 incoming owners profiled, 9 with the quote matched; 0 judge failures |
| E9 Ownership timelines vs NSE's register | 24 of 27 read step by step; 24 with three or more dated steps; the last promoter holding the documents state agrees with the register (within two points) at 21, differs at 0 |
| E10 Listed and trading | 27 of 27 reported companies traded on NSE in the 5 sessions to 2026-12-01; 0 left out of the report as not listed; 0 companies with an ownership change have a filing that speaks of delisting (0 not yet reviewed) |
| E11 Final holdings and the route of acquisition | 25 of 27 ownership changes state the final holding of every side; 27 state the route; the new promoter group agrees with NSE's register (within two points) at 9, differs at 2; a route of 'open offer' and an open-offer filing disagree at 2; 6 companies not yet reviewed |
| E12 Share prices beside the timelines | 432 of 441 dated steps carry a price (0 are dates after the last price file, 9 others have none); 1 session closes compared with a second source (_all_daily_long.csv): 1 agree within 1%, 0 differ; 10 of 10 splits and bonuses borne out by the price on the ex-date; 27 of 27 changes have the announcement and present price (0 companies not yet reviewed) |

**Hard failures:** none.

## E1 — coverage by category

| Category | Read | No text | Failed | Skipped (size) | Other |
|---|---:|---:|---:|---:|---:|
| Acquisition | 155 | 0 | 0 | 0 | 0 |
| Allotment of Securities | 160 | 1 | 0 | 0 | 0 |
| Amalgamation/Merger | 42 | 0 | 0 | 0 | 0 |
| Change in Management | 364 | 0 | 0 | 0 | 0 |
| Clarification | 0 | 0 | 12 | 0 | 0 |
| Disclosure of material issue | 8 | 0 | 0 | 0 | 0 |
| Disclosure under SEBI Takeover Regulations | 525 | 677 | 0 | 0 | 0 |
| General Updates | 1 | 0 | 0 | 0 | 0 |
| News Verification | 39 | 1 | 92 | 0 | 0 |
| Offer for sale | 5 | 6 | 0 | 0 | 0 |
| Open Offer | 5 | 0 | 0 | 0 | 0 |
| Outcome of Board Meeting | 351 | 0 | 0 | 0 | 0 |
| Preferential issue | 6 | 0 | 0 | 0 | 0 |
| Press Release | 530 | 0 | 0 | 0 | 0 |
| Public Announcement-Open Offer | 11 | 1 | 0 | 0 | 0 |
| Scheme of Arrangement | 48 | 0 | 0 | 0 | 0 |
| Shareholders meeting | 381 | 0 | 0 | 0 | 0 |
| Updates | 1869 | 2 | 1 | 0 | 0 |

## E2 — every major move in the promoter holding

| Company | Promoter holding | Change | Crossed | Verdict | What the skill read | Reviewed |
|---|---|---:|---|---|---|---|
| **UJJIVANSFB** | 73.66% (2023-09-30) → 0.0% (2024-09-30) | -73.66 | below 50%, below 25%, to nil | promoter_exit | The exchange shareholding register shows the promoter-and-group holding falling from 73.52% on 31 March 2024 to 0.0% in a shareholding pattern dated 6 May 2024, and stay… | — |
| **IDFCFIRSTB** | 37.51% (2023-10-06) → 0.0% (2024-10-11) | -37.51 | below 25%, to nil | promoter_exit | The exchange shareholding register shows the promoter-and-group holding falling from 37.51% to 35.37% by 30 September 2024 and then to 0.0% on 11 October 2024. No new pr… | — |
| **CMSINFO** | 26.69% (2023-09-30) → 0.0% (2024-09-30) | -26.69 | below 25%, to nil | promoter_exit | The only promoter, Sion Investment Holdings Pte. Ltd, sold its entire 26.69% stake in the open market in late February 2024. Promoter holding fell to 0% and no new promo… | — |
| **WHIRLPOOL** | 75.0% (2023-09-30) → 51.0% (2024-09-30) | -24.00 | — | stake_change_no_control_change | Promoter Whirlpool Mauritius Limited sold 24% of the capital on the open market in February 2024, cutting the promoter holding from 75% to 51%. It remains the promoter w… | — |
| **SWSOLAR** | 67.56% (2023-09-30) → 45.75% (2024-09-30) | -21.81 | below 50% | stake_change_no_control_change | The promoter group's holding fell from 67.56% to 45.75% as promoters sold shares in several blocks. Shapoorji Pallonji and Company and Khurshed Yazdi Daruvala both sold… | — |
| **CAMS** | 19.87% (2023-09-30) → 0.0% (2024-09-30) | -19.87 | to nil | promoter_exit | Great Terrain Investment Ltd, the only promoter, sold its entire 19.87% stake in the open market in December 2023. It then asked to be reclassified as public; the board… | — |
| **NETWORK18** | 75.0% (2023-09-30) → 56.89% (2024-10-25) | -18.11 | — | dilution_only | The promoter-and-group holding was 75.0% at every quarter-end to 30 September 2024 and 56.89% in a shareholding pattern dated 25 October 2024. No filing explains it. An… | — |
| **ROUTE** | 58.15% (2023-09-30) → 74.9% (2024-09-30) | +16.75 | — | change_of_control | Proximus Opal, the Belgian Proximus group's vehicle, bought the Gupta founding family's entire 57.71% stake under a July 2023 share purchase agreement and took 24.99% mo… | — |
| **STYRENIX** | 62.73% (2023-09-30) → 46.24% (2024-09-30) | -16.49 | below 50% | stake_change_no_control_change | Promoter Shiva Performance Materials Private Ltd sold 16.49% of the capital in June 2024, cutting the promoter holding from 62.73% to 46.24%. Management said the sale wa… | — |
| **INOXWIND** | 64.64% (2023-09-30) → 48.27% (2024-09-30) | -16.37 | below 50% | stake_change_no_control_change | Promoter Inox Wind Energy Limited sold 4.6% of the capital in the open market in June 2024, leaving it with 33.83%. Promoter-group holding fell from 52.87% to 48.27%. Th… | — |
| **KFINTECH** | 49.12% (2023-09-30) → 33.04% (2024-09-30) | -16.08 | — | stake_change_no_control_change | Promoter General Atlantic Singapore Fund Pte. Ltd. sold 9.98% in December 2023 and 5.84% in June 2024. It still held 32.15% afterwards and remains the promoter. Promoter… | — |
| **INDUSTOWER** | 69.0% (2023-09-30) → 53.01% (2024-09-30) | -15.99 | — | stake_change_no_control_change | Promoter Al-Amin Limited Investment, which the August 2024 call links to Vodafone PLC, sold 17.98% in the open market in June 2024 and kept 3.06%. Promoter holding fell… | — |
| **GVT&D** | 75.0% (2023-09-30) → 59.38% (2024-09-30) | -15.62 | — | stake_change_no_control_change | The promoter-and-group holding fell from 75.0% at 30 June 2024 to 59.38% at 30 September 2024. No filing explains how. The promoters still hold a majority, so control ap… | — |
| **SAPPHIRE** | 41.68% (2023-09-30) → 26.2% (2024-09-30) | -15.48 | — | promoter_exit | Promoter Arinjaya (Mauritius) Limited sold its entire 3.75% on the open market in August 2024 and now holds nothing. Promoter-group holding fell from 41.68% to 26.2% ove… | — |
| **SKYGOLD** | 73.55% (2023-09-30) → 58.24% (2024-10-17) | -15.31 | — | dilution_only | The promoter group's holding fell from 73.55% to 58.24% as the company's share capital changed. Promoter Mangesh Ramesh Chauhan took 4.68% through preferential allotment… | — |
| **MPHASIS** | 55.57% (2023-09-30) → 40.32% (2024-09-30) | -15.25 | below 50% | stake_change_no_control_change | The promoter BCP Topco IX Pte. Ltd. and persons acting in concert sold 15.08% of the capital in June 2024. The promoter group holding fell from 55.45% to 40.35%. The sam… | — |
| **INDIGO** | 63.24% (2023-09-30) → 49.29% (2024-09-30) | -13.95 | below 50% | stake_change_no_control_change | Promoters sold blocks during the window: the Gangwal family sold about 11.66% in March and August 2024, and InterGlobe Enterprises sold 2% in June 2024. Promoter holding… | — |
| **IDEA** | 50.36% (2023-09-30) → 37.32% (2024-09-30) | -13.04 | below 50% | dilution_only | The promoter group's holding fell from 50.36% to 37.32% as the company issued new shares, including a preferential allotment to vendors Nokia and Ericsson. Promoters the… | — |
| **AAVAS** | 39.11% (2023-09-30) → 26.47% (2024-09-30) | -12.64 | — | change_of_control | Promoters Kedaara Capital and Partners Group cut their stake from 39.1% to 26.47% by market sales in March 2024. On 10 August 2024 they agreed to sell the remaining 26.4… | — |
| **ETHOSLTD** | 63.82% (2023-09-30) → 51.21% (2024-09-30) | -12.61 | — | stake_change_no_control_change | Promoter-group entities KDDL Limited, Mahen Distribution and Saboo Ventures LLP sold shares in the open market. The promoter holding fell from 63.82% to 51.21%. The same… | — |
| **ABSLAMC** | 86.48% (2023-09-30) → 74.95% (2024-09-30) | -11.53 | — | stake_change_no_control_change | The two promoters, Aditya Birla Capital and Sun Life (India) AMC Investments, sold about 11.16% in March 2024 and a further 0.31% in the open market to meet minimum publ… | — |
| **TIPSMUSIC** | 75.0% (2023-09-30) → 64.15% (2024-09-30) | -10.85 | — | stake_change_no_control_change | The promoters sold about 6% in the December 2023 quarter, taking their holding from 75.0% to 68.92%. It fell again to 63.86% by March 2024. A buyback of 5,95,000 shares… | — |
| **SWANCORP** | 64.09% (2023-09-30) → 53.96% (2024-09-30) | -10.13 | — | dilution_only | The promoter-and-group holding fell from 64.09% at 31 December 2023 to 53.96% in a shareholding pattern dated 29 February 2024, then stayed flat. No filing explains it.… | — |
| **COHANCE** | 60.0% (2023-09-30) → 50.1% (2024-09-30) | -9.90 | — | promoter_exit | Advent's Berhyanda had already bought 50.10% and control from the Jasti family on 29 September 2023. In this window the Jasti family's residual holding of about 9.9% lef… | — |
| **STLTECH** | 54.0% (2023-09-30) → 44.17% (2024-09-30) | -9.83 | below 50% | dilution_only | The promoter-and-group holding fell from 53.98% on 31 March 2024 to 44.19% in an off-cycle shareholding pattern dated 12 April 2024, then stayed flat. No filing explains… | — |
| **CSBBANK** | 49.72% (2023-09-30) → 40.0% (2024-09-30) | -9.72 | — | stake_change_no_control_change | Promoter FIH Mauritius Investments Ltd sold 9.72% of CSB Bank's capital in June 2024, cutting the promoter holding from 49.72% to 40%. It remains the promoter. No new pr… | — |
| **FIVESTAR** | 31.3% (2023-09-30) → 21.59% (2024-09-30) | -9.71 | below 25% | promoter_exit | Matrix Partners and Peak XV, named institutional promoters only to meet the IPO lock-in, asked on 25 October 2024 to be reclassified as public. Matrix now holds no share… | — |
| **POLYMED** | 53.16% (2023-09-30) → 62.56% (2024-09-30) | +9.40 | — | stake_change_no_control_change | The promoter group, Jai Polypan Private Ltd with persons acting in concert, reported acquiring 12.88% by a route recorded only as "Others", lifting its holding from 53.1… | — |
| **GMRP&UI** | 59.83% (2023-09-30) → 50.54% (2024-09-30) | -9.29 | — | dilution_only | Promoter-group holding fell from 59.83% to 50.52% on 2024-07-10 while promoters sold nothing. Non-promoters Synergy Industrials, Metals and Power Holdings (8.71%) and Gr… | — |
| **SBFC** | 64.05% (2023-09-30) → 55.05% (2024-09-30) | -9.00 | — | promoter_exit | The three Arpwood-side promoters sold their entire combined 5.45% on the open market around 2 May 2024 and then applied to be reclassified as public. The board approved… | — |
| **THOMASCOOK** | 72.34% (2023-09-30) → 63.83% (2024-09-30) | -8.51 | — | stake_change_no_control_change | Promoter Fairbridge Capital (Mauritius) Limited sold 8.5% of the capital, disclosed on 2023-12-04. Promoter-group holding fell from 72.34% to 63.83% and stayed there. Th… | — |
| **APTUS** | 62.12% (2023-09-30) → 53.91% (2024-09-30) | -8.21 | — | stake_change_no_control_change | In May 2024 two promoter entities sold about 7.0% of the capital. Westbridge Crossover Fund LLC sold 4.97% and kept 29.5%. JIH II, LLC sold its whole 2.03%. Promoter-and… | — |
| **BANKINDIA** | 81.41% (2023-09-30) → 73.38% (2024-09-30) | -8.03 | — | dilution_only | The promoter-and-group holding fell from 81.41% on 30 September 2023 to 73.38% on 11 December 2023 and stayed there through September 2024. No filing explains the fall;… | — |
| **IRCON** | 73.18% (2023-09-30) → 65.17% (2024-09-30) | -8.01 | — | stake_change_no_control_change | The Government of India, through the Ministry of Railways, sold 8% of IRCON's capital in December 2023. Its promoter holding fell from 73.18% to about 65.17%. It remains… | — |
| **ALIVUS** | 82.85% (2023-09-30) → 75.0% (2024-09-30) | -7.85 | — | change_of_control | Nirma Limited bought 75% of the company from Glenmark Pharmaceuticals under a share purchase agreement and became the new promoter in March 2024. Glenmark and Glenn Sald… | — |
| **EMIL** | 72.97% (2023-09-30) → 65.17% (2024-09-30) | -7.80 | — | stake_change_no_control_change | Promoter-and-group holding fell from 72.97% at 30 June 2024 to 65.17% at 30 September 2024. No filing in the window explains the fall, and no promoter Reg 29 sale was di… | — |
| **FIEMIND** | 66.56% (2023-09-30) → 58.96% (2024-09-30) | -7.60 | — | stake_change_no_control_change | Promoter-group members Rahul Jain and Aanchal Jain sold shares on the open market in June 2024. The promoter-and-group holding fell from 66.56% to 58.96%. The same promo… | — |
| **ZFCVINDIA** | 75.0% (2023-09-30) → 67.49% (2024-09-30) | -7.51 | — | stake_change_no_control_change | Promoter WABCO Asia Private Limited sold 7.51% of the capital in the open market in June 2024. Its holding fell from 75.0% to 67.49%. It remains the promoter and majorit… | — |
| **VEDL** | 63.71% (2023-09-30) → 56.38% (2024-09-30) | -7.33 | — | stake_change_no_control_change | The promoter group's holding fell from 63.71% to 56.38%. Promoter entity Fidsider International sold its whole 4.4% stake by June 2024. A further fall to 56.38% shows at… | — |
| **PTCIL** | 67.03% (2023-09-30) → 59.8% (2024-09-30) | -7.23 | — | promoter_exit | Three minor promoter-group relatives, Bina Agarwal, Kiran Arun Prasad and Arun Jawala Prasad, were reclassified as public with exchange approval on 2 August 2024. Sachin… | — |
| **PCJEWELLER** | 54.53% (2023-09-30) → 47.39% (2024-11-12) | -7.14 | below 50% | dilution_only | The promoter-and-group holding was flat at 54.53% until 30 September 2024, then fell to 50.84% on 30 October 2024 and 47.39% on 12 November 2024. The off-quarter shareho… | — |
| **HAPPSTMNDS** | 51.35% (2023-09-30) → 44.22% (2024-09-30) | -7.13 | below 50% | stake_change_no_control_change | Ashok Soota sold about 6% of the capital in the open market on 27 June 2024 and held 44.13% afterwards. Promoter-group holding fell from 50.24% to 44.22%. No promoter le… | — |
| **NAZARA** | 17.16% (2023-10-07) → 10.05% (2024-09-30) | -7.11 | — | stake_change_no_control_change | Promoter entity Mitter Infotech LLP sold 6.38% of Nazara on the open market in May 2024, keeping 7.37%. Promoter-group holding fell from 16.43% to 10.05%. Non-promoter i… | — |
| **SHYAMMETL** | 81.62% (2023-09-30) → 74.59% (2024-09-30) | -7.03 | — | dilution_only | Promoter-and-group holding fell from 81.62% to 74.59% between 31 December 2023 and 5 January 2024 and stayed there. The filing does not explain the fall. The off-quarter… | — |
| **GMRAIRPORT** | 59.07% (2023-09-30) → 66.07% (2024-09-30) | +7.00 | — | stake_change_no_control_change | The promoter-and-group holding was 59.07% until 30 June 2024, fell to 49.88% on 10 July 2024 and rose to 66.07% on 25 July 2024, where it stayed. No filing explains the… | — |
| **NLCINDIA** | 79.2% (2023-09-30) → 72.2% (2024-09-30) | -7.00 | — | stake_change_no_control_change | The Government of India, through the Ministry of Coal, sold about 7% of NLC India in March 2024, including a small employee offer for sale. Its holding fell from 79.2% t… | — |
| **MAHABANK** | 86.46% (2023-09-30) → 79.6% (2024-10-05) | -6.86 | — | dilution_only | The promoter-and-group holding fell from 86.46% on 30 September 2024 to 79.6% on 5 October 2024. Promoters sold no shares in the window, so the fall points to the compan… | — |
| **HOMEFIRST** | 30.19% (2023-09-30) → 23.38% (2024-09-30) | -6.81 | below 25% | stake_change_no_control_change | The two private-equity promoters, True North Fund V LLP and Aether (Mauritius) Limited, sold 6.54% of the capital on the open market in November 2023. Promoter holding f… | — |
| **HUDCO** | 81.81% (2023-09-30) → 75.0% (2024-09-30) | -6.81 | — | stake_change_no_control_change | The promoter-and-group holding fell from 81.81% at 30 September 2023 to 75.17% at 31 December 2023 and 75.0% from 31 March 2024. No filing explains how. The promoter gro… | — |
| **TIMKEN** | 57.7% (2023-09-30) → 51.05% (2024-09-30) | -6.65 | — | stake_change_no_control_change | Timken Singapore Pte Ltd, the promoter, sold about 5 million equity shares, or 6.65% of the capital, in June 2024. Its holding fell from 57.7% to 51.05%. It remains the… | — |
| **MOTHERSON** | 64.77% (2023-09-30) → 58.13% (2024-09-30) | -6.64 | — | promoter_exit | Sumitomo Wiring Systems and its subsidiary H.K. Wiring Systems, holding 9.89% together, asked to be reclassified from promoter to public. The board approved on 29 May 20… | — |
| **DBREALTY** | 53.82% (2023-09-30) → 47.38% (2024-09-30) | -6.44 | below 50% | dilution_only | The promoter group's holding fell from 53.82% to 47.38% while promoters disclosed selling only 0.09%. The company sought approval for a QIP of up to Rs. 2,000 crore in w… | — |
| **CRAFTSMAN** | 54.99% (2023-09-30) → 48.7% (2024-09-30) | -6.29 | below 50% | dilution_only | Promoter-and-group holding fell from 54.99% to 48.7% in a shareholding pattern dated 2024-06-21 and stayed there. The filings do not explain the fall; the mid-quarter pa… | — |
| **ABFRL** | 55.45% (2023-09-30) → 49.25% (2024-09-30) | -6.20 | below 50% | dilution_only | The promoter group's holding fell from 55.45% to 49.25% as the share capital expanded, including a 6.48% acquisition by non-promoter Caladium Investment. Birla Group Hol… | — |
| **ZENTEC** | 57.45% (2023-09-30) → 51.26% (2024-09-30) | -6.19 | — | stake_change_no_control_change | Three promoters sold 2.38% of the capital in December 2023, taking the promoter group from 57.45% to 55.07%. The holding then fell to 51.26% by 23 August 2024, apparentl… | — |
| **KPIGREEN** | 54.83% (2023-09-30) → 48.77% (2024-09-30) | -6.06 | below 50% | dilution_only | The promoter group's holding rose from 54.83% to 56.65% by December 2023, then fell to 53.08% and later to 48.77% by August 2024. Promoters reported no sales, so the fal… | — |
| **360ONE** | 20.83% (2023-09-30) → 14.78% (2024-10-29) | -6.05 | — | stake_change_no_control_change | Promoters Nirmal Jain, Madhu Jain and Venkataraman Rajamani sold about 2.8% in December 2023 and Kalki Family Private Trust sold 0.14% in April 2024. Promoter-group hold… | — |
| **ASKAUTOLTD** | 85.0% (2023-11-10) → 78.95% (2024-09-30) | -6.05 | — | stake_change_no_control_change | Promoter Kuldip Singh Rathee sold 6.05% of the capital, taking his own holding to 34.18%. Total promoter-and-group holding fell from 85.0% to 78.95%. No promoter left an… | — |
| **WOCKPHARMA** | 55.14% (2023-09-30) → 49.09% (2024-11-11) | -6.05 | below 50% | dilution_only | The promoter group's holding fell from 55.14% to 49.09% while Reg 29 disclosures show promoters sold and bought 0.0%. The steps down coincide with off-quarter shareholdi… | — |
| **GLAND** | 57.86% (2023-09-30) → 51.83% (2024-09-30) | -6.03 | — | stake_change_no_control_change | Promoter Fosun Pharma Industrial Pte. Ltd sold 6.01% of Gland Pharma on the open market in June 2024. Its holding fell from 57.86% to 51.83%. It remains the promoter wit… | — |
| **INDIANB** | 79.86% (2023-09-30) → 73.84% (2024-09-30) | -6.02 | — | dilution_only | The promoter-and-group holding fell from 79.86% at 30 September 2023 to 73.84% in a shareholding pattern dated 16 December 2023, then stayed at 73.84% through September… | — |
| **HSCL** | 44.86% (2023-09-30) → 50.78% (2024-09-30) | +5.92 | above 50% | stake_change_no_control_change | The promoter group's holding rose from 44.86% to 50.78%, mainly through conversion of preferentially issued warrants into equity shares in January and February 2024. The… | — |
| **THANGAMAYL** | 67.16% (2023-09-30) → 61.27% (2024-09-30) | -5.89 | — | stake_change_no_control_change | The promoter-and-group holding fell from 67.32% at 30 June 2024 to 61.27% at 30 September 2024. No filing explains the fall and Reg 29 disclosures show no promoter sale,… | — |
| **AXISCADES** | 65.74% (2023-09-30) → 59.86% (2024-09-30) | -5.88 | — | dilution_only | The promoter group's holding fell from 65.74% to 59.86% without any promoter selling. It dropped to 60.51% by 15 January 2024, consistent with a share issue, then drifte… | — |
| **KPIL** | 41.07% (2023-09-30) → 35.24% (2024-09-30) | -5.83 | — | stake_change_no_control_change | The promoter group, Kalpataru Constructions Pvt. Ltd. with persons acting in concert, sold 5.84% of the capital in the open market in June 2024. Its holding fell from 40… | — |
| **KAYNES** | 63.57% (2023-09-30) → 57.75% (2024-09-30) | -5.82 | — | dilution_only | The promoter-and-group holding fell from 63.57% at 30 September 2023 to 57.83% in an off-cycle shareholding pattern dated 21 December 2023, which points to a share issue… | — |
| **JKTYRE** | 56.26% (2023-09-30) → 50.55% (2024-09-30) | -5.71 | — | dilution_only | Promoter-group holding fell from 56.26% to 53.13% in December 2023 and to 50.55% in September 2024. Promoters sold and bought nothing, so the fall points to the company… | — |
| **SHILPAMED** | 50.01% (2023-09-30) → 44.33% (2024-09-30) | -5.68 | below 50% | promoter_exit | Promoter-group members Suraj Innani and his wife Priya Innani, holding 4.80% together, asked to be reclassified as public shareholders. The board and shareholders approv… | — |
| **NEOGEN** | 56.89% (2023-11-01) → 51.23% (2024-09-30) | -5.66 | — | stake_change_no_control_change | Promoter Haridas Kanani, Chairman and Managing Director, sold about 5.67% of the company in the open market on 28 June 2024 to SBI Mutual Fund and White Oak Group. Promo… | — |
| **SKIPPER** | 71.89% (2023-09-30) → 66.48% (2024-09-30) | -5.41 | — | dilution_only | The company raised capital through a rights issue that was oversubscribed about 1.77 times. The promoter group, Sajan Kumar Bansal with persons acting in concert, subscr… | — |
| **SUDARSCHEM** | 35.82% (2023-09-30) → 30.55% (2024-09-30) | -5.27 | — | stake_change_no_control_change | Promoter-family members Ajay Balkrishna Rathi and Nisha Ajay Rathi sold about 5.27% of the capital on the open market in February and June 2024. Promoter holding fell fr… | — |
| **JAYNECOIND** | 49.48% (2023-09-30) → 54.47% (2024-09-30) | +4.99 | above 50% | stake_change_no_control_change | The promoters took a transfer of about 4.99% of the capital from the ACRE Trusts under an arrangement shareholders approved on 21 December 2023. Promoter holding rose fr… | — |
| **ICICIGI** | 48.0% (2023-09-30) → 51.66% (2024-09-30) | +3.66 | above 50% | stake_change_no_control_change | Promoter ICICI Bank bought 2.15% of the capital in the open market, taking its holding to 50.06% on 1 March 2024. The promoter holding rose from 48.0% to 51.66% by Septe… | — |
| **ADANIENSOL** | 73.22% (2023-09-30) → 69.94% (2024-09-30) | -3.28 | — | dilution_only | The Adani promoter group stayed in control throughout. Its holding rose from 73.22% to 74.94% by June 2024 after a promoter entity bought shares on the open market, then… | — |
| **RATEGAIN** | 51.28% (2023-11-20) → 48.22% (2024-09-30) | -3.06 | below 50% | stake_change_no_control_change | The promoter group's holding fell from 51.28% to 48.22%, mostly in the June 2024 quarter. Promoter Ms. Usha Chopra sold 0.37% in the open market; the rest of the fall is… | — |
| **AUBANK** | 25.49% (2023-09-30) → 22.9% (2024-09-30) | -2.59 | below 25% | dilution_only | AU Small Finance Bank allotted 7,35,25,352 new equity shares to shareholders of Fincare Small Finance Bank on 1 April 2024 under the amalgamation. The promoter group's h… | — |
| **KNRCON** | 51.09% (2023-09-30) → 48.81% (2024-09-30) | -2.28 | below 50% | stake_change_no_control_change | The promoter-and-group holding fell from 51.09% to 48.81% between the March 2024 and June 2024 quarters. No filing explains the fall, so a promoter stake sale is inferre… | — |
| **BECTORFOOD** | 51.17% (2023-09-30) → 49.03% (2024-09-30) | -2.14 | below 50% | dilution_only | The promoter-and-group holding fell from 51.18% at 30 June 2024 to 49.03% at 30 September 2024. Promoters reported selling 0.0% and buying 0.0% in the window, so the fal… | — |
| **TEXRAIL** | 50.16% (2023-11-24) → 48.14% (2024-09-30) | -2.02 | below 50% | dilution_only | The promoter group's holding fell from 50.16% to 48.14% between December 2023 and 27 March 2024 and then stayed flat. The filings show no promoter sale, only share issua… | — |
| **WELCORP** | 49.96% (2023-09-30) → 50.01% (2024-09-30) | +0.05 | above 50% | none | No change in ownership. The promoter group, led by Balkrishan Goenka as trustee of Welspun Group Master Trust, bought 0.17% in the open market in March 2024. Promoter-gr… | Read 2026-12-03 (three years): the promoter holding drifts either side of 50% (49.77%–50.01%); the same promoters throughout. |

## E3 — open-offer filings not read as a change of control

None.

## E4 — a seat whose holder differs between the calls, not reported

| Company | Seat | Earlier call lists | Later call lists | Calls | The skill | Reviewed |
|---|---|---|---|---|---|---|
| **ADANIENSOL** | CEO | bimal dayal, kapil sharma | kanda rp patel, kandarp patel | Nov 2023 → Oct 2024 | not a candidate | — |
| **ADANIPORTS** | CEO | karan adani, subrat a tripathy, subrata tripathy, sushant kumar mishra | ashwani gupta, divij taneja, pranav choudhary | Nov 2023 → Oct 2024 | not a candidate | — |
| **BANDHANBNK** | CEO | chandra shekhar ghosh | ratan kumar kesh | Apr 2024 → Jul 2024 | not a candidate | — |
| **BANDHANBNK** | MD | chandra shekhar ghosh | ratan kumar kesh | Apr 2024 → Oct 2024 | not a candidate | — |
| **CELLO** | MD | gaurav rathod, pankaj rathod | gawav rathod | Dec 2023 → Nov 2024 | not a candidate | — |
| **CIEINDIA** | CEO | ander arenaza | ander alvarez | Oct 2023 → Oct 2024 | not a candidate | — |
| **CONCORDBIO** | CEO | sudhir vaid | ankur vaid | Sep 2023 → Nov 2024 | not a candidate | — |
| **CUMMINSIND** | MD | ashwath ram | shveta arya | Nov 2023 → Nov 2024 | not a candidate | — |
| **DALBHARAT** | CEO | mahendra singhi | puneet dalmia | Oct 2023 → Nov 2024 | not a candidate | — |
| **DCBBANK** | MD | murali m natrajan | prav een kutty, praveen kutty | Oct 2023 → Oct 2024 | not a candidate | — |
| **DOMS** | MD | santosh rasiklal rav eshia | santosh raveshia | Feb 2024 → Nov 2024 | not a candidate | — |
| **EICHERMOT** | MD | siddhartha lal | vinod aggarwal | Nov 2023 → Nov 2024 | not a candidate | — |
| **EXIDEIND** | MD | subir chakraborty | avik roy, mandar deo | Nov 2023 → Nov 2024 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **GABRIEL** | MD | manoj kolhatkar | atul jaggi | Feb 2024 → Oct 2024 | not a candidate | — |
| **GLAND** | CEO | srinivas sadu | alain kirchmeyer | Nov 2023 → Nov 2024 | not a candidate | — |
| **HEROMOTOCO** | CEO | vivek anand | rahul arora | Aug 2024 → Nov 2024 | not a candidate | — |
| **ICICIGI** | CEO | bhargav dasgupta | sanjeev mantri | Oct 2023 → Oct 2024 | not a candidate | — |
| **ICICIGI** | MD | bhargav dasgupta | sanjeev mantri | Oct 2023 → Oct 2024 | not a candidate | — |
| **IFBIND** | CEO | mn an q nn rrnnv, mn ra ishankar ray | rajshankar ray | Nov 2023 → Jun 2024 | not a candidate | — |
| **IFBIND** | MD | mn ra ishankar ray | p h narayanan, rajshankar ray | Nov 2023 → Aug 2024 | not a candidate | — |
| **IPCALAB** | MD | a k jain | jit kumar jain | Nov 2023 → Nov 2024 | not a candidate | — |
| **IRCTC** | MD | seema kumar | sanjay kumar jain | Sep 2023 → Aug 2024 | not a candidate | — |
| **JYOTICNC** | MD | parakram g jadeja | parakramsinh jadeja | Aug 2024 → Nov 2024 | not a candidate | — |
| **KOTAKBANK** | CEO | dipak gupta, jaideep hansraj | ashok vaswani | Oct 2023 → Oct 2024 | not a candidate | — |
| **LTF** | CEO | dinanath dubhashi | sudipta roy | Oct 2023 → Oct 2024 | not a candidate | — |
| **LTF** | MD | dinanath dubhashi | sudipta roy | Oct 2023 → Oct 2024 | not a candidate | — |
| **MAHABANK** | MD | a s rajeev | nidhu saxena | Oct 2023 → Oct 2024 | not a candidate | — |
| **MASTEK** | CEO | hiral chandrana | umang nahata | Oct 2023 → Oct 2024 | not a candidate | — |
| **MOTILALOFS** | MD | motilal oswal | agarwal navin agarwal, navin agarwal, prateek agrawal | Nov 2023 → Nov 2024 | not a candidate | — |
| **MSTCLTD** | MD | surinder kumar gupta | manobendra ghoshal | Nov 2023 → Aug 2024 | not a candidate | — |
| **NAVINFLUOR** | MD | radhesh welling | nitin kulkarni | Nov 2023 → Oct 2024 | not a candidate | — |
| **PTC** | MD | rajib k mishra | pankaj goel | Jun 2024 → Nov 2024 | not a candidate | — |
| **RALLIS** | CEO | sanjiv lal | gyanendra shukla | Nov 2023 → Oct 2024 | not a candidate | — |
| **RALLIS** | MD | sanjiv lal | gyanendra shukla | Nov 2023 → Oct 2024 | not a candidate | — |
| **SBIN** | MD | ashwini kumar tewari | rana ashutosh kumar singh | Nov 2023 → Nov 2024 | not a candidate | Read 2026-11-26: one of several Managing Directors under the Chairman. |
| **SJVN** | MD | n l sharma sir | sushil sharma sir | Nov 2023 → Aug 2024 | not a candidate | — |
| **STAR** | CEO | neeraj sharma | badree komandur | Oct 2023 → Oct 2024 | not a candidate | — |
| **SUPRIYA** | MD | satish wagh | saloni wagh | Nov 2023 → Nov 2024 | not a candidate | Read 2026-11-26: the earlier call's roster put the CEO / MD in the CFO seat; the CFO named in the later call is the CFO in the filings throughout. |
| **TECHM** | MD | c p gurnani | mohit joshi | Oct 2023 → Oct 2024 | not a candidate | — |
| **TMB** | CEO | s krishnan | s alee s nair | Nov 2023 → Nov 2024 | not a candidate | — |
| **TMB** | MD | s krishnan | s alee s nair | Nov 2023 → Nov 2024 | not a candidate | — |
| **UJJIVANSFB** | CEO | ittira davis | sanjeev nautiyal | Oct 2023 → Oct 2024 | not a candidate | — |
| **UJJIVANSFB** | MD | ittira davis | sanjeev nautiyal | Oct 2023 → Oct 2024 | not a candidate | — |
| **VIYASH** | CEO | raja ram | hari babu | Oct 2024 → Nov 2024 | not a candidate | — |
| **WELCORP** | CEO | vipul mathur | ashish prasad | Nov 2023 → Aug 2024 | not a candidate | — |
| **WIPRO** | CEO | thierry delaporte | srini pallia | Oct 2023 → Oct 2024 | not a candidate | — |

## E5 — a headline names a seat, no change reported

| Company | Seat | Date | Headline | The skill | Reviewed |
|---|---|---|---|---|---|
| **BANDHANBNK** | CEO/MD | 2024-10-10 | [Bandhan Bank Limited has informed the Exchange about RBI approval for appointment of MD&CEO](https://nsearchives.nseindia.in/corporate/BANDHANBNK_10102024191140_SE_Disclosure_RBI_Approval_for_Appointment_of_MD_CEO_sd.pdf) | not a candidate | — |
| **CASTROLIND** | CEO/MD | 2024-10-30 | [Castrol India Limited has informed the Exchange regarding a press release dated October 30, 2024, titled "Castrol India…](https://nsearchives.nseindia.in/corporate/CASTROLIND_30102024100317_PressRelease.pdf) | not a candidate | — |
| **CCAVENUE** | CEO/MD | 2024-01-17 | [Infibeam Avenues Limited has informed the Exchange regarding a press release dated January 17, 2024, titled "Infibeam A…](https://nsearchives.nseindia.in/corporate/INFIBEAM_17012024115649_IALPressRelease17012024.pdf) | not a candidate | — |
| **CDSL** | CEO/MD | 2024-08-29 | [CDSL has informed the Exchange regarding receipt of SEBI Approval for the appointment of Shri Nehal Vora as MD & CEO of…](https://nsearchives.nseindia.in/corporate/CDSL_29082024182914_NSEIntimationSEBIapproval.pdf) | not a candidate | — |
| **CHOLAFIN** | CEO/MD | 2024-07-26 | [Cholamandalam Investment and Finance Company Limited has informed the Exchange regarding a press release dated July 26,…](https://nsearchives.nseindia.in/corporate/CHOLAFIN_26072024172249_Outcome_26Jul2024_Appointment_of_MD.pdf) | not a candidate | — |
| **COROMANDEL** | CEO/MD | 2024-08-07 | [Coromandel International Limited has informed the Exchange regarding a press release dated August 07, 2024, titled "Pre…](https://nsearchives.nseindia.in/corporate/COROMANDEL_07082024172333_CIL_PressRelease_MD_SD.pdf) | not a candidate | — |
| **CUMMINSIND** | CEO/MD | 2024-08-13 | [Cummins India Limited has informed the Exchange regarding a press release dated August 13, 2024, titled "Cummins India…](https://nsearchives.nseindia.in/corporate/CUMMINSIND_13082024113837_SignedPressReleaseMD13August2024.pdf) | not a candidate | — |
| **FINPIPE** | CEO/MD | 2024-11-20 | [Finolex Industries Limited has informed the Exchange regarding a press release on the appointment of Mr. Saurabh Dhanor…](https://nsearchives.nseindia.in/corporate/FINPIPE_20112024125034_Cover_Letter_and_Press_Release_s.pdf) | not a candidate | — |
| **GILLETTE** | CEO/MD | 2024-05-06 | [Further to our letter dated March 18,2024, with respect to change in the Managing Director of the Company, a copy of le…](https://nsearchives.nseindia.in/corporate/GILLETTE_06052024193922_GILChangeMDresignatonletter.pdf) | not a candidate | — |
| **GLAND** | CEO/MD | 2024-06-07 | [Gland Pharma Limited has informed the Exchange regarding a press release dated Jun 07, 2024, titled "Srinivas Sadu appo…](https://nsearchives.nseindia.in/corporate/GLAND_07062024182540_Final_Press_Release.pdf) | not a candidate | — |
| **GREAVESCOT** | CEO/MD | 2024-04-05 | [Greaves Cotton Limited has informed the Exchange regarding a press release dated April 05, 2024, titled "Greaves Electr…](https://nsearchives.nseindia.in/corporate/GREAVESCOT_05042024160550_GREAVESCOT_GEMPL.pdf) | not a candidate | — |
| **IIFLCAPS** | CEO/MD | 2024-05-10 | [IIFL Securities Limited has informed the Exchange regarding a press release dated May 10, 2024, titled "Press Release o…](https://nsearchives.nseindia.in/corporate/IIFLSEC_10052024201549_PressRelease.pdf) | not a candidate | — |
| **INDIANB** | CEO/MD | 2024-11-26 | [The Exchange has sought clarification from Indian Bank with respect to recent news item captioned Indian Bank shares su…](https://nsearchives.nseindia.in/corporate/INDIANB_26112024100945_SE_New_Clarification.pdf) | not a candidate | — |
| **JIOFIN** | CEO/MD | 2024-04-29 | [Intimation of receipt of approval of Ministry of Corporate Affairs for appointment of Shri Hitesh Kumar Sethia as Manag…](https://nsearchives.nseindia.in/corporate/JIOFIN_29042024222629_MDapproval.pdf) | not a candidate | — |
| **KPIGREEN** | CEO/MD | 2024-11-11 | [KPI Green Energy Limited has informed the Exchange regarding 'Appointment of Group Chief Executive Officer (Group CEO)'.](https://nsearchives.nseindia.in/corporate/KPIGREEN_11112024113204_21_KPI_Appt_of_Group_CEO_11112024_Signed.pdf) | not a candidate | — |
| **LALPATHLAB** | CEO/MD | 2024-04-26 | [Dr. Lal Path Labs Ltd. has informed the Exchange regarding 'Update on Resignation of Mr. Bharath U, Chief Executive Off…](https://nsearchives.nseindia.in/corporate/LALPATHLAB_26042024165904_intimationBU.pdf) | not a candidate | — |
| **MAHABANK** | CEO/MD | 2024-04-15 | [Bank of Maharashtra has informed the Exchange regarding 'Additional disclosure w.r.t. appointment of Shri Nidhu Saxena…](https://nsearchives.nseindia.in/corporate/MAHABANK_15042024173125_LettertoSE_AdditionalDisclosure.pdf) | not a candidate | — |
| **MOIL** | CEO/MD | 2024-04-19 | [MOIL Limited has informed the Exchange regarding 'Cessation of additional charge of the Post of CMD, MECON Limited assi…](https://nsearchives.nseindia.in/corporate/MOIL_19042024222818_Letter_19042024.pdf) | not a candidate | — |
| **NAVINFLUOR** | CEO/MD | 2024-06-03 | [Navin Fluorine International Limited has informed the Exchange regarding 'Appointment of Mr. Nitin G. Kulkarni as Addit…](https://nsearchives.nseindia.in/corporate/NAVINFLUOR_03062024141509_signedNFILIntimationJune032024.pdf) | not a candidate | — |
| **PAYTM** | CEO/MD | 2024-04-09 | [One 97 Communications Limited has informed the Exchange regarding 'Intimation of resignation of Mr. Surinder Chawla, Ma…](https://nsearchives.nseindia.in/corporate/PAYTM_09042024170424_SEDisclosureonresignationofSurinderChawla.pdf) | not a candidate | — |
| **RALLIS** | CEO/MD | 2024-03-01 | [Rallis India Limited has informed the Exchange regarding a press release dated March 01, 2024, titled "Appointment of D…](https://nsearchives.nseindia.in/corporate/RALLIS_01032024162526_PressRelease.pdf) | not a candidate | — |
| **RCF** | CEO/MD | 2024-09-30 | [Rashtriya Chemicals and Fertilizers Limited has informed the Exchange regarding 'In pursuance to order no 1/2023-HR PSU…](https://nsearchives.nseindia.in/corporate/RCF_30092024182014_Re_Appointment_CMD.pdf) | not a candidate | Read 2026-11-26: the Director (Finance) & CFO continues in the seat; a formal re-appointment. |
| **RHIM** | CEO/MD | 2024-08-14 | [RHI MAGNESITA INDIA LTD has informed the Exchange regarding a press release dated August 14, 2024, titled "RHIM India a…](https://nsearchives.nseindia.in/corporate/RHIM_14082024220412_PR.pdf) | not a candidate | — |
| **SHILPAMED** | CEO/MD | 2024-03-28 | [Shilpa Medicare Limited has informed the Exchange regarding 'Appointment of CEO in Shilpa Pharma Lifesciences Limited '.](https://nsearchives.nseindia.in/corporate/SHILPAMED_28032024132158_SEintimationCEO.pdf) | not a candidate | — |
| **TMB** | CEO/MD | 2024-04-12 | [Tamilnad Mercantile Bank Limited has informed the Exchange regarding further communication received from Reserve Bank o…](https://nsearchives.nseindia.in/corporate/TMB_12042024215915_6.pdf) | not a candidate | — |
| **WIPRO** | CEO/MD | 2024-04-06 | [Wipro Limited has informed the Exchange regarding a press release dated April 06, 2024, titled "Wipro Appoints Srinivas…](https://nsearchives.nseindia.in/corporate/WIPRO_06042024192736_PR_.pdf) | not a candidate | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |

## E8 — reported changes whose name or quote was not matched

| Company | Seat | Names in documents | Quote in documents | Quote |
|---|---|---|---|---|
| **UJJIVANSFB** | ownership | False | None |  |

## E9 — the ownership timelines

The reading is shown the register's quarter-end figures, so agreement here confirms that each timeline arrives at the exchange's end point; it is not an independent proof of every step. The steps themselves carry their source filing.

| Company | Legs | Dated steps read | Shown in the report | Exchange rows | Last promoter holding in the documents | NSE register (latest) | Gap | Reviewed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **AAVAS** | 6 | 14 | 8 | 5 | 26.47% | 26.47% | 0.0 | — |
| **ALIVUS** | 4 | 21 | 13 | 2 | 75.0007% | 75% | 0.0 | — |
| **ANGELONE** | 1 | 13 | 9 | 3 | 35.61% | 35.61% | 0.0 | — |
| **CAMS** | 2 | 7 | 4 | 3 | 0% | 0% | 0.0 | — |
| **CCAVENUE** | 1 | 6 | 4 | 2 | 27.43% | 27.43% | 0.0 | — |
| **CEMPRO** | 3 | 4 | 1 | 1 | 46.64% | 46.64% | 0.0 | — |
| **CMSINFO** | 1 | 6 | 1 | 3 | 0% | 0% | 0.0 | — |
| **COFORGE** | 3 | 11 | 9 | 1 | 0% | 0% | 0.0 | — |
| **COHANCE** | 4 | 25 | 12 | 2 | 50.1% | 50.1% | 0.0 | — |
| **CUPID** | 3 | 17 | 8 | 7 | — | 45.61% | — | — |
| **DIACABS** | 4 | 11 | 5 | 5 | 90.58% | 90.58% | 0.0 | — |
| **FIVESTAR** | 2 | 11 | 4 | 8 | 21.59% | 21.59% | 0.0 | — |
| **GMMPFAUDLR** | 2 | 6 | 5 | 3 | 25.18% | 25.18% | 0.0 | — |
| **HDFCLIFE** | 3 | 8 | 5 | 1 | — | 50.34% | — | — |
| **IDFCFIRSTB** | 0 | 0 | 0 | 5 | — | 0% | — | — |
| **INDIACEM** | 6 | 20 | 8 | 4 | 28.42% | 28.42% | 0.0 | — |
| **KIMS** | 4 | 9 | 5 | 1 | 38.82% | 38.82% | 0.0 | — |
| **MOTHERSON** | 3 | 9 | 3 | 3 | 58.13% | 58.13% | 0.0 | — |
| **ORIENTCEM** | 4 | 19 | 7 | 1 | — | 37.9% | — | — |
| **PTCIL** | 5 | 16 | 7 | 6 | 59.8% | 59.8% | 0.0 | — |
| **RELIGARE** | 2 | 10 | 8 | 3 | 0% | 0% | 0.0 | — |
| **ROUTE** | 4 | 33 | 10 | 16 | 74.9% | 74.9% | 0.0 | — |
| **SANOFICONR** | 4 | 22 | 9 | 4 | 60.4% | 60.4% | 0.0 | — |
| **SAPPHIRE** | 0 | 0 | 0 | 9 | — | 26.2% | — | — |
| **SBFC** | 4 | 9 | 6 | 9 | 55.05% | 55.05% | 0.0 | — |
| **SHILPAMED** | 1 | 13 | 7 | 4 | 44.39% | 44.33% | 0.06 | — |
| **UJJIVANSFB** | 0 | 0 | 0 | 4 | — | 0% | — | — |

## E10 — listed and trading

The report lists only companies still listed and trading. The test is the exchange's own daily price files — a share with no trade in the last sessions (under its own symbol or the one its ISIN carries now) is left out — and the ownership documents, when the change itself takes the company off the exchange. Below, independently of that reading, every company with an ownership change whose filings speak of delisting: the passage is very often about ANOTHER company (a parent in insolvency, a subsidiary), which is why each is read.

**Left out of the report:** none.

No filing of a company with an ownership change speaks of delisting.

## E11 — final holdings and the route of acquisition

Each ownership change states what the outgoing and the new promoter hold at the end and how the stake was acquired. Checked here against two things the reading did not decide: NSE's shareholding register (the arriving and staying promoters together should come to the promoter-and-group figure of the latest quarter, once the change is completed) and the exchange's filing categories (a route of 'open offer' should have an open-offer filing, and the reverse). A gap is expected where the latest quarter on file ends before completion.

| Company | Status | Outgoing — final | New promoter — final | Staying — final | New promoter group | NSE register (quarter) | Gap | Figure in the record | Route | Open-offer filing | Reviewed |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| **AAVAS** | in progress | 0% | 26.47% | — | 26.47% | 26.47% (2024-09-30) | — | yes | Share purchase (buyout) + Open offer | yes | — |
| **ALIVUS** | completed | 0% | 75% | — | 75% | 75.0% (2024-09-30) | 0.0 | yes | Share purchase (buyout) + Open offer | yes | — |
| **ANGELONE** | in progress | 6.61% | — | 29% | 29% | 35.61% (2024-09-30) | — | yes | Reclassification | no | — |
| **CAMS** | completed | 0% | — | — | — | 0.0% (2024-09-30) | — | yes | Market sale / OFS + Reclassification | no | — |
| **CCAVENUE** | in progress | 0% | — | 27.43% | 27.43% | 27.43% (2024-09-30) | — | yes | Reclassification | no | — |
| **CEMPRO** | in progress | 0% | 46.64% | — | 46.64% | 46.64% (2024-09-30) | — | yes | Share purchase (buyout) + Open offer | yes | — |
| **CMSINFO** | completed | 0% | — | — | — | 0.0% (2024-09-30) | — | yes | Market sale / OFS | no | — |
| **COFORGE** | in progress | 0% | — | — | — | 0.0% (2024-09-30) | — | yes | Market sale / OFS + Reclassification | no | — |
| **COHANCE** | completed | 9.9% | — | 50.1% | 50.1% | 50.1% (2024-09-30) | 0.0 | **no** | Reclassification + Open offer | no ≠ route | — |
| **CUPID** | completed | 3% | 41.85% | — | 41.85% | 45.61% (2024-09-30) | 3.76 | yes | Share purchase (buyout) + Open offer | yes | — |
| **DIACABS** | completed | 0.58% | — | 90% | 90% | 90.58% (2024-09-30) | 0.58 | yes | Insolvency resolution + Reclassification | no | — |
| **FIVESTAR** | in progress | 2.92% | — | 18.67% | 18.67% | 21.59% (2024-09-30) | — | yes | Market sale / OFS + Reclassification | no | — |
| **GMMPFAUDLR** | completed | 0% | — | 25.18% | 25.18% | 25.18% (2024-09-30) | 0.0 | yes | Other + Reclassification | no | — |
| **HDFCLIFE** | completed | 0% | — | 50.34% | 50.34% | 50.34% (2024-09-30) | 0.0 | yes | Reclassification | no | — |
| **IDFCFIRSTB** | completed | — | — | — | — | 0.0% (2024-10-11) | — | — | Other | no | — |
| **INDIACEM** | in progress | 0% | 55.49% | — | 55.49% | 28.42% (2024-09-30) | — | yes | Block / bulk deal + Share purchase (buyout) + Open offer | yes | — |
| **KIMS** | in progress | 4.71% | — | 34.11% | 34.11% | 38.82% (2024-09-30) | — | yes | Reclassification | no | — |
| **MOTHERSON** | in progress | 9.89% | — | not stated | — | 58.13% (2024-09-30) | — | yes | Reclassification | no | — |
| **ORIENTCEM** | in progress | 0% | 46.8% | — | 46.8% | 37.9% (2024-09-30) | — | yes | Share purchase (buyout) + Open offer | yes | — |
| **PTCIL** | completed | not stated | — | 59.8% | 59.8% | 59.8% (2024-09-30) | 0.0 | — | Gift / inheritance + Reclassification | no | — |
| **RELIGARE** | in progress | — | 53.94% | — | 53.94% | 0.0% (2024-09-30) | — | yes | Block / bulk deal + Open offer | no ≠ route | — |
| **ROUTE** | completed | 0% | 82.7% | — | 82.7% | 74.9% (2024-09-30) | 7.8 | yes | Open offer + Share purchase (buyout) | yes | — |
| **SANOFICONR** | in progress | not stated | 60.4% | — | 60.4% | 60.4% (2024-10-10) | — | yes | Parent acquired (indirect) + Open offer | yes | — |
| **SAPPHIRE** | completed | 0% | — | 26.2% | 26.2% | 26.2% (2024-09-30) | 0.0 | yes | Market sale / OFS | no | — |
| **SBFC** | completed | 0% | — | 55.05% | 55.05% | 55.05% (2024-09-30) | 0.0 | yes | Market sale / OFS + Reclassification | no | — |
| **SHILPAMED** | completed | 4.8% | — | 44.39% | 44.39% | 44.33% (2024-09-30) | 0.06 | yes | Reclassification | no | — |
| **UJJIVANSFB** | completed | 0% | — | — | — | 0.0% (2024-09-30) | — | yes | Other | no | — |

## E12 — the share prices beside the timelines

The price beside each step is the NSE close from the exchange's own daily price file, read under the symbol the company carried on that day. It is compared here with a second, independent source where that source has the same session — Yahoo's daily bars, fetched for the volume skill. A difference usually means a split or bonus after the second source was fetched (it restates earlier prices; the exchange file does not).

No session differs by more than 1%.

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
