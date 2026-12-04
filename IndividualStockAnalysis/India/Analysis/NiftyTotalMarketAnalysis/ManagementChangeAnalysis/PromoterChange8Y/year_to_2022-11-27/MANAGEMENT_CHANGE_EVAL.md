# Management change — evaluation

*Run 2022-11-27 · window 2021-11-27 → 2022-11-27.* Each check compares the skill's list with something its own detector did not decide. An exception a person has read and explained (`evals/reviewed_exceptions.csv`) is shown with the note.

| Check | Result |
|---|---|
| E1 Coverage — management / takeover filings read | 6,609 of 6,895 (95.9%) |
| E2 Ownership vs NSE shareholding register | 43 major promoter moves; 43 carry a verdict; 4 read as no change (0 not yet reviewed) |
| E3 Open-offer filings | 5 companies; 5 read as a change in the promoters (or the same owner changing vehicle); 0 others not yet reviewed |
| E4 Call rosters | 9 seats whose listed holder changed; 0 reported; 9 not (7 not yet reviewed) |
| E5 Headlines naming a CEO / MD / CFO | 13 company-seats; 0 reported; 13 not (13 not yet reviewed) |
| E6 Management filings whose PDF gave no text | 219 at 106 companies; 1 name a seat in the headline (covered by E5) |
| E7 Hand-labelled filings (48) | mechanical flag: recall 0.0%, precision None% (tp 0, fp 0, fn 11, tn 37); final list: 0 of 4 labelled changes found |
| E8 Names and quotes found in the documents | 0 of 0 MD / CEO changes, 23 of 24 ownership changes (95.8%); 6 incoming owners profiled, 6 with the quote matched; 0 judge failures |
| E9 Ownership timelines vs NSE's register | 23 of 24 read step by step; 22 with three or more dated steps; the last promoter holding the documents state agrees with the register (within two points) at 19, differs at 2 |
| E10 Listed and trading | 24 of 24 reported companies traded on NSE in the 5 sessions to 2026-12-01; 0 left out of the report as not listed; 0 companies with an ownership change have a filing that speaks of delisting (0 not yet reviewed) |
| E11 Final holdings and the route of acquisition | 21 of 24 ownership changes state the final holding of every side; 24 state the route; the new promoter group agrees with NSE's register (within two points) at 14, differs at 0; a route of 'open offer' and an open-offer filing disagree at 1; 4 companies not yet reviewed |
| E12 Share prices beside the timelines | 399 of 404 dated steps carry a price (0 are dates after the last price file, 5 others have none); no second source to compare with; 2 of 2 splits and bonuses borne out by the price on the ex-date; 23 of 24 changes have the announcement and present price (0 companies not yet reviewed) |

**Hard failures:** none.

## E1 — coverage by category

| Category | Read | No text | Failed | Skipped (size) | Other |
|---|---:|---:|---:|---:|---:|
| Acquisition | 140 | 1 | 1 | 0 | 0 |
| Allotment of Securities | 56 | 0 | 0 | 0 | 0 |
| Amalgamation/Merger | 108 | 1 | 0 | 0 | 0 |
| Clarification | 0 | 0 | 73 | 0 | 0 |
| Communication to shareholders as per Reg 30 | 130 | 2 | 0 | 0 | 0 |
| Disclosure of other UPSI/material event | 129 | 1 | 0 | 0 | 0 |
| Disclosure under SEBI Takeover Regulations | 1486 | 66 | 1 | 0 | 0 |
| General updates | 2084 | 28 | 1 | 0 | 0 |
| News Verification | 50 | 4 | 57 | 0 | 0 |
| Offer for sale | 2 | 6 | 0 | 0 | 0 |
| Open Offer | 73 | 0 | 0 | 0 | 0 |
| Outcome of Board Meeting | 744 | 22 | 2 | 0 | 0 |
| Postal Ballot | 207 | 2 | 1 | 0 | 0 |
| Preferential Issue | 9 | 0 | 0 | 0 | 0 |
| Preferential issue | 2 | 0 | 0 | 0 | 0 |
| Press Release | 887 | 3 | 3 | 0 | 0 |
| Public Announcement-Open Offer | 2 | 0 | 0 | 0 | 0 |
| Scheme of Arrangement | 33 | 0 | 0 | 0 | 0 |
| Shareholders meeting | 78 | 3 | 0 | 0 | 0 |
| Updates | 389 | 8 | 0 | 0 | 0 |

