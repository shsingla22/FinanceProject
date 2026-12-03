# Management change — evaluation

*Run 2023-11-27 · window 2022-11-27 → 2023-11-27.* Each check compares the skill's list with something its own detector did not decide. An exception a person has read and explained (`evals/reviewed_exceptions.csv`) is shown with the note.

| Check | Result |
|---|---|
| E1 Coverage — management / takeover filings read | 8,221 of 8,896 (92.4%) |
| E2 Ownership vs NSE shareholding register | 56 major promoter moves; 56 carry a verdict; 0 read as no change (0 not yet reviewed) |
| E3 Open-offer filings | 5 companies; 5 read as a change in the promoters (or the same owner changing vehicle); 0 others not yet reviewed |
| E4 Call rosters | 74 seats whose listed holder changed; 0 reported; 74 not (70 not yet reviewed) |
| E5 Headlines naming a CEO / MD / CFO | 11 company-seats; 0 reported; 11 not (11 not yet reviewed) |
| E6 Management filings whose PDF gave no text | 96 at 57 companies; 0 name a seat in the headline (covered by E5) |
| E7 Hand-labelled filings (48) | mechanical flag: recall 0.0%, precision None% (tp 0, fp 0, fn 11, tn 37); final list: 0 of 4 labelled changes found |
| E8 Names and quotes found in the documents | 0 of 0 MD / CEO changes, 24 of 27 ownership changes (88.9%); 6 incoming owners profiled, 6 with the quote matched; 0 judge failures |
| E9 Ownership timelines vs NSE's register | 22 of 27 read step by step; 21 with three or more dated steps; the last promoter holding the documents state agrees with the register (within two points) at 18, differs at 0 |
| E10 Listed and trading | 27 of 27 reported companies traded on NSE in the 5 sessions to 2026-12-01; 0 left out of the report as not listed; 0 companies with an ownership change have a filing that speaks of delisting (0 not yet reviewed) |
| E11 Final holdings and the route of acquisition | 25 of 27 ownership changes state the final holding of every side; 27 state the route; the new promoter group agrees with NSE's register (within two points) at 12, differs at 2; a route of 'open offer' and an open-offer filing disagree at 1; 5 companies not yet reviewed |
| E12 Share prices beside the timelines | 316 of 319 dated steps carry a price (0 are dates after the last price file, 3 others have none); no second source to compare with; 9 of 9 splits and bonuses borne out by the price on the ex-date; 27 of 27 changes have the announcement and present price (0 companies not yet reviewed) |

**Hard failures:** E8: only 88.9% of reported changes verified

## E1 — coverage by category

| Category | Read | No text | Failed | Skipped (size) | Other |
|---|---:|---:|---:|---:|---:|
| Acquisition | 236 | 0 | 1 | 0 | 0 |
| Allotment of Securities | 264 | 0 | 0 | 0 | 0 |
| Amalgamation/Merger | 98 | 0 | 0 | 0 | 0 |
| Change in Management | 97 | 0 | 0 | 0 | 0 |
| Clarification | 0 | 0 | 16 | 0 | 0 |
| Communication to shareholders as per Reg 30 | 5 | 0 | 0 | 0 | 0 |
| Disclosure of material issue | 7 | 0 | 0 | 0 | 0 |
| Disclosure of other UPSI/material event | 7 | 0 | 0 | 0 | 0 |
| Disclosure under SEBI Takeover Regulations | 491 | 579 | 0 | 0 | 0 |
| General updates | 122 | 0 | 0 | 0 | 0 |
| News Verification | 48 | 0 | 48 | 0 | 0 |
| Offer for sale | 13 | 9 | 0 | 0 | 0 |
| Open Offer | 6 | 0 | 0 | 0 | 0 |
| Outcome of Board Meeting | 742 | 4 | 2 | 0 | 0 |
| Postal Ballot | 22 | 0 | 0 | 0 | 0 |
| Preferential issue | 14 | 0 | 0 | 0 | 0 |
| Press Release | 1266 | 0 | 1 | 0 | 0 |
| Public Announcement-Open Offer | 5 | 0 | 0 | 0 | 0 |
| Scheme of Arrangement | 112 | 0 | 0 | 0 | 0 |
| Shareholders meeting | 1108 | 1 | 2 | 0 | 0 |
| Updates | 3558 | 9 | 3 | 0 | 0 |

## E2 — every major move in the promoter holding

