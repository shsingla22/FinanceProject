# Management change — evaluation

*Run 2025-11-26 · window 2024-11-26 → 2025-11-26.* Each check compares the skill's list with something its own detector did not decide. An exception a person has read and explained (`evals/reviewed_exceptions.csv`) is shown with the note.

| Check | Result |
|---|---|
| E1 Coverage — management / takeover filings read | 3,504 of 4,308 (81.3%) |
| E2 Ownership vs NSE shareholding register | 68 major promoter moves; 68 carry a verdict; 2 read as no change (0 not yet reviewed) |
| E3 Open-offer filings | 14 companies; 13 read as a change in the promoters (or the same owner changing vehicle); 0 others not yet reviewed |
| E4 Call rosters | 80 seats whose listed holder changed; 0 reported; 80 not (69 not yet reviewed) |
| E5 Headlines naming a CEO / MD / CFO | 72 company-seats; 0 reported; 72 not (68 not yet reviewed) |
| E6 Management filings whose PDF gave no text | 91 at 60 companies; 0 name a seat in the headline (covered by E5) |
| E7 Hand-labelled filings (48) | mechanical flag: recall 0.0%, precision None% (tp 0, fp 0, fn 11, tn 37); final list: 0 of 4 labelled changes found |
| E8 Names and quotes found in the documents | 0 of 0 MD / CEO changes, 39 of 39 ownership changes (100.0%); 15 incoming owners profiled, 15 with the quote matched; 0 judge failures |
| E9 Ownership timelines vs NSE's register | 38 of 39 read step by step; 38 with three or more dated steps; the last promoter holding the documents state agrees with the register (within two points) at 34, differs at 0 |
| E10 Listed and trading | 39 of 39 reported companies traded on NSE in the 5 sessions to 2026-12-01; 0 left out of the report as not listed; 1 companies with an ownership change have a filing that speaks of delisting (0 not yet reviewed) |
| E11 Final holdings and the route of acquisition | 34 of 39 ownership changes state the final holding of every side; 39 state the route; the new promoter group agrees with NSE's register (within two points) at 29, differs at 2; a route of 'open offer' and an open-offer filing disagree at 2; 10 companies not yet reviewed |
| E12 Share prices beside the timelines | 742 of 742 dated steps carry a price (0 are dates after the last price file, 0 others have none); 60 session closes compared with a second source (_all_daily_long.csv): 60 agree within 1%, 0 differ; 8 of 8 splits and bonuses borne out by the price on the ex-date; 39 of 39 changes have the announcement and present price (0 companies not yet reviewed) |

**Hard failures:** none.

## E1 — coverage by category

| Category | Read | No text | Failed | Skipped (size) | Other |
|---|---:|---:|---:|---:|---:|
| Acquisition | 6 | 0 | 0 | 0 | 0 |
| Agreements | 2 | 0 | 0 | 0 | 0 |
| Allotment of Securities | 1 | 0 | 0 | 0 | 0 |
| Amalgamation/Merger | 4 | 0 | 0 | 0 | 0 |
| Appointment | 504 | 2 | 0 | 0 | 0 |
| Cessation | 123 | 0 | 1 | 0 | 0 |
| Change in Company Secretary/Compliance Officer | 1 | 0 | 0 | 0 | 0 |
| Change in Director(s) | 242 | 0 | 0 | 0 | 0 |
| Change in Management | 635 | 2 | 0 | 0 | 0 |
| Disclosure of material issue | 5 | 0 | 0 | 0 | 0 |
| Disclosure under SEBI Takeover Regulations | 691 | 713 | 0 | 0 | 0 |
| General Updates | 104 | 1 | 1 | 0 | 0 |
| News Verification | 0 | 0 | 70 | 0 | 0 |
| Offer for sale | 1 | 0 | 0 | 0 | 0 |
| Open Offer | 3 | 3 | 0 | 0 | 0 |
| Outcome of Board Meeting | 587 | 5 | 0 | 1 | 0 |
| Press Release | 35 | 0 | 0 | 0 | 0 |
| Public Announcement-Open Offer | 22 | 0 | 0 | 0 | 0 |
| Resignation | 187 | 0 | 0 | 0 | 0 |
| Resignation of Independent director | 35 | 0 | 0 | 0 | 0 |
| Retirement | 32 | 0 | 0 | 0 | 0 |
| Scheme of Arrangement | 5 | 0 | 0 | 0 | 0 |
| Shareholders meeting | 144 | 1 | 0 | 0 | 0 |
| Updates | 135 | 3 | 1 | 0 | 0 |

## E2 — every major move in the promoter holding

