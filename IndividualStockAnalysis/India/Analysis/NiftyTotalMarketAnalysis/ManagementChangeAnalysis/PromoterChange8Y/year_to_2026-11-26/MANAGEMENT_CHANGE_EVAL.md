# Management change — evaluation

*Run 2026-11-26 · window 2025-11-26 → 2026-11-26.* Each check compares the skill's list with something its own detector did not decide. An exception a person has read and explained (`evals/reviewed_exceptions.csv`) is shown with the note.

| Check | Result |
|---|---|
| E1 Coverage — management / takeover filings read | 8,293 of 8,793 (94.3%) |
| E2 Ownership vs NSE shareholding register | 64 major promoter moves; 64 carry a verdict; 0 read as no change (0 not yet reviewed) |
| E3 Open-offer filings | 7 companies; 7 read as a change in the promoters (or the same owner changing vehicle); 0 others not yet reviewed |
| E4 Call rosters | 54 seats whose listed holder changed; 0 reported; 54 not (32 not yet reviewed) |
| E5 Headlines naming a CEO / MD / CFO | 132 company-seats; 0 reported; 132 not (95 not yet reviewed) |
| E6 Management filings whose PDF gave no text | 139 at 86 companies; 1 name a seat in the headline (covered by E5) |
| E7 Hand-labelled filings (48) | mechanical flag: recall 100.0%, precision 45.8% (tp 11, fp 13, fn 0, tn 24); final list: 0 of 4 labelled changes found |
| E8 Names and quotes found in the documents | 0 of 0 MD / CEO changes, 23 of 24 ownership changes (95.8%); 11 incoming owners profiled, 10 with the quote matched; 0 judge failures |
| E9 Ownership timelines vs NSE's register | 23 of 24 read step by step; 23 with three or more dated steps; the last promoter holding the documents state agrees with the register (within two points) at 20, differs at 0 |
| E10 Listed and trading | 24 of 24 reported companies traded on NSE in the 5 sessions to 2026-12-01; 0 left out of the report as not listed; 1 companies with an ownership change have a filing that speaks of delisting (0 not yet reviewed) |
| E11 Final holdings and the route of acquisition | 23 of 24 ownership changes state the final holding of every side; 24 state the route; the new promoter group agrees with NSE's register (within two points) at 16, differs at 0; a route of 'open offer' and an open-offer filing disagree at 3; 0 companies not yet reviewed |
| E12 Share prices beside the timelines | 437 of 447 dated steps carry a price (10 are dates after the last price file, 0 others have none); 243 session closes compared with a second source (_all_daily_long.csv): 243 agree within 1%, 0 differ; 1 of 1 splits and bonuses borne out by the price on the ex-date; 24 of 24 changes have the announcement and present price (0 companies not yet reviewed) |

**Hard failures:** none.

## E1 — coverage by category

| Category | Read | No text | Failed | Skipped (size) | Other |
|---|---:|---:|---:|---:|---:|
| Acquisition | 10 | 0 | 1 | 0 | 0 |
| Agreements | 2 | 0 | 0 | 0 | 0 |
| Allotment of Securities | 2 | 0 | 0 | 0 | 0 |
| Amalgamation/Merger | 4 | 1 | 0 | 0 | 0 |
| Appointment | 1394 | 2 | 0 | 0 | 0 |
| Awarding of order(s)/contract(s) | 1 | 0 | 0 | 0 | 0 |
| Cessation | 470 | 0 | 0 | 0 | 0 |
| Change in Company Secretary/Compliance Officer | 5 | 0 | 0 | 0 | 0 |
| Change in Director(s) | 782 | 0 | 0 | 0 | 0 |
| Change in Management | 1382 | 1 | 0 | 0 | 0 |
| Corporate Insolvency Resolution Process | 1 | 0 | 0 | 0 | 0 |
| Disclosure of material issue | 1 | 0 | 0 | 0 | 0 |
| Disclosure under SEBI Takeover Regulations | 1085 | 361 | 0 | 0 | 0 |
| General Updates | 336 | 2 | 5 | 2 | 0 |
| Incorporation | 1 | 0 | 0 | 0 | 0 |
| Issue of Securities | 2 | 0 | 0 | 0 | 0 |
| News Verification | 0 | 0 | 107 | 0 | 0 |
| Offer for sale | 3 | 0 | 0 | 0 | 0 |
| Open Offer | 2 | 0 | 0 | 1 | 0 |
| Outcome of Board Meeting | 1111 | 8 | 0 | 1 | 0 |
| Press Release | 68 | 0 | 1 | 0 | 0 |
| Public Announcement-Open Offer | 7 | 0 | 0 | 0 | 0 |
| Record Date | 2 | 0 | 0 | 0 | 0 |
| Resignation | 510 | 0 | 0 | 0 | 0 |
| Resignation of Director/KMP/SMP | 557 | 0 | 0 | 0 | 0 |
| Resignation of Independent director | 33 | 0 | 0 | 0 | 0 |
| Retirement | 119 | 0 | 0 | 0 | 0 |
| Scheme of Arrangement | 8 | 0 | 0 | 0 | 0 |
| Shareholders meeting | 164 | 0 | 0 | 1 | 0 |
| Updates | 231 | 5 | 1 | 0 | 0 |

## E2 — every major move in the promoter holding