| Company | Promoter holding | Change | Crossed | Verdict | What the skill read | Reviewed |
|---|---|---:|---|---|---|---|
| **EQUITASBNK** | 74.5% (2022-09-30) → 0.0% (2023-09-30) | -74.50 | below 50%, below 25%, to nil | promoter_exit | The exchange register shows the promoter-and-group holding falling from 74.48% on 31 December 2022 to 0.0% by 3 March 2023 and staying at zero. No new promoter appears.… | — |
| **COFORGE** | 40.06% (2022-09-30) → 0.0% (2023-09-30) | -40.06 | below 25%, to nil | promoter_exit | BPEA EQT, the promoter of Coforge, sold its entire stake in stages during 2023. The promoter holding fell from 40.06% to 30.16%, then 26.63%, then 0% by September 2023.… | — |
| **CMSINFO** | 63.01% (2022-09-30) → 26.69% (2023-09-30) | -36.32 | below 50% | stake_change_no_control_change | The promoter group's holding fell from 63.01% in September 2022 to 26.69% in September 2023, mostly in two steps after March 2023. An analyst on the July 2023 call refer… | — |
| **GMMPFAUDLR** | 56.06% (2022-09-30) → 25.18% (2023-09-30) | -30.88 | below 50% | promoter_exit | Pfaudler Inc, the DBAG-owned co-promoter, sold 17.32% on the open market in December 2022 and another 13.56% in August 2023, leaving it with 1%. Total promoter holding f… | — |
| **HDFCBANK** | 25.64% (2022-09-30) → 0.0% (2023-09-30) | -25.64 | below 25%, to nil | promoter_exit | The promoter group held about 25.5% until 30 June 2023 and is shown at 0.0% from 14 July 2023. Management had said a merger with NCLT approval was expected to close in J… | — |
| **RBA** | 40.9% (2022-09-30) → 15.43% (2023-09-30) | -25.47 | below 25% | stake_change_no_control_change | The promoter QSR Asia Pte. Ltd. sold 25.36% of the capital in September 2023, cutting the promoter holding from 40.8% to about 15.4%. It remains the promoter. ICICI Prud… | — |
| **IDEA** | 74.99% (2022-09-30) → 50.36% (2023-09-30) | -24.63 | — | dilution_only | The Government of India acquired 33.44% of the company in February 2023 and is recorded as not a promoter. The promoter group's holding fell from 74.99% to 49.92%, then… | — |
| **TDPOWERSYS** | 58.45% (2022-11-01) → 34.27% (2023-09-30) | -24.18 | below 50% | promoter_exit | Promoters sold 24.2% of the capital on the open market, disclosed on 4 July 2023. Mohib Khericha, Sofia Khericha, Chartered Capital and Investments and Lavanaya Sankaran… | — |
| **SONACOMS** | 53.59% (2022-09-30) → 29.76% (2023-09-30) | -23.83 | below 50% | promoter_exit | Promoter Singapore VII Topco III Pte. Ltd sold its entire 20.5% stake in March 2023 and ceased to be a promoter. The other promoter, Aureus Investment Private Limited, s… | — |
| **AVALON** | 70.75% (2023-03-31) → 51.09% (2023-09-30) | -19.66 | — | dilution_only | The promoter-and-group holding fell from 70.75% at 31 March 2023 to 51.24% at 30 June 2023 and 51.09% at 30 September 2023. Promoters disclosed no sales or purchases, an… | — |
| **KIRLOSENG** | 59.44% (2022-09-30) → 41.23% (2023-09-30) | -18.21 | below 50% | promoter_exit | Three Kulkarni promoters (Jyotsna Gautam Kulkarni, Ambar Kulkarni and Nihal Gautam Kulkarni) sold their entire combined 18.06% on the open market in March 2023. Promoter… | — |
| **RHIM** | 70.19% (2022-09-30) → 56.07% (2023-09-30) | -14.12 | — | dilution_only | The promoter group's holding fell from 70.19% to 55.47% because the company issued new shares to Dalmia Bharat Refractories (a non-promoter) and to institutions in a QIP… | — |
| **JSL** | 70.1% (2022-09-30) → 57.94% (2023-09-30) | -12.16 | — | dilution_only | Promoter-group holding fell from 70.1% to 57.94% by 16 March 2023 with no promoter sale disclosed, which points to a larger share capital; the cause is not stated. Other… | — |
| **VOLTAMP** | 50.0% (2022-09-30) → 38.0% (2023-09-30) | -12.00 | below 50% | stake_change_no_control_change | Promoter Kunjal L Patel sold 12% of the capital in the open market, disclosed on 4 October 2023. The promoter-and-group holding fell from 50.0% to 38.0%. The same promot… | — |
| **PGEL** | 65.24% (2022-09-30) → 53.59% (2023-09-30) | -11.65 | — | dilution_only | Promoter-group holding fell from 65.24% to 53.59% while the promoters were net buyers (bought 2.26%, sold 0.52%). The fall is therefore inferred to come from the company… | — |
| **PVRINOX** | 16.97% (2022-09-30) → 27.84% (2023-09-30) | +10.87 | above 25% | new_co_promoter | Promoter-and-group holding jumped from 16.94% at 31 December 2022 to 27.46% in an off-quarter shareholding pattern dated 22 February 2023, with no promoter purchases dis… | — |
| **KPIL** | 51.55% (2022-09-30) → 41.07% (2023-09-30) | -10.48 | below 50% | stake_change_no_control_change | The promoter group's holding fell from 51.55% to 41.07%. About 4.3 points went in January 2023 when the company issued shares to JMC Projects shareholders on amalgamatio… | — |
| **HDFCAMC** | 62.8% (2022-09-30) → 52.55% (2023-09-30) | -10.25 | — | same_owner_different_vehicle | The parent, HDFC Ltd, was amalgamated into HDFC Bank, which became the promoter with 52.55%. The co-promoter abrdn sold its entire 10.20% through a block deal on 20 June… | — |
| **TIMKEN** | 67.8% (2022-09-30) → 57.7% (2023-09-30) | -10.10 | — | stake_change_no_control_change | Promoter Timken Singapore PTE Ltd sold 10.1% of Timken India, taking the promoter holding from 67.8% to 57.7%. It remains the promoter and majority owner. Nobody arrived… | — |
| **SYNGENE** | 64.86% (2022-09-30) → 54.79% (2023-09-30) | -10.07 | — | stake_change_no_control_change | Biocon Limited, the promoter, sold 9.96% of Syngene's capital on the open market, disclosed on 2023-02-01. It held 54.6% afterwards and remains the promoter. Promoter-gr… | — |
| **MANYAVAR** | 84.91% (2022-09-30) → 74.99% (2023-09-30) | -9.92 | — | stake_change_no_control_change | The promoter Ravi Modi Family Trust sold 9.88% of the capital in June 2023, taking the promoter-and-group holding from 84.88% to 75%. The same promoters remain and still… | — |
| **GOKEX** | 20.97% (2022-09-30) → 11.06% (2023-09-30) | -9.91 | — | stake_change_no_control_change | Promoter Clear Wealth Consultancy Services LLP sold 9.9% of the capital in March 2023, cutting its stake to 10.66%. Total promoter holding fell from 20.97% to 11.07%. It… | — |
| **SAMMAANCAP** | 9.59% (2022-09-30) → 0.0% (2023-09-30) | -9.59 | to nil | promoter_exit | The promoter and promoter group held 9.59% at 31 December 2022 and 0.0% at 31 March 2023, and stayed at 0.0% through September 2023. No new promoter appears. The filings… | — |
| **SAPPHIRE** | 51.26% (2022-09-30) → 41.68% (2023-09-30) | -9.58 | below 50% | stake_change_no_control_change | Promoter entities Sapphire Foods Mauritius Limited and the QSR Management Trust sold shares on the open market in December 2022 and August–September 2023. Promoter-group… | — |
| **CIEINDIA** | 74.96% (2022-09-30) → 65.7% (2023-09-30) | -9.26 | — | promoter_exit | Mahindra & Mahindra, a co-promoter, sold its entire remaining 3.195% stake on the open market, reaching nil on 24 May 2023. The 2013 shareholders' agreement was terminat… | — |
| **SWSOLAR** | 76.69% (2022-09-30) → 67.56% (2023-09-30) | -9.13 | — | stake_change_no_control_change | The promoters sold shares through an offer for sale in December 2022 and further sales in 2023. Promoter-group holding fell from 76.69% to 67.56%. The same promoters rem… | — |
| **INDIGO** | 71.93% (2022-09-30) → 63.24% (2023-09-30) | -8.69 | — | stake_change_no_control_change | The Gangwal promoter family sold blocks of shares in February 2023 and August 2023. Shobha Gangwal's holding fell to 0%, while Rakesh Gangwal with persons acting in conc… | — |
| **WOCKPHARMA** | 63.83% (2022-09-30) → 55.14% (2023-09-30) | -8.69 | — | stake_change_no_control_change | Promoter entities sold shares on the open market: Habil Khorakiwala Trust sold 0.94% and Humuza Consultants (as trustee) sold 2.64%. Promoter-group holding fell from 63.… | — |
| **MFSL** | 14.72% (2022-09-30) → 6.52% (2023-09-30) | -8.20 | — | stake_change_no_control_change | The promoter group's holding fell from 14.72% to 6.52% over the window. Promoter entity Max Ventures Investment Holdings Pvt Ltd sold 3.62% in the open market in August… | — |
| **TEXRAIL** | 58.35% (2022-09-30) → 50.16% (2023-11-24) | -8.19 | — | dilution_only | The promoter group's holding fell from 58.7% to 50.16% by 24 November 2023 because the company issued new shares. Promoters Adventz Finance and Saroj Kumar Poddar subscr… | — |
| **MTARTECH** | 47.18% (2022-09-30) → 39.14% (2023-09-30) | -8.04 | — | stake_change_no_control_change | Several members of the promoter group sold shares on the open market, mostly in June 2023. The promoter-and-group holding fell from 47.18% to 39.14%. The same individual… | — |
| **DATAMATICS** | 74.3% (2022-09-30) → 66.5% (2023-09-30) | -7.80 | — | stake_change_no_control_change | Promoters Asha L. Kanodia and Lalit Surajmal Kanodia transferred 3.39% and 4.41% off-market. Ashiana Trust, disclosed as not a promoter, received the 4.41% and holds 7.8… | — |
| **INOXWIND** | 72.24% (2022-09-30) → 64.64% (2023-09-30) | -7.60 | — | stake_change_no_control_change | Inox Wind Energy Limited and Devansh Trademart LLP sold shares on the open market in August and November 2023, cutting the promoter group from 72.01% to 64.64% by Septem… | — |
| **SFL** | 72.95% (2022-09-30) → 65.48% (2023-09-30) | -7.47 | — | dilution_only | The promoter group's holding fell from 72.95% to 65.48% between 30 June and 26 August 2023, while promoters reported no sales or purchases. This points to the company is… | — |
| **HCC** | 25.96% (2022-09-30) → 18.59% (2023-09-30) | -7.37 | below 25% | stake_change_no_control_change | The promoter group's holding fell from 25.96% at 30 September 2022 to 18.59% at 31 December 2022 and stayed there through September 2023. No filing explains the fall and… | — |
| **TRIVENI** | 68.26% (2022-09-30) → 60.98% (2023-09-30) | -7.28 | — | stake_change_no_control_change | Promoter Dhruv M Sawhney sold 7.03% of the capital in the open market in December 2022, cutting the promoter group from 68.26% to about 61%. In September 2023, 4.06% mov… | — |
| **LODHA** | 82.2% (2022-09-30) → 74.93% (2023-09-30) | -7.27 | — | stake_change_no_control_change | The promoter group's holding fell from 82.2% to 75.0% by 12 December 2022, alongside a proposed secondary offering of equity shares overseen by the company's MPS Committ… | — |
| **CREDITACC** | 73.74% (2022-09-30) → 66.69% (2023-09-30) | -7.05 | — | stake_change_no_control_change | The promoter, CreditAccess India B.V., sold 90 lakh shares (5.7%) on 30 June 2023 to widen the shareholder base and free float. Shares issued to MMFL shareholders on the… | — |
| **PATANJALI** | 80.82% (2022-09-30) → 73.82% (2023-09-30) | -7.00 | — | stake_change_no_control_change | Promoter Patanjali Ayurved Limited sold 7% of Patanjali Foods through an offer for sale on the stock exchanges on 13-14 July 2023 to meet the minimum public shareholding… | — |
| **SHYAMMETL** | 88.35% (2022-09-30) → 81.62% (2023-09-30) | -6.73 | — | stake_change_no_control_change | Two promoter entities, Narantak Dealcomm Limited and Subham Buildwell Private Limited, sold 2.58% and 3.73% of the capital in September 2023. Promoter-and-group holding… | — |
| **GRAVITA** | 73.0% (2022-09-30) → 66.48% (2023-09-30) | -6.52 | — | stake_change_no_control_change | Promoter Rajat Agrawal sold about 6.51% of the capital on the open market in May and June 2023. The promoter group's holding fell from 73.0% to 66.48%. The same promoter… | — |
| **UNIONBANK** | 83.49% (2022-09-30) → 76.99% (2023-09-30) | -6.50 | — | dilution_only | Promoter-group holding fell from 83.49% at 30 June 2023 to 76.99% in an off-quarter shareholding pattern dated 25 August 2023, and stayed there. No filing explains it; a… | — |
| **VEDL** | 69.69% (2022-09-30) → 63.71% (2023-09-30) | -5.98 | — | stake_change_no_control_change | Promoter entities Twin Star Holdings and Vedanta Netherland Investment BV sold 5.97% of the capital, disclosed on 9 August 2023. Promoter-group holding fell from 69.69%… | — |
| **LTFOODS** | 56.81% (2022-09-30) → 51.0% (2023-09-30) | -5.81 | — | stake_change_no_control_change | LT Foods issued 7.89% new shares to SALIC International Investment Company at ₹142.23, and promoters Vandana Arora and Ranju Arora agreed to sell it a further 1.33%. Pro… | — |
| **ANGELONE** | 43.71% (2022-09-30) → 38.26% (2023-09-30) | -5.45 | — | promoter_exit | Sixteen individuals were reclassified from the 'Promoter and Promoter Group' category to 'Public' under Regulation 31A, with BSE and NSE approval received on 9 January 2… | — |
| **RVNL** | 78.2% (2022-09-30) → 72.84% (2023-09-30) | -5.36 | — | stake_change_no_control_change | The Government of India, acting through the Ministry of Railways, sold 5.36% of RVNL's capital in July 2023. Its promoter holding fell from 78.2% to 72.84%. It remains t… | — |
| **APOLLO** | 59.1% (2022-09-30) → 53.78% (2023-11-23) | -5.32 | — | dilution_only | The company issued new shares on conversion of share warrants allotted preferentially to non-promoters (including Maybank Securities, 5.2%) and to promoter Baddam Karuna… | — |
| **AETHER** | 87.09% (2022-09-30) → 81.81% (2023-09-30) | -5.28 | — | dilution_only | The promoter group's holding fell from 87.07% to 81.81% in June 2023 because the company issued new shares in a QIP that raised ₹7,500 million. Promoters neither sold no… | — |
| **ESCORTS** | 72.9% (2022-09-30) → 67.64% (2023-09-30) | -5.26 | — | dilution_only | Escort Benefit and Welfare Trust, a promoter-group entity, disposed of its entire 16.25% by a route recorded as 'Others'. Promoter holding fell from 72.9% to 67.64%, whi… | — |
| **TARIL** | 74.91% (2022-09-30) → 69.65% (2023-10-13) | -5.26 | — | dilution_only | The company issued up to 10,000,011 new equity shares at ₹120 each to seven non-promoter public investors by preferential issue. The promoter group did not subscribe, so… | — |
| **CDSL** | 20.0% (2022-09-30) → 15.0% (2023-09-30) | -5.00 | — | stake_change_no_control_change | BSE Limited, the promoter of CDSL, sold 5% of the capital in June 2023, cutting its holding from 20% to 15%. BSE remains the promoter. Nobody arrived as a promoter and n… | — |
| **EMIL** | 77.97% (2022-10-12) → 72.97% (2023-09-30) | -5.00 | — | stake_change_no_control_change | Promoters Pavan Kumar Bajaj and Karan Bajaj each sold 2.5% of the capital in the open market in September 2023 so the company could meet the 25% minimum public sharehold… | — |
| **IRCTC** | 67.4% (2022-09-30) → 62.4% (2023-09-30) | -5.00 | — | stake_change_no_control_change | The Government of India (President of India) sold about 5% of IRCTC through an Offer for Sale directed by DIPAM during FY 2022-23. Its holding fell from 67.40% to 62.40%… | — |
| **MARKSANS** | 48.6% (2022-09-30) → 43.85% (2023-09-30) | -4.75 | — | dilution_only | The promoter holding fell from 49.0% to 43.8% in January 2023 although promoters sold nothing. OrbiMed Asia IV Mauritius FVCI, a non-promoter, acquired 10.88% by a non-m… | — |
| **DBREALTY** | 58.14% (2022-09-30) → 53.82% (2023-09-30) | -4.32 | — | stake_change_no_control_change | The existing promoters took new shares by preferential allotment in September 2023. Shares issued to non-promoters then cut the promoter group from 60.74% to 53.83%. Pro… | — |
| **CROMPTON** | 2.54% (2022-09-30) → 0.0% (2023-09-30) | -2.54 | to nil | promoter_exit | MacRitchie Investments and Seletar Investments, the only promoter-group entities, were reclassified from promoter group to public with stock exchange approval on 21 Dece… | — |