## E2 — every major move in the promoter holding

| Company | Promoter holding | Change | Crossed | Verdict | What the skill read | Reviewed |
|---|---|---:|---|---|---|---|
| **DIACABS** | 11.41% (2022-06-30) → 95.47% (2022-09-17) | +84.06 | above 50%, above 25% | change_of_control | Under an NCLT-approved resolution plan, the company's existing share capital was reduced and extinguished by 99%, and 5,00,00,000 new shares were allotted at par to the… | — |
| **MAXHEALTH** | 60.91% (2021-09-30) → 23.8% (2022-09-30) | -37.11 | below 50%, below 25% | promoter_exit | Kayak Investments Holding Pte. Ltd., the KKR vehicle and co-promoter, sold its entire stake on the open market, including 26.83% in August 2022, and asked to be reclassi… | — |
| **ESCORTS** | 36.59% (2021-09-30) → 72.9% (2022-09-30) | +36.31 | above 50% | new_co_promoter | Kubota Corporation of Japan, until then a 9.09% public shareholder, subscribed to new shares and bought 28.42% in an open offer, reaching 44.80%. It became joint promote… | — |
| **JUSTDIAL** | 51.68% (2021-09-30) → 76.98% (2022-09-30) | +25.30 | — | new_co_promoter | Reliance Retail Ventures took sole control of Just Dial on 1 September 2021, before this window opened. The open offer's result shows in the December 2021 register, wher… | Read 2026-12-03 (year to 2022-11-27): Reliance Retail Ventures took control on 1 September 2021, before the five years begin; nothing changed in the window. |
| **IRB** | 58.46% (2021-09-30) → 34.2% (2022-09-30) | -24.26 | below 50% | dilution_only | IRB issued 25.245 crore new shares at ₹211.79 to Cintra (Ferrovial) and Bricklayers (GIC) on 29 December 2021. The Mhaiskar promoter group sold nothing but fell from 58.… | — |
| **PATANJALI** | 98.9% (2021-09-30) → 80.82% (2022-09-30) | -18.08 | — | dilution_only | The Patanjali group's promoter holding fell from 98.9% to 80.82% on the 5 April 2022 shareholding pattern. The filings do not state the cause; an off-quarter pattern poi… | — |
| **TEJASNET** | 37.37% (2021-10-29) → 52.2% (2022-09-30) | +14.83 | above 50% | stake_change_no_control_change | Tata Sons' arm Panatone Finvest, already the promoter since October 2021, raised its holding from about 37.3% to 52.45% by 8 April 2022. The rise matches the Series A wa… | — |
| **JWL** | 60.65% (2021-09-30) → 74.62% (2022-09-30) | +13.97 | — | stake_change_no_control_change | The promoter-and-group holding rose from 60.65% at 31 March 2022 to 74.62% in a shareholding pattern dated 29 May 2022 and stayed there. No filing explains how, and the… | — |
| **STYRENIX** | 75.0% (2021-09-30) → 61.19% (2022-09-30) | -13.81 | — | change_of_control | INEOS sold its entire 61.19% stake to Shiva Performance Materials, the Agrawal family's Shiva Group company, under a share purchase agreement dated 1 August 2022. Shiva… | — |
| **SONACOMS** | 67.3% (2021-09-30) → 53.59% (2022-09-30) | -13.71 | — | stake_change_no_control_change | Promoter Singapore VII Topco III Pte. Ltd. sold 13.59% of the capital in the open market on 2022-08-18 and kept 20.52%. Promoter-group holding fell from 67.18% to 53.59%… | — |
| **SAMMAANCAP** | 21.69% (2021-09-30) → 9.59% (2022-09-30) | -12.10 | — | promoter_exit | Founder Sameer Gehlaut sold 11.9% through his promoter companies to institutional investors led by Blackstone and ADIA, resigned from the board, and applied to be reclas… | — |
| **TRITURBINE** | 67.78% (2021-12-31) → 55.94% (2022-09-30) | -11.84 | — | promoter_exit | Triveni Engineering & Industries, a promoter, sold its entire 21.85% stake on 21 September 2022. It sold 10% to existing promoter Rati Sawhney by inter-se transfer and 1… | — |
| **JKCEMENT** | 57.62% (2021-09-30) → 45.84% (2022-09-30) | -11.78 | below 50% | promoter_exit | Singhania relatives outside the controlling branch (Abhishek Singhania, Manorama Devi Singhania, J.K. Traders Ltd. and Ramapati Singhania) were reclassified from promote… | — |
| **RBA** | 52.56% (2021-09-30) → 40.9% (2022-09-30) | -11.66 | below 50% | dilution_only | Shareholders approved an issue of securities by QIP, preferential issue or other modes on 20 January 2022. The promoter group's holding then fell from 52.52% to 40.96% b… | — |
| **ELECTCAST** | 55.29% (2021-09-30) → 44.08% (2022-09-30) | -11.21 | below 50% | dilution_only | Promoter-group holding fell from 55.29% to 44.08% in the March 2022 quarter although promoters disclosed no sales, which points to an enlarged share capital; the filings… | — |
| **CAMS** | 30.96% (2021-09-30) → 19.92% (2022-09-30) | -11.04 | below 25% | stake_change_no_control_change | Promoter Great Terrain Investment Ltd sold 7.17% of the capital on the open market in December 2021, taking promoter holding from 30.96% to about 23.8%. The register sho… | — |
| **POONAWALLA** | 72.52% (2021-09-30) → 61.48% (2022-09-30) | -11.04 | — | promoter_exit | The original Magma promoters (Sanjay Chamria, Mayank Poddar, their relatives and companies), holding 6.732% together, were reclassified from promoter to public. Sharehol… | — |
| **COFORGE** | 50.18% (2021-09-30) → 40.06% (2022-09-30) | -10.12 | below 50% | stake_change_no_control_change | Promoter Hulst B.V. sold 9.86% of Coforge in the open market, disclosed on 14 March 2022, cutting its stake from about 49.97% to 40.11%. Hulst B.V. remains the promoter.… | — |
| **UJJIVANSFB** | 83.32% (2021-09-30) → 73.68% (2022-09-30) | -9.64 | — | dilution_only | The promoter-and-group holding fell from 83.32% to 73.68% between 30 June and 15 September 2022. No filing explains it. The off-quarter shareholding pattern dated 15 Sep… | — |
| **HCC** | 34.71% (2021-09-30) → 25.96% (2022-09-30) | -8.75 | — | stake_change_no_control_change | The promoter-and-group holding in HCC fell from 34.71% to 25.96% between March and September 2022. An analyst on the August 2022 call noted the promoter had sold about 2… | — |
| **POLYMED** | 44.77% (2021-09-30) → 53.33% (2022-09-30) | +8.56 | above 50% | stake_change_no_control_change | The promoter-and-group holding rose from 44.66% at 31 March 2022 to 53.34% at 30 June 2022 and was 53.33% at 30 September 2022. No filing explains the rise. Nothing show… | — |
| **SWSOLAR** | 69.36% (2021-09-30) → 76.69% (2022-09-30) | +7.33 | — | new_co_promoter | Reliance New Energy, a wholly owned subsidiary of Reliance Industries, acquired 40.00% of the company through a preferential issue, purchases from the promoters and an o… | — |
| **EQUITASBNK** | 81.55% (2021-09-30) → 74.5% (2022-09-30) | -7.05 | — | dilution_only | The promoter-and-group holding fell from 81.36% at 31 December 2021 to 74.63% in the shareholding patterns dated 19 and 21 February 2022, then stayed near 74.5%. Mid-qua… | — |
| **THOMASCOOK** | 65.6% (2021-09-30) → 72.34% (2022-09-30) | +6.74 | — | stake_change_no_control_change | Promoter Fairbridge Capital Mauritius Limited raised its stake by converting securities into shares, acquiring 4.98% and holding 70.58% afterwards. The promoter-group ho… | — |
| **MOTHERSON** | 61.73% (2021-09-30) → 68.16% (2022-10-06) | +6.43 | — | stake_change_no_control_change | The exchange register shows the promoter-and-group holding rising from 61.73% at 2021-12-31 to 68.16% by 2022-03-03 and staying there. The documents do not explain the r… | — |
| **EMBDL** | 6.15% (2021-09-30) → 0.0% (2022-09-30) | -6.15 | to nil | promoter_exit | Sameer Gehlaut and his promoter-group entities, whose holding had fallen from 6.15% to 0.26%, asked to be reclassified as public. The exchanges approved this on 2 June 2… | — |
| **HDFCAMC** | 68.85% (2021-09-30) → 62.8% (2022-09-30) | -6.05 | — | same_owner_different_vehicle | HDFC Ltd., the parent of HDFC AMC, is to amalgamate into HDFC Bank under a composite scheme. SEBI gave in-principle approvals in August 2022 for the resulting change in… | — |
| **APLAPOLLO** | 36.84% (2021-09-30) → 31.17% (2022-11-09) | -5.67 | — | dilution_only | On 9 November 2022 the company allotted 2,68,60,000 new shares to Apollo Tricoat Tubes shareholders under an NCLT-sanctioned amalgamation. This diluted the promoter grou… | — |
| **SYNGENE** | 70.42% (2021-09-30) → 64.86% (2022-09-30) | -5.56 | — | stake_change_no_control_change | Biocon Limited, the promoter, sold 5.43% of Syngene in the open market in September 2022. Its holding fell to 64.56% and it remains the promoter and majority owner. Nobo… | — |
| **CGPOWER** | 52.7% (2021-09-30) → 58.12% (2022-09-30) | +5.42 | — | stake_change_no_control_change | The existing promoter, Tube Investments of India with persons acting in concert, raised its holding in two steps. Promoter-group holding rose from 52.7% to 55.64% by 11… | — |
| **INOXWIND** | 66.82% (2021-09-30) → 72.24% (2022-09-30) | +5.42 | — | stake_change_no_control_change | The existing promoters raised their combined holding from 67.55% to 72.24% through preferential allotments in May and June 2022. Inox Wind Energy Limited and Inox Leasin… | — |
| **LTM** | 74.09% (2021-09-30) → 68.69% (2022-11-25) | -5.40 | — | dilution_only | Promoter-group holding fell from 74.0% on 30 September 2022 to 68.69% in an off-quarter shareholding pattern dated 25 November 2022. No filing explains the fall. The off… | — |
| **SAREGAMA** | 63.77% (2021-11-10) → 58.49% (2022-09-30) | -5.28 | — | dilution_only | The promoter-and-group holding fell from 63.77% to 57.65% by 31 December 2021, then edged up to 58.49% by 30 June 2022. No filing explains the moves; dilution is inferre… | — |
| **DBREALTY** | 62.93% (2021-09-30) → 58.14% (2022-09-30) | -4.79 | — | stake_change_no_control_change | The Goenka and Balwa promoter entities subscribed to convertible warrants on a preferential basis and converted them into shares during 2022. Non-promoter investors also… | — |
| **MTARTECH** | 50.25% (2021-09-30) → 47.18% (2022-09-30) | -3.07 | below 50% | stake_change_no_control_change | Several members of the promoter group sold shares on the open market between May and September 2022. Promoter-group holding fell from 50.25% to 47.18%. The same promoter… | — |
| **REFEX** | 49.72% (2021-09-30) → 52.7% (2022-10-07) | +2.98 | above 50% | same_owner_different_vehicle | Managing Director and promoter Anil Jain moved 22.75% of Refex to promoter company Sherisha Technologies by inter-se transfer. Sherisha's 44.7% then passed to promoter e… | — |
| **ADVENZYMES** | 52.55% (2021-09-30) → 49.87% (2022-09-30) | -2.68 | below 50% | none | Fourteen minor promoter-group members holding 0.94% together asked to be reclassified as public. The board and then shareholders (19 August 2022) approved, subject to ex… | Read 2026-12-03 (year to 2022-11-27): fourteen minor promoter-group members holding 0.94% asked to be reclassified; the controlling promoters are unchanged and the holding slipped under 50%. |
| **LEMONTREE** | 25.88% (2021-09-30) → 23.61% (2022-09-30) | -2.27 | below 25% | stake_change_no_control_change | The promoter-and-group holding fell from 25.88% to 23.61% over the window, mostly in the March 2022 quarter. No filing explains the fall and no promoter Reg 29 disclosur… | — |
| **JPPOWER** | 26.02% (2021-09-30) → 24.0% (2022-09-30) | -2.02 | below 25% | stake_change_no_control_change | Promoter Jaiprakash Associates Ltd sold 2.02% of the capital in the open market, disclosed on 2022-03-29. Promoter-group holding fell from 26.02% to 24.0% and stayed the… | — |
| **USHAMART** | 50.13% (2021-09-30) → 48.7% (2022-09-30) | -1.43 | below 50% | stake_change_no_control_change | Promoter-group holding slipped from 50.13% to 48.7% as promoter entity Peterhouse Investments Ltd sold small lots on the open market, ending at 1.21%. Other promoters ma… | — |
| **METROPOLIS** | 50.33% (2021-09-30) → 49.76% (2022-09-30) | -0.57 | below 50% | none | No ownership change is shown. The promoter group held 50.33% in September 2021 and 49.76% in September 2022. Promoters reported no sales or purchases, and the documents… | Read 2026-12-03 (year to 2022-11-27): the promoter holding drifted from 50.33% to 49.76%; nobody arrived or left. |
| **WELCORP** | 50.01% (2021-12-31) → 49.9% (2022-09-30) | -0.11 | below 50% | none | No change in ownership is shown. The promoter group's holding stayed at 50.01% through June 2022 and edged to 49.9% by September 2022, with no promoter sale or purchase… | Read 2026-12-03 (three years): the promoter holding drifts either side of 50% (49.77%–50.01%); the same promoters throughout. |
| **JAMNAAUTO** | 50.0% (2021-09-30) → 49.98% (2022-09-30) | -0.02 | below 50% | none | No change in ownership. The Jauhar family promoter group held about 50% throughout. Sonia Jauhar gifted 0.75% to Pradeep Singh Jauhar in May 2022, and the late Bhupinder… | Read 2026-12-03 (year to 2022-11-27): the Jauhar family held about 50% throughout; a gift inside the family and a pending transmission. |