| Company | Promoter holding | Change | Crossed | Verdict | What the skill read | Reviewed |
|---|---|---:|---|---|---|---|
| **RBLBANK** | 0.0% (2025-09-30) → 59.88% (2026-09-30) | +59.88 | above 50%, above 25%, from nil | change_of_control | RBL Bank had no promoter and was widely held. On 18 June 2026 it allotted 929,134,820 new shares at ₹280 to Emirates NBD Bank, giving it 60% and control. Emirates NBD be… | — |
| **SAMMAANCAP** | 0.0% (2025-09-30) → 33.32% (2026-10-30) | +33.32 | above 25%, from nil | change_of_control | Sammaan Capital had no promoter. Abu Dhabi's International Holding Company (IHC), through Avenir Investment RSC Ltd, subscribed to a preferential issue of shares and war… | — |
| **RBA** | 11.27% (2025-09-30) → 41.73% (2026-09-30) | +30.46 | above 25% | change_of_control | Inspira Global, the Agrawal family group, took control of Restaurant Brands Asia on 7 July 2026 through a preferential issue, a mandatory open offer and the purchase of… | — |
| **EPL** | 26.4% (2025-09-30) → 0.0% (2026-09-30) | -26.40 | below 25%, to nil | promoter_exit | Epsilon Bidco Pte. Ltd., the sole promoter (a Blackstone vehicle), sold its entire 26.37% stake through on-market trades on 1 September 2026. No new promoter arrived. It… | — |
| **THYROCARE** | 71.06% (2025-09-30) → 51.02% (2026-09-30) | -20.04 | — | stake_change_no_control_change | Promoter Docon Technologies sold about 9.9% in August 2026, taking the promoter holding from 60.92% to 51.02%. Docon was then amalgamated into its group company API Hold… | — |
| **SAGILITY** | 67.38% (2025-09-30) → 50.95% (2026-09-30) | -16.43 | — | stake_change_no_control_change | Promoter Sagility B.V. sold 11.96% of the capital in the open market, disclosed on 19 November 2026, cutting its holding from 50.95% to 38.99%. It remains the promoter.… | — |
| **TENNIND** | 74.79% (2025-11-18) → 59.79% (2026-09-30) | -15.00 | — | stake_change_no_control_change | The Tenneco promoter entities sold 15.0% of the capital on the open market in August 2026. Tenneco Mauritius Holdings sold 12.53% and Tenneco (Mauritius) sold 2.47%. Pro… | — |
| **VMM** | 54.11% (2025-09-30) → 40.02% (2026-09-30) | -14.09 | below 50% | stake_change_no_control_change | The promoter Samayat Services LLP sold 13.97% of the capital, disclosed on 2 March 2026. Promoter holding fell from 54.09% to 40.12%. Samayat Services LLP remains the pr… | — |
| **ASTERDM** | 40.39% (2025-09-30) → 53.79% (2026-09-30) | +13.40 | above 50% | new_co_promoter | Quality Care India Limited was amalgamated into Aster DM Healthcare under a scheme effective 1 July 2026. BCP Asia II Topco IV received new shares and was categorised as… | — |
| **AXISCADES** | 58.08% (2025-09-30) → 44.82% (2026-09-30) | -13.26 | below 50% | stake_change_no_control_change | Promoter Jupiter Capital Private Limited sold about 13.21% of the capital in two tranches (2.35% disclosed in July 2026 and 10.86% disclosed in October 2026). Promoter-g… | — |
| **ACMESOLAR** | 83.41% (2025-09-30) → 71.4% (2026-09-30) | -12.01 | — | dilution_only | The promoter group's holding fell from 83.29% at 31 March 2026 to 71.48% in a mid-quarter shareholding pattern dated 4 June 2026, then 71.4%. The documents do not explai… | — |
| **BELRISE** | 73.01% (2025-09-30) → 61.15% (2026-09-30) | -11.86 | — | stake_change_no_control_change | Promoter-group entity Sumedh Tools Private Limited sold its entire 6.56% stake through a block deal on 23 December 2025. Promoter holding fell from 73.01% to 66.46%, and… | — |
| **GABRIEL** | 55.0% (2025-09-30) → 66.29% (2026-09-30) | +11.29 | — | stake_change_no_control_change | The ANAND Group promoters raised their holding from 55.0% to 66.29%. Gabriel issued shares to promoter entities under an NCLT-approved scheme of arrangement, then made a… | — |
| **WHIRLPOOL** | 51.0% (2025-09-30) → 39.76% (2026-09-30) | -11.24 | below 50% | stake_change_no_control_change | Promoter Whirlpool Mauritius Limited sold 11.24% of the capital in the open market, cutting the promoter holding from 51.0% to 39.76%. It remains the promoter, and no ne… | — |
| **AADHARHFC** | 75.32% (2025-09-30) → 64.51% (2026-09-30) | -10.81 | — | same_owner_different_vehicle | Blackstone moved its controlling stake in Aadhar Housing Finance from its older funds' vehicle, BCP Topco VII, to a newer funds' vehicle, BCP Asia II Holdco VII. The old… | — |
| **DIACABS** | 84.02% (2025-09-30) → 74.03% (2026-09-30) | -9.99 | — | dilution_only | The promoter holding fell from 84.02% to 74.03% because the company issued new shares to institutional buyers in a Qualified Institutions Placement raising Rs.1,613.97 c… | — |
| **BIOCON** | 54.45% (2025-09-30) → 44.68% (2026-09-30) | -9.77 | below 50% | dilution_only | Biocon issued 17,12,79,553 new shares to Mylan, Serum Institute Life Sciences, Tata Capital Growth Fund II and Activ Pine, all non-promoters, as payment for Biocon Biolo… | — |
| **JSWINFRA** | 83.62% (2025-09-30) → 73.93% (2026-09-30) | -9.69 | — | stake_change_no_control_change | In June 2026 the company ran a qualified institutions placement combining a fresh issue with an offer for sale by the promoter, Sajjan Jindal Family Trust, to meet the m… | — |
| **MPHASIS** | 40.1% (2025-09-30) → 30.53% (2026-09-30) | -9.57 | — | stake_change_no_control_change | The promoter holding fell from 40.1% at 30 September 2025 to 30.59% at 31 December 2025, a reduction of about 9.5% of the capital. BCP Topco IX Pte. Ltd. remains the pro… | — |
| **PRIVISCL** | 69.89% (2025-09-30) → 60.6% (2026-09-30) | -9.29 | — | stake_change_no_control_change | Promoter entity Vivira Investment & Trading Private Limited sold 9.29% of the capital in the open market, disclosed on 2026-01-02. The promoter group holding fell from 6… | — |
| **LLOYDSENGG** | 49.26% (2025-09-30) → 40.0% (2026-09-30) | -9.26 | — | stake_change_no_control_change | Three promoter entities sold 7.15% of the capital on the open market in February 2026, while non-promoter Thriveni Earthmovers bought 7.14%. Promoter holding fell from 4… | — |
| **KFINTECH** | 22.89% (2025-09-30) → 14.06% (2026-09-30) | -8.83 | — | stake_change_no_control_change | General Atlantic Singapore Fund Pte Ltd, the promoter, sold 8.76% of the capital in August 2026. The promoter-group holding fell from 22.82% to 14.06%, and General Atlan… | — |
| **RUBICON** | 59.99% (2025-10-15) → 51.25% (2026-09-30) | -8.74 | — | stake_change_no_control_change | Promoter General Atlantic Singapore RR Pte. Ltd. sold 8.45% of the capital, disclosed on 1 September 2026, and holds 27.34% after. Promoter-group holding fell from 59.99… | — |
| **JSWDULUX** | 69.76% (2025-09-30) → 61.2% (2026-09-30) | -8.56 | — | change_of_control | JSW Paints bought 60.76% from the Akzo Nobel entities under a share purchase agreement and 0.44% in the open offer, becoming sole promoter with 61.2% on 10 December 2025… | — |
| **ELECTCAST** | 46.21% (2025-09-30) → 54.53% (2026-09-30) | +8.32 | above 50% | stake_change_no_control_change | The existing promoter group raised its holding from 46.21% to 54.53% by buying shares on the open market. Electrosteel Thermal Coal Limited bought 3.32% in March 2026 an… | — |
| **CENTRALBK** | 89.27% (2025-09-30) → 81.19% (2026-09-30) | -8.08 | — | stake_change_no_control_change | The Government of India, the promoter, sold 8.08% of the bank's capital, taking its holding from 89.27% to 81.19%. It remains the promoter and majority owner. LIC, not a… | — |
| **TEGA** | 74.8% (2025-09-30) → 67.08% (2026-10-15) | -7.72 | — | within_promoter_family | Manish Mohanka gifted 9.69% of Tega to MM Business Trust, a promoter-group trust whose trustee is Mehul Mohanka, on 23 March 2026 under a SEBI exemption. Earlier, a pref… | — |
| **TORNTPHARM** | 68.31% (2025-09-30) → 60.78% (2026-09-30) | -7.53 | — | dilution_only | The promoter-group holding fell from 68.31% to 60.78% in a shareholding pattern dated 2026-07-20 and stayed there. The filings do not explain it; an off-quarter pattern… | — |
| **VIPIND** | 49.73% (2025-09-30) → 42.35% (2026-09-30) | -7.38 | — | new_co_promoter | Multiples Private Equity took control of VIP Industries from the Dilip Piramal family under a July 2025 share purchase agreement. In December 2025 the Piramal entities s… | — |
| **AWL** | 63.94% (2025-09-30) → 56.94% (2026-09-30) | -7.00 | — | promoter_exit | The Adani Group left AWL. Adani Commodities LLP sold 13% to co-promoter Lence (Wilmar) off-market on 19 November 2025 and its last 7% in a bulk deal on 21 November 2025.… | — |
| **DOMS** | 70.39% (2025-09-30) → 63.39% (2026-09-30) | -7.00 | — | stake_change_no_control_change | Promoter F.I.L.A. Fabbrica Italiana Lapis Ed Affini S.p.A. sold 7% of DOMS Industries, disclosed on 22 June 2026, and holds 19.01% afterwards. Total promoter-and-group h… | — |
| **NETWEB** | 71.0% (2025-09-30) → 64.16% (2026-09-30) | -6.84 | — | stake_change_no_control_change | The four Lodha promoters sold 3.65% of the capital on the open market in February 2026. Promoter-group holding fell from 71.0% to 66.98%, and then to 64.16% by September… | — |
| **BLUEJET** | 79.81% (2025-09-30) → 73.15% (2026-09-30) | -6.66 | — | dilution_only | Promoter-and-group holding fell from 79.81% to 73.15% in a shareholding pattern dated 2026-07-09. No filing explains it. The off-quarter pattern suggests new shares were… | — |
| **LICI** | 96.5% (2025-09-30) → 90.0% (2026-09-30) | -6.50 | — | stake_change_no_control_change | The Government of India, LIC's promoter, sold 6.5% of the capital, taking its holding from 96.5% to 90.0%. It remains the only promoter and still controls the company. T… | — |
| **PNGJL** | 83.11% (2025-09-30) → 76.62% (2026-09-30) | -6.49 | — | dilution_only | The promoter group's holding fell from 83.11% on 30 June 2026 to 76.62% in an off-quarter shareholding pattern dated 4 August 2026. No filing explains it; the off-cycle… | — |
| **MANAPPURAM** | 35.25% (2025-09-30) → 41.66% (2026-09-30) | +6.41 | — | new_co_promoter | Bain Capital affiliates subscribed to a preferential issue of 9.89% equity plus warrants at ₹236. After the mandatory open offer closed with nil tenders, they acquired c… | — |
| **CRAFTSMAN** | 48.7% (2025-09-30) → 42.41% (2026-09-30) | -6.29 | — | stake_change_no_control_change | Promoter, Chairman and Managing Director Srinivasan Ravi sold 5,25,000 shares (2.01%) in the open market on 23 June 2026, cutting his stake from 40.15% to 38.14%. Promot… | — |
| **GLAND** | 51.83% (2025-09-30) → 45.75% (2026-09-30) | -6.08 | below 50% | stake_change_no_control_change | Promoter Fosun Pharma Industrial Pte. Ltd. sold 6% of Gland Pharma's capital on the open market, disclosed on 22 September 2026. It still holds 45.76% and remains the pr… | — |
| **NHPC** | 67.4% (2025-09-30) → 61.39% (2026-09-30) | -6.01 | — | stake_change_no_control_change | The Government of India, NHPC's promoter, sold 6.01% of the capital in June 2026. Its holding fell from 67.4% to 61.39%. It remains the promoter and majority owner. No n… | — |
| **HINDCOPPER** | 66.14% (2025-09-30) → 60.14% (2026-09-30) | -6.00 | — | stake_change_no_control_change | The promoter-and-group holding fell from 66.14% at 30 June 2026 to 60.14% at 30 September 2026. No filing explains the six-point fall. The promoters still hold a majorit… | — |
| **MAHABANK** | 79.6% (2025-09-30) → 73.6% (2026-09-30) | -6.00 | — | stake_change_no_control_change | The Government of India, the promoter of Bank of Maharashtra, sold 6% of the capital in December 2025. Its holding fell from 79.6% to 73.6%. It remains the promoter and… | — |
| **YATHARTH** | 61.64% (2025-09-30) → 55.8% (2026-09-30) | -5.84 | — | stake_change_no_control_change | Promoter Dr. Neena Tyagi sold 5.85% of the capital on the open market on 8 December 2025, keeping 0.62%. Promoter-group holding fell from 61.64% to 55.8% and has been un… | — |
| **PREMIERENE** | 63.94% (2025-09-30) → 58.49% (2026-09-30) | -5.45 | — | stake_change_no_control_change | Promoter Surenderpal Singh Saluja sold 5.33% of the capital in the open market, disclosed on 29 May 2026. The promoter group's holding fell from 63.94% to 58.61%, then t… | — |
| **RELIGARE** | 25.83% (2025-09-30) → 31.26% (2026-09-30) | +5.43 | — | stake_change_no_control_change | The Burman family, promoters of Religare since February 2025, raised their holding from 25.83% to 31.26%. They converted preferential warrants at ₹235 in December 2025 a… | — |
| **HOMEFIRST** | 12.39% (2025-09-30) → 6.97% (2026-09-30) | -5.42 | — | stake_change_no_control_change | The two promoters, True North Fund V LLP and Aether (Mauritius) Ltd, sold 2.71% and 2.63% of the capital on the open market in March 2026. Both remain promoters. Promote… | — |
| **CPPLUS** | 77.12% (2025-09-30) → 71.8% (2026-09-30) | -5.32 | — | stake_change_no_control_change | Khemka family promoters sold up to 2% in the open market to meet minimum public shareholding. Aditya Khemka moved 13.62% to his family trust and relatives by inter-se tr… | — |
| **IIFLCAPS** | 30.98% (2025-09-30) → 25.8% (2026-11-04) | -5.18 | — | new_co_promoter | Fairfax, already a large public shareholder, subscribed to a ₹2,000 crore preferential issue at ₹350, made a 26% open offer and agreed to buy shares from the existing pr… | — |
| **JAMNAAUTO** | 49.94% (2025-09-30) → 44.81% (2026-09-30) | -5.13 | — | stake_change_no_control_change | Two Jauhar family promoters, Pradeep Singh Jauhar and Ranadeep Singh Jauhar, each sold 2.49% of the capital in September 2026. Promoter-group holding fell from 49.84% to… | Read 2026-12-03 (year to 2022-11-27): the Jauhar family held about 50% throughout; a gift inside the family and a pending transmission. |
| **KRN** | 70.79% (2025-09-30) → 65.69% (2026-09-30) | -5.10 | — | stake_change_no_control_change | The promoters said on 26 May 2026 they may sell up to 10,00,000 shares after a QIP. The QIP of 33,01,886 new shares cut the promoter holding from 70.79% to 67.22%, and i… | — |
| **SHRIRAMFIN** | 25.39% (2025-09-30) → 20.3% (2026-09-30) | -5.09 | below 25% | dilution_only | Shriram Finance issued new shares to MUFG Bank by preferential allotment on 8 April 2026, giving MUFG 20.02% as a non-promoter. The Shriram promoters sold nothing and st… | — |
| **BHEL** | 63.17% (2025-09-30) → 58.17% (2026-09-30) | -5.00 | — | stake_change_no_control_change | The Government of India, the promoter of BHEL, sold 5% of the capital in February 2026. Its holding fell from 63.17% to 58.17%. It remains the only promoter and still ho… | — |
| **GICRE** | 82.4% (2025-09-30) → 77.4% (2026-09-30) | -5.00 | — | stake_change_no_control_change | The President of India, acting through the Ministry of Finance, sold 5% of the capital in June 2026. The Government's promoter holding fell from 82.4% to 77.4%. It remai… | — |
| **JSFB** | 21.87% (2025-09-30) → 16.87% (2026-09-30) | -5.00 | — | stake_change_no_control_change | Promoter Jana Holdings Limited agreed on 18 May 2026 to sell about 4.9% of the bank to TVS Motor Company Limited for ₹193.31 crore. Promoter holding fell from 21.85% to… | — |
| **SKIPPER** | 66.48% (2025-09-30) → 61.48% (2026-09-30) | -5.00 | — | dilution_only | The company issued 92,23,402 new shares by preferential allotment, which lowered the promoter group's holding from 66.5% to 61.48%. Nobody arrived as a promoter and nobo… | — |
| **CAPILLARY** | 52.16% (2025-11-20) → 47.23% (2026-09-30) | -4.93 | below 50% | stake_change_no_control_change | Promoter Capillary Technologies International Pte Ltd sold 4.14% of the capital in August 2026 by a route recorded only as "Others", and holds 44.78% after. Promoter-gro… | — |
| **GODREJPROP** | 47.05% (2025-09-30) → 51.66% (2026-09-30) | +4.61 | above 50% | stake_change_no_control_change | The promoter group's holding rose from 47.17% at December 2025 to 51.66% at March 2026 and stayed there. Promoter entity Anamudi Real Estates LLP bought shares on the op… | — |
| **GMRP&UI** | 50.56% (2025-09-30) → 46.53% (2026-09-30) | -4.03 | below 50% | dilution_only | The promoter group's holding fell from 50.56% to 46.28% in January 2026 when the company made a preferential allotment, including 4.77% to non-promoter Synergy. Later, G… | — |
| **JIOFIN** | 47.12% (2025-09-30) → 50.98% (2026-10-30) | +3.86 | above 50% | stake_change_no_control_change | The promoter group's holding rose from 47.12% to 49.13% in April 2026 and to 50.98% by 30 October 2026. Two existing promoter entities, Jamnagar Utilities & Power and Si… | — |
| **JKPAPER** | 49.63% (2025-09-30) → 52.94% (2026-09-30) | +3.31 | above 50% | stake_change_no_control_change | Promoter-group holding rose from 49.63% to 52.94% by 20 March 2026. Promoter entities Accurate Finman Services and JK Credit reported acquisitions in March 2026 and YPL… | — |
| **VIYASH** | 52.33% (2025-09-30) → 49.24% (2026-09-30) | -3.09 | below 50% | stake_change_no_control_change | Promoters CA Harbor Investments and CA Hull Investments sold 10.83% of the capital in the open market, disclosed on 1 September 2026. They still hold 46.75% together and… | — |
| **NEOGEN** | 51.23% (2025-09-30) → 48.31% (2026-09-30) | -2.92 | below 50% | same_owner_different_vehicle | On 31 December 2025 Haridas Kanani and Beena Kanani gifted 31.90% of the capital to three Kanani family trusts under a SEBI exemption. Promoter-group company Cadamba Sol… | — |
| **APOLLO** | 52.41% (2025-11-26) → 49.98% (2026-09-30) | -2.43 | below 50% | dilution_only | Promoter-and-group holding slipped from 52.41% to 49.98% as the company issued shares on warrant conversions and preferential allotments. Promoter-group members Chanakya… | — |
| **BLACKBUCK** | 27.19% (2025-09-30) → 24.99% (2026-09-30) | -2.20 | below 25% | stake_change_no_control_change | Two founder-promoters sold 1.55% of the capital on the open market in December 2025. Promoter-and-group holding fell from 27.19% to 25.12%, then drifted to 24.99% by Sep… | — |
| **ALKEM** | 51.2% (2025-09-30) → 49.7% (2026-09-30) | -1.50 | below 50% | stake_change_no_control_change | Promoter-group holding fell from 51.2% to 49.7% in the June 2026 quarter. Bulk/block deal records show the Samprada & Nanhamati Singh Family Trust sold 0.96% and Jayanti… | — |