## E3 — open-offer filings not read as a change of control

None.

## E4 — a seat whose holder differs between the calls, not reported

| Company | Seat | Earlier call lists | Later call lists | Calls | The skill | Reviewed |
|---|---|---|---|---|---|---|
| **AAVAS** | CEO | sushil kumar agarwal | sachinder bhinder | Oct 2022 → Nov 2023 | not a candidate | — |
| **AAVAS** | MD | sushil kumar agarwal | sachinder bhinder | Oct 2022 → Nov 2023 | not a candidate | — |
| **APOLLOHOSP** | CEO | c chandra s ekhar | sriram iyer | Nov 2022 → Nov 2023 | not a candidate | — |
| **APTUS** | MD | m ananadan | p balaji | Nov 2022 → Nov 2023 | not a candidate | — |
| **BANKBARODA** | CEO | sanjiv chadha | debadatta chand | Nov 2022 → Nov 2023 | not a candidate | — |
| **BANKBARODA** | MD | sanjiv chadha | debadatta chand | Nov 2022 → Nov 2023 | not a candidate | — |
| **BANKINDIA** | CEO | a k das | rajneesh karnatak | Nov 2022 → Nov 2023 | not a candidate | — |
| **BANKINDIA** | MD | a k das | rajneesh karnatak | Nov 2022 → Nov 2023 | not a candidate | — |
| **BRITANNIA** | CEO | rajneet kohli | varun berry | Feb 2023 → Aug 2023 | not a candidate | — |
| **BSOFT** | CEO | dharmender kapoor | angan guha | Oct 2022 → Nov 2023 | not a candidate | — |
| **CANBK** | CEO | l v prabhakar | k satya narayana raju, k satyanarayana raju | Oct 2022 → Oct 2023 | not a candidate | — |
| **CANBK** | MD | l v prabhakar | k satya narayana raju, k satyanarayana raju | Oct 2022 → Oct 2023 | not a candidate | — |
| **CANFINHOME** | CEO | girish kousgi | suresh s iyer | Oct 2022 → Oct 2023 | not a candidate | — |
| **CANFINHOME** | MD | girish kousgi | suresh s iyer | Oct 2022 → Oct 2023 | not a candidate | — |
| **CARBORUNIV** | MD | n ananthaseshan | sridharan rangarajan | Oct 2022 → Aug 2023 | not a candidate | — |
| **CHAMBLFERT** | MD | gaurav mathur | abhay baijal | Nov 2022 → Nov 2023 | not a candidate | — |
| **CIEINDIA** | CEO | and er alvarez, ander alvarez | ander arenaza | Oct 2022 → Oct 2023 | not a candidate | — |
| **COHANCE** | MD | venkat jasti | v prasad a raju | Nov 2022 → Nov 2023 | not a candidate | — |
| **CONCOR** | MD | v kalyana rama | sanjay swarup | Nov 2022 → Nov 2023 | not a candidate | — |
| **CREDITACC** | CEO | udaya kumar | ganesh narayanan | Oct 2022 → Oct 2023 | not a candidate | — |
| **CROMPTON** | CEO | rangarajan sriram | promeet ghosh | Feb 2023 → Sep 2023 | not a candidate | — |
| **CUPID** | MD | om garg | aditya halwasiya | Nov 2022 → Nov 2023 | not a candidate | — |
| **CYIENT** | CEO | krishna bodanapu | karthik natarajan | Nov 2022 → Nov 2023 | not a candidate | — |
| **DLF** | MD | sriram khattar | aakash ohri, ashok kumar tyagi | Oct 2022 → Nov 2023 | not a candidate | — |
| **DMART** | CEO | ignatius navil noronha | neville noronha | Aug 2023 → Aug 2023 | not a candidate | — |
| **DMART** | MD | ignatius navil noronha | neville noronha | Aug 2023 → Aug 2023 | not a candidate | — |
| **FINPIPE** | MD | anil whabi | ajit venkataraman | Oct 2022 → Oct 2023 | not a candidate | — |
| **GODREJPROP** | CEO | mohit malhotra, pirojsha godrej | gaurav pandey | Nov 2022 → Nov 2023 | not a candidate | — |
| **GODREJPROP** | MD | mohit malhotra, pirojsha godrej | gaurav pandey | Nov 2022 → Nov 2023 | not a candidate | — |
| **HINDUNILVR** | CEO | sanjiv mehta | rohit jawa | Nov 2022 → Oct 2023 | not a candidate | — |
| **HINDUNILVR** | MD | sanjiv mehta | rohit jawa | Nov 2022 → Oct 2023 | not a candidate | — |
| **ICICIPRULI** | CEO | n s kannan | anup bagchi | Nov 2022 → Nov 2023 | not a candidate | — |
| **ICICIPRULI** | MD | n s kannan | anup bagchi | Nov 2022 → Nov 2023 | not a candidate | — |
| **IEX** | MD | rajesh mediratta | satyanarayan goel, sn goel | Sep 2022 → Jun 2023 | not a candidate | — |
| **IFBIND** | CEO | rajshankar ray | mn an q nn rrnnv, mn ra ishankar ray | Nov 2022 → Nov 2023 | not a candidate | — |
| **IFBIND** | MD | rajshankar ray | mn ra ishankar ray | Nov 2022 → Nov 2023 | not a candidate | — |
| **INTELLECT** | CEO | manish m akkan ceo igtb | banesh prabhu, manish maakan, rajesh saxena | Nov 2022 → Nov 2023 | not a candidate | — |
| **IRCTC** | MD | rajni hasijaji | seema kumar | Jun 2023 → Nov 2023 | not a candidate | — |
| **JUBLINGREA** | CEO | rajesh srivastava | deepak jain | Nov 2022 → Nov 2023 | not a candidate | — |
| **JUBLINGREA** | MD | rajesh srivastava | deepak jain | Nov 2022 → Nov 2023 | not a candidate | — |
| **KTKBANK** | CEO | sekhar rao | srikrishna n h | Jun 2023 → Nov 2023 | not a candidate | — |
| **KTKBANK** | MD | sekhar rao | srikrishna n h | Jun 2023 → Nov 2023 | not a candidate | — |
| **LICI** | MD | b c patnaik, mini ipe, raj kumar, siddhartha mohanty | m r m jagannath, m r r doraiswamy, m r sat pal bhanoo, m r tablesh pandey | Nov 2022 → Nov 2023 | not a candidate | — |
| **LODHA** | CEO | shaishav dharia | prateek bhattacharya | Nov 2022 → Aug 2023 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **LXCHEM** | CEO | satej nabar | rajan venkatesh | Nov 2022 → Oct 2023 | not a candidate | — |
| **LXCHEM** | MD | ravi goenka | rajan venkatesh | Jan 2023 → Oct 2023 | not a candidate | — |
| **METROPOLIS** | CEO | surendran c | surendran chemmenkotil | Feb 2023 → Nov 2023 | not a candidate | — |
| **NAZARA** | CEO | manish agarwal, manish agra wal | nitish mittersain | Oct 2022 → Nov 2023 | not a candidate | — |
| **NBCC** | MD | p k gupta | k p mahadeva swamy, k p mahadevaswamy | Nov 2022 → Nov 2023 | not a candidate | — |
| **NHPC** | MD | y k chaubey sir | rajeev kumar vishnoi | Nov 2022 → Aug 2023 | not a candidate | — |
| **NMDC** | MD | sumit deb | amitava mukherjee | Feb 2023 → May 2023 | not a candidate | — |
| **OLECTRA** | MD | sharat chandra | k v pradeep | May 2023 → Aug 2023 | not a candidate | — |
| **POLICYBZR** | CEO | naveen kukreja, yashish dahiya | sarbvir singh | Nov 2022 → Aug 2023 | not a candidate | — |
| **SBICARD** | CEO | rama mohan rao amara | abhijit chakravorty | Nov 2022 → Nov 2023 | not a candidate | — |
| **SBICARD** | MD | rama mohan rao amara | abhijit chakravorty | Nov 2022 → Nov 2023 | not a candidate | — |
| **SBILIFE** | CEO | mahesh kumar sharma | amit jhingran | Nov 2022 → Oct 2023 | not a candidate | — |
| **SBILIFE** | MD | mahesh kumar sharma | amit jhingran | Nov 2022 → Oct 2023 | not a candidate | — |
| **SCHNEIDER** | MD | sanjay sudhakaran | udai singh | Nov 2022 → Nov 2023 | not a candidate | — |
| **SONATSOFTW** | MD | srikar reddy | samir d hir, sujit mohanty | Oct 2022 → Oct 2023 | not a candidate | Read 2026-11-26: the earlier call's roster put the CEO / MD in the CFO seat; the CFO named in the later call is the CFO in the filings throughout. |
| **SOUTHBANK** | CEO | murali ramakrishnan | p r seshadri | Oct 2022 → Oct 2023 | not a candidate | — |
| **SOUTHBANK** | MD | murali ramakrishnan | p r seshadri | Oct 2022 → Oct 2023 | not a candidate | — |
| **SPLPETRO** | CEO | rakesh nayyar | dilip deole | Apr 2023 → Nov 2023 | not a candidate | — |
| **SUZLON** | CEO | ashwani kumar | jp chalasani | Nov 2022 → Nov 2023 | not a candidate | — |
| **TCS** | CEO | rajesh gopinathan | k krithivas an | Oct 2022 → Oct 2023 | not a candidate | — |
| **TCS** | MD | rajesh gopinathan | k krithivas an | Oct 2022 → Oct 2023 | not a candidate | — |
| **TEJASNET** | CEO | sanjay nayak | ana nd athreya, anand athreya | Oct 2022 → Oct 2023 | not a candidate | — |
| **TEJASNET** | MD | sanjay nayak | ana nd athreya | Oct 2022 → Oct 2023 | not a candidate | — |
| **TMPV** | CEO | thierry bollore | adrian mardell | Dec 2022 → Jun 2023 | not a candidate | — |
| **UCOBANK** | CEO | soma sankara prasad | ashwani kumar | Feb 2023 → Nov 2023 | not a candidate | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **UCOBANK** | MD | soma sankara prasad | ashwani kumar | Feb 2023 → Nov 2023 | not a candidate | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **VEDL** | CEO | arun misra, sunil duggal | john slaven, sunil gupta | Oct 2022 → Nov 2023 | not a candidate | — |
| **VIPIND** | MD | anindya dutta | neetu kashiramka | Nov 2022 → Nov 2023 | not a candidate | — |
| **WABAG** | CEO | rajiv mittal | pankaj malhan, s hailesh kumar, shailesh kumar | Nov 2022 → May 2023 | not a candidate | — |
| **WESTLIFE** | MD | smita jatia | saurabh kalra | Dec 2022 → Nov 2023 | not a candidate | — |