| Company | Promoter holding | Change | Crossed | Verdict | What the skill read | Reviewed |
|---|---|---:|---|---|---|---|
| **INDIACEM** | 28.42% (2024-09-30) → 75.6% (2025-09-30) | +47.18 | above 50% | change_of_control | UltraTech Cement, already a 22.77% shareholder, bought 32.72% from the N. Srinivasan promoter group and another shareholder on 24 December 2024 and became sole promoter.… | — |
| **EMBDL** | 0.0% (2024-09-30) → 42.66% (2025-09-30) | +42.66 | above 25%, from nil | change_of_control | The company had no promoter. NAM Estates, an Embassy Group entity, merged into it under a scheme effective January 24, 2025. Jitendra Virwani, Aditya Virwani and Embassy… | — |
| **ORIENTCEM** | 37.9% (2024-09-30) → 72.66% (2025-09-30) | +34.76 | above 50% | change_of_control | Ambuja Cements, an Adani Group company, bought the CK Birla promoter group's entire stake and shares from certain public shareholders on 22 April 2025, taking sole contr… | — |
| **APTUS** | 53.91% (2024-09-30) → 23.87% (2025-09-30) | -30.04 | below 50%, below 25% | promoter_exit | WestBridge Crossover Fund, a promoter, sold 13.26% in June 2025 and its remaining 16.19% on the exchange on 4 September 2025, taking its holding to nil. Its group trusts… | — |
| **RELIGARE** | 0.0% (2024-09-30) → 25.83% (2025-09-30) | +25.83 | above 25%, from nil | change_of_control | Religare had no identifiable promoter. The Burman Group, a 21.10% public shareholder, completed its open offer in February 2025, took its stake to 25.16%, acquired contr… | — |
| **NAZARA** | 10.05% (2024-09-30) → 35.46% (2025-09-30) | +25.41 | above 25% | new_co_promoter | Axana Estates LLP subscribed to a 5.40% preferential issue at ₹990, which triggered a 26% open offer with Plutus Wealth Management LLP. After the offer the acquirers wer… | — |
| **EPL** | 51.47% (2024-09-30) → 26.4% (2025-09-30) | -25.07 | below 50% | stake_change_no_control_change | Blackstone's vehicle Epsilon BidCo sold 24.9% of EPL to Indorama Netherlands B V (Indorama Ventures) under a share purchase agreement. Blackstone remains the promoter wi… | — |
| **CLEAN** | 74.97% (2024-09-30) → 50.97% (2025-09-30) | -24.00 | — | stake_change_no_control_change | A faction of the Boob family, six promoters, sold 24.0% of the capital in August 2025. Promoter holding fell from 74.97% to 50.97%. The sellers remain promoters with sma… | — |
| **AWL** | 87.87% (2024-09-30) → 63.94% (2025-09-30) | -23.93 | — | promoter_exit | The Adani Group sold its entire 43.94% stake in stages during 2025. The last 20% went in November: 13% to co-promoter Lence (Wilmar) off-market and 7% in a bulk deal. Th… | — |
| **AAVAS** | 26.47% (2024-09-30) → 48.96% (2025-09-30) | +22.49 | — | change_of_control | CVC Capital Partners, through Aquilo House Pte. Ltd., took 22.50% in an open offer and then bought the 26.47% held by promoters Kedaara Capital and Partners Group. On 30… | — |
| **SUDARSCHEM** | 30.55% (2024-09-30) → 8.19% (2025-09-30) | -22.36 | below 25% | promoter_exit | Two of the three Rathi family branches left the promoter group. The Pradeep Rathi branch sold 3.0% on the market in November 2024. The Anuj Rathi and Pradeep Rathi group… | — |
| **VMM** | 76.02% (2024-12-16) → 54.11% (2025-09-30) | -21.91 | — | stake_change_no_control_change | Promoter Samayat Services LLP sold 19.36% of the capital on 18 June 2025 and still holds a majority of about 54%. Earlier, the promoter selling shareholders sold 1,02,56… | — |
| **CEMPRO** | 46.64% (2024-09-30) → 67.46% (2025-09-30) | +20.82 | above 50% | change_of_control | Italian-Thai Development sold its entire 46.64% promoter stake to Renew Exim DMCC of the Adani Group under a share purchase agreement. Renew also acquired 20.83% in the… | — |
| **SAGILITY** | 82.39% (2024-11-11) → 67.38% (2025-09-30) | -15.01 | — | stake_change_no_control_change | Promoter Sagility B.V. sold 15.02% of the capital on the open market around June 2025 and a further 16.42% around November 2025. Its holding fell from 82.39% to 50.95%.… | — |
| **SMLMAH** | 43.96% (2024-09-30) → 58.97% (2025-09-30) | +15.01 | above 50% | change_of_control | Mahindra & Mahindra bought Sumitomo Corporation's 43.96% promoter stake and Isuzu Motors' 15.00% public stake on 1 August 2025. It took sole control and became the promo… | — |
| **IDEA** | 37.32% (2024-09-30) → 25.57% (2025-09-30) | -11.75 | — | dilution_only | The promoter group's holding rose from 37.32% to 38.8% in January 2025 through a preferential allotment to two promoter entities. It then fell to 25.57% by 8 April 2025,… | — |
| **GODREJPROP** | 58.48% (2024-09-30) → 47.05% (2025-09-30) | -11.43 | below 50% | dilution_only | Promoter holding fell from 50.34% after the October 2024 reclassification to 46.48% by 3 December 2024 with no net promoter selling, which implies a share issue the docu… | — |
| **AWFIS** | 28.24% (2024-09-30) → 17.01% (2025-09-30) | -11.23 | below 25% | promoter_exit | Peak XV Partners Investments V, a promoter, sold 7.62% in December 2024, leaving it with about 3.3%. It then asked to be reclassified as public. The board, both exchange… | — |
| **LLOYDSENT** | 73.91% (2024-10-17) → 62.72% (2025-09-30) | -11.19 | — | dilution_only | The promoter-and-group holding fell from 73.91% at 30 June 2025 to 62.72% in a shareholding pattern dated 10 September 2025. No filing explains it. The off-quarter patte… | — |
| **HOMEFIRST** | 23.38% (2024-09-30) → 12.39% (2025-09-30) | -10.99 | — | stake_change_no_control_change | The two promoters sold part of their holdings on the open market in December 2024: True North Fund V LLP sold 5.39% and Aether (Mauritius) Ltd sold 3.6%. Both remain pro… | — |
| **SANOFICONR** | 60.4% (2024-10-10) → 71.27% (2025-09-30) | +10.87 | — | change_of_control | Clayton, Dubilier & Rice (CD&R), through Opal Bidco SAS, bought Sanofi's global consumer healthcare arm Opella, which holds 60.40% of the company. CD&R took ultimate vot… | — |
| **AZAD** | 65.9% (2024-09-30) → 55.42% (2025-09-30) | -10.48 | — | stake_change_no_control_change | Promoter Rakesh Chopdar sold 4.9% of the capital in the open market in June 2025 and still held 54.44% afterwards. Promoter-group holding fell from 65.9% to 55.42% over… | — |
| **KFINTECH** | 33.04% (2024-09-30) → 22.89% (2025-09-30) | -10.15 | below 25% | stake_change_no_control_change | Promoter General Atlantic Singapore Fund Pte Ltd sold 10% of the capital in May 2025 and still holds 21.98% as promoter. Promoter-group holding fell from 32.91% to 22.9%… | — |
| **CGCL** | 69.89% (2024-09-30) → 59.95% (2025-09-30) | -9.94 | — | dilution_only | The promoter group's holding fell from 69.87% to 59.95% between March and June 2025 although promoters sold no shares. This points to the company issuing new shares, tho… | — |
| **GODREJCP** | 63.0% (2024-09-30) → 53.06% (2025-09-30) | -9.94 | — | promoter_exit | After the Godrej family settlement of 30 April 2024, the Jamshyd Godrej and Smita Godrej Crishna branch, including Godrej & Boyce, asked to be reclassified from promoter… | — |
| **PGEL** | 53.42% (2024-09-30) → 43.6% (2025-09-30) | -9.82 | below 50% | stake_change_no_control_change | The Gupta promoter family's holding fell from 53.42% to 49.37% after the December 2024 capital raise, then to 43.72% after the promoters sold shares in May 2025. A 0.32%… | — |
| **PCJEWELLER** | 47.39% (2024-11-12) → 37.6% (2025-09-30) | -9.79 | — | dilution_only | The promoter group's holding fell from 47.39% to 37.6% while no promoter sold any shares. Promoter entities New Track Garments and Balram Garg HUF took new shares in pre… | — |
| **MOTHERSON** | 58.13% (2024-09-30) → 48.58% (2025-09-30) | -9.55 | below 50% | promoter_exit | Sumitomo Wiring Systems and its group entity H. K. Wiring Systems were reclassified from promoter and promoter group to public on 7 May 2025. They kept their 9.53% share… | — |
| **PFOCUS** | 69.87% (2024-09-30) → 60.8% (2025-09-30) | -9.07 | — | promoter_exit | Monsoon Studio Private Limited, a promoter-group entity, was reclassified to public after the exchanges gave no-objection on 2 September 2025. The Malhotra promoters rem… | — |
| **STARCEMENT** | 66.47% (2024-09-30) → 57.59% (2025-09-30) | -8.88 | — | stake_change_no_control_change | The promoter group led by Sajjan Bhajanka sold 9.06% of the capital on the open market, and bought 0.31%. UltraTech Cement acquired 8.42% on the open market as a non-pro… | — |
| **TI** | 40.14% (2024-09-30) → 31.5% (2025-11-20) | -8.64 | — | dilution_only | The promoter-and-group holding fell from 40.14% to 31.5% while the promoters disclosed no sales or purchases. This points to dilution from new shares issued by the compa… | — |
| **360ONE** | 14.78% (2024-10-29) → 6.26% (2025-09-30) | -8.52 | — | promoter_exit | Promoters Nirmal Jain and Venkataraman Rajamani, with sixteen related promoter-group entities, were reclassified from promoter to public on 5 May 2025. Their shares simp… | — |
| **GVT&D** | 59.38% (2024-09-30) → 51.0% (2025-09-30) | -8.38 | — | stake_change_no_control_change | Promoter Grid Equipments Private Ltd sold 8.38% of the capital, disclosed on 2024-11-29. Promoter-group holding fell from 59.38% to 51.0% and stayed there through Septem… | — |
| **ONESOURCE** | 37.77% (2024-12-01) → 29.77% (2025-09-30) | -8.00 | — | stake_change_no_control_change | Promoter Tenshi Pharmaceuticals sold 3.49% in the open market, disclosed on 4 February 2025, and held 34.28% afterwards. The promoter-group holding fell from 37.77% to 2… | — |
| **VOLTAMP** | 38.0% (2024-09-30) → 30.0% (2025-09-30) | -8.00 | — | stake_change_no_control_change | The Patel promoter group sold about 8% of Voltamp on the open market. Taral K Patel sold his 0.2% in May 2025 and Kunjal L. Patel sold 7.79% in September 2025. Promoter… | — |
| **INDIGO** | 49.29% (2024-09-30) → 41.58% (2025-09-30) | -7.71 | — | stake_change_no_control_change | Promoters Rakesh Gangwal and The Chinkerpoo Family Trust sold 7.68% of the capital in two tranches, in May and August 2025. Promoter-group holding fell from 49.27% to 41… | — |
| **GRAVITA** | 63.37% (2024-09-30) → 55.88% (2025-09-30) | -7.49 | — | stake_change_no_control_change | Promoter Rajat Agrawal sold 3.39% of the capital in the open market, disclosed on 27 May 2025, and holds 32.38% after. Promoter-group holding fell from 59.27% to 55.88%.… | — |
| **ZFCVINDIA** | 67.49% (2024-09-30) → 60.0% (2025-09-30) | -7.49 | — | stake_change_no_control_change | The promoter, Wabco Asia Private Ltd, sold about 4.32% in the open market in November 2024 and a further 3.16% in June 2025. Its holding fell from 67.49% to 60.0%. It re… | — |
| **HCG** | 71.23% (2024-09-30) → 63.78% (2025-09-30) | -7.45 | — | change_of_control | CVC's vehicle Aceso sold its controlling stake in HCG to KKR's Hector Asia Holdings II at ₹445 a share. KKR took sole control on 30 May 2025 and made a 26% open offer. A… | — |
| **COHANCE** | 50.1% (2024-09-30) → 57.49% (2025-09-30) | +7.39 | — | stake_change_no_control_change | Promoter Jusmiral Holdings Limited sold 8.93% of the capital in the open market in September 2025 and still holds 57.49%. The promoter holding had earlier risen from 50.… | — |
| **TDPOWERSYS** | 34.27% (2024-09-30) → 26.88% (2025-09-30) | -7.39 | — | stake_change_no_control_change | In May 2025 three promoters sold about 6.3% of the capital on the open market, taking the promoter group from 33.22% to 26.88%. Earlier, about 1.05% left the promoter co… | — |
| **LLOYDSENGG** | 56.38% (2024-10-15) → 49.26% (2025-09-30) | -7.12 | below 50% | dilution_only | The promoter group's holding fell from 56.38% to 49.26%, mostly around the June 2025 rights issue, in which promoter Lloyds Enterprises Limited acquired 5.62%. Promoters… | — |
| **DBL** | 70.15% (2024-09-30) → 63.14% (2025-09-30) | -7.01 | — | dilution_only | The promoter-and-group holding fell from 70.15% to 63.14% in June 2025 because the company allotted 16,229,862 new equity shares to four non-promoter investors. Promoter… | — |
| **AETHER** | 81.79% (2024-09-30) → 75.0% (2025-09-30) | -6.79 | — | stake_change_no_control_change | Promoter Purnima Ashwin Desai sold 6.77% of the capital in May 2025, taking the promoter group from 81.77% to 75.0%. The same promoters remain and still control the comp… | — |
| **ANGELONE** | 35.61% (2024-09-30) → 28.91% (2025-09-30) | -6.70 | — | promoter_exit | Nineteen members of the Thakkar promoter group, mainly nephews Lalit and Deepak Thakkar, were reclassified from promoter to public with exchange approval on 27 June 2025… | — |
| **DIACABS** | 90.58% (2024-09-30) → 84.02% (2025-09-30) | -6.56 | — | stake_change_no_control_change | Promoters GSEC Ltd and Monarch Infraparks each sold 2.99% of the capital in June 2025, taking the promoter holding from 90.0% to 84.02%. The same promoters remain in con… | — |
| **GODREJAGRO** | 74.03% (2024-09-30) → 67.53% (2025-09-30) | -6.50 | — | promoter_exit | Forty-six promoter-group members, namely Jamshyd Godrej and Smita Godrej Crishna family members, their trusts and related entities, together holding 6.47%, were reclassi… | — |
| **SKYGOLD** | 58.24% (2024-10-17) → 51.74% (2025-09-30) | -6.50 | — | stake_change_no_control_change | The promoter group's holding fell from 58.24% to 51.74%. Promoter Darshan Ramesh Chauhan disclosed an open-market sale of 4.97% in June 2025; management said the net sal… | — |
| **JUBLINGREA** | 51.47% (2024-09-30) → 45.22% (2025-09-30) | -6.25 | below 50% | stake_change_no_control_change | Promoter entities of the Shyam Sunder Bhartia Family Trust group sold 6.25% of the capital, disclosed on 18 June 2025. The promoter-group holding fell from 51.47% to 45.… | — |
| **AVALON** | 50.7% (2024-09-30) → 44.46% (2025-09-30) | -6.24 | below 50% | stake_change_no_control_change | Promoters Bhaskar Srinivasan, BBS Family Trust and KBS Family Trust sold 5.71% of the capital in June 2025. Promoter-and-group holding fell from 50.57% to 44.6%, then 44… | — |
| **HFCL** | 36.24% (2024-09-30) → 30.02% (2025-09-30) | -6.22 | — | stake_change_no_control_change | Promoter entity MN Ventures Private Limited sold about 3.97% of HFCL in the open market in two tranches. Promoter-group holding fell from 35.89% to 30.02%. The same prom… | — |
| **BIOCON** | 60.64% (2024-09-30) → 54.45% (2025-09-30) | -6.19 | — | dilution_only | The promoter-and-group holding fell from 60.64% to 54.45% in the shareholding pattern dated 2025-06-19. Reg 29 disclosures show the promoters sold and bought 0.0%, so th… | — |
| **BLUEJET** | 86.0% (2024-09-30) → 79.81% (2025-09-30) | -6.19 | — | stake_change_no_control_change | Promoter Akshay Bansarilal Arora sold 10,734,529 shares (6.19% of capital) through an exchange Offer for Sale on 10 and 11 September 2025 to meet the minimum public shar… | — |
| **AIIL** | 74.95% (2024-09-30) → 68.79% (2025-09-30) | -6.16 | — | stake_change_no_control_change | Promoter entity Mentor Capital Limited sold about 6.15% of Authum on the open market in July and August 2025. Promoter-group holding fell from 74.95% to 68.79%. Mentor C… | — |
| **AVL** | 53.23% (2024-11-05) → 47.32% (2025-09-30) | -5.91 | below 50% | stake_change_no_control_change | Promoter Yashovardhan Sinha sold 5.07% of the capital on the open market, disclosed on 11 September 2025, and holds 27.48% after. Promoter-group holding fell from 53.23%… | — |
| **PARAS** | 58.94% (2024-09-30) → 53.2% (2025-09-30) | -5.74 | — | stake_change_no_control_change | Five promoters sold a combined 3.85% of the capital on the open market, disclosed on 21 May 2025. Promoter-and-group holding fell from 58.94% in September 2024 to 53.2%… | — |
| **ANANDRATHI** | 47.99% (2024-09-30) → 42.72% (2025-09-30) | -5.27 | — | promoter_exit | Amit Rathi, a promoter-group member holding 4.58%, was reclassified as a public shareholder on 23 May 2025 after a family settlement with Anand Rathi. He kept his shares… | — |
| **MTARTECH** | 36.42% (2024-09-30) → 31.41% (2025-09-30) | -5.01 | — | promoter_exit | Two promoter-group members, D Anitha Reddy and Usha Reddy Chigarapalli (with persons acting in concert), sold their entire holdings on the open market in December 2024.… | — |
| **JSWDULUX** | 74.76% (2024-09-30) → 69.76% (2025-09-30) | -5.00 | — | change_of_control | The Akzo Nobel group agreed on 27 June 2025 to sell its 74.76% promoter stake to JSW Paints. One seller sold 5% on the market, JSW Paints took the remaining 69.76% under… | — |
| **YATHARTH** | 66.54% (2024-09-30) → 61.64% (2025-09-30) | -4.90 | — | dilution_only | Promoter-and-group holding fell from 66.54% to 61.44% in the December 2024 quarter although promoters sold no shares, which points to a share issue by the company (not d… | — |
| **TIMETECHNO** | 51.56% (2024-09-30) → 47.46% (2025-11-11) | -4.10 | below 50% | dilution_only | The promoter-and-group holding was steady at 51.56–51.62% through 2025-09-30 and fell to 47.46% in a shareholding pattern dated 2025-11-11. No filing explains it. The of… | — |
| **JUBLPHARMA** | 50.68% (2024-09-30) → 47.68% (2025-09-30) | -3.00 | below 50% | stake_change_no_control_change | The promoter group (Shyam Sunder Bhartia Family Trust through its trustees, Jubilant Enpro and Nikita Resources) sold 3% of the capital in June 2025. Promoter holding fe… | — |
| **ZENTEC** | 51.26% (2024-09-30) → 48.51% (2025-09-30) | -2.75 | below 50% | promoter_exit | Ravi Kumar Midathala, a promoter holding 0.55%, asked to be reclassified as a public shareholder after retiring as Whole-Time Director. The Board approved and NSE and BS… | — |
| **VIPIND** | 51.74% (2024-09-30) → 49.73% (2025-09-30) | -2.01 | below 50% | change_of_control | The Dilip Piramal family agreed on 13 July 2025 to sell up to 31.89% to a consortium led by Multiples Private Equity at ₹388. Multiples took control and became promoter… | — |
| **SHAREINDIA** | 50.43% (2024-09-30) → 48.61% (2025-09-30) | -1.82 | below 50% | dilution_only | The promoter-and-group holding slipped from 50.43% to 48.44% in the December 2024 quarter and then stayed near 48.6%. Management said the promoters have not sold any sha… | — |
| **NAVA** | 48.85% (2024-09-30) → 50.13% (2025-09-30) | +1.28 | above 50% | dilution_only | Promoter-group holding rose from 48.89% to 50.13% by 24 March 2025 with no net promoter buying, which points to a reduced share capital such as a buyback; the filings do… | — |
| **CHOLAFIN** | 50.24% (2024-09-30) → 49.88% (2025-09-30) | -0.36 | below 50% | none | Two promoter-group entities holding no shares, Yanmar Coromandel Agrisolutions and Coromandel Engineering, asked to be reclassified as public. The Board approved this on… | Read 2026-12-03 (year to 2025-11-26): two promoter-group entities holding no shares asked to be reclassified; the holding only drifted across 50%. No change of owner. |
| **WELCORP** | 50.01% (2024-09-30) → 49.77% (2025-09-30) | -0.24 | below 50% | none | No ownership change is shown. The promoter-and-group holding drifted from 50.01% to 49.77% between March and September 2025. No filing explains the 0.24-point decline, a… | Read 2026-12-03 (three years): the promoter holding drifts either side of 50% (49.77%–50.01%); the same promoters throughout. |

## E3 — open-offer filings not read as a change of control

| Company | Verdict | What the skill read | Reviewed |
|---|---|---|---|
| **FORTIS** | stake_change_no_control_change | IHH Healthcare, promoter since its 2018 preferential allotment with 31.17%, finally ran its long-stalled mandatory open offer for up to 26.10% after SEBI cleared it on 1 October 2025. The offer compl… | Read 2026-12-03 (year to 2025-11-26): IHH Healthcare has been the promoter since 2018; the open offer of 2025 is the long-stalled one that followed that acquisition. Same controller: a stake change, not a new owner. |

## E4 — a seat whose holder differs between the calls, not reported

| Company | Seat | Earlier call lists | Later call lists | Calls | The skill | Reviewed |
|---|---|---|---|---|---|---|
| **ACC** | CEO | ajay kapur | vinod bahety | Nov 2024 → Nov 2025 | not a candidate | Read 2026-11-26: the cement-business CFO moved on 22 November 2025 (Orient Cement filing of 21 November 2025), four days before the window opens; the filings in the window only list the successor. |
| **ADANIGREEN** | CEO | amit singh | ashish khanna | Feb 2025 → Nov 2025 | not a candidate | — |
| **AMBUJACEM** | CEO | ajay kapur | vinod bahety | Nov 2024 → Nov 2025 | not a candidate | Read 2026-11-26: the cement-business CFO moved on 22 November 2025 (Orient Cement filing of 21 November 2025), four days before the window opens; the filings in the window only list the successor. |
| **ARVINDFASN** | MD | shailesh chaturvedi | amisha jain | Aug 2025 → Nov 2025 | not a candidate | — |
| **ASKAUTOLTD** | MD | kuldeep singh rathee | aman rat hee, aman rathee | Nov 2024 → Nov 2025 | not a candidate | — |
| **AWL** | CEO | angshu mallick | shrikant kanhere | Nov 2024 → Nov 2025 | not a candidate | — |
| **AWL** | MD | angshu mallick | shrikant kanhere | May 2025 → Nov 2025 | not a candidate | — |
| **AXISCADES** | CEO | arun krishnamurth i | anurag sharma | Nov 2024 → Aug 2025 | not a candidate | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **BANDHANBNK** | MD | ratan kumar kesh | partha pratim seng upta | Oct 2024 → Nov 2025 | not a candidate | — |
| **BHARTIARTL** | CEO | gopal vittal | shashwat sharma | Nov 2024 → Nov 2025 | not a candidate | — |
| **BHARTIHEXA** | CEO | gopal vittal | shashwat sharma | Nov 2024 → Nov 2025 | not a candidate | — |
| **CELLO** | MD | gawav rathod | gaurav rathod | Nov 2024 → Nov 2025 | not a candidate | — |
| **CENTRALBK** | CEO | m v rao | kalyan kumar | Oct 2024 → Oct 2025 | not a candidate | — |
| **CENTRALBK** | MD | m v rao | kalyan kumar | Oct 2024 → Oct 2025 | not a candidate | — |
| **COHANCE** | CEO | naresh jain | yann d herve | Dec 2024 → Nov 2025 | not a candidate | — |
| **COHANCE** | MD | vivek sharma | prasada raju | Feb 2025 → Aug 2025 | not a candidate | — |
| **CREDITACC** | MD | udaya kumar hebbar | ganesh narayanan | Oct 2024 → Nov 2025 | not a candidate | — |
| **CYIENT** | CEO | karthik natarajan, karthikeyan natarajan | sukamal banerjee | Nov 2024 → May 2025 | not a candidate | — |
| **DCMSHRIRAM** | MD | ajit shriram | ajay shriram | Nov 2024 → Nov 2025 | not a candidate | — |
| **FEDFINA** | CEO | anil kothuri | parvez mulla | Oct 2024 → Oct 2025 | not a candidate | — |
| **FEDFINA** | MD | anil kothuri | parvez mulla | Oct 2024 → Oct 2025 | not a candidate | — |
| **FINPIPE** | MD | ajit venkataraman | udipt agarwal | Oct 2024 → Nov 2025 | not a candidate | — |
| **GMMPFAUDLR** | CEO | tarak patel, thomas kehl | dhananjay bajpeyee | Nov 2024 → Nov 2025 | not a candidate | — |
| **GRASIM** | MD | hari krishna agarwal, harikrishna agarwal, krishna agarwal | himanshu kapania | Nov 2024 → Nov 2025 | not a candidate | — |
| **GREAVESCOT** | CEO | k vijaya kumar, narasimha jayakumar | parag satpute | Nov 2024 → Nov 2025 | not a candidate | — |
| **GREAVESCOT** | MD | arup basu | parag satpute, vikas singh | Nov 2024 → Nov 2025 | not a candidate | — |
| **GRSE** | MD | cmde p r hari | commodore p r hari | Feb 2025 → Aug 2025 | not a candidate | — |
| **HEROMOTOCO** | CEO | rahul arora | v s ka sbeka r, vikram kasbekar | Nov 2024 → Nov 2025 | not a candidate | — |
| **HINDUNILVR** | CEO | rohit jawa | is rohlt jclwa, rohlt jawa | Oct 2024 → Apr 2025 | not a candidate | — |
| **HINDUNILVR** | MD | rohit jawa | priya nair | Oct 2024 → Oct 2025 | not a candidate | — |
| **IDEA** | CEO | akshaya moondra | abhijit kishore | Dec 2024 → Nov 2025 | not a candidate | Read 2026-11-26: the CEO changed on 19 August 2025 (filing of 14 August 2025), before the window. |
| **INDIANB** | CEO | s l jain, shanti lal jain | binod kumar | Nov 2024 → Oct 2025 | not a candidate | — |
| **INDIANB** | MD | s l jain, shanti lal jain | binod kumar | Nov 2024 → Oct 2025 | not a candidate | — |
| **INDUSINDBK** | CEO | sumant kathpalia | rajiv anand | Oct 2024 → Oct 2025 | not a candidate | — |
| **INDUSINDBK** | MD | suman t kathpalia, sumant kathpalia | rajiv anand | Oct 2024 → Oct 2025 | not a candidate | — |
| **INOXWIND** | CEO | kailash tarachandani | mathu sudhana, s k mathu sudhana, sanjeev agarwal | Feb 2025 → Nov 2025 | not a candidate | Read 2026-11-26: the roster read "InoxGFL Group" as a name; the same group CFO continues. |
| **IPCALAB** | MD | jit kumar jain | a k jain | Nov 2024 → Nov 2025 | not a candidate | — |
| **IRCTC** | MD | rabindra mishra | sanjay kumar jain | Feb 2025 → Nov 2025 | not a candidate | — |
| **JINDALSTEL** | CEO | pankaj malhan | gautam malhotra | Nov 2024 → Nov 2025 | not a candidate | — |
| **JSWINFRA** | CEO | arun maheshwari | rinkesh roy | Nov 2024 → Oct 2025 | not a candidate | — |
| **JSWINFRA** | MD | arun maheshwari | rinkesh roy | Nov 2024 → Oct 2025 | not a candidate | — |
| **JUBLPHARMA** | CEO | chris preti, giuliano perfetti, harsher singh, jaidev rajpal, jaidev sanjeev rajpal, syed kazmi | deepak jain | Feb 2025 → Jul 2025 | not a candidate | — |
| **JUBLPHARMA** | MD | arjun s bhartia, priyavrat bhartia | deepak jain | Feb 2025 → Jul 2025 | not a candidate | — |
| **KAYNES** | MD | ramesh kannan | muthukumar narayanaswamy | Nov 2024 → Nov 2025 | not a candidate | — |
| **KTKBANK** | CEO | srikrishnan h | raghavendra s bhat | Oct 2024 → Nov 2025 | not a candidate | — |
| **KTKBANK** | MD | srikrishnan h | raghavendra s bhat | Oct 2024 → Nov 2025 | not a candidate | — |
| **LEMONTREE** | CEO | saurabh shatdal | neelendra singh | Aug 2025 → Nov 2025 | not a candidate | Read 2026-11-26: Kapil Sharma signs as Executive Director & CFO in filings of September to November 2026; the roster picked another person. |
| **LEMONTREE** | MD | patanjali keswani | neelendra singh | Nov 2024 → Nov 2025 | not a candidate | Read 2026-11-26: Kapil Sharma signs as Executive Director & CFO in filings of September to November 2026; the roster picked another person. |
| **LICI** | CEO | siddhartha mohanty | r doraiswamy | Sep 2024 → Nov 2025 | not a candidate | — |
| **LTM** | CEO | debashis chatterjee | venu lambu | Oct 2024 → Oct 2025 | not a candidate | — |
| **LTM** | MD | debashis chatterjee | venu lambu | Oct 2024 → Oct 2025 | not a candidate | — |
| **MAPMYINDIA** | MD | rakesh verma | m r rohan verma | Nov 2024 → Nov 2025 | not a candidate | — |
| **MFSL** | CEO | prashant tripathy | sumit madan | May 2025 → Nov 2025 | not a candidate | — |
| **MFSL** | MD | prashant tripathy | sumit madan | May 2025 → Nov 2025 | not a candidate | — |
| **NEOGEN** | MD | harin kanani | anurag surana | Nov 2024 → Nov 2025 | not a candidate | — |
| **PNB** | MD | atul kumar goel | ashok chandra | Nov 2024 → Oct 2025 | not a candidate | — |
| **PTC** | MD | pankaj goel | manoj kumar jhawar | Nov 2024 → Nov 2025 | not a candidate | — |
| **PURVA** | CEO | abhishek kapoor | mallanna sasalu, rajat rastogi | Nov 2024 → Nov 2025 | not a candidate | — |
| **RECLTD** | MD | vivek kumar dewangan | jitendra srivastava | Nov 2024 → Nov 2025 | not a candidate | — |
| **RRKABEL** | MD | shreegopal kabra | mahendrakumar kabra | Oct 2024 → Nov 2025 | not a candidate | — |
| **SBICARD** | CEO | abhijit chakravorty | salila pande | Nov 2024 → Oct 2025 | not a candidate | — |
| **SBICARD** | MD | abhijit chakravorty | salila pande | Nov 2024 → Oct 2025 | not a candidate | — |
| **SJVN** | MD | r k chaudhary sir | bhupender gupta | Feb 2025 → Nov 2025 | not a candidate | — |
| **SUBROS** | CEO | parmod kumar duggal | from sub | Nov 2024 → Nov 2025 | not a candidate | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **SUNPHARMA** | CEO | abhay gandhi, kirti ganorkar | richard ascroft | Nov 2024 → Nov 2025 | not a candidate | Read 2026-11-26: no filing in the window or the lead-in states a change of Managing Director; the hand-over predates the documents read. Not confirmed from a filing. |
| **SUNPHARMA** | MD | dilip shanghvi | kirti ganorkar | Nov 2024 → Nov 2025 | not a candidate | Read 2026-11-26: no filing in the window or the lead-in states a change of Managing Director; the hand-over predates the documents read. Not confirmed from a filing. |
| **SURYAROSNI** | CEO | jitendra agrawal | vasumitra pandey | Nov 2024 → Nov 2025 | not a candidate | — |
| **SWSOLAR** | CEO | amit jain | c k thakur | Oct 2024 → Oct 2025 | not a candidate | — |
| **SYNGENE** | MD | jonathan hunt | peter bains | Oct 2024 → Nov 2025 | not a candidate | — |
| **TECHNOE** | MD | p p guptaji | p p gupta | Nov 2024 → Aug 2025 | not a candidate | — |
| **TEJASNET** | CEO | anand athr eya, anand athreya | arnob roy | Oct 2024 → Jul 2025 | not a candidate | — |
| **TRIVENI** | CEO | sameer sinha | rajiv rajpal | Nov 2024 → Nov 2025 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **UNIONBANK** | MD | a manimekhalai | asheesh pandey | Oct 2024 → Nov 2025 | not a candidate | — |
| **UPL** | CEO | ashish dobhal, bhupen dubey, mike frank, raj tiwari | global crop protection upl corp, india crop protection upl sas | Nov 2024 → Nov 2025 | not a candidate | — |
| **VEDL** | CEO | chris griffith, sunil gupta | deshnee naidoo, rajiv kumar | Nov 2024 → Nov 2025 | not a candidate | — |
| **VIYASH** | CEO | raja ram | hari babu | Oct 2024 → Nov 2025 | not a candidate | — |
| **VOLTAS** | MD | pradeep bakshi | mukundan menon | Sep 2024 → Nov 2025 | not a candidate | — |
| **WELCORP** | CEO | ashish prasad | vipul mathur | Feb 2025 → Nov 2025 | not a candidate | — |
| **ZENTEC** | MD | ashok atluri | afzal malkani | Nov 2024 → Aug 2025 | not a candidate | — |
| **ZFCVINDIA** | MD | p kaniappan | paramjit singh chadha, singh chadha | Nov 2024 → Nov 2025 | not a candidate | — |

## E5 — a headline names a seat, no change reported

| Company | Seat | Date | Headline | The skill | Reviewed |
|---|---|---|---|---|---|
| **AKUMS** | CEO/MD | 2025-05-26 | [Akums Drugs and Pharmaceuticals Limited has informed the Exchange about General Updates_Resignation of Mr. Amrut Medhek…](https://nsearchives.nseindia.in/corporate/NSEAKUMS10_26052025191735_AKUMSOUTCOME26052025.pdf) | not a candidate | — |
| **ANGELONE** | CEO/MD | 2025-01-13 | [Angel One Limited has informed the Exchange regarding a press release dated January 13, 2025, titled "Angel One Appoint…](https://nsearchives.nseindia.in/corporate/ANGEL8896_13012025191900_PressreleaseKMP13012025upload.pdf) | not a candidate | — |
| **ARVINDFASN** | CEO/MD | 2025-07-16 | [Arvind Fashions Limited has informed the Exchange regarding a press release dated July 16, 2025, titled "Arvind Fashion…](https://nsearchives.nseindia.in/corporate/ARVINDFASN_16072025202133_Intimation.pdf) | not a candidate | — |
| **ASTERDM** | CEO/MD | 2025-09-30 | [Aster DM Healthcare Limited has informed the Exchange regarding Resignation of Dr Harsha Rajaram as CEO-Aster Digital H…](https://nsearchives.nseindia.in/corporate/ASTERDM2_30092025115043_SE_Intimation_30092025.pdf) | not a candidate | — |
| **AWFIS** | CEO/MD | 2025-05-26 | [Awfis Space Solutions Limited has informed the Exchange regarding a press release dated May 26, 2025, titled "Awfis Ele…](https://nsearchives.nseindia.in/corporate/AWFIS2014_26052025155800_Sumit.pdf) | not a candidate | — |
| **AXISCADES** | CEO/MD | 2025-01-15 | [AXISCADES Technologies Limited has informed the Exchange regarding a press release dated January 15, 2025, titled "AXIS…](https://nsearchives.nseindia.in/corporate/AXISCADES_15012025163307_PressReleaseCEO.pdf) | not a candidate | — |
| **BSOFT** | CEO/MD | 2025-10-08 | [BIRLASOFT LIMITED has informed the Exchange regarding a press release dated October 08, 2025, titled "Birlasoft Appoint…](https://nsearchives.nseindia.in/corporate/BSOFT_08102025112051_SEPressreleasesigned.pdf) | not a candidate | — |
| **CENTRALBK** | CEO/MD | 2025-07-31 | [Central Bank of India has informed the Exchange about Retirement of Shri Matam Venkat Rao, Managing Director & CEO](https://nsearchives.nseindia.in/corporate/CENTRALBK_31072025225831_Final_SE_V_MVRAO.pdf) | not a candidate | — |
| **CGCL** | CEO/MD | 2025-10-04 | [Capri Global Capital Limited has informed the Exchange regarding Appointment of Mr. Monu Ratra as Chief Executive Offic…](https://nsearchives.nseindia.in/corporate/CGCL_04102025140416_Outcome_of_Board_Meeting_04Oct_25.pdf) | not a candidate | — |
| **CONCOR** | CEO/MD | 2025-02-04 | [Container Corporation Of India Limited has informed the Exchange about General Updates-Appointment of Shri Sanjay Swaru…](https://nsearchives.nseindia.in/corporate/CONCOR_04022025132652_CONCOR_SE_04022025.pdf) | not a candidate | — |
| **CREDITACC** | CEO/MD | 2025-08-06 | [CREDITACCESS GRAMEEN LIMITED has informed the Exchange regarding Appointment of Mr Ganesh Narayanan as Managing Directo…](https://nsearchives.nseindia.in/corporate/CREDITACC_06082025131843_06082025_Appointment.pdf) | not a candidate | — |
| **CYIENT** | CEO/MD | 2025-02-19 | [Cyient Limited has informed the Exchange regarding a press release dated February 19, 2025, titled "Mr. Sukamal Banerje…](https://nsearchives.nseindia.in/corporate/CYIENT_19022025213931_19022025PRSigned.pdf) | not a candidate | — |
| **DATAPATTNS** | CEO/MD | 2025-08-11 | [Data Patterns (India) Limited has informed the Exchange regarding Appointment of Mr Rangarajan as Chairman & Managing D…](https://nsearchives.nseindia.in/corporate/Datapatterns_11082025191105_IntimationunderReg30.pdf) | not a candidate | — |
| **EIEL** | CEO/MD | 2025-08-29 | [Enviro Infra Engineers Limited has informed the Exchange regarding Appointment of Mr Manish Jain as Managing Director o…](https://nsearchives.nseindia.in/corporate/ENVIRO_29082025205303_Intimation_MJ.pdf) | not a candidate | — |
| **EMBDL** | CEO/MD | 2025-03-04 | [Equinox India Developments Limited has informed the Exchange regarding a press release dated March 04, 2025, titled "Pr…](https://nsearchives.nseindia.in/corporate/IBREL_04032025102534_EMBDL_Press_Release_Signed.pdf) | not a candidate | — |
| **EPL** | CEO/MD | 2025-10-08 | [EPL Limited has informed the Exchange regarding a press release dated October 08, 2025, titled "Blackstone-backed EPL a…](https://nsearchives.nseindia.in/corporate/Sonia_Gupte_08102025183419_OutcomeOfBMsd.pdf) | not a candidate | — |
| **FINPIPE** | CEO/MD | 2025-08-02 | [Finolex Industries Limited has informed the Exchange about Intimation regarding resignation of the Managing Director of…](https://nsearchives.nseindia.in/corporate/FINPIPE2_02082025212041_Outcome.pdf) | not a candidate | — |
| **GMMPFAUDLR** | CEO/MD | 2025-08-07 | [GMM Pfaudler Limited has informed the Exchange regarding Resignation of Mr Aseem Joshi as Chief Executive Officer of th…](https://nsearchives.nseindia.in/corporate/GMMPFAUDLR_07082025170850_CEOResignation.pdf) | not a candidate | — |
| **GNFC** | CEO/MD | 2025-02-14 | [Gujarat Narmada Valley Fertilizers and Chemicals Limited has informed the Exchange about appointment of Dr. T. Nataraja…](https://nsearchives.nseindia.in/corporate/rajeshpillai8741_14022025175645_Appointment_MD_Chairman_Signed.pdf) | not a candidate | — |
| **GODREJAGRO** | CEO/MD | 2025-09-02 | [Godrej Agrovet Limited has informed the Exchange regarding a press release dated September 02, 2025, titled "Mr. Sunil…](https://nsearchives.nseindia.in/corporate/GODREJAGRO_02092025105521_BSENSEMEDIARELEASE.pdf) | not a candidate | — |
| **GREAVESCOT** | CEO/MD | 2024-11-29 | [Greaves Cotton Limited has informed the Exchange regarding a press release dated November 29, 2024, titled " Neeraj Sha…](https://nsearchives.nseindia.in/corporate/GREAVESCOT_29112024175516_Greaves291124.pdf) | not a candidate | — |
| **GRSE** | CEO/MD | 2025-05-02 | [In terms of Regulation 30 of SEBI (LODR) Regulations, 2015, we would like to inform that, in pursuance to Ministry of D…](https://nsearchives.nseindia.in/corporate/GRSE_02052025172844_Additional_Charge_to_CMD_of_Director_Personnel.pdf) | not a candidate | — |
| **GSFC** | CEO/MD | 2025-08-04 | [Gujarat State Fertilizers & Chemicals Limited has informed the Exchange regarding Resignation of Kamal Dayani as Managi…](https://nsearchives.nseindia.in/corporate/GSFC_04082025160341_ResgKamalDayani04082025.pdf) | not a candidate | — |
| **HEROMOTOCO** | CEO/MD | 2025-09-08 | [Pursuant to the Regulation 30 of SEBI Listing Regulations, please find attached the disclosure w.r.t. appointment of Mr…](https://nsearchives.nseindia.in/corporate/HEROMOTO_08092025091820_Stkintimation08092025.pdf) | not a candidate | — |
| **HINDPETRO** | CEO/MD | 2025-03-13 | [The Exchange has sought clarification from Hindustan Petroleum Corporation Limited with respect to recent news item cap…](https://nsearchives.nseindia.in/corporate/HINDPETRO1_13032025172857_CMD-appointment-clarificatin-NSE.pdf) | not a candidate | — |
| **HINDUNILVR** | CEO/MD | 2025-08-28 | [Intimation of Postal Ballot Notice for the appointment of Ms. Priya Nair as Managing Director and Chief Executive Offic…](https://nsearchives.nseindia.in/corporate/HINDUNILVR_28082025193732_SEIntimationPBNoticesigned.pdf) | not a candidate | — |
| **HYUNDAI** | CEO/MD | 2025-11-11 | [Hyundai Motor India Limited has informed the Exchange regarding Notice of Postal Ballot for the Appointment of Mr. Taru…](https://nsearchives.nseindia.com/corporate/HMILNSE_11112025141115_Postal_Ballot_Notice.pdf) | not a candidate | — |
| **IDEA** | CEO/MD | 2025-08-14 | [Vodafone Idea Limited has informed the Exchange regarding Appointment of Abhijit Kishore as Chief Executive Officer of…](https://nsearchives.nseindia.in/corporate/IDEA_14082025183111_SEIntimationKMPChangesSigned.pdf) | not a candidate | — |
| **INDIANB** | CEO/MD | 2024-11-26 | [The Exchange has sought clarification from Indian Bank with respect to recent news item captioned Indian Bank shares su…](https://nsearchives.nseindia.in/corporate/INDIANB_26112024100945_SE_New_Clarification.pdf) | not a candidate | — |
| **INDUSINDBK** | CEO/MD | 2025-08-04 | [Indusind Bank Limited has informed the Exchange regarding appointment of Mr. Rajiv Anand (DIN:02541753) as Managing Dir…](https://nsearchives.nseindia.in/corporate/INDUSINDBK3_04082025220403_SEAppointmentOfMDCEO04082025.pdf) | not a candidate | — |
| **IREDA** | CEO/MD | 2025-05-01 | [Extension of tenure of appointment of Shri Pradip Kumar Das, CMD, IREDA](https://nsearchives.nseindia.in/corporate/IREDAEQ_01052025160907_signedIntimationstockexchangecmd.pdf) | not a candidate | — |
| **JINDALSTEL** | CEO/MD | 2025-10-28 | [JINDAL STEEL LIMITED has informed the Exchange regarding Appointment of Mr Gautam as Chief Executive Officer of the com…](https://nsearchives.nseindia.in/corporate/JINDALSTEL_28102025181452_Binder2_signed.pdf) | not a candidate | — |
| **JSL** | CEO/MD | 2025-06-25 | [Appointment of Mr. Tarun Kumar Khulbe, CEO & Whole-time Director as also the Chief Financial Officer of the Company](https://nsearchives.nseindia.in/corporate/JSL_25062025140636_StockExchangeIntimation250625.pdf) | not a candidate | — |
| **KAJARIACER** | CEO/MD | 2025-09-29 | [Pursuant to the provisions of the Listing Regulations, we wish to inform you that the Board of Directors ( Board ) of K…](https://nsearchives.nseindia.in/corporate/KAJARIACER_29092025121858_Outcome_BM.pdf) | not a candidate | — |
| **KAYNES** | CEO/MD | 2025-09-19 | [Kaynes Technology India Limited has informed the Exchange regarding Resignation of Mr Rajesh Sharma as Chief Executive…](https://nsearchives.nseindia.in/corporate/KAYNESTECH_19092025112318_ResignationofRajeshsharmaSigned.pdf) | not a candidate | — |
| **KTKBANK** | CEO/MD | 2025-06-29 | [The Karnataka Bank Limited has informed the Exchange regarding a press release dated Jun 29, 2025, titled "Resignation…](https://nsearchives.nseindia.in/corporate/KTKBANK_29062025214241_SEFilingMDEDResignPressRelease29062025Signed.pdf) | not a candidate | — |
| **LICI** | CEO/MD | 2025-05-14 | [Life Insurance Corporation Of India has informed the Exchange regarding 'appointment of Shri Dinesh Pant as Managing Di…](https://nsearchives.nseindia.in/corporate/LIC_BOARD_14052025220207_Intimation_DPMD.pdf) | not a candidate | Read 2026-11-26: one of several Managing Directors serving under the chief executive (LIC's CEO & MD, SBI's Chairman). |
| **LTM** | CEO/MD | 2025-05-30 | [LTIMindtree Limited has informed the Exchange regarding a press release dated May 30, 2025, titled "LTIMindtree announc…](https://nsearchives.nseindia.in/corporate/LTI_30052025151339_SEIntimationoutcomefinal.pdf) | not a candidate | — |
| **LUMAXTECH** | CEO/MD | 2025-08-07 | [Lumax Auto Technologies Limited has informed the Exchange about the approval by the Board of Directors at its meeting h…](https://nsearchives.nseindia.in/corporate/LUMAXTECH_07082025151952_LATLOutcome07082025.pdf) | not a candidate | — |
| **M&M** | CEO/MD | 2025-08-25 | [Mahindra & Mahindra Limited has informed the Exchange regarding a press release dated August 25, 2025, titled "Mr. Avin…](https://nsearchives.nseindia.in/corporate/ferozebaria_25082025140932_SEIntimationMahindraSustenMDCEO.pdf) | not a candidate | — |
| **MAHSCOOTER** | CEO/MD | 2025-07-31 | [Maharashtra Scooters Limited has informed the Exchange regarding Resignation of Shri Sanjay Uttekar as Chief Executive…](https://nsearchives.nseindia.in/corporate/MAHSCOOTER_31072025211432_Binder1_6.pdf) | not a candidate | — |
| **MARKSANS** | CEO/MD | 2025-07-25 | [Marksans Pharma Limited has informed the Exchange regarding Appointment of Mr Mark Saldanha as Chairman & Managing Dire…](https://nsearchives.nseindia.in/corporate/MARKSANS_25072025180553_Cover_letter_Signed.pdf) | not a candidate | — |
| **MASTEK** | CEO/MD | 2025-01-16 | [Mastek Limited has informed the Exchange regarding a press release dated January 16, 2025, titled "Mastek Appoints Uman…](https://nsearchives.nseindia.in/corporate/MASTEK12_16012025153651_PressRelease16012025signed.pdf) | not a candidate | — |
| **MAZDOCK** | CEO/MD | 2025-04-18 | [Mazagon Dock Shipbuilders Limited has informed the Exchange about Appointment of CMD.](https://nsearchives.nseindia.in/corporate/MAZDOCK_18042025185933_SE_disclosure_Appointment_of_CMD.PDF) | not a candidate | — |
| **MIDHANI** | CEO/MD | 2025-04-15 | [Mishra Dhatu Nigam Limited has informed the Exchange regarding 'Update on appointment of Chairman and Managing Director…](https://nsearchives.nseindia.in/corporate/MIDHANI_15042025151838_MDN_ChangeInMgmt_15042025.PDF) | not a candidate | — |
| **NAM-INDIA** | CEO/MD | 2025-10-30 | [Nippon Life India Asset Management Limited has informed the Exchange regarding Appointment of Mr Sundeep Sikka as Manag…](https://nsearchives.nseindia.in/corporate/RNLAM_30102025154326_Outcome_Oct_2025_final_VV.pdf) | not a candidate | — |
| **NATIONALUM** | CEO/MD | 2025-01-08 | [National Aluminium Company Limited has informed the Exchange regarding a press release dated January 08, 2025, titled "…](https://nsearchives.nseindia.in/corporate/bharatsahu_08012025164826_LetterReg30.pdf) | not a candidate | — |
| **NESTLEIND** | CEO/MD | 2025-07-31 | [Nestle India Limited has informed the Exchange about Retirement of Mr. Suresh Narayanan as Chairman and Managing Direct…](https://nsearchives.nseindia.in/corporate/NESTLEIND1_31072025183833_SNNretirementIntimationsigned.pdf) | not a candidate | — |
| **NHPC** | CEO/MD | 2025-09-04 | [NHPC Limited has informed the Exchange regarding Appointment of Shri Bhupender Gupta as Chairman & Managing Director of…](https://nsearchives.nseindia.in/corporate/NHPC_04092025191502_Appointment_CMD_04092025.pdf) | not a candidate | — |
| **OBEROIRLTY** | CEO/MD | 2025-09-29 | [Oberoi Realty Limited has informed the Exchange regarding Appointment of Ms. Tanu Prasad as CEO-Malls w.e.f. September…](https://nsearchives.nseindia.in/corporate/OBEROIRLTY_29092025183024_Changeinmangement_Tanu.pdf) | not a candidate | — |
| **PCBL** | CEO/MD | 2025-11-03 | [PCBL Chemical Limited has informed the Exchange regarding Resignation of Kaushik Roy as Managing Director of the compan…](https://nsearchives.nseindia.com/corporate/PCBL_03112025131133_FinalBMOutcomeheldon3rdNovember2025.pdf) | not a candidate | — |
| **PFC** | CEO/MD | 2025-03-21 | [Power Finance Corporation Limited has informed the Exchange regarding 'Assumption of Addl. Charge of CMD, REC Limited b…](https://nsearchives.nseindia.in/corporate/PFC2023_21032025160349_intimation21032025mgtSIGNED.pdf) | not a candidate | — |
| **POLICYBZR** | CEO/MD | 2025-08-27 | [PB Fintech Limited has informed the Exchange regarding Appointment of Mr Yashish Dahiya as Chief Executive Officer of t…](https://nsearchives.nseindia.in/corporate/POLICYBZR_27082025170642_IntimationReg30POLICYBZR27082025.pdf) | not a candidate | — |
| **POWERINDIA** | CEO/MD | 2025-05-29 | [Hitachi Energy India Limited has informed the Exchange regarding a press release dated May 29, 2025, titled "Hitachi In…](https://nsearchives.nseindia.in/corporate/HitachiEnergy_29052025113637_StockExchangefiling.pdf) | not a candidate | — |
| **PURVA** | CEO/MD | 2025-05-16 | [Puravankara Limited has informed the Exchange regarding Outcome of Board Meeting held on May 16, 2025 for issuance of N…](https://nsearchives.nseindia.in/corporate/PURVA_16052025174035_Outcome_of_Board_Meeting_signed.pdf) | not a candidate | Read 2026-11-26: two headlines: (1) re-appointment of the same Managing Director; (2) the headline says Chief Financial Officer but the filing text appoints Mr. Amit Narain Ahuja as Chief Risk Officer — the exchange headline is wrong. |
| **RAINBOW** | CEO/MD | 2025-11-13 | [Rainbow Childrens Medicare Limited has informed the Exchange regarding Appointment of Mr Abrarali Dalal as Chief Execut…](https://nsearchives.nseindia.com/corporate/RAINBOWUSER_13112025175245_Outcome_of_Board_Meeting.pdf) | not a candidate | — |
| **RAYMONDLSL** | CEO/MD | 2025-02-11 | [Raymond Lifestyle Limited has informed the Exchange regarding a press release dated February 11, 2025, titled "Sunil Ka…](https://nsearchives.nseindia.in/corporate/RLL_11022025132758_SE_intimation_-_Press_release.pdf) | not a candidate | — |
| **ROUTE** | CEO/MD | 2024-12-17 | [ROUTE MOBILE LIMITED has informed the Exchange about change in Management - Re-designation of Mr. Rajdipkumar Gupta as…](https://nsearchives.nseindia.in/corporate/ROUTE_17122024184544_upload.pdf) | not a candidate | — |
| **RVNL** | CEO/MD | 2025-08-29 | [Rail Vikas Nigam Limited has informed the Exchange regarding Cessation of Mr Pradeep Gaur as Chairman & Managing Direct…](https://nsearchives.nseindia.in/corporate/RVNL_29082025192151_pardeepgaurcessation.pdf) | not a candidate | — |
| **SAILIFE** | CEO/MD | 2025-08-08 | [Sai Life Sciences Limited has informed the Exchange regarding Appointment of Mr. Krishnamraju Kanumuri as Managing Dire…](https://nsearchives.nseindia.in/corporate/SAILIFE_08082025003652_Intimation_Change_in_Management.pdf) | not a candidate | — |
| **SANOFI** | CEO/MD | 2025-09-11 | [Sanofi India Limited has submitted the Exchange a copy of the Scrutinizer's report for the Postal Ballot to seek the Me…](https://nsearchives.nseindia.in/corporate/COSECSANOFI_11092025195117_BSENSEIntimationPostalBallotSigned.pdf) | not a candidate | Read 2026-11-26: the filing only reports government approval for an appointment that took effect before the window. |
| **SBICARD** | CEO/MD | 2025-04-01 | [Sbi Cards And Payment Services Limited has informed the Exchange regarding a press release dated April 01, 2025, titled…](https://nsearchives.nseindia.in/corporate/SBICARDS_01042025121546_SEFilingPressRelease.pdf) | not a candidate | — |
| **SKFINDIA** | CEO/MD | 2025-09-30 | [SKF India Limited has informed the Exchange regarding Cessation of Mr Mukund Vasudevan as Managing Director & CEO of th…](https://nsearchives.nseindia.in/corporate/SKFINDIA25_30092025175306_NSE.pdf) | not a candidate | — |
| **SMLMAH** | CEO/MD | 2025-04-16 | [SML Isuzu Limited has informed the Exchange about General Updates regarding cessation of Mr. Junya Yamanishi as Directo…](https://nsearchives.nseindia.in/corporate/SMLISUZU_16042025181700_003-Director-resig-appt-16-04-2025.pdf) | not a candidate | — |
| **SURYAROSNI** | CEO/MD | 2025-08-13 | [Surya Roshni Limited has informed the Exchange regarding Resignation of Mr Jitendra J Agarwal as Chief Executive Office…](https://nsearchives.nseindia.in/corporate/SURYAROSNI_13082025161343_JA_Resignation_signed.pdf) | not a candidate | — |
| **THYROCARE** | CEO/MD | 2025-08-06 | [Thyrocare Technologies Limited has informed the Exchange about Intimation regarding the appointment of Mr. Rahul Guha,…](https://nsearchives.nseindia.in/corporate/THYROCARE_06082025175155_SE_Letter_RG_Appointment.pdf) | not a candidate | — |
| **TMPV** | CEO/MD | 2025-09-26 | [Tata Motors Limited has informed the Exchange regarding Appointment of Mr Shailesh Chandra as Additional Director, Mana…](https://nsearchives.nseindia.in/corporate/TATAMOTORSSJS_26092025195942_NSEBSELETTERFINAL.pdf) | not a candidate | — |
| **TORNTPHARM** | CEO/MD | 2025-07-28 | [Torrent Pharmaceuticals Limited has informed the Exchange regarding Appointment of Mr Aman Mehta as Managing Director o…](https://nsearchives.nseindia.in/corporate/TORNTPHARM_28072025171320_ASM.pdf) | not a candidate | — |
| **TVSMOTOR** | CEO/MD | 2025-06-05 | [TVS Motor Company Limited has informed the Exchange about Elevation of Mr Sudarshan Venu, Managing Director, as Chairma…](https://nsearchives.nseindia.in/corporate/TVSMOTOR_05062025130120_TVSM_SV_ELEVATION_SD.pdf) | not a candidate | — |
| **UNOMINDA** | CEO/MD | 2025-03-30 | [UNO Minda Limited has informed the Exchange regarding a press release dated March 30, 2025, titled "Press Release dated…](https://nsearchives.nseindia.in/corporate/MINDAIND1_30032025121905_PressRelease.pdf) | not a candidate | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **UTIAMC** | CEO/MD | 2025-09-03 | [UTI Asset Management Company Limited has informed the Exchange regarding Appointment of Mr Vetri Subramaniam as Managin…](https://nsearchives.nseindia.in/corporate/CSUTIAMC_03092025215046_Outcome_of_Board_Meeting.pdf) | not a candidate | — |
| **WAAREERTL** | CEO/MD | 2025-08-26 | [Waaree Renewable Technologies Limited has informed the Exchange regarding Appointment of Mr Kamlesh Harchandani as CEO-…](https://nsearchives.nseindia.in/corporate/WAAREERTL_26082025154421_Outcome_of_BM.pdf) | not a candidate | — |

## E8 — reported changes whose name or quote was not matched

None.

## E9 — the ownership timelines

The reading is shown the register's quarter-end figures, so agreement here confirms that each timeline arrives at the exchange's end point; it is not an independent proof of every step. The steps themselves carry their source filing.

| Company | Legs | Dated steps read | Shown in the report | Exchange rows | Last promoter holding in the documents | NSE register (latest) | Gap | Reviewed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **360ONE** | 1 | 12 | 3 | 4 | 6.26% | 6.26% | 0.0 | — |
| **AAVAS** | 5 | 23 | 14 | 6 | 48.96% | 48.96% | 0.0 | — |
| **ANANDRATHI** | 2 | 10 | 5 | 5 | 42.72% | 42.72% | 0.0 | — |
| **ANANTRAJ** | 1 | 8 | 4 | 3 | 57.35% | 57.35% | 0.0 | — |
| **ANGELONE** | 2 | 12 | 7 | 3 | 28.91% | 28.91% | 0.0 | — |
| **APTUS** | 5 | 7 | 3 | 9 | 23.87% | 23.87% | 0.0 | — |
| **AWFIS** | 2 | 11 | 5 | 5 | 17.01% | 17.01% | 0.0 | — |
| **AWL** | 5 | 9 | 7 | 10 | 63.94% | 63.94% | 0.0 | — |
| **CCAVENUE** | 1 | 5 | 4 | 3 | 27.36% | 27.27% | 0.09 | — |
| **CEMPRO** | 3 | 20 | 9 | 2 | 67.46% | 67.46% | 0.0 | — |
| **CMSINFO** | 2 | 8 | 7 | 1 | 0% | 0% | 0.0 | — |
| **CUPID** | 2 | 5 | 1 | 4 | 45.55% | 45.55% | 0.0 | — |
| **EMBDL** | 3 | 18 | 6 | 27 | 42.66% | 42.66% | 0.0 | — |
| **FIVESTAR** | 1 | 12 | 7 | 5 | 18.57% | 18.57% | 0.0 | — |
| **GODREJAGRO** | 1 | 13 | 6 | 2 | 67.56% | 67.53% | 0.03 | — |
| **GODREJCP** | 2 | 13 | 8 | 2 | 53.04% | 53.06% | 0.02 | — |
| **HCG** | 5 | 38 | 7 | 8 | 63.78% | 63.78% | 0.0 | — |
| **INDIACEM** | 6 | 15 | 8 | 9 | 75.6% | 75.6% | 0.0 | — |
| **INDUSTOWER** | 4 | 9 | 7 | 4 | 50% | 51.03% | 1.03 | — |
| **JSWDULUX** | 4 | 21 | 8 | 2 | 69.76% | 69.76% | 0.0 | — |
| **KIMS** | 1 | 7 | 2 | 2 | 34.11% | 34.11% | 0.0 | — |
| **MANAPPURAM** | 4 | 8 | 6 | 1 | 35.25% | 35.25% | 0.0 | — |
| **MOTHERSON** | 3 | 7 | 1 | 2 | 48.58% | 48.58% | 0.0 | — |
| **MTARTECH** | 0 | 0 | 0 | 12 | — | 31.41% | — | — |
| **NAZARA** | 3 | 21 | 8 | 6 | 35.46% | 35.46% | 0.0 | — |
| **ORIENTCEM** | 4 | 21 | 10 | 12 | 72.66% | 72.66% | 0.0 | — |
| **PFOCUS** | 3 | 11 | 8 | 6 | 60.8% | 60.8% | 0.0 | — |
| **RBLBANK** | 3 | 12 | 4 | 2 | — | 0% | — | — |
| **RELIGARE** | 3 | 36 | 5 | 4 | 25.83% | 25.83% | 0.0 | — |
| **RKFORGE** | 1 | 3 | 2 | 1 | — | 43.13% | — | — |
| **SAMMAANCAP** | 4 | 16 | 9 | 2 | — | 0% | — | — |
| **SANOFICONR** | 4 | 24 | 13 | 6 | 71.27% | 71.27% | 0.0 | — |
| **SHILPAMED** | 2 | 12 | 7 | 2 | 44.23% | 44.23% | 0.0 | — |
| **SMLMAH** | 4 | 28 | 12 | 2 | 58.97% | 58.97% | 0.0 | — |
| **SONACOMS** | 2 | 5 | 4 | 1 | — | 28.02% | — | — |
| **STAR** | 2 | 6 | 4 | 4 | 27.86% | 27.86% | 0.0 | — |
| **SUDARSCHEM** | 6 | 26 | 12 | 9 | 8.19% | 8.19% | 0.0 | — |
| **VIPIND** | 3 | 22 | 9 | 4 | 51.73% | 49.73% | 2.0 | — |
| **ZENTEC** | 3 | 9 | 5 | 5 | 48.51% | 48.51% | 0.0 | — |

## E10 — listed and trading

The report lists only companies still listed and trading. The test is the exchange's own daily price files — a share with no trade in the last sessions (under its own symbol or the one its ISIN carries now) is left out — and the ownership documents, when the change itself takes the company off the exchange. Below, independently of that reading, every company with an ownership change whose filings speak of delisting: the passage is very often about ANOTHER company (a parent in insolvency, a subsidiary), which is why each is read.

**Left out of the report:** none.

| Company | Filings | Read as | In the report | Latest passage | Reviewed |
|---|---:|---|---|---|---|
| **MANAPPURAM** | 1 | stays listed | yes | h adversely affects the rights of Existing Promoters, (ii) any re-organization/restructuring/merger/demerger/ voluntary delisting involving the Target Company, (iii) any issuance of equity securities granting superior rights, (iv) divestments exceeding speciﬁ | — |

## E11 — final holdings and the route of acquisition

Each ownership change states what the outgoing and the new promoter hold at the end and how the stake was acquired. Checked here against two things the reading did not decide: NSE's shareholding register (the arriving and staying promoters together should come to the promoter-and-group figure of the latest quarter, once the change is completed) and the exchange's filing categories (a route of 'open offer' should have an open-offer filing, and the reverse). A gap is expected where the latest quarter on file ends before completion.

| Company | Status | Outgoing — final | New promoter — final | Staying — final | New promoter group | NSE register (quarter) | Gap | Figure in the record | Route | Open-offer filing | Reviewed |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| **360ONE** | completed | not stated | — | 7.27% | 7.27% | 6.26% (2025-09-30) | 1.01 | — | Reclassification | no | — |
| **AAVAS** | completed | 0% | 48.96% | — | 48.96% | 48.96% (2025-09-30) | 0.0 | yes | Open offer + Share purchase (buyout) | yes | — |
| **ANANDRATHI** | completed | 4.58% | — | 42.72% | 42.72% | 42.72% (2025-09-30) | 0.0 | yes | Reclassification | no | — |
| **ANANTRAJ** | completed | not stated | — | 57.35% | 57.35% | 57.35% (2025-10-13) | 0.0 | — | Reclassification | no | — |
| **ANGELONE** | completed | 6.52% | — | 28.91% | 28.91% | 28.91% (2025-09-30) | 0.0 | yes | Reclassification | no | — |
| **APTUS** | completed | 0% | — | 23.87% | 23.87% | 23.87% (2025-09-30) | 0.0 | yes | Block / bulk deal + Market sale / OFS + Reclassification | no | — |
| **AWFIS** | completed | 3.269% | — | 17.01% | 17.01% | 17.01% (2025-09-30) | 0.0 | yes | Other + Reclassification | no | — |
| **AWL** | completed | 0% | — | 56.94% | 56.94% | 63.94% (2025-09-30) | 7.0 | yes | Other + Share purchase (buyout) + Block / bulk deal + Reclassification | no | — |
| **CCAVENUE** | completed | 0% | — | 27.36% | 27.36% | 27.27% (2025-09-30) | 0.09 | yes | Reclassification | no | — |
| **CEMPRO** | completed | 0% | 67.46% | — | 67.46% | 67.46% (2025-09-30) | 0.0 | yes | Share purchase (buyout) + Open offer | yes | — |
| **CMSINFO** | completed | 0% | — | — | — | 0.0% (2025-09-30) | — | yes | Reclassification | no | — |
| **CUPID** | completed | 3.2% | — | 45.55% | 45.55% | 45.55% (2025-09-30) | 0.0 | **no** | Reclassification | no | — |
| **EMBDL** | completed | — | 42.66% | — | 42.66% | 42.66% (2025-09-30) | 0.0 | yes | Merger / scheme + Other | no | — |
| **FIVESTAR** | completed | 2.9% | — | 18.57% | 18.57% | 18.57% (2025-09-30) | 0.0 | yes | Reclassification | no | — |
| **GODREJAGRO** | completed | 6.47% | — | 67.53% | 67.53% | 67.53% (2025-09-30) | 0.0 | yes | Reclassification | no | — |
| **GODREJCP** | completed | 9.96% | — | 53.06% | 53.06% | 53.06% (2025-09-30) | 0.0 | yes | Gift / inheritance + Reclassification | no | — |
| **HCG** | completed | 0% | 54.45% | 9.3% | 63.75% | 63.78% (2025-09-30) | 0.03 | yes | Share purchase (buyout) + Open offer | yes | — |
| **INDIACEM** | completed | 0% | 81.49% | — | 81.49% | 75.6% (2025-09-30) | 5.89 | yes | Share purchase (buyout) + Open offer | yes | — |
| **INDUSTOWER** | completed | 0% | — | 51.03% | 51.03% | 51.03% (2025-09-30) | 0.0 | yes | Block / bulk deal + Reclassification | no | — |
| **JSWDULUX** | completed | 0% | 70.2% | — | 70.2% | 69.76% (2025-09-30) | 0.44 | yes | Share purchase (buyout) + Open offer | yes | Read 2026-12-02: the open offer was made in 2025, before the window whose filings are read; the documents of the window state its result (about 0.44% tendered). |
| **KIMS** | completed | not stated | — | 34.11% | 34.11% | 34.11% (2025-09-30) | 0.0 | — | Reclassification | no | — |
| **MANAPPURAM** | in progress | — | 18% | 28.91% | 46.91% | 35.25% (2025-09-30) | — | yes | Preferential issue + Open offer + Warrants / convertibles | yes | Read 2026-12-02: the open offer followed the March 2025 agreement, before the window; the new promoter group agrees with the register (41.66%). |
| **MOTHERSON** | completed | 9.53% | — | 48.6% | 48.6% | 48.58% (2025-09-30) | 0.02 | yes | Reclassification | no | — |
| **MTARTECH** | completed | 0% | — | 31.41% | 31.41% | 31.41% (2025-09-30) | 0.0 | yes | Market sale / OFS | no | — |
| **NAZARA** | completed | — | 27.15% | 8.31% | 35.46% | 35.46% (2025-09-30) | 0.0 | yes | Other + Preferential issue + Open offer | yes | — |
| **ORIENTCEM** | completed | 0% | 72.66% | — | 72.66% | 72.66% (2025-09-30) | 0.0 | yes | Share purchase (buyout) + Open offer | no ≠ route | — |
| **PFOCUS** | completed | not stated | — | 60.8% | 60.8% | 60.8% (2025-09-30) | 0.0 | — | Reclassification | no | — |
| **RBLBANK** | in progress | — | 60% | — | 60% | 0.0% (2025-09-30) | — | yes | Preferential issue + Open offer | yes | — |
| **RELIGARE** | completed | — | 25.83% | — | 25.83% | 25.83% (2025-09-30) | 0.0 | yes | Block / bulk deal + Open offer + Preferential issue | yes | — |
| **RKFORGE** | in progress | 3.59% | — | 39.54% | 39.54% | 43.13% (2025-09-30) | — | yes | Reclassification | no | — |
| **SAMMAANCAP** | in progress | — | 41.2% | — | 41.2% | 0.0% (2025-09-30) | — | yes | Preferential issue + Warrants / convertibles + Open offer | yes | — |
| **SANOFICONR** | completed | 0% | 71.27% | — | 71.27% | 71.27% (2025-09-30) | 0.0 | yes | Parent acquired (indirect) + Open offer | no ≠ route | — |
| **SHILPAMED** | in progress | 4.09% | — | 40.14% | 40.14% | 44.23% (2025-09-30) | — | yes | Reclassification | no | — |
| **SMLMAH** | completed | 0% | 58.97% | — | 58.97% | 58.97% (2025-09-30) | 0.0 | yes | Share purchase (buyout) + Open offer | yes | — |
| **SONACOMS** | in progress | 0% | — | 28.02% | 28.02% | 28.02% (2025-09-30) | — | yes | Market sale / OFS + Reclassification | no | — |
| **STAR** | completed | not stated | — | 27.86% | 27.86% | 27.86% (2025-09-30) | 0.0 | — | Reclassification | no | — |
| **SUDARSCHEM** | completed | 15.7% | — | 8.19% | 8.19% | 8.19% (2025-09-30) | 0.0 | yes | Market sale / OFS + Reclassification | no | — |
| **VIPIND** | in progress | 17.34% | 22.84% | — | 22.84% | 49.73% (2025-09-30) | — | **no** | Share purchase (buyout) + Open offer | yes | Read 2026-12-02: the open offer followed the July 2025 agreement, before the window; the 2.32-point gap to the register is other promoter-group holders outside the two named (42.35% in total, as the basis line says). |
| **ZENTEC** | completed | 0.55% | — | 48.51% | 48.51% | 48.51% (2025-09-30) | 0.0 | yes | Reclassification | no | — |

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