## E3 — open-offer filings not read as a change of control

None.

## E4 — a seat whose holder differs between the calls, not reported

| Company | Seat | Earlier call lists | Later call lists | Calls | The skill | Reviewed |
|---|---|---|---|---|---|---|
| **BRIGADE** | MD | m r jaishankar | pavitra shankar | Aug 2022 → Nov 2022 | not a candidate | — |
| **CIEINDIA** | CEO | ander arenaza | and er alvarez, ander alvarez | Jul 2022 → Oct 2022 | not a candidate | — |
| **EPL** | CEO | anand kripalu | anand md | Jul 2022 → Aug 2022 | not a candidate | — |
| **IDEA** | CEO | ravinder takkar | akshaya moondra | Aug 2022 → Nov 2022 | not a candidate | Read 2026-11-26: the CEO changed on 19 August 2025 (filing of 14 August 2025), before the window. |
| **IIFL** | CEO | nirmal jain | monu ratra, n venkatesh | Aug 2022 → Nov 2022 | not a candidate | — |
| **INDIGO** | CEO | ronojoy dutta | pieter elbers | Aug 2022 → Nov 2022 | not a candidate | — |
| **JINDALSTEL** | MD | v r sharma | bimlendra jha | Jul 2022 → Nov 2022 | not a candidate | — |
| **LODHA** | CEO | abhishek lodha, tikam jain | shaishav dharia | Aug 2022 → Nov 2022 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **UPL** | CEO | jai shroff | jaidev shroff, mike frank | Aug 2022 → Nov 2022 | not a candidate | — |