## E5 — a headline names a seat, no change reported

| Company | Seat | Date | Headline | The skill | Reviewed |
|---|---|---|---|---|---|
| **ASTERDM** | CEO/MD | 2023-03-17 | [Aster DM Healthcare Limited has informed the Exchange regarding 'Appointment of Dr. Nitish Shetty as Chief Executive Of…](https://nsearchives.nseindia.in/corporate/ASTERDM_17032023115406_TofileDrnitishappt.pdf) | not a candidate | — |
| **AURIONPRO** | CEO/MD | 2023-10-26 | [Aurionpro Solutions Limited has informed the Exchange regarding a press release dated October 26, 2023, titled "Ashish…](https://nsearchives.nseindia.in/corporate/AURIONPRO_26102023155055_Aurionpro_Solutions_Ashish_Press_Release_.pdf) | not a candidate | — |
| **BSOFT** | CEO/MD | 2022-12-13 | [BIRLASOFT LIMITED has informed the Exchange about Notice of Postal Ballot for seeking the approval of the members of th…](https://nsearchives.nseindia.in/corporate/BSOFT_13122022144615_IntimationPostalBallotNotice.pdf) | not a candidate | — |
| **CRAFTSMAN** | CEO/MD | 2023-06-22 | [We wish to inform that Mr. S.Ravi, Chairman and Managing Director is the core and operating Promoter of the Company. He…](https://nsearchives.nseindia.in/corporate/CRAFTSMAN_22062023154158_signed_Craftsman_Shareholding_of_Promoter.pdf) | not a candidate | — |
| **CREDITACC** | CEO/MD | 2023-07-25 | [CREDITACCESS GRAMEEN LIMITED has informed the Exchange regarding a press release dated July 25, 2023, titled "CreditAcc…](https://nsearchives.nseindia.in/corporate/CREDITACC_25072023101953_25072023PressRelease.pdf) | not a candidate | — |
| **HUDCO** | CEO/MD | 2023-10-16 | [Housing & Urban Development Corporation Limited has informed the Exchange about change in Management- Appointment of Sh…](https://nsearchives.nseindia.in/corporate/HUDCO_16102023184738_SKK.pdf) | not a candidate | — |
| **INDUSTOWER** | CEO/MD | 2022-12-23 | [Indus Towers Limited has informed the Exchange about change in Management-Pursuant to Regulation 30 of the Listing Regu…](https://nsearchives.nseindia.in/corporate/INDUSTOWER_23122022113150_Regulation30.pdf) | not a candidate | — |
| **NHPC** | CEO/MD | 2023-09-21 | [In continuation to our letter dated 31.08.2023 and in compliance to Regulation 30 of SEBI LODR, 2015, it is to inform t…](https://nsearchives.nseindia.in/corporate/NHPC_21092023173447_SE_Intimation_CMD_Update.pdf) | not a candidate | — |
| **PAYTM** | CEO/MD | 2023-01-08 | [One 97 Communications Limited has informed the Exchange regarding a press release dated January 08, 2023, titled "The C…](https://nsearchives.nseindia.in/corporate/PAYTM_08012023161952_SEDisclosurePressRelease.pdf) | not a candidate | — |
| **REDINGTON** | CEO/MD | 2023-09-01 | [Redington Limited has informed the Exchange about change in Management- Appointment of Mr. V S Hariharan as the Group C…](https://nsearchives.nseindia.in/corporate/REDINGTON_01092023105112_SE_Final.pdf) | not a candidate | — |
| **THOMASCOOK** | CEO/MD | 2023-07-28 | [Thomas Cook (India) Limited has informed the Exchange regarding 'Appointment of Mr. Vishal Suri as the Managing Directo…](https://nsearchives.nseindia.in/corporate/THOMASCOOK_28072023184829_SEIntimationOutcomeSOTCSigned.pdf) | not a candidate | — |

## E8 — reported changes whose name or quote was not matched

| Company | Seat | Names in documents | Quote in documents | Quote |
|---|---|---|---|---|
| **HDFCBANK** | ownership | False | True | We made the application to S EBI as it relates to the change in promoter and giving notices to mutual fund holders. |
| **PVRINOX** | ownership | False | None |  |
| **SAMMAANCAP** | ownership | False | None |  |

## E9 — the ownership timelines

The reading is shown the register's quarter-end figures, so agreement here confirms that each timeline arrives at the exchange's end point; it is not an independent proof of every step. The steps themselves carry their source filing.

| Company | Legs | Dated steps read | Shown in the report | Exchange rows | Last promoter holding in the documents | NSE register (latest) | Gap | Reviewed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **ALIVUS** | 3 | 16 | 4 | 1 | — | 82.85% | — | — |
| **ANGELONE** | 1 | 2 | 1 | 3 | — | 38.26% | — | — |
| **CIEINDIA** | 4 | 9 | 8 | 4 | — | 65.7% | — | — |
| **COFORGE** | 3 | 5 | 0 | 5 | 0% | 0% | 0.0 | — |
| **COHANCE** | 3 | 22 | 11 | 1 | 60% | 60% | 0.0 | — |
| **CROMPTON** | 2 | 8 | 6 | 3 | 0% | 0% | 0.0 | — |
| **CUMMINSIND** | 1 | 4 | 3 | 1 | 51% | 51% | 0.0 | — |
| **CUPID** | 3 | 18 | 7 | 4 | 45.06% | 45.06% | 0.0 | — |
| **EIHOTEL** | 2 | 3 | 2 | 2 | 32.85% | 32.85% | 0.0 | — |
| **EQUITASBNK** | 0 | 0 | 0 | 2 | — | 0% | — | — |
| **GMMPFAUDLR** | 3 | 6 | 1 | 7 | 25.18% | 25.18% | 0.0 | — |
| **GOKULAGRO** | 2 | 7 | 3 | 4 | 72.56% | 72.56% | 0.0 | — |
| **HDFCBANK** | 1 | 6 | 0 | 3 | 0% | 0% | 0.0 | — |
| **HDFCLIFE** | 3 | 5 | 4 | 3 | — | 50.39% | — | — |
| **KIRLOSENG** | 4 | 5 | 1 | 5 | 41.23% | 41.23% | 0.0 | — |
| **MAXHEALTH** | 3 | 7 | 6 | 2 | 23.78% | 23.76% | 0.02 | — |
| **POWERINDIA** | 5 | 12 | 10 | 1 | 75% | 75% | 0.0 | — |
| **PVRINOX** | 0 | 0 | 0 | 4 | — | 27.84% | — | — |
| **RELIGARE** | 2 | 24 | 10 | 2 | 0% | 0% | 0.0 | — |
| **ROUTE** | 4 | 22 | 8 | 4 | 58.15% | 58.15% | 0.0 | — |
| **SAMMAANCAP** | 0 | 0 | 0 | 2 | — | 0% | — | — |
| **SHILPAMED** | 1 | 3 | 3 | 1 | 50.01% | 50.01% | 0.0 | — |
| **SONACOMS** | 0 | 0 | 0 | 8 | — | 29.76% | — | — |
| **STAR** | 2 | 5 | 4 | 5 | 28.24% | 27.78% | 0.46 | — |
| **STYRENIX** | 3 | 20 | 7 | 2 | 62.73% | 62.73% | 0.0 | — |
| **TDPOWERSYS** | 0 | 0 | 0 | 9 | — | 34.27% | — | — |
| **VMART** | 2 | 7 | 1 | 7 | 44.33% | 44.33% | 0.0 | — |

## E10 — listed and trading

The report lists only companies still listed and trading. The test is the exchange's own daily price files — a share with no trade in the last sessions (under its own symbol or the one its ISIN carries now) is left out — and the ownership documents, when the change itself takes the company off the exchange. Below, independently of that reading, every company with an ownership change whose filings speak of delisting: the passage is very often about ANOTHER company (a parent in insolvency, a subsidiary), which is why each is read.

**Left out of the report:** none.

No filing of a company with an ownership change speaks of delisting.

## E11 — final holdings and the route of acquisition

Each ownership change states what the outgoing and the new promoter hold at the end and how the stake was acquired. Checked here against two things the reading did not decide: NSE's shareholding register (the arriving and staying promoters together should come to the promoter-and-group figure of the latest quarter, once the change is completed) and the exchange's filing categories (a route of 'open offer' should have an open-offer filing, and the reverse). A gap is expected where the latest quarter on file ends before completion.

| Company | Status | Outgoing — final | New promoter — final | Staying — final | New promoter group | NSE register (quarter) | Gap | Figure in the record | Route | Open-offer filing | Reviewed |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| **ALIVUS** | in progress | 7.83% | 74.84% | — | 74.84% | 82.85% (2023-09-30) | — | yes | Share purchase (buyout) + Open offer | yes | — |
| **ANGELONE** | completed | not stated | — | 38.48% | 38.48% | 38.26% (2023-09-30) | 0.22 | — | Reclassification | no | — |
| **CIEINDIA** | completed | 0% | — | 65.7% | 65.7% | 65.7% (2023-09-30) | 0.0 | yes | Market sale / OFS + Reclassification | no | — |
| **COFORGE** | completed | 0% | — | — | — | 0.0% (2023-09-30) | — | yes | Block / bulk deal | no | — |
| **COHANCE** | completed | 9.9% | 50.1% | — | 50.1% | 60.0% (2023-09-30) | 9.9 | yes | Share purchase (buyout) + Open offer | yes | — |
| **CROMPTON** | completed | 2.54% | — | — | — | 0.0% (2023-09-30) | — | yes | Reclassification | no | — |
| **CUMMINSIND** | completed | 0% | — | 51% | 51% | 51.0% (2023-09-30) | 0.0 | yes | Reclassification | no | — |
| **CUPID** | completed | 3% | 41.84% | — | 41.84% | 45.06% (2023-09-30) | 3.22 | yes | Share purchase (buyout) + Open offer | yes | — |
| **EIHOTEL** | completed | 2.89% | — | 32.85% | 32.85% | 32.85% (2023-09-30) | 0.0 | yes | Reclassification | no | — |
| **EQUITASBNK** | completed | — | — | — | — | 0.0% (2023-09-30) | — | — | Other | no | — |
| **GMMPFAUDLR** | in progress | 0% | — | 25.18% | 25.18% | 25.18% (2023-09-30) | — | yes | Market sale / OFS | no | — |
| **GOKULAGRO** | completed | 0.21% | — | 71.97% | 71.97% | 72.56% (2023-09-30) | 0.59 | yes | Reclassification | no | — |
| **HDFCBANK** | completed | 0% | — | — | — | 0.0% (2023-09-30) | — | yes | Merger / scheme | no | — |
| **HDFCLIFE** | in progress | 0% | — | 50.39% | 50.39% | 50.39% (2023-09-30) | — | yes | Block / bulk deal + Reclassification | no | — |
| **KIRLOSENG** | completed | 0% | — | 41.23% | 41.23% | 41.23% (2023-09-30) | 0.0 | yes | Market sale / OFS | no | — |
| **MAXHEALTH** | in progress | 0% | — | 23.76% | 23.76% | 23.76% (2023-09-30) | — | yes | Other + Reclassification | no | — |
| **POWERINDIA** | completed | 0% | — | 75% | 75% | 75.0% (2023-09-30) | 0.0 | yes | Other + Reclassification | no | — |
| **PVRINOX** | completed | — | not stated | not stated | — | 27.84% (2023-09-30) | — | — | Merger / scheme | no | — |
| **RELIGARE** | in progress | — | 51.15% | — | 51.15% | 0.0% (2023-09-30) | — | yes | Block / bulk deal + Open offer | yes | — |
| **ROUTE** | in progress | 0% | 57.56% | — | 57.56% | 58.15% (2023-09-30) | — | yes | Share purchase (buyout) + Open offer | yes | — |
| **SAMMAANCAP** | completed | 0% | — | — | — | 0.0% (2023-09-30) | — | yes | Other | no | — |
| **SHILPAMED** | in progress | 4.8% | — | 45.21% | 45.21% | 50.01% (2023-09-30) | — | yes | Reclassification | no | — |
| **SONACOMS** | completed | 0% | — | 29.76% | 29.76% | 29.76% (2023-09-30) | 0.0 | yes | Market sale / OFS | no | — |
| **STAR** | completed | 3.22% | — | 28.24% | 28.24% | 27.78% (2023-09-30) | 0.46 | yes | Reclassification | no | — |
| **STYRENIX** | completed | 0% | 62.73% | — | 62.73% | 62.73% (2023-09-30) | 0.0 | yes | Share purchase (buyout) + Open offer | no ≠ route | — |
| **TDPOWERSYS** | completed | 0% | — | 34.27% | 34.27% | 34.27% (2023-09-30) | 0.0 | yes | Market sale / OFS | no | — |
| **VMART** | completed | 2.17% | — | 44.48% | 44.48% | 44.33% (2023-09-30) | 0.15 | yes | Reclassification | no | — |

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