## E3 — open-offer filings not read as a change of control

None.

## E4 — a seat whose holder differs between the calls, not reported

| Company | Seat | Earlier call lists | Later call lists | Calls | The skill | Reviewed |
|---|---|---|---|---|---|---|
| **AAVAS** | CEO | sachinder bhinder | manu singh | Nov 2025 → Jul 2026 | not a candidate | — |
| **AAVAS** | MD | sachinder bhinder | manu singh | Nov 2025 → Jul 2026 | not a candidate | — |
| **ABDL** | MD | alok gupta, m r alok gupta | amar sinha | Nov 2025 → Jul 2026 | not a candidate | — |
| **ACI** | MD | ranjit pendurthi | rampraveen swaminathan | Nov 2025 → May 2026 | not a candidate | — |
| **ATGL** | CEO | suresh p manglani | sanjay pandita | Nov 2025 → Jul 2026 | not a candidate | — |
| **AVALON** | MD | kunhamed bicha | bicha for the initial remarks | Nov 2025 → May 2026 | not a candidate | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **AXISCADES** | MD | s rn | sampath ravinarayanan | Jun 2026 → Jun 2026 | not a candidate | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **BHARTIARTL** | MD | harjeet kohli | shashwat sharma | Nov 2025 → May 2026 | not a candidate | — |
| **BHARTIHEXA** | MD | harjeet kohli | shashwat sharma | Nov 2025 → Feb 2026 | not a candidate | — |
| **CANBK** | CEO | satyanarayana raju | brajesh kumar singh | Nov 2025 → Jul 2026 | not a candidate | — |
| **CANBK** | MD | satyanarayana raju | brajesh kumar singh | Nov 2025 → Jul 2026 | not a candidate | — |
| **CHALET** | CEO | sanjay sethi | shwetank singh | Nov 2025 → May 2026 | not a candidate | — |
| **CHALET** | MD | sanjay sethi | shwetank singh | Nov 2025 → May 2026 | not a candidate | — |
| **CIPLA** | CEO | umang vohra | achin gupta | Nov 2025 → Jul 2026 | not a candidate | — |
| **CIPLA** | MD | umang vohra | achin gupta | Nov 2025 → Jul 2026 | not a candidate | — |
| **CUB** | CEO | n kamakodi | r vijay anandh | Nov 2025 → Aug 2026 | not a candidate | — |
| **CUB** | MD | n kamakodi | r vijay anandh | Nov 2025 → Aug 2026 | not a candidate | — |
| **DEVYANI** | CEO | sanjay purohit, virag joshi | manish dawar | Jan 2026 → May 2026 | not a candidate | — |
| **EPL** | MD | anand kripalu | hemant bakshi | Oct 2025 → May 2026 | not a candidate | — |
| **EXIDEIND** | CEO | pravin saraf | from exide industries, manoj kumar agarwal | Feb 2026 → May 2026 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **EXIDEIND** | MD | pravin saraf | from exide industries, manoj kumar agarwal | Feb 2026 → May 2026 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **FIEMIND** | MD | j k jain | aanchal jain | Nov 2025 → Jun 2026 | not a candidate | — |
| **FORTIS** | CEO | anand k, ashutosh raghuvanshi | from agilus, vivek goyal from agilus | Nov 2025 → May 2026 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **FORTIS** | MD | ashutosh raghuvanshi | anand k | Nov 2025 → May 2026 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **GMMPFAUDLR** | CEO | dhananjay bajpeyee | gregory gelhaus, tarak patel | Nov 2025 → May 2026 | not a candidate | — |
| **HEROMOTOCO** | CEO | v s ka sbeka r, vikram kasbekar | harshavardhan chitale | Nov 2025 → May 2026 | not a candidate | — |
| **IDEA** | CEO | akshaya moondra | abhijit kishore | Sep 2025 → May 2026 | not a candidate | Read 2026-11-26: the CEO changed on 19 August 2025 (filing of 14 August 2025), before the window. |
| **IFBIND** | MD | p h narayanan | sandeep joseph abraham | Nov 2025 → Jun 2026 | not a candidate | — |
| **KIMS** | CEO | d r nitish shetty, hospital d r nitish shetty, nitish shetty | abhinay bollineni | Feb 2026 → May 2026 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **KIRLPNU** | MD | k srinivasan | aman kirloskar | Oct 2025 → Apr 2026 | not a candidate | — |
| **LEMONTREE** | CEO | neelendra singh | saurabh shatdal | Nov 2025 → Jun 2026 | not a candidate | Read 2026-11-26: Kapil Sharma signs as Executive Director & CFO in filings of September to November 2026; the roster picked another person. |
| **LODHA** | CEO | abhishek lodha, sanjay chauhan, tikam jain | prashant bindal | Nov 2025 → Jul 2026 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **MGL** | MD | ashu shinghal, ashu singhal | kumar srivastava, praveer kumar srivastava | Nov 2025 → May 2026 | not a candidate | — |
| **NH** | MD | anesh shetty | emmanuel rupert | Nov 2025 → Feb 2026 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **PCBL** | MD | kaushik roy | nilesh koul | Oct 2025 → May 2026 | not a candidate | Read 2026-11-26: the Managing Director changed on 3 November 2025 (filing of that date), before the window; the December 2025 filing is the shareholders' approval of it. |
| **POWERGRID** | MD | r k tyagi | burra vamsi rama mohan, burra vamsi rama mohan ji | Nov 2025 → May 2026 | not a candidate | — |
| **PPLPHARMA** | CEO | jagdeep mallareddy, jairam sridharan, yesh nadkarni | peter deyoung | Oct 2025 → Jul 2026 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **PRAJIND** | MD | ashish gaikwad | sachin raole | Mar 2026 → Jun 2026 | not a candidate | Read 2026-11-26: the CFO was made Joint Managing Director & CFO; the Managing Director continues. |
| **REDINGTON** | CEO | v s hariharan | cem borhan, ramesh natarajan | Nov 2025 → Jun 2026 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **ROUTE** | CEO | rajdipkumar gupta | tushar agnihotri | Nov 2025 → Jul 2026 | not a candidate | — |
| **SBFC** | CEO | aseem dhru | mahesh dayani | Nov 2025 → May 2026 | not a candidate | — |
| **SBFC** | MD | aseem dhru | mahesh dayani | Nov 2025 → May 2026 | not a candidate | — |
| **SBIN** | MD | rana ashutosh kumar singh, vinay m tonse | ram a mohan rao amara, ravi ranjan | Nov 2025 → May 2026 | not a candidate | Read 2026-11-26: one of several Managing Directors under the Chairman. |
| **SONATSOFTW** | CEO | samir dhir | rajsekhar datta roy, sujit mohanty | Nov 2025 → May 2026 | not a candidate | Read 2026-11-26: the earlier call's roster put the CEO / MD in the CFO seat; the CFO named in the later call is the CFO in the filings throughout. |
| **SUBROS** | CEO | from sub | parmod kumar duggal | Nov 2025 → May 2026 | not a candidate | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **SUNPHARMA** | MD | dilip shanghvi | kirti ganorkar | Sep 2025 → May 2026 | not a candidate | Read 2026-11-26: no filing in the window or the lead-in states a change of Managing Director; the hand-over predates the documents read. Not confirmed from a filing. |
| **SUZLON** | CEO | j p chalasani | ajay kapur, m r ajay kapur | Nov 2025 → Jun 2026 | not a candidate | — |
| **TBOTEK** | MD | gaurav bhatnagar | ankush nijhawan | Sep 2025 → Jun 2026 | not a candidate | Read 2026-11-26: two joint Managing Directors, both continuing; the calls list one or the other. |
| **TEGA** | CEO | mehul mohanka | m r sourav sen, sourav sen | Sep 2025 → Jun 2026 | not a candidate | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **TRIVENI** | CEO | rajiv rajpal | sameer sinha, suresh taneja | Nov 2025 → Jun 2026 | not a candidate | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **VIKRAMSOLR** | CEO | k k maskara | amitabh kant, sameer nagpal | Sep 2025 → May 2026 | not a candidate | — |
| **VIYASH** | MD | rajaram narayanan | hari babu, haribabu b | Nov 2025 → Jun 2026 | not a candidate | — |
| **YESBANK** | CEO | prashant kumar | vinay m tonse | Jan 2026 → Jul 2026 | not a candidate | — |
| **YESBANK** | MD | prashant kumar | vinay m tonse | Oct 2025 → Jul 2026 | not a candidate | — |