## E5 — a headline names a seat, no change reported

| Company | Seat | Date | Headline | The skill | Reviewed |
|---|---|---|---|---|---|
| **AEGISLOG** | CEO/MD | 2022-05-27 | [Aegis Logistics Limited has informed the Exchange about The appointment of Mr. Sudhir Omprakash Malhotra as ���Chief Ex…](https://nsearchives.nseindia.in/corporate/AEGISCHEM_27052022195836_Outcome_of_Board_Meeting_27052022.pdf) | not a candidate | — |
| **BSOFT** | CEO/MD | 2022-11-04 | [BIRLASOFT LIMITED has informed the Exchange about press release dated 04-Nov-2022 titled Birlasoft appoints Angan Guha…](https://nsearchives.nseindia.in/corporate/BSOFT_04112022164218_PressReleaseNov42022Signed.pdf) | not a candidate | — |
| **EQUITASBNK** | CEO/MD | 2021-12-28 | [Equitas Small Finance Bank Limited has informed the Exchange regarding Re - Appointment of Mr Vasudevan P N as the Mana…](https://nsearchives.nseindia.in/corporate/EQUITASBNK_28122021172040_28122021Reg30ReappointmentofMDandCEO.pdf) | not a candidate | — |
| **INDUSTOWER** | CEO/MD | 2022-07-28 | [Indus Towers Limited Pursuant to Regulation 30 of the Listing Regulations, please see enclosed an announcement issued b…](https://nsearchives.nseindia.in/corporate/INDUSTOWER_28072022161730_Resign_MD.pdf) | not a candidate | — |
| **JWL** | CEO/MD | 2022-06-02 | [Commercial Engineers & Body Builders Co Limited has informed the Exchange about Correction of inadvertent typographical…](https://nsearchives.nseindia.in/corporate/CEBBCO_02062022155804_typoerror02062022.pdf) | not a candidate | — |
| **PAGEIND** | CEO/MD | 2022-03-01 | [Page Industries Limited has informed the Exchange about Board Meeting held on 01-Mar-2022 to consider Appointment of (i…](https://nsearchives.nseindia.in/corporate/PAGEIND_01032022111655_MDAPT01032022.pdf) | not a candidate | — |
| **QUESS** | CEO/MD | 2022-02-10 | [Quess Corp Limited has informed the Exchange regarding a press release dated February 10, 2022, titled "Quess CorpEleva…](https://nsearchives.nseindia.in/corporate/QUESS_10022022201859_Pressrelease_2.pdf) | not a candidate | — |
| **RTNPOWER** | CEO/MD | 2022-09-01 | [Pursuant to the Regulation 30 of the SEBI (Listing Obligations and Disclosure Requirements) Regulations, 2015, read wit…](https://nsearchives.nseindia.in/corporate/RTNPOWER_01092022184857_RPLLH.pdf) | not a candidate | — |
| **SAMMAANCAP** | CEO/MD | 2022-04-26 | [Indiabulls Housing Finance Limited has informed the Exchange about In compliance with Regulation 30 of the SEBI (Listin…](https://nsearchives.nseindia.in/corporate/IBULHSGFIN_26042022200528_IBH_Exchange_Intimation_26Apr2022.pdf) | not a candidate | — |
| **THOMASCOOK** | CEO/MD | 2022-04-05 | [Thomas Cook (India) Limited has informed the Exchange about press release dated 04-Apr-2022 titled ���Vikram Lalvani ap…](https://nsearchives.nseindia.in/corporate/THOMASCOOK_05042022104833_SEINTIMATION.pdf) | not a candidate | — |
| **THYROCARE** | CEO/MD | 2022-02-07 | [Thyrocare Technologies Limited has informed the Exchange regarding a press release dated February 07, 2022, titled "Pre…](https://nsearchives.nseindia.in/corporate/THYROCARE_07022022124001_AppointmentofMDandCEOPPressRelease.pdf) | not a candidate | — |
| **TVSMOTOR** | CEO/MD | 2022-05-05 | [TVS Motor Company Limited has informed the Exchange about Elevation of Mr Sudarshan Venu as Managing Director](https://nsearchives.nseindia.in/corporate/TVSMOTOR_05052022163911_BSENSEELEVATIONSV.pdf) | not a candidate | — |
| **UPL** | CEO/MD | 2022-09-01 | [UPL Limited has informed the Exchange about press release dated 01-Sep-2022 titled UPL appoints Mike Frank as Chief Exe…](https://nsearchives.nseindia.in/corporate/UPL_01092022191909_MikeCEOPR.pdf) | not a candidate | — |

## E8 — reported changes whose name or quote was not matched

| Company | Seat | Names in documents | Quote in documents | Quote |
|---|---|---|---|---|
| **DIACABS** | ownership | False | True | The Company has issued and allotted 5,00,00,000 (Five Crore only) EquityShares of Rs. 10 each at PAR, aggregating to Rs. 50 Crores, to theS… |

## E9 — the ownership timelines

The reading is shown the register's quarter-end figures, so agreement here confirms that each timeline arrives at the exchange's end point; it is not an independent proof of every step. The steps themselves carry their source filing.

| Company | Legs | Dated steps read | Shown in the report | Exchange rows | Last promoter holding in the documents | NSE register (latest) | Gap | Reviewed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **ACC** | 2 | 18 | 7 | 2 | 56.68% | 56.68% | 0.0 | — |
| **AMBUJACEM** | 2 | 17 | 6 | 1 | — | 63.22% | — | — |
| **CROMPTON** | 2 | 3 | 2 | 3 | 2.54% | 2.54% | 0.0 | — |
| **DIACABS** | 0 | 0 | 0 | 2 | — | 95.47% | — | — |
| **EIHOTEL** | 2 | 2 | 1 | 1 | 35.74% | 35.74% | 0.0 | — |
| **EMBDL** | 4 | 23 | 13 | 3 | 0% | 0% | 0.0 | — |
| **ERIS** | 2 | 7 | 4 | 2 | 52.3% | 52.29% | 0.01 | — |
| **ESCORTS** | 6 | 33 | 10 | 7 | 72.9% | 72.9% | 0.0 | — |
| **GOKULAGRO** | 2 | 13 | 3 | 4 | 72.17% | 72.17% | 0.0 | — |
| **HSCL** | 3 | 7 | 6 | 1 | 45.39% | 45.39% | 0.0 | — |
| **JKCEMENT** | 3 | 17 | 7 | 5 | 45.84% | 45.84% | 0.0 | — |
| **JUSTDIAL** | 3 | 20 | 11 | 6 | 76.98% | 76.98% | 0.0 | — |
| **LLOYDSENGG** | 4 | 11 | 5 | 2 | 53.41% | 57.65% | 4.24 | — |
| **MAXHEALTH** | 3 | 21 | 11 | 6 | 23.8% | 23.8% | 0.0 | — |
| **OLECTRA** | 1 | 10 | 9 | 5 | 50.01% | 50.02% | 0.01 | — |
| **POONAWALLA** | 4 | 13 | 9 | 7 | 61.52% | 61.48% | 0.04 | — |
| **SAMMAANCAP** | 2 | 11 | 5 | 4 | 9.59% | 9.59% | 0.0 | — |
| **SBILIFE** | 1 | 7 | 2 | 2 | 55.46% | 55.46% | 0.0 | — |
| **STAR** | 5 | 18 | 10 | 4 | 31.07% | 31.07% | 0.0 | — |
| **STYRENIX** | 3 | 20 | 8 | 2 | 61.19% | 61.19% | 0.0 | — |
| **SWSOLAR** | 5 | 24 | 8 | 15 | 74.1% | 76.69% | 2.59 | — |
| **TRITURBINE** | 2 | 5 | 4 | 7 | 55.94% | 55.94% | 0.0 | — |
| **VAIBHAVGBL** | 3 | 3 | 3 | 3 | — | 57.89% | — | — |
| **WABAG** | 1 | 3 | 2 | 2 | 19.13% | 19.13% | 0.0 | — |

## E10 — listed and trading

The report lists only companies still listed and trading. The test is the exchange's own daily price files — a share with no trade in the last sessions (under its own symbol or the one its ISIN carries now) is left out — and the ownership documents, when the change itself takes the company off the exchange. Below, independently of that reading, every company with an ownership change whose filings speak of delisting: the passage is very often about ANOTHER company (a parent in insolvency, a subsidiary), which is why each is read.

**Left out of the report:** none.

No filing of a company with an ownership change speaks of delisting.

## E11 — final holdings and the route of acquisition

Each ownership change states what the outgoing and the new promoter hold at the end and how the stake was acquired. Checked here against two things the reading did not decide: NSE's shareholding register (the arriving and staying promoters together should come to the promoter-and-group figure of the latest quarter, once the change is completed) and the exchange's filing categories (a route of 'open offer' should have an open-offer filing, and the reverse). A gap is expected where the latest quarter on file ends before completion.

| Company | Status | Outgoing — final | New promoter — final | Staying — final | New promoter group | NSE register (quarter) | Gap | Figure in the record | Route | Open-offer filing | Reviewed |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| **ACC** | completed | 0% | 56.68% | — | 56.68% | 56.68% (2022-09-30) | 0.0 | yes | Parent acquired (indirect) + Open offer | yes | — |
| **AMBUJACEM** | in progress | 0% | 63.15% | — | 63.15% | 63.22% (2022-09-30) | — | yes | Parent acquired (indirect) + Open offer | yes | — |
| **CROMPTON** | in progress | 2.54% | — | — | — | 2.54% (2022-09-30) | — | yes | Market sale / OFS + Reclassification | no | — |
| **DIACABS** | completed | not stated | 95.47% | — | 95.47% | 95.47% (2022-09-17) | 0.0 | yes | Insolvency resolution + Preferential issue | no | — |
| **EIHOTEL** | in progress | 2.89% | — | 32.85% | 32.85% | 35.74% (2022-09-30) | — | yes | Reclassification | no | — |
| **EMBDL** | completed | 0.03% | — | — | — | 0.0% (2022-09-30) | — | yes | Market sale / OFS + Reclassification | no | — |
| **ERIS** | completed | not stated | — | 52.29% | 52.29% | 52.29% (2022-09-30) | 0.0 | — | Reclassification | no | — |
| **ESCORTS** | completed | — | 44.8% | 28.1% | 72.9% | 72.9% (2022-09-30) | 0.0 | yes | Preferential issue + Open offer | yes | — |
| **GOKULAGRO** | in progress | 0.21% | — | 71.96% | 71.96% | 72.17% (2022-09-30) | — | yes | Reclassification | no | — |
| **HSCL** | in progress | 1.49% | — | 43.9% | 43.9% | 45.39% (2022-09-30) | — | yes | Gift / inheritance + Reclassification | no | — |
| **JKCEMENT** | completed | not stated | — | 45.84% | 45.84% | 45.84% (2022-09-30) | 0.0 | — | Reclassification | no | — |
| **JUSTDIAL** | completed | — | 67% | 10.7% | 77.7% | 76.98% (2022-09-30) | 0.72 | yes | Share purchase (buyout) + Preferential issue + Open offer | no ≠ route | — |
| **LLOYDSENGG** | completed | 0% | — | 57.65% | 57.65% | 57.65% (2022-09-30) | 0.0 | yes | Reclassification | no | — |
| **MAXHEALTH** | completed | 0.04% | — | 23.8% | 23.8% | 23.8% (2022-09-30) | 0.0 | yes | Market sale / OFS + Reclassification | no | — |
| **OLECTRA** | completed | 1.74% | — | 50.01% | 50.01% | 50.02% (2022-09-30) | 0.01 | yes | Reclassification | no | — |
| **POONAWALLA** | completed | 6.732% | — | 61.5% | 61.5% | 61.48% (2022-09-30) | 0.02 | yes | Reclassification | no | — |
| **SAMMAANCAP** | in progress | 9.59% | — | — | — | 9.59% (2022-09-30) | — | yes | Market sale / OFS + Reclassification | no | — |
| **SBILIFE** | in progress | 0% | — | 55.46% | 55.46% | 55.46% (2022-09-30) | — | yes | Reclassification | no | — |
| **STAR** | in progress | 3.23% | — | 26.36% | 26.36% | 31.07% (2022-09-30) | — | yes | Reclassification | no | — |
| **STYRENIX** | completed | 0% | 62.73% | — | 62.73% | 61.19% (2022-09-30) | 1.54 | yes | Share purchase (buyout) + Open offer | yes | — |
| **SWSOLAR** | completed | — | 40% | 38.56% | 78.56% | 76.69% (2022-09-30) | 1.87 | yes | Preferential issue + Share purchase (buyout) + Open offer | yes | — |
| **TRITURBINE** | completed | 0% | — | 55.94% | 55.94% | 55.94% (2022-09-30) | 0.0 | yes | Block / bulk deal | no | — |
| **VAIBHAVGBL** | in progress | 0.71% | — | 57.18% | 57.18% | 57.89% (2022-09-30) | — | yes | Reclassification | no | — |
| **WABAG** | completed | 2.57% | — | 19.13% | 19.13% | 19.13% (2022-09-30) | 0.0 | yes | Reclassification | no | — |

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