## E5 — a headline names a seat, no change reported

| Company | Seat | Date | Headline | The skill | Reviewed |
|---|---|---|---|---|---|
| **360ONE** | CEO/MD | 2026-09-22 | [360 ONE WAM LIMITED has informed the Exchange regarding Appointment of Mr Aashish Agarwal as Chief Executive Officer of…](https://nsearchives.nseindia.com/corporate/IIFLWAM_22092026164952_20260922BoardOutcomeCEOandVCandMD.pdf) | not a candidate | — |
| **ABB** | CEO/MD | 2026-05-08 | [ABB India Limited has informed the Exchange regarding Appointment of Mr TK Sridhar as Managing Director of the company…](https://nsearchives.nseindia.com/corporate/ABB_08052026175432_Announcement_to_SEs_May82026.pdf) | not a candidate | — |
| **ABDL** | CEO/MD | 2026-04-02 | [Allied Blenders and Distillers Limited has informed the Exchange regarding Appointment of Mr Amar Sinha as Managing Dir…](https://nsearchives.nseindia.com/corporate/ABDINDIA_02042026173910_SE_Intimation_-_AS-_Final-sd.pdf) | not a candidate | — |
| **ABFRL** | CEO/MD | 2026-03-24 | [Aditya Birla Fashion and Retail Limited has informed the Exchange regarding Appointment of Mr Suraj Bahirwani as CEO (D…](https://nsearchives.nseindia.com/corporate/ABFRL_24032026131435_ABFRL_SE_Change_in_Management.pdf) | not a candidate | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **ACI** | CEO/MD | 2026-11-24 | [Archean Chemical Industries Limited has informed the Exchange about appointment of CEO in SiCSem Private Limited](https://nsearchives.nseindia.in/corporate/ARCHEAN_24112026215549_Intimation_CEO_Appointment_SicSem.pdf) | not a candidate | — |
| **AFFLE** | CEO/MD | 2026-01-02 | [Affle 3i Limited has informed the Exchange regarding Appointment of Mr Sameer Sondhi as as Chief Executive Officer, Nor…](https://nsearchives.nseindia.com/corporate/AFFLE_02012026110310_Appointment_as_senior_management_Sameer_Sondhi.pdf) | not a candidate | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **ALKEM** | CEO/MD | 2026-04-24 | [Alkem Laboratories Limited has informed the Exchange about Change in Key Managerial Personnel Resignation of Chief Exec…](https://nsearchives.nseindia.com/corporate/ALKEM_24042026143327_Reg30ResignationofCEOsigned.pdf) | not a candidate | — |
| **ALOKINDS** | CEO/MD | 2026-01-30 | [Alok Industries Limited has informed the Exchange regarding Resignation of Shri Harsh Bapna as Chief Executive Officer…](https://nsearchives.nseindia.com/corporate/ALOKIND_30012026155900_Reg30_Intimation_CEO_Resignation.pdf) | not a candidate | — |
| **AMBUJACEM** | CEO/MD | 2026-01-30 | [Ambuja Cements Limited has informed the Exchange regarding Cessation of Mr. Ajay Kapur as Managing Director of the Comp…](https://nsearchives.nseindia.com/corporate/AMBUJACEM_30012026144049_ACL_Outcome.pdf) | not a candidate | — |
| **APARINDS** | CEO/MD | 2025-12-15 | [Apar Industries Limited has informed the Exchange regarding Resignation of Mr. Shashi Amin, as Chief Executive Officer…](https://nsearchives.nseindia.com/corporate/APARINDS_15122025125716_FinalIntimationwithresignationletter.pdf) | not a candidate | Read 2026-11-26: the filing text reads Chief Executive Officer of the Cable Solutions business; the exchange headline drops the division. |
| **APLLTD** | CEO/MD | 2026-04-01 | [Alembic Pharmaceuticals Limited has informed the Exchange that Mr. Chirayu Amin has Relinquished the position of Chief…](https://nsearchives.nseindia.com/corporate/APLLTD_01042026183655_APL_Intimation_Reg30_CRA_Signed.pdf) | not a candidate | — |
| **ASHAPURMIN** | CEO/MD | 2026-02-05 | [Ashapura Minechem Limited has informed the Exchange regarding Appointment of Mr HEMUL SHAH as Executive Director & CEO…](https://nsearchives.nseindia.com/corporate/ASHAPURMIN_05022026203138_Outcome05022026.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **ASTRAMICRO** | CEO/MD | 2026-04-03 | [Astra Microwave Products Limited has informed the Exchange regarding Resignation of Mr. S. Gurunatha Reddy (DIN: 000038…](https://nsearchives.nseindia.com/corporate/ASTRAMICRO_03042026182628_Resignation.pdf) | not a candidate | — |
| **BAJAJELEC** | CEO/MD | 2026-10-28 | [Bajaj Electricals Limited has informed the Exchange regarding Appointment of Mr. Sanjay Sachdeva as Managing Director &…](https://nsearchives.nseindia.com/corporate/BAJAJELEC_28102026145908_SEIntimationOutcome.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **BDL** | CEO/MD | 2026-07-09 | [Bharat Dynamics Limited has informed the Exchange regarding Appointment of Mr Shailesh Vagerwal as Chairman & Managing…](https://nsearchives.nseindia.com/corporate/BDL_09072026125244_CMDSE09JULY2026.pdf) | not a candidate | — |
| **BERGEPAINT** | CEO/MD | 2026-08-12 | [Berger Paints (I) Limited has informed the Exchange regarding Appointment of Mr Abhijit Roy as Managing Director & CEO…](https://nsearchives.nseindia.com/corporate/PAINTBERGE_12082026201424_Re-appointmentofMrRoy.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **BIOCON** | CEO/MD | 2026-03-27 | [Biocon Limited has informed the Exchange regarding Outcome of Board Meeting held on March 27, 2026 - Appointment of CEO…](https://nsearchives.nseindia.com/corporate/BIOCON_27032026115323_Outcome_of_BM27032026.pdf) | not a candidate | — |
| **BLS** | CEO/MD | 2026-08-07 | [BLS International Services Limited has informed the Exchange regarding Appointment of Mr Shikhar Aggarwal as Managing D…](https://nsearchives.nseindia.com/corporate/BLS_07082026195810_Final_Outcome_07082026_signed.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **BRITANNIA** | CEO/MD | 2026-02-12 | [Pursuant to Regulation 30 read with Clause 12 of Para A of Part A of Schedule III of the SEBI Listing Regulations, 2015…](https://nsearchives.nseindia.com/corporate/BRITANNIA1_12022026002614_Intimation_Signed.pdf) | not a candidate | — |
| **BSOFT** | CEO/MD | 2026-03-30 | [BIRLASOFT LIMITED has informed the Exchange regarding Resignation of Mr. Manjunath Kygonahally as Chief Executive Offic…](https://nsearchives.nseindia.com/corporate/BSOFT_30032026173905_BMOutcome.pdf) | not a candidate | — |
| **CAMS** | CEO/MD | 2026-02-25 | [Computer Age Management Services Limited has informed the Exchange regarding a press release dated February 25, 2026, t…](https://nsearchives.nseindia.com/corporate/Jaiganesh_25022026164318_CAMS_Press_Release.pdf) | not a candidate | Read 2026-11-26: a press release about MF Central, a joint venture — not the company's own seat. |
| **CANBK** | CEO/MD | 2025-12-31 | [Canara Bank has informed the Exchange about Retirement of Shri K. Satyanarayana Raju, MD & CEO](https://nsearchives.nseindia.com/corporate/CANBK_31122025184102_LettertoSE31122025Sd.pdf) | not a candidate | — |
| **CASTROLIND** | CEO/MD | 2026-05-28 | [Castrol India Limited has informed the Exchange regarding Outcome of Board Meeting held on Thursday, 28 May 2026 Appoin…](https://nsearchives.nseindia.com/corporate/CASTROLINDIA_28052026150938_CIl_Outcome_of_BM_28_May_2026_Final.pdf) | not a candidate | — |
| **CCAVENUE** | CEO/MD | 2025-12-11 | [Infibeam Avenues Limited has informed the Exchange regarding Appointment of Mr Vishwas Ambalal Patel as Managing Direct…](https://nsearchives.nseindia.com/corporate/INFIBEAM_11122025143520_OutcomeofBM11122025.pdf) | not a candidate | — |
| **CGCL** | CEO/MD | 2026-01-19 | [Capri Global Capital Limited has informed the Exchange regarding Resignation of Mr Monu Ratra as Chief Executive Office…](https://nsearchives.nseindia.com/corporate/CGCL_19012026160631_Intimation_ResignationofCEO.pdf) | not a candidate | — |
| **CIPLA** | CEO/MD | 2026-03-30 | [Cipla Limited has informed the Exchange regarding Resignation of Mr. Umang Vohra as Managing Director & CEO of the comp…](https://nsearchives.nseindia.com/corporate/CIPLA_30032026182231_Signed_SMP_intimation_30_March_2026.pdf) | not a candidate | — |
| **CLEAN** | CEO/MD | 2025-12-17 | [approved appointment of Mr. Ashok Ramnarayan Boob (DIN: 00410740), Managing Director as Whole Time Director - Executive…](https://nsearchives.nseindia.com/corporate/CLEAN_17122025152115_Postal_Ballot_Result_outcome_Scrutinizers_Report_16122025.pdf) | not a candidate | — |
| **COALINDIA** | CEO/MD | 2025-12-26 | [Coal India Limited has informed the Exchange regarding Appointment of Mr B.Sairam as Chief Executive Officer of the com…](https://nsearchives.nseindia.com/corporate/COALINDIA_26122025141308_NSECEO.pdf) | not a candidate | — |
| **COLPAL** | CEO/MD | 2026-08-21 | [Colgate Palmolive (India) Limited has informed the Exchange regarding Cessation of Ms Prabha Narasimhan as Managing Dir…](https://nsearchives.nseindia.com/corporate/COLPALS_21082026090256_SEOutcomeAug2026.pdf) | not a candidate | — |
| **CONCOR** | CEO/MD | 2026-06-29 | [Container Corporation Of India Limited has informed the Exchange about General Updates regarding receipt of order of Ap…](https://nsearchives.nseindia.com/corporate/CONCOR_29062026152238_CONCOR_SE_29062026S.pdf) | not a candidate | — |
| **CRISIL** | CEO/MD | 2026-02-13 | [CRISIL Limited has informed the Exchange regarding Appointment of Mr. Amish Mehta as Managing Director of the company w…](https://nsearchives.nseindia.com/corporate/CRISIL_13022026184248_SignedBSENSE_V1.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **CUB** | CEO/MD | 2026-02-09 | [Approval of RBI for appointment of Shri R Vijay Anandh (DIN: 09656376) (currently Executive Director), as the MD & CEO…](https://nsearchives.nseindia.com/corporate/CUB_09022026192708_CUBRBIApprovalMDCEOSD.pdf) | not a candidate | — |
| **CUMMINSIND** | CEO/MD | 2026-08-05 | [Cummins India Limited has informed the Exchange regarding Resignation of Ms Shveta Arya as Managing Director of the com…](https://nsearchives.nseindia.com/corporate/CILINDIA_05082026170532_SEintimationOutcome05082026FINAL.pdf) | not a candidate | — |
| **DABUR** | CEO/MD | 2026-11-04 | [Dabur India Limited has informed the Exchange regarding Resignation of Mr. Mohit Malhotra as Global Chief Executive Off…](https://nsearchives.nseindia.com/corporate/DABURA_04112026172329_ChangeinManagement.pdf) | not a candidate | — |
| **EICHERMOT** | CEO/MD | 2026-03-10 | [Eicher Motors Limited has informed the Exchange about General Updates on VE Commercial Vehicles Ltd appoints B Srinivas…](https://nsearchives.nseindia.com/corporate/rahulrathore_royalenfield_com_10032026181624_EML_VECV_Intimation_Final_Signed.pdf) | not a candidate | Read 2026-11-26: the seat is at VE Commercial Vehicles, a joint venture. |
| **EMBDL** | CEO/MD | 2026-10-09 | [Resignation of Mr. Sachin Shah from the position of "CEO & Executive Director" and Re-Designation of Mr. Aditya Virwani…](https://nsearchives.nseindia.com/corporate/EMBDL_09102026182830_EDL_BM_Outcome_09102026_Final.pdf) | not a candidate | — |
| **EQUITASBNK** | CEO/MD | 2026-10-29 | [Equitas Small Finance Bank Limited has informed the Exchange regarding Resignation of Mr. P N Vasudevan as Managing Dir…](https://nsearchives.nseindia.com/corporate/EQUITASBNK_29102026150035_KMPresignationfinal.pdf) | not a candidate | — |
| **FACT** | CEO/MD | 2026-01-01 | [Fertilizers and Chemicals Travancore Limited has informed the Exchange regarding Cessation of Mr S C MUDGERIKAR as Chai…](https://nsearchives.nseindia.com/corporate/FACT_01012026100305_cessation_of_CMD.pdf) | not a candidate | — |
| **FIEMIND** | CEO/MD | 2026-03-27 | [Fiem Industries Limited has informed the Exchange regarding Appointment of Mr Vineet Sahni as CEO & Whole-time Director…](https://nsearchives.nseindia.com/corporate/FIEMIND_27032026192316_FIEMINDReAppCEOWTD.pdf) | not a candidate | — |
| **FORTIS** | CEO/MD | 2026-07-08 | [Fortis Healthcare Limited has informed the Exchange regarding Appointment of Dr. Ashutosh Raghuvanshi as Managing Direc…](https://nsearchives.nseindia.com/corporate/FORTIS_08072026144456_OUTCOMEOFBM.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **GAIL** | CEO/MD | 2026-03-01 | [GAIL (India) Limited has informed the Exchange regarding Appointment of Mr as Chairman & Managing Director of the compa…](https://nsearchives.nseindia.com/corporate/DEVIKA_01032026110929_Letter_Head_-_CMD_Appointment.pdf) | not a candidate | — |
| **GLAND** | CEO/MD | 2026-03-03 | [Gland Pharma Limited has informed the Exchange regarding Resignation of Mr Shyamakant Giri as Chief Executive Officer o…](https://nsearchives.nseindia.com/corporate/GLAND_03032026190932_CEO_Resignation.pdf) | not a candidate | — |
| **GMDCLTD** | CEO/MD | 2026-09-29 | [Gujarat Mineral Development Corporation Limited has informed the Exchange regarding Appointment of Mr Ajay Bhadoo IAS a…](https://nsearchives.nseindia.com/corporate/GMDCLTD_29092026192940_stock_exchange_letter_ajay_bhadoo.pdf) | not a candidate | — |
| **GNFC** | CEO/MD | 2025-12-29 | [Gujarat Narmada Valley Fertilizers and Chemicals Limited has informed the Exchange regarding Resignation of Mr THIRUVEN…](https://nsearchives.nseindia.com/corporate/rajeshpillai8741_29122025183846_SE_Final_Letter_Signed_OCR.pdf) | not a candidate | — |
| **GODREJCP** | CEO/MD | 2026-08-11 | [Godrej Consumer Products Limited has informed the Exchange regarding a press release dated August 11, 2026, titled "God…](https://nsearchives.nseindia.com/corporate/GODREJCP_11082026155304_Press_Release_F1_-_signed.pdf) | not a candidate | — |
| **GRASIM** | CEO/MD | 2026-01-16 | [Appointment of Mr. Sachin Sahay as Chief Executive Officer of Birla Opus Paints, and as Senior Management Personnel of…](https://nsearchives.nseindia.com/corporate/GRASIM_16012026112645_SEIntimation_ChangeinSMP_16012026.pdf) | not a candidate | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **GSFC** | CEO/MD | 2026-01-06 | [Gujarat State Fertilizers & Chemicals Limited has informed about appointment of Managing Director by Nomination & Remun…](https://nsearchives.nseindia.com/corporate/GSFC_06012026151732_NRC_approval_for_appointment_of_MD.pdf) | not a candidate | — |
| **HCC** | CEO/MD | 2026-11-05 | [Hindustan Construction Company Limited has informed the Exchange regarding a press release dated November 05, 2026, tit…](https://nsearchives.nseindia.com/corporate/HCC_05112026162853_Press_Release__Digitally_Signed_.pdf) | not a candidate | — |
| **HDFCLIFE** | CEO/MD | 2026-04-21 | [HDFC Life Insurance Company Limited has informed the Exchange regarding Appointment of Ms Vibha Padalkar as Managing Di…](https://nsearchives.nseindia.com/corporate/PRASAD_21042026195755_BMoutcome.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **HEGAM** | CEO/MD | 2026-08-24 | [HEG Limited has informed the Exchange regarding Appointment of Shri Riju Jhunjhunwala as Chairman, Managing Director &…](https://nsearchives.nseindia.com/corporate/HEG_24082026184932_FinalOutcome24082026.pdf) | not a candidate | — |
| **HEXT** | CEO/MD | 2026-09-02 | [Hexaware Technologies Limited has informed the Exchange regarding Resignation of Mr R Srikrishna as Chief Executive Off…](https://nsearchives.nseindia.com/corporate/HEXAWARETECH_02092026183321_Intimation_of_change_in_KMP.pdf) | not a candidate | — |
| **HINDZINC** | CEO/MD | 2026-07-31 | [Hindustan Zinc Limited has informed the Exchange regarding Cessation of Mr. Arun Misra as CEO and Whole-time Director o…](https://nsearchives.nseindia.com/corporate/HINDZINCNSE_31072026181740_SE_Intimation-Cessation.pdf) | not a candidate | — |
| **HYUNDAI** | CEO/MD | 2026-01-01 | [Hyundai Motor India Limited has informed the Exchange regarding a press release dated January 01, 2026, titled "Tarun G…](https://nsearchives.nseindia.com/corporate/HMILNSE_01012026093340_News_Release_Tarun_Garg_sd.pdf) | not a candidate | — |
| **ICIL** | CEO/MD | 2026-02-13 | [Indo Count Industries Limited has informed the Exchange about Cessation of Mr. Kailash Lalpuria as Chief Executive Offi…](https://nsearchives.nseindia.com/corporate/ICIL_13022026152828_Stock_Exchange_Intimation-_Cessation_as_CEO__KMP_and_Designation_as_KMP.pdf) | not a candidate | — |
| **IFBIND** | CEO/MD | 2026-03-28 | [IFB Industries Limited has informed the Exchange regarding Cessation of Mr PANAMANNA HARIHARAN NARAYANAN as Managing Di…](https://nsearchives.nseindia.com/corporate/IFBIND1_28032026153401_Resignation_MrPHNarayanan_merged.pdf) | not a candidate | — |
| **INDIGO** | CEO/MD | 2026-03-31 | [InterGlobe Aviation Limited has informed the Exchange regarding a press release dated March 31, 2026, titled "Press Rel…](https://nsearchives.nseindia.com/corporate/Indigo1_31032026153024_SE_disclosure_31032026.pdf) | not a candidate | — |
| **INFY** | CEO/MD | 2026-07-23 | [Infosys Limited has informed the Exchange regarding 'Appointed of Ashiss Kumar Dash as the Chief Executive Officer Desi…](https://nsearchives.nseindia.com/corporate/Infosys_23072026164257_Outcome23072026V1_1.pdf) | not a candidate | — |
| **IRCON** | CEO/MD | 2026-06-26 | [Ircon International Limited has informed the Exchange regarding 'Approval of appointment of Shri Saleem Ahmad, as CMD,…](https://nsearchives.nseindia.com/corporate/IRCON_26062026134621_STXLETTER26062026.pdf) | not a candidate | — |
| **IREDA** | CEO/MD | 2026-07-01 | [1. Cessation of Shri Pradip Kumar Das, as Chairman & Managing Director of IREDA 2. Entrustment of Additional Charge of…](https://nsearchives.nseindia.com/corporate/IREDAEQ_01072026125859_Signedchangeindirector01072026.pdf) | not a candidate | — |
| **JINDALSTEL** | CEO/MD | 2026-07-11 | [JINDAL STEEL LIMITED has informed the Exchange regarding Resignation of Mr Gautam Malhotra as Chief Executive Officer o…](https://nsearchives.nseindia.com/corporate/JINDALSTEL_11072026182053_stx_signed.pdf) | not a candidate | — |
| **JUBLPHARMA** | CEO/MD | 2026-05-22 | [Jubilant Pharmova Limited has informed the Exchange regarding Appointment of Mr. Priyavrat Bhartia as Managing Director…](https://nsearchives.nseindia.com/corporate/JUBLPHARMA_22052026145717_MDJMDSIGNED.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **KFINTECH** | CEO/MD | 2026-02-25 | [KFin Technologies Limited has informed the Exchange regarding a press release dated February 25, 2026, titled "MF Centr…](https://nsearchives.nseindia.com/corporate/KFINTECHNSE_25022026160728_Intimation.pdf) | not a candidate | Read 2026-11-26: a press release about MF Central, a joint venture — not the company's own seat. |
| **KIRLPNU** | CEO/MD | 2026-04-01 | [Kirloskar Pneumatic Company Limited has informed the Exchange regarding Cessation of Mr K Srinivasan as Managing Direct…](https://nsearchives.nseindia.com/corporate/revatideshpande_01042026110036_Final_outcome.pdf) | not a candidate | — |
| **KOTAKBANK** | CEO/MD | 2026-10-01 | [Update on Appointment of New Managing Director & CEO of the Bank](https://nsearchives.nseindia.com/corporate/KMBLTAB_01102026080559_SEIntimation.pdf) | not a candidate | — |
| **KTKBANK** | CEO/MD | 2026-11-15 | [The Karnataka Bank Limited has informed the Exchange regarding Cessation of Mr. Raghavendra Srinivas Bhat as Managing D…](https://nsearchives.nseindia.in/corporate/KTKBANK_15112026222440_MDCESSATIONSigned.pdf) | not a candidate | — |
| **LATENTVIEW** | CEO/MD | 2026-07-15 | [Latent View Analytics Limited has informed the Exchange regarding1. 1. Transition of Mr. Rajan Sethuraman from the posi…](https://nsearchives.nseindia.com/corporate/LATENTVIEW_15072026184010_SE_Intimation_Leadership_change_v2signed.pdf) | not a candidate | Read 2026-11-26: the CFO withdrew his resignation and continues; no change. |
| **LICHSGFIN** | CEO/MD | 2026-08-28 | [LIC Housing Finance Limited has informed the Exchange regarding Cessation of Mr T Adhikari as Managing Director and Chi…](https://nsearchives.nseindia.com/corporate/LICHSGFIN_28082026210642_Cessation_of_T_Adhikari.PDF) | not a candidate | — |
| **LICI** | CEO/MD | 2025-12-01 | [Life Insurance Corporation of India has informed the Exchange regarding Appointment of Mr Ramakrishnan Chander as Manag…](https://nsearchives.nseindia.com/corporate/LIC_BOARD_01122025214032_Intimation_MDRC_01122025.pdf) | not a candidate | Read 2026-11-26: one of several Managing Directors serving under the chief executive (LIC's CEO & MD, SBI's Chairman). |
| **LINDEINDIA** | CEO/MD | 2025-12-29 | [Linde India Limited has informed the Exchange regarding Resignation of Mr Abhijit Banerjee as Managing Director of the…](https://nsearchives.nseindia.com/corporate/LINDEINDIA_29122025131245_Linde_India_Outcome_of_BM_29122025.pdf) | not a candidate | — |
| **MANAPPURAM** | CEO/MD | 2026-07-03 | [Manappuram Finance Limited has informed the Exchange regarding Resignation of Mr Deepak Reddy as Chief Executive Office…](https://nsearchives.nseindia.com/corporate/MANAPPURAM_03072026172226_Reg30CEOResignationfinal.pdf) | not a candidate | — |
| **MANORAMA** | CEO/MD | 2026-11-12 | [Manorama Industries Limited has informed the Exchange regarding Appointment of Mr Deep Saraf as Managing Director of th…](https://nsearchives.nseindia.in/corporate/MANORAMA_12112026201236_SignedFinaloutcome.pdf) | not a candidate | — |
| **MANYAVAR** | CEO/MD | 2026-07-25 | [Vedant Fashions Limited has informed the Exchange regarding Appointment of Mr. Ravi Modi as Chairman & Managing Directo…](https://nsearchives.nseindia.com/corporate/MANYAVAR_25072026190133_OutcomeofBM25072026FinalSigned.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **MGL** | CEO/MD | 2026-04-10 | [Mahanagar Gas Limited has informed the Exchange regarding Appointment of Mr Praveer Kumar Srivastava as Managing Direct…](https://nsearchives.nseindia.com/corporate/MGL24_10042026194641_changeindirectorMD10042026.pdf) | not a candidate | — |
| **MOIL** | CEO/MD | 2026-01-01 | [MOIL Limited has informed the Exchange regarding Cessation of Chairman-cum-Managing Director of the company w.e.f. Janu…](https://nsearchives.nseindia.com/corporate/MOIL_01012026110940_Cessation_of_Shri_AK_Saxena.pdf) | not a candidate | — |
| **MUTHOOTFIN** | CEO/MD | 2026-10-01 | [Muthoot Finance Limited has informed the Exchange regarding Appointment of Mr Alexander George as Managing Director of…](https://nsearchives.nseindia.com/corporate/MUTHOOTFIN_01102026181347_Appointment_of_Directors_SD.pdf) | not a candidate | — |
| **NAUKRI** | CEO/MD | 2026-10-28 | [Info Edge (India) Limited has informed the Exchange regarding a press release dated October 28, 2026, titled "Hitesh Ob…](https://nsearchives.nseindia.com/corporate/NAUKRI2_28102026140721_IEIL_SE_Intimation_MD_and_CEO.pdf) | not a candidate | — |
| **NAZARA** | CEO/MD | 2026-08-03 | [Nazara Technologies Limited has informed the Exchange regarding a press release dated August 03, 2026, titled Nazara re…](https://nsearchives.nseindia.com/corporate/NAZARA_03082026221421_PRIntimation.pdf) | not a candidate | — |
| **NEWGEN** | CEO/MD | 2026-06-09 | [Newgen Software Technologies Limited has informed the Exchange regarding Resignation of Mr Virender Jeet as Chief Execu…](https://nsearchives.nseindia.com/corporate/NEWGEN2_09062026175955_Resignation_Newgen.pdf) | not a candidate | — |
| **NIACL** | CEO/MD | 2026-07-31 | [The New India Assurance Company Limited has informed the Exchange regarding Cessation of Ms as Chairman & Managing Dire…](https://nsearchives.nseindia.com/corporate/NIACL_31072026183506_CMD_Cessation_signed.pdf) | not a candidate | — |
| **NLCINDIA** | CEO/MD | 2026-06-30 | [NLC India Limited has informed the Exchange regarding Cessation of Mr Prasanna Kumar Motupalli as Chairman & Managing D…](https://nsearchives.nseindia.com/corporate/NLCINDIA_30062026203828_Cessation_CMD.pdf) | not a candidate | — |
| **OFSS** | CEO/MD | 2026-07-22 | [Oracle Financial Services Software Limited has informed the Exchange regarding Appointment of Mr. Avadhut Ketkar as Man…](https://nsearchives.nseindia.com/corporate/OFSS_22072026184622_Outcome_of_Board_Meeting_22072026sd.pdf) | not a candidate | — |
| **OSWALPUMPS** | CEO/MD | 2026-08-08 | [Oswal Pumps Limited has informed the Exchange regarding Appointment of Mr Vivek Gupta as Chairman & Managing Director o…](https://nsearchives.nseindia.com/corporate/OSWALPUMPS_08082026194624_SELetterReAppVGAppCFOOPL08082026.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **PARADEEP** | CEO/MD | 2026-02-02 | [Paradeep Phosphates Limited has informed the Exchange regarding Appointment of Mr N Suresh Krishnan as Managing Directo…](https://nsearchives.nseindia.com/corporate/PPLTD_02022026190907_Outcome02022026.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **PNBHOUSING** | CEO/MD | 2025-12-12 | [PNB Housing Finance Limited has informed the Exchange regarding Appointment of Mr Ajai Kumar Shukla as Managing Directo…](https://nsearchives.nseindia.com/corporate/PNBHOUSING_12122025140027_SEintimationAppointment11122025VGK.pdf) | not a candidate | — |
| **PRICOLLTD** | CEO/MD | 2026-05-14 | [Pricol Limited has informed the Exchange regarding Appointment of Mr.Vikram Mohan as Chairman & Managing Director of th…](https://nsearchives.nseindia.com/corporate/PRICOLLTD_14052026201017_sedisclosure.pdf) | not a candidate | Read 2026-11-26: the Managing Director became Chairman & Managing Director; he already held the MD seat. |
| **PRSMJOHNSN** | CEO/MD | 2026-03-02 | [Prism Johnson Limited has informed the Exchange regarding appointment of Mr. Sanjaykumar Shivajee Roy as an Additional…](https://nsearchives.nseindia.com/corporate/PRSMJOHNSN_02032026082607_SEIntimationApptOfSanjayRoy.pdf) | not a candidate | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **PURVA** | CEO/MD | 2026-02-12 | [Puravankara Limited has informed the Exchange regarding Appointment of Mr Ashish Ravi Puravankara as Managing Director…](https://nsearchives.nseindia.com/corporate/PURVA_12022026183646_SEINTIMATIONsd.pdf) | not a candidate | Read 2026-11-26: two headlines: (1) re-appointment of the same Managing Director; (2) the headline says Chief Financial Officer but the filing text appoints Mr. Amit Narain Ahuja as Chief Risk Officer — the exchange headline is wrong. |
| **QPOWER** | CEO/MD | 2026-02-04 | [Quality Power Electrical Equipments Limited has informed the Exchange regarding Appointment of Mr Sanjog Mhatre as Chie…](https://nsearchives.nseindia.com/corporate/QPOWER1234_04022026192421_Outcome_signed_final.pdf) | not a candidate | — |
| **QUESS** | CEO/MD | 2025-12-05 | [Quess Corp Limited has informed the Exchange about change in Management - Appointment of CEO and CFO and Chanage in des…](https://nsearchives.nseindia.com/corporate/Quesscorp_05122025174420_SE_Intimation_Change_in_KMP_final.pdf) | not a candidate | — |
| **RAINBOW** | CEO/MD | 2026-05-23 | [Rainbow Childrens Medicare Limited has informed the Exchange regarding Appointment of Dr. Ramesh Kancharla as Chairman…](https://nsearchives.nseindia.com/corporate/RAINBOWUSER_23052026211926_Intimation_Chnageinmgmt.pdf) | not a candidate | — |
| **RATEGAIN** | CEO/MD | 2026-07-31 | [Rategain Travel Technologies Limited has informed the Exchange regarding Appointment of Mr. Bhanu Chopra as Chairman &…](https://nsearchives.nseindia.com/corporate/RATEGAIN_31072026112239_RG_Outcome_Reappointment.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **RAYMOND** | CEO/MD | 2026-07-06 | [Raymond Limited has informed the Exchange regarding a press release dated July 06, 2026, titled "Raymond Limited Appoin…](https://nsearchives.nseindia.in/corporate/RAYMOND_06072026113315_RLSEintimationPRsigned.pdf) | not a candidate | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **RAYMONDLSL** | CEO/MD | 2026-01-19 | [Raymond Lifestyle Limited has informed the Exchange regarding Appointment of Mr Satyaki Ghosh as Chief Executive Office…](https://nsearchives.nseindia.com/corporate/RLL_19012026150951_RLLCEOappointmentsigned.pdf) | not a candidate | — |
| **RELAXO** | CEO/MD | 2026-03-26 | [Relaxo Footwears Limited has informed the Exchange regarding Outcome of Board Meeting - Appointment of Co-Chief Executi…](https://nsearchives.nseindia.com/corporate/RELAXO_26032026180044_Signed_STX_Intimation_-_Restructuring.pdf) | not a candidate | Read 2026-12-02: two promoter-family executives were re-designated Co-Chief Executive Officers from 1 April 2026; a joint seat, no outgoing chief executive named; the report lists a company's single chief executive. |
| **RELIGARE** | CEO/MD | 2026-08-12 | [Religare Enterprises Limited has informed the Exchange regarding Appointment of Mr Arjun Lamba as Managing Director of…](https://nsearchives.nseindia.com/corporate/RELIGARE_12082026202225_RELOUTCOME120820260.pdf) | not a candidate | — |
| **RHIM** | CEO/MD | 2026-09-30 | [RHI MAGNESITA INDIA LTD has informed the Exchange regarding Appointment of Mr. Pankaj Malhan as Director as well as Man…](https://nsearchives.nseindia.com/corporate/RHIM_30092026205558_AppointmentofMD.pdf) | not a candidate | — |
| **RKFORGE** | CEO/MD | 2026-05-01 | [Ramkrishna Forgings Limited has informed the Exchange regarding Appointment of Mr Mr. Naresh Jalan as Managing Director…](https://nsearchives.nseindia.com/corporate/RKFORGE_01052026175232_BMOutcom1May26.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **ROUTE** | CEO/MD | 2026-02-09 | [ROUTE MOBILE LIMITED has informed the Exchange regarding Appointment of Mr Tushar Agnihotri as Chief Executive Officer…](https://nsearchives.nseindia.com/corporate/ROUTE_09022026223558_Upload.pdf) | not a candidate | — |
| **RVNL** | CEO/MD | 2025-12-23 | [Rail Vikas Nigam Limited has informed the Exchange regarding Cessation of Mr. Sukhmal Chand Jain as Chairman & Managing…](https://nsearchives.nseindia.com/corporate/RVNL_23122025191548_ChangeinMgt23122025.pdf) | not a candidate | — |
| **SAFARI** | CEO/MD | 2026-02-10 | [Safari Industries (India) Limited has informed the Exchange regarding Appointment of Mr. Sudhir Jatia as Chairman & Man…](https://nsearchives.nseindia.com/corporate/SAFARI_10022026143542_BMOUTCOMEOTHERMATTERS.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **SAIL** | CEO/MD | 2026-04-02 | [Steel Authority of India Limited has informed the Exchange regarding Resignation of Mr Amarendu Prakash as Chairman & M…](https://nsearchives.nseindia.com/corporate/SAIL_02042026122818_02042026.pdf) | not a candidate | — |
| **SANOFI** | CEO/MD | 2026-04-02 | [Sanofi India Limited has informed the Exchange regarding 'Intimation Regarding Receipt Of Central Government Approval F…](https://nsearchives.nseindia.in/corporate/COSECSANOFI_02042026195933_Intimation_-Approval_Signed.pdf) | not a candidate | Read 2026-11-26: the filing only reports government approval for an appointment that took effect before the window. |
| **SBIN** | CEO/MD | 2026-01-28 | [State Bank of India has informed the Exchange about Assumption of Charge by Shri Ashwini Kumar Tewari, Managing Directo…](https://nsearchives.nseindia.com/corporate/SBIN_28012026113842_BSE_NSE_AKT_28012026.pdf) | not a candidate | Read 2026-11-26: one of several Managing Directors serving under the chief executive (LIC's CEO & MD, SBI's Chairman). |
| **SHRIRAMFIN** | CEO/MD | 2025-12-05 | [Shriram Finance Limited has informed the Exchange regarding Cessation of Mr. Y. S. Chakravarti as Managing Director & C…](https://nsearchives.nseindia.com/corporate/Mathew_05122025151753_NSBSEIntimationofcompletionoftenure.pdf) | not a candidate | — |
| **SKFINDUS** | CEO/MD | 2026-08-11 | [SKF India (Industrial) Limited has informed the Exchange regarding Cessation of Mr Mukund Vasudevan as Managing Directo…](https://nsearchives.nseindia.com/corporate/SKFINDUS25_11082026214632_NSE.pdf) | not a candidate | — |
| **SKYGOLD** | CEO/MD | 2026-06-09 | [Pursuant to Regulation 30 of the SEBI (Listing Obligations and Disclosure Requirements) Regulations, 2015, as amended (…](https://nsearchives.nseindia.com/corporate/SKYGOLD_09062026122205_Ouctome09062026.pdf) | not a candidate | — |
| **SMLMAH** | CEO/MD | 2026-06-10 | [SML Mahindra Limited has informed the Exchange regarding Cessation of Dr. Venkataraman Srinivas (DIN: 11163042) as Exec…](https://nsearchives.nseindia.com/corporate/SMLMAH_10062026202312_outcome_OF_BM.pdf) | not a candidate | — |
| **SOBHA** | CEO/MD | 2026-05-04 | [Sobha Limited has informed the Exchange regarding Appointment of Mr. Jagadish Nangineni as Managing Director of the com…](https://nsearchives.nseindia.com/corporate/SOBHA_04052026175724_SOBHA_Outcome_of_BM_Q4_FY2026.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **SOUTHBANK** | CEO/MD | 2026-07-08 | [The South Indian Bank Limited has informed regarding the RBI approval for appointment of Mr. Mahesh Muralidhar Pai as M…](https://nsearchives.nseindia.com/corporate/SOUTHBANK_08072026084914_SD_STT_MDAPPOPINTMENT_08JULT2026__.pdf) | not a candidate | — |
| **STLTECH** | CEO/MD | 2026-04-29 | [Sterlite Technologies Limited has informed the Exchange regarding Appointment of Mr Ankit Agarwal as Managing Director…](https://nsearchives.nseindia.com/corporate/STLTECH_29042026140807_SEintimationAppointmentsigned.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **SYNGENE** | CEO/MD | 2026-07-01 | [Syngene International Limited has informed the Exchange regarding a press release dated July 01, 2026, titled "Siddhart…](https://nsearchives.nseindia.com/corporate/SYNGENE2_01072026173255_PR_SM.pdf) | not a candidate | — |
| **SYRMA** | CEO/MD | 2026-06-26 | [Pursuant to Regulation 30 of the SEBI (Listing Obligations and Disclosure Requirements) Regulations, 2015, we hereby in…](https://nsearchives.nseindia.com/corporate/SYRMASGS_26062026190657_SEDisclosureCEO260626.pdf) | not a candidate | — |
| **TARIL** | CEO/MD | 2026-01-08 | [Transformers And Rectifiers (India) Limited has informed the Exchange regarding 'Resignation Letter of Mr. Mukul Srivas…](https://nsearchives.nseindia.com/corporate/TRIL_08012026164717_ResignationLetterCEO07012026.pdf) | not a candidate | — |
| **TATACOMM** | CEO/MD | 2026-04-13 | [Tata Communications Limited has informed the Exchange about Retirement of Mr. A. S. Lakshminarayanan, Managing Director…](https://nsearchives.nseindia.com/corporate/TATACOMM_13042026180422_18396.pdf) | not a candidate | — |
| **TDPOWERSYS** | CEO/MD | 2026-04-02 | [TD Power Systems Limited has informed the Exchange regarding Appointment of Mr. Deepak Kumar Sinha as Chief Executive O…](https://nsearchives.nseindia.com/corporate/TDPOWERSYS_02042026130604_FIANL-SG.pdf) | not a candidate | — |
| **TIPSMUSIC** | CEO/MD | 2026-03-10 | [Tips Music Limited has informed the Exchange regarding Resignation of Mr Hari Nair as Chief Executive Officer of the co…](https://nsearchives.nseindia.com/corporate/TIPSINDLTD_10032026164201_TIPSMUSICCEOResignationP.pdf) | not a candidate | — |
| **TRIDENT** | CEO/MD | 2026-09-28 | [Trident Limited has informed the Exchange regarding Resignation of Mr Samir Prabodhchandra Joshipura as Chief Executive…](https://nsearchives.nseindia.com/corporate/TRIDENT_28092026202421_Intimation_Letter_STX.pdf) | not a candidate | — |
| **TVSMOTOR** | CEO/MD | 2026-08-28 | [TVS Motor Company Limited has informed the Exchange regarding a press release dated August 28, 2026, titled "TVS Motor…](https://nsearchives.nseindia.com/corporate/TVSMOTOR_28082026103636_BSENSEPRESSRELEASESD.pdf) | not a candidate | — |
| **TVSSCS** | CEO/MD | 2026-01-14 | [Tvs Supply Chain Solutions Limited has informed the Exchange regarding Appointment of Mr. Vikas Chadha as Global Chief…](https://nsearchives.nseindia.com/corporate/CSCOMPLIANCE_14012026185919_SE_Intimation_Appointment_of_CEO.pdf) | not a candidate | — |
| **UCOBANK** | CEO/MD | 2026-06-01 | [UCO Bank has informed the Exchange regarding Cessation of Mr.Ashwani Kumar as Managing Director & CEO of the company w.…](https://nsearchives.nseindia.com/corporate/UCOBANK_01062026110236_NSEBSE01062026.pdf) | not a candidate | — |
| **UJJIVANSFB** | CEO/MD | 2026-09-01 | [Ujjivan Small Finance Bank Limited has informed the Exchange about RBI Approval for appointment of Interim CEO](https://nsearchives.nseindia.com/corporate/UJJIVANBANK_01092026191531_75_Intimation_RBI_Approval_Interim_CEO_01092026.pdf) | not a candidate | — |
| **ULTRACEMCO** | CEO/MD | 2026-03-06 | [UltraTech Cement Limited has informed the Exchange regarding Appointment of Mr. Jayant Dua as Managing Director of the…](https://nsearchives.nseindia.com/corporate/ULTRACEMCO1_06032026142633_SEIntimation_UTCL_6March.pdf) | not a candidate | — |
| **UNOMINDA** | CEO/MD | 2026-04-19 | [UNO Minda Limited has informed the Exchange regarding Appointment of Mr Vivek Shripad Joshi as CEO-LPS Domain of the co…](https://nsearchives.nseindia.com/corporate/MINDAIND1_19042026150053_Outcome_SMP_App_VivekJoshi.pdf) | not a candidate | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **V2RETAIL** | CEO/MD | 2026-05-28 | [V2 Retail Limited has informed the Exchange regarding Appointment of Mr Ram Chandra Agarwal as Chairman & Managing Dire…](https://nsearchives.nseindia.com/corporate/V2RETAIL_28052026190338_Covering_MD_Appointment.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **VEDL** | CEO/MD | 2026-07-30 | [Vedanta Limited has informed the Exchange regarding Appointment of Mr Arun Misra as Chief Executive Officer of the comp…](https://nsearchives.nseindia.com/corporate/VEDL_30072026151513_VEDLSEIntimationOtherMatterssigned.pdf) | not a candidate | — |
| **VGUARD** | CEO/MD | 2026-07-29 | [V-Guard Industries Limited has informed the Exchange regarding Appointment of Mr Mithun K Chittilappilly as Chairman &…](https://nsearchives.nseindia.com/corporate/VGUARD4321_29072026133228_OutcomeIntimation.pdf) | not a candidate | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **VIKRAMSOLR** | CEO/MD | 2026-03-20 | [Vikram Solar Limited has informed the Exchange regarding a press release dated March 20, 2026, titled "Vikram Solar App…](https://nsearchives.nseindia.com/corporate/VSLCS_20032026185757_VSLPRESSRELEASE20032026.pdf) | not a candidate | — |
| **VOLTAS** | CEO/MD | 2026-11-06 | [Voltas Limited has informed the Exchange about Retirement of Mr. Mukundan Menon C. P. Managing Director of the Company…](https://nsearchives.nseindia.com/corporate/VOLTAS_RB_06112026171317_02SE_Directorssigned.pdf) | not a candidate | — |
| **WAAREEENER** | CEO/MD | 2025-12-29 | [Waaree Energies Limited has informed the Exchange regarding Resignation of Mr Amit Paithankar as Whole - Time Director…](https://nsearchives.nseindia.com/corporate/WAAREE_29122025201548_OutcomeofBoardMeeting_signed.pdf) | not a candidate | — |
| **WELENT** | CEO/MD | 2026-05-14 | [Welspun Enterprises Limited has informed the Exchange regarding Appointment of Mr Sandeep Garg as Managing Director of…](https://nsearchives.nseindia.com/corporate/WELENT_14052026204256_Upload.pdf) | not a candidate | Read 2026-11-26: the same Managing Director given an added interim role; the other seats named are divisions. |
| **WIPRO** | CEO/MD | 2026-04-01 | [Wipro Limited has informed the Exchange regarding Resignation of Ms Suzanne Dann as Chief Executive Officer for America…](https://nsearchives.nseindia.com/corporate/Wipro_Secretarial_01042026174222_Reg30SEIntimation.pdf) | not a candidate | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **YESBANK** | CEO/MD | 2026-02-03 | [Yes Bank Limited has informed the Exchange about - Disclosure under Regulation 30 of SEBI (Listing Obligations and Disc…](https://nsearchives.nseindia.com/corporate/YESBANK_03022026223356_SE_Intimation_RBI_approval_appointment_of_MD_CEO_signed.pdf) | not a candidate | — |

## E8 — reported changes whose name or quote was not matched

| Company | Seat | Names in documents | Quote in documents | Quote |
|---|---|---|---|---|
| **JPPOWER** | ownership | True | False | 24% voting right earlier held by JAL shall stand transferred to APL. |

## E9 — the ownership timelines

The reading is shown the register's quarter-end figures, so agreement here confirms that each timeline arrives at the exchange's end point; it is not an independent proof of every step. The steps themselves carry their source filing.

| Company | Legs | Dated steps read | Shown in the report | Exchange rows | Last promoter holding in the documents | NSE register (latest) | Gap | Reviewed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **ANTHEM** | 0 | 0 | 0 | 3 | — | 71.4% | — | — |
| **APLAPOLLO** | 6 | 9 | 6 | 2 | — | 28.18% | — | — |
| **APTUS** | 2 | 9 | 5 | 2 | 23.86% | 23.86% | 0.0 | — |
| **ASTERDM** | 1 | 6 | 3 | 4 | 53.79% | 53.79% | 0.0 | — |
| **AVALON** | 2 | 5 | 4 | 5 | 40.35% | 40.35% | 0.0 | — |
| **AWL** | 5 | 8 | 7 | 6 | 56.94% | 56.94% | 0.0 | — |
| **CASTROLIND** | 2 | 21 | 10 | 3 | 51% | 51% | 0.0 | — |
| **EDELWEISS** | 2 | 5 | 3 | 9 | — | 31.54% | — | — |
| **EPL** | 2 | 4 | 3 | 7 | 0% | 0% | 0.0 | — |
| **IIFLCAPS** | 4 | 20 | 12 | 7 | 25.8% | 25.8% | 0.0 | — |
| **INDIASHLTR** | 2 | 12 | 6 | 5 | 45.91% | 45.91% | 0.0 | — |
| **JPPOWER** | 2 | 6 | 5 | 2 | — | 24% | — | — |
| **JSWDULUX** | 5 | 28 | 12 | 2 | 61.2% | 61.2% | 0.0 | — |
| **KPITTECH** | 1 | 7 | 6 | 3 | 38.6% | 38.6% | 0.0 | — |
| **MANAPPURAM** | 3 | 30 | 6 | 3 | 41.66% | 41.66% | 0.0 | — |
| **RBA** | 5 | 27 | 12 | 4 | 41.73% | 41.73% | 0.0 | — |
| **RBLBANK** | 3 | 29 | 12 | 5 | 59.88% | 59.88% | 0.0 | — |
| **RKFORGE** | 3 | 13 | 9 | 8 | 39.82% | 40.93% | 1.11 | — |
| **SAMMAANCAP** | 4 | 31 | 13 | 5 | 33.32% | 33.32% | 0.0 | — |
| **SHILPAMED** | 2 | 13 | 4 | 2 | 40.13% | 40.13% | 0.0 | — |
| **SIEMENS** | 3 | 4 | 2 | 3 | 75% | 75% | 0.0 | — |
| **STARCEMENT** | 1 | 8 | 6 | 4 | 58.11% | 58.11% | 0.0 | — |
| **SUNPHARMA** | 1 | 11 | 6 | 2 | 52.68% | 52.68% | 0.0 | — |
| **VIPIND** | 3 | 31 | 14 | 13 | 42.35% | 42.35% | 0.0 | — |

## E10 — listed and trading

The report lists only companies still listed and trading. The test is the exchange's own daily price files — a share with no trade in the last sessions (under its own symbol or the one its ISIN carries now) is left out — and the ownership documents, when the change itself takes the company off the exchange. Below, independently of that reading, every company with an ownership change whose filings speak of delisting: the passage is very often about ANOTHER company (a parent in insolvency, a subsidiary), which is why each is read.

**Left out of the report:** none.

| Company | Filings | Read as | In the report | Latest passage | Reviewed |
|---|---:|---|---|---|---|
| **JPPOWER** | 1 | not stated | yes | llows: i. As an integral part of the Approved Resolution Plan, the securities of the Corporate Debtor shall stand delisted from the relevant stock exchanges in accordance with applicable law, pursuant to NCLT Approval (“Delisting”). ii. In | Read 2026-12-02: the passage is from the resolution plan of Jaiprakash Associates, the former parent ('the Corporate Debtor shall stand delisted'); it is not about Jaiprakash Power Ventures, whose shares traded on NSE on 1 December 2026 (close 13.21). |

## E11 — final holdings and the route of acquisition

Each ownership change states what the outgoing and the new promoter hold at the end and how the stake was acquired. Checked here against two things the reading did not decide: NSE's shareholding register (the arriving and staying promoters together should come to the promoter-and-group figure of the latest quarter, once the change is completed) and the exchange's filing categories (a route of 'open offer' should have an open-offer filing, and the reverse). A gap is expected where the latest quarter on file ends before completion.

| Company | Status | Outgoing — final | New promoter — final | Staying — final | New promoter group | NSE register (quarter) | Gap | Figure in the record | Route | Open-offer filing | Reviewed |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| **ANTHEM** | completed | 0% | — | 71.4% | 71.4% | 71.4% (2026-09-30) | 0.0 | yes | Market sale / OFS | no | — |
| **APLAPOLLO** | in progress | 1.58% | 26.38% | — | 26.38% | 28.18% (2026-09-30) | — | **no** | Block / bulk deal + Share purchase (buyout) + Open offer | yes | Read 2026-12-02: in progress; the 1.58% left with the other promoter-group members is 28.18% less the 26.38% being sold, worked out by the reading and marked so in the report; the register cannot show the change yet. |
| **APTUS** | in progress | 0% | — | 23.86% | 23.86% | 23.86% (2026-09-30) | — | yes | Market sale / OFS + Reclassification | no | — |
| **ASTERDM** | completed | — | 29.71% | 24.01% | 53.72% | 53.79% (2026-09-30) | 0.07 | yes | Merger / scheme | no | — |
| **AVALON** | in progress | 9.42% | — | 28.93% | 28.93% | 40.35% (2026-09-30) | — | yes | Block / bulk deal + Reclassification | no | — |
| **AWL** | completed | 0% | — | 56.94% | 56.94% | 56.94% (2026-09-30) | 0.0 | yes | Share purchase (buyout) + Block / bulk deal + Reclassification | no | — |
| **CASTROLIND** | completed | 0% | 51% | — | 51% | 51.0% (2026-09-30) | 0.0 | yes | Parent acquired (indirect) + Open offer | yes | — |
| **EDELWEISS** | in progress | not stated | — | not stated | — | 31.54% (2026-09-30) | — | — | Block / bulk deal + Reclassification | no | Read 2026-12-02: the filings on the reclassification request do not give the two leaving promoters' holdings; the report says 'not stated'. |
| **EPL** | completed | 0% | — | — | — | 0.0% (2026-09-30) | — | yes | Block / bulk deal + Reclassification | no | — |
| **IIFLCAPS** | completed | — | 51% | not stated | — | 25.8% (2026-11-04) | — | yes | Preferential issue + Open offer + Share purchase (buyout) | yes | Read 2026-12-02: 51% is what Fairfax holds on completion of the purchase from the promoters (38.04% on 19 November 2026); the register row of 4 November 2026 still shows the earlier promoters alone (25.8%). |
| **INDIASHLTR** | completed | 1.44% | — | 45.91% | 45.91% | 45.91% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **JPPOWER** | completed | 0% | 24% | — | 24% | 24.0% (2026-09-30) | 0.0 | yes | Insolvency resolution + Share purchase (buyout) | no | — |
| **JSWDULUX** | completed | 0% | 61.2% | — | 61.2% | 61.2% (2026-09-30) | 0.0 | yes | Open offer + Share purchase (buyout) | no ≠ route | Read 2026-12-02: the open offer was made in 2025, before the window whose filings are read; the documents of the window state its result (about 0.44% tendered). |
| **KPITTECH** | completed | 0.82% | — | 38.6% | 38.6% | 38.6% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **MANAPPURAM** | completed | — | 9.89% | 31.77% | 41.66% | 41.66% (2026-09-30) | 0.0 | yes | Preferential issue + Open offer | no ≠ route | Read 2026-12-02: the open offer followed the March 2025 agreement, before the window; the new promoter group agrees with the register (41.66%). |
| **RBA** | completed | 0% | 41.78% | — | 41.78% | 41.73% (2026-09-30) | 0.05 | yes | Preferential issue + Open offer + Share purchase (buyout) | yes | — |
| **RBLBANK** | completed | — | 60% | — | 60% | 59.88% (2026-09-30) | 0.12 | yes | Preferential issue + Open offer | yes | — |
| **RKFORGE** | completed | 3.57% | — | 40.93% | 40.93% | 40.93% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **SAMMAANCAP** | completed | — | 33.32% | — | 33.32% | 33.32% (2026-10-30) | 0.0 | yes | Preferential issue + Open offer + Warrants / convertibles | yes | — |
| **SHILPAMED** | completed | 4.09% | — | 40.13% | 40.13% | 40.13% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **SIEMENS** | in progress | 0% | — | 75% | 75% | 75.0% (2026-09-30) | — | yes | Other + Reclassification | no | — |
| **STARCEMENT** | in progress | 6.05% | — | 52.06% | 52.06% | 58.11% (2026-09-30) | — | yes | Reclassification | no | — |
| **SUNPHARMA** | completed | 1.8% | — | 52.68% | 52.68% | 52.68% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **VIPIND** | completed | — | 22.92% | 19.43% | 42.35% | 42.35% (2026-09-30) | 0.0 | yes | Share purchase (buyout) + Open offer | no ≠ route | Read 2026-12-02: the open offer followed the July 2025 agreement, before the window; the 2.32-point gap to the register is other promoter-group holders outside the two named (42.35% in total, as the basis line says). |

## E12 — the share prices beside the timelines

The price beside each step is the NSE close from the exchange's own daily price file, read under the symbol the company carried on that day. It is compared here with a second, independent source where that source has the same session — Yahoo's daily bars, fetched for the volume skill. A difference usually means a split or bonus after the second source was fetched (it restates earlier prices; the exchange file does not).

No session differs by more than 1%.

## E7 — labelled changes missed

| Filing | Company | Kind | Note |
|---|---|---|---|
| 106493886 | DMART | final miss | MD & CEO term ends; CEO designate appointed |
| 106481535 | GNFC | final miss | new MD nominated by the state government |
| 106837545 | IREDA | final miss | new CMD assumed charge |
| 106798987 | TRIDENT | final miss | Group CEO resigned |
