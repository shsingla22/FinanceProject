# Management change — evaluation

*Run 2026-11-26 · window 2025-11-26 → 2026-11-26.* Each check compares the skill's list with something its own detector did not decide. An exception a person has read and explained (`evals/reviewed_exceptions.csv`) is shown with the note.

| Check | Result |
|---|---|
| E1 Coverage — management / takeover filings read | 8,293 of 8,793 (94.3%) |
| E2 Ownership vs NSE shareholding register | 64 major promoter moves; 64 carry a verdict; 0 read as no change (0 not yet reviewed) |
| E3 Open-offer filings | 7 companies; 7 read as a change in the promoters (or the same owner changing vehicle); 0 others not yet reviewed |
| E4 Call rosters | 54 seats whose listed holder changed; 33 reported; 21 not (0 not yet reviewed) |
| E5 Headlines naming a CEO / MD / CFO | 132 company-seats; 96 reported; 36 not (0 not yet reviewed) |
| E6 Management filings whose PDF gave no text | 139 at 86 companies; 1 name a seat in the headline (covered by E5) |
| E7 Hand-labelled filings (48) | mechanical flag: recall 100.0%, precision 45.8% (tp 11, fp 13, fn 0, tn 24); final list: 4 of 4 labelled changes found |
| E8 Names and quotes found in the documents | 167 of 171 MD / CEO changes, 23 of 24 ownership changes (97.4%); 11 incoming owners profiled, 10 with the quote matched; 0 judge failures |
| E9 Ownership timelines vs NSE's register | 23 of 24 read step by step; 23 with three or more dated steps; the last promoter holding the documents state agrees with the register (within two points) at 20, differs at 0 |
| E10 Listed and trading | 170 of 170 reported companies traded on NSE in the 5 sessions to 2026-12-01; 0 left out of the report as not listed; 1 companies with an ownership change have a filing that speaks of delisting (0 not yet reviewed) |
| E11 Final holdings and the route of acquisition | 23 of 24 ownership changes state the final holding of every side; 24 state the route; the new promoter group agrees with NSE's register (within two points) at 15, differs at 2; a route of 'open offer' and an open-offer filing disagree at 3; 0 companies not yet reviewed |
| E12 Share prices beside the timelines | 393 of 403 dated steps carry a price (10 are dates after the last price file, 0 others have none); 222 session closes compared with a second source (_all_daily_long.csv): 222 agree within 1%, 0 differ; 1 of 1 splits and bonuses borne out by the price on the ex-date; 24 of 24 changes have the announcement and present price (0 companies not yet reviewed) |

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
| **RBLBANK** | 0.0% (2025-09-30) → 59.88% (2026-09-30) | +59.88 | above 50%, above 25%, from nil | change_of_control | Emirates NBD Bank subscribed to a preferential issue of 929,134,820 new RBL Bank shares at ₹280 on 18 June 2026, taking 60% and becoming the promoter. Its mandatory open… | — |
| **SAMMAANCAP** | 0.0% (2025-09-30) → 33.32% (2026-10-30) | +33.32 | above 25%, from nil | change_of_control | Sammaan Capital had no promoter. Abu Dhabi's IHC, through Avenir Investment RSC Ltd, took 28.4% by a preferential issue at ₹139, completed a mandatory open offer, and be… | — |
| **RBA** | 11.27% (2025-09-30) → 41.73% (2026-09-30) | +30.46 | above 25% | change_of_control | Everstone's QSR Asia sold its entire 11.26% promoter stake to Inspira Global, the Agrawal family group. Inspira also subscribed to new shares and warrants and completed… | — |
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
| **BIOCON** | 54.45% (2025-09-30) → 44.68% (2026-09-30) | -9.77 | below 50% | dilution_only | The promoter group's holding fell from 54.45% to 44.68% because the company issued new shares, including a preferential allotment of 6.88% to Mylan Inc in January 2026 a… | — |
| **JSWINFRA** | 83.62% (2025-09-30) → 73.93% (2026-09-30) | -9.69 | — | stake_change_no_control_change | In June 2026 the company ran a qualified institutions placement combining a fresh issue with an offer for sale by the promoter, Sajjan Jindal Family Trust, to meet the m… | — |
| **MPHASIS** | 40.1% (2025-09-30) → 30.53% (2026-09-30) | -9.57 | — | stake_change_no_control_change | The promoter holding fell from 40.1% at 30 September 2025 to 30.59% at 31 December 2025, a reduction of about 9.5% of the capital. BCP Topco IX Pte. Ltd. remains the pro… | — |
| **PRIVISCL** | 69.89% (2025-09-30) → 60.6% (2026-09-30) | -9.29 | — | stake_change_no_control_change | Promoter entity Vivira Investment & Trading Private Limited sold 9.29% of the capital in the open market, disclosed on 2026-01-02. The promoter group holding fell from 6… | — |
| **LLOYDSENGG** | 49.26% (2025-09-30) → 40.0% (2026-09-30) | -9.26 | — | stake_change_no_control_change | Three promoter entities sold 7.15% of the capital on the open market in February 2026, while non-promoter Thriveni Earthmovers bought 7.14%. Promoter holding fell from 4… | — |
| **KFINTECH** | 22.89% (2025-09-30) → 14.06% (2026-09-30) | -8.83 | — | stake_change_no_control_change | General Atlantic Singapore Fund Pte Ltd, the promoter, sold 8.76% of the capital in August 2026. The promoter-group holding fell from 22.82% to 14.06%, and General Atlan… | — |
| **RUBICON** | 59.99% (2025-10-15) → 51.25% (2026-09-30) | -8.74 | — | stake_change_no_control_change | Promoter General Atlantic Singapore RR Pte. Ltd. sold 8.45% of the capital, disclosed on 1 September 2026, and holds 27.34% after. Promoter-group holding fell from 59.99… | — |
| **JSWDULUX** | 69.76% (2025-09-30) → 61.2% (2026-09-30) | -8.56 | — | change_of_control | JSW Paints bought 60.76% of the company from Akzo Nobel's two promoter entities under a share purchase agreement, completed on 10 December 2025, and holds 61.2%. The Akz… | — |
| **ELECTCAST** | 46.21% (2025-09-30) → 54.53% (2026-09-30) | +8.32 | above 50% | stake_change_no_control_change | The existing promoter group raised its holding from 46.21% to 54.53% by buying shares on the open market. Electrosteel Thermal Coal Limited bought 3.32% in March 2026 an… | — |
| **CENTRALBK** | 89.27% (2025-09-30) → 81.19% (2026-09-30) | -8.08 | — | stake_change_no_control_change | The Government of India, the promoter, sold 8.08% of the bank's capital, taking its holding from 89.27% to 81.19%. It remains the promoter and majority owner. LIC, not a… | — |
| **TEGA** | 74.8% (2025-09-30) → 67.08% (2026-10-15) | -7.72 | — | within_promoter_family | Promoter Manish Mohanka gifted 9.69% of Tega Industries to MM Business Trust, a promoter-group trust whose trustee is Mehul Mohanka, on 23 March 2026. The Mohanka family… | — |
| **TORNTPHARM** | 68.31% (2025-09-30) → 60.78% (2026-09-30) | -7.53 | — | dilution_only | The promoter-group holding fell from 68.31% to 60.78% in a shareholding pattern dated 2026-07-20 and stayed there. The filings do not explain it; an off-quarter pattern… | — |
| **VIPIND** | 49.73% (2025-09-30) → 42.35% (2026-09-30) | -7.38 | — | new_co_promoter | Multiples Private Equity took control from the Piramal family under a July 2025 share purchase agreement. Control passed on 23 September 2025. In December 2025 Piramal e… | — |
| **AWL** | 63.94% (2025-09-30) → 56.94% (2026-09-30) | -7.00 | — | promoter_exit | The Adani Group left AWL. Adani Commodities LLP sold 13% to co-promoter Lence (Wilmar) off-market on 19 November 2025 and its last 7% in a bulk deal on 21 November 2025.… | — |
| **DOMS** | 70.39% (2025-09-30) → 63.39% (2026-09-30) | -7.00 | — | stake_change_no_control_change | Promoter F.I.L.A. Fabbrica Italiana Lapis Ed Affini S.p.A. sold 7% of DOMS Industries, disclosed on 22 June 2026, and holds 19.01% afterwards. Total promoter-and-group h… | — |
| **NETWEB** | 71.0% (2025-09-30) → 64.16% (2026-09-30) | -6.84 | — | stake_change_no_control_change | The four Lodha promoters sold 3.65% of the capital on the open market in February 2026. Promoter-group holding fell from 71.0% to 66.98%, and then to 64.16% by September… | — |
| **BLUEJET** | 79.81% (2025-09-30) → 73.15% (2026-09-30) | -6.66 | — | dilution_only | Promoter-and-group holding fell from 79.81% to 73.15% in a shareholding pattern dated 2026-07-09. No filing explains it. The off-quarter pattern suggests new shares were… | — |
| **LICI** | 96.5% (2025-09-30) → 90.0% (2026-09-30) | -6.50 | — | stake_change_no_control_change | The Government of India, LIC's promoter, sold 6.5% of the capital, taking its holding from 96.5% to 90.0%. It remains the only promoter and still controls the company. T… | — |
| **PNGJL** | 83.11% (2025-09-30) → 76.62% (2026-09-30) | -6.49 | — | dilution_only | The promoter group's holding fell from 83.11% on 30 June 2026 to 76.62% in an off-quarter shareholding pattern dated 4 August 2026. No filing explains it; the off-cycle… | — |
| **MANAPPURAM** | 35.25% (2025-09-30) → 41.66% (2026-09-30) | +6.41 | — | new_co_promoter | Bain Capital affiliates subscribed to a preferential issue of 9.89% equity plus warrants at ₹236. The mandatory open offer drew nil tenders. From 21 April 2026 Bain beca… | — |
| **CRAFTSMAN** | 48.7% (2025-09-30) → 42.41% (2026-09-30) | -6.29 | — | stake_change_no_control_change | Promoter, Chairman and Managing Director Srinivasan Ravi sold 5,25,000 shares (2.01%) in the open market on 23 June 2026, cutting his stake from 40.15% to 38.14%. Promot… | — |
| **GLAND** | 51.83% (2025-09-30) → 45.75% (2026-09-30) | -6.08 | below 50% | stake_change_no_control_change | Promoter Fosun Pharma Industrial Pte. Ltd. sold 6% of Gland Pharma's capital on the open market, disclosed on 22 September 2026. It still holds 45.76% and remains the pr… | — |
| **NHPC** | 67.4% (2025-09-30) → 61.39% (2026-09-30) | -6.01 | — | stake_change_no_control_change | The Government of India, NHPC's promoter, sold 6.01% of the capital in June 2026. Its holding fell from 67.4% to 61.39%. It remains the promoter and majority owner. No n… | — |
| **HINDCOPPER** | 66.14% (2025-09-30) → 60.14% (2026-09-30) | -6.00 | — | stake_change_no_control_change | The promoter-and-group holding fell from 66.14% at 30 June 2026 to 60.14% at 30 September 2026. No filing explains the six-point fall. The promoters still hold a majorit… | — |
| **MAHABANK** | 79.6% (2025-09-30) → 73.6% (2026-09-30) | -6.00 | — | stake_change_no_control_change | The Government of India, the promoter of Bank of Maharashtra, sold 6% of the capital in December 2025. Its holding fell from 79.6% to 73.6%. It remains the promoter and… | — |
| **YATHARTH** | 61.64% (2025-09-30) → 55.8% (2026-09-30) | -5.84 | — | stake_change_no_control_change | Promoter Dr. Neena Tyagi sold 5.85% of the capital on the open market on 8 December 2025, keeping 0.62%. Promoter-group holding fell from 61.64% to 55.8% and has been un… | — |
| **PREMIERENE** | 63.94% (2025-09-30) → 58.49% (2026-09-30) | -5.45 | — | stake_change_no_control_change | Promoter Surenderpal Singh Saluja sold 5.33% of the capital in the open market, disclosed on 29 May 2026. The promoter group's holding fell from 63.94% to 58.61%, then t… | — |
| **RELIGARE** | 25.83% (2025-09-30) → 31.26% (2026-09-30) | +5.43 | — | stake_change_no_control_change | The Burman family, already promoters of Religare since February 2025, raised their holding from 25.83% to 31.26% by converting preferential warrants at Rs. 235 and buyin… | — |
| **HOMEFIRST** | 12.39% (2025-09-30) → 6.97% (2026-09-30) | -5.42 | — | stake_change_no_control_change | The two promoters, True North Fund V LLP and Aether (Mauritius) Ltd, sold 2.71% and 2.63% of the capital on the open market in March 2026. Both remain promoters. Promote… | — |
| **CPPLUS** | 77.12% (2025-09-30) → 71.8% (2026-09-30) | -5.32 | — | stake_change_no_control_change | Khemka family promoters sold up to 2% in the open market to meet minimum public shareholding. Aditya Khemka moved 13.62% to his family trust and relatives by inter-se tr… | — |
| **IIFLCAPS** | 30.98% (2025-09-30) → 25.8% (2026-11-04) | -5.18 | — | new_co_promoter | Fairfax, already a large public shareholder, took a ₹2,000 crore preferential issue at ₹350, made a 26% open offer and agreed to buy promoter shares to reach 51%. It acq… | — |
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
| **AVALON** | MD | kunhamed bicha | bicha for the initial remarks | Nov 2025 → May 2026 | dropped: not a change: re-appointment | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **AXISCADES** | MD | s rn | sampath ravinarayanan | Jun 2026 → Jun 2026 | dropped: not a change: other: a real change of chief executive, but announced and effective in August 2025, before the period 2025-11-26 to 2026-11-26 | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **EXIDEIND** | CEO | pravin saraf | from exide industries, manoj kumar agarwal | Feb 2026 → May 2026 | dropped: not a change: division or subsidiary seat | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **EXIDEIND** | MD | pravin saraf | from exide industries, manoj kumar agarwal | Feb 2026 → May 2026 | dropped: not a change: division or subsidiary seat | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **FORTIS** | CEO | anand k, ashutosh raghuvanshi | from agilus, vivek goyal from agilus | Nov 2025 → May 2026 | dropped: not a change: re-appointment | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **FORTIS** | MD | ashutosh raghuvanshi | anand k | Nov 2025 → May 2026 | dropped: not a change: re-appointment | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **IDEA** | CEO | akshaya moondra | abhijit kishore | Sep 2025 → May 2026 | dropped: before the window (2025-08-19) | Read 2026-11-26: the CEO changed on 19 August 2025 (filing of 14 August 2025), before the window. |
| **KIMS** | CEO | d r nitish shetty, hospital d r nitish shetty, nitish shetty | abhinay bollineni | Feb 2026 → May 2026 | dropped: not a change: re-appointment | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **LEMONTREE** | CEO | neelendra singh | saurabh shatdal | Nov 2025 → Jun 2026 | dropped: not a change: other: a real change of Managing Director, but it was announced on 2025-08-08 and took effect on 2025-10-01, both before the period starting 2025-11-26 | Read 2026-11-26: Kapil Sharma signs as Executive Director & CFO in filings of September to November 2026; the roster picked another person. |
| **LODHA** | CEO | abhishek lodha, sanjay chauhan, tikam jain | prashant bindal | Nov 2025 → Jul 2026 | dropped: not a change: not the chief executive | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **NH** | MD | anesh shetty | emmanuel rupert | Nov 2025 → Feb 2026 | dropped: not a change: other: remuneration revision for the person who already holds the seat; the filings state no appointment, resignation or re-designation — Dr. Emmanuel Rupert signs as Managing Director & Group CEO on 2026-02-13, 2026-07-31 and 2026-10-30, with his current tenure running up to February 10, 2028 | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **PCBL** | MD | kaushik roy | nilesh koul | Oct 2025 → May 2026 | dropped: before the window (2025-11-03) | Read 2026-11-26: the Managing Director changed on 3 November 2025 (filing of that date), before the window; the December 2025 filing is the shareholders' approval of it. |
| **PPLPHARMA** | CEO | jagdeep mallareddy, jairam sridharan, yesh nadkarni | peter deyoung | Oct 2025 → Jul 2026 | dropped: not a change: re-appointment | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **PRAJIND** | MD | ashish gaikwad | sachin raole | Mar 2026 → Jun 2026 | dropped: not a change: deputy or joint seat | Read 2026-11-26: the CFO was made Joint Managing Director & CFO; the Managing Director continues. |
| **REDINGTON** | CEO | v s hariharan | cem borhan, ramesh natarajan | Nov 2025 → Jun 2026 | judge read, no change | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |
| **SBIN** | MD | rana ashutosh kumar singh, vinay m tonse | ram a mohan rao amara, ravi ranjan | Nov 2025 → May 2026 | dropped: not a change: not the chief executive | Read 2026-11-26: one of several Managing Directors under the Chairman. |
| **SUBROS** | CEO | from sub | parmod kumar duggal | Nov 2025 → May 2026 | judge read, no change | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **SUNPHARMA** | MD | dilip shanghvi | kirti ganorkar | Sep 2025 → May 2026 | dropped: before the window (2025-09-01) | Read 2026-11-26: no filing in the window or the lead-in states a change of Managing Director; the hand-over predates the documents read. Not confirmed from a filing. |
| **TBOTEK** | MD | gaurav bhatnagar | ankush nijhawan | Sep 2025 → Jun 2026 | dropped: not a change: other: no appointment or cessation in the Managing Director seat is stated; the filings name both Ankush Nijhawan and Gaurav Bhatnagar as Joint Managing Directors as on March 31, 2026 and again in the November 23, 2026 resignation letter, so the different names in the call-transcript cross-check reflect two co-holders, not a succession | Read 2026-11-26: two joint Managing Directors, both continuing; the calls list one or the other. |
| **TEGA** | CEO | mehul mohanka | m r sourav sen, sourav sen | Sep 2025 → Jun 2026 | dropped: not a change: not the chief executive | Read 2026-11-26: the transcript prints the same person differently or the participants block is garbled; no change of holder (Tega's CFO changes are reported, its CEO is unchanged). |
| **TRIVENI** | CEO | rajiv rajpal | sameer sinha, suresh taneja | Nov 2025 → Jun 2026 | dropped: not a change: other: same person stays in the seat — Tarun Sawhney only ceased to be a Key Managerial Personnel of the Company (Section 203 compliance) on becoming Managing Director of associate Triveni Power Transmission Ltd.; he continues as Vice Chairman & Managing Director, and the same filing names Dhruv M. Sawhney as Chairman and Managing Director | Read 2026-11-26: the later call lists heads of a subsidiary, a hospital unit, a division or a region alongside the company's own chief executive, who continues. |

## E5 — a headline names a seat, no change reported

| Company | Seat | Date | Headline | The skill | Reviewed |
|---|---|---|---|---|---|
| **ABFRL** | CEO/MD | 2026-03-24 | [Aditya Birla Fashion and Retail Limited has informed the Exchange regarding Appointment of Mr Suraj Bahirwani as CEO (D…](https://nsearchives.nseindia.com/corporate/ABFRL_24032026131435_ABFRL_SE_Change_in_Management.pdf) | CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **AFFLE** | CEO/MD | 2026-01-02 | [Affle 3i Limited has informed the Exchange regarding Appointment of Mr Sameer Sondhi as as Chief Executive Officer, Nor…](https://nsearchives.nseindia.com/corporate/AFFLE_02012026110310_Appointment_as_senior_management_Sameer_Sondhi.pdf) | CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **APARINDS** | CEO/MD | 2025-12-15 | [Apar Industries Limited has informed the Exchange regarding Resignation of Mr. Shashi Amin, as Chief Executive Officer…](https://nsearchives.nseindia.com/corporate/APARINDS_15122025125716_FinalIntimationwithresignationletter.pdf) | CEO: not a change: division or subsidiary seat | Read 2026-11-26: the filing text reads Chief Executive Officer of the Cable Solutions business; the exchange headline drops the division. |
| **ASHAPURMIN** | CEO/MD | 2026-02-05 | [Ashapura Minechem Limited has informed the Exchange regarding Appointment of Mr HEMUL SHAH as Executive Director & CEO…](https://nsearchives.nseindia.com/corporate/ASHAPURMIN_05022026203138_Outcome05022026.pdf) | CEO: not a change: not the chief executive; CEO: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **BAJAJELEC** | CEO/MD | 2026-10-28 | [Bajaj Electricals Limited has informed the Exchange regarding Appointment of Mr. Sanjay Sachdeva as Managing Director &…](https://nsearchives.nseindia.com/corporate/BAJAJELEC_28102026145908_SEIntimationOutcome.pdf) | Executive Chairman: not a change: not the chief executive — the documents say the Company "continues to be led by Managing Director and Chief Executi… | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **BERGEPAINT** | CEO/MD | 2026-08-12 | [Berger Paints (I) Limited has informed the Exchange regarding Appointment of Mr Abhijit Roy as Managing Director & CEO…](https://nsearchives.nseindia.com/corporate/PAINTBERGE_12082026201424_Re-appointmentofMrRoy.pdf) | MD & CEO: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **BLS** | CEO/MD | 2026-08-07 | [BLS International Services Limited has informed the Exchange regarding Appointment of Mr Shikhar Aggarwal as Managing D…](https://nsearchives.nseindia.com/corporate/BLS_07082026195810_Final_Outcome_07082026_signed.pdf) | MD: not a change: deputy or joint seat | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **CAMS** | CEO/MD | 2026-02-25 | [Computer Age Management Services Limited has informed the Exchange regarding a press release dated February 25, 2026, t…](https://nsearchives.nseindia.com/corporate/Jaiganesh_25022026164318_CAMS_Press_Release.pdf) | CEO: not a change: division or subsidiary seat; CEO: not a change: not this company; MD: not a change: re-appointment | Read 2026-11-26: a press release about MF Central, a joint venture — not the company's own seat. |
| **CRISIL** | CEO/MD | 2026-02-13 | [CRISIL Limited has informed the Exchange regarding Appointment of Mr. Amish Mehta as Managing Director of the company w…](https://nsearchives.nseindia.com/corporate/CRISIL_13022026184248_SignedBSENSE_V1.pdf) | MD & CEO: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **EICHERMOT** | CEO/MD | 2026-03-10 | [Eicher Motors Limited has informed the Exchange about General Updates on VE Commercial Vehicles Ltd appoints B Srinivas…](https://nsearchives.nseindia.com/corporate/rahulrathore_royalenfield_com_10032026181624_EML_VECV_Intimation_Final_Signed.pdf) | Executive Chairman: not a change: not the chief executive; MD & CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is at VE Commercial Vehicles, a joint venture. |
| **FORTIS** | CEO/MD | 2026-07-08 | [Fortis Healthcare Limited has informed the Exchange regarding Appointment of Dr. Ashutosh Raghuvanshi as Managing Direc…](https://nsearchives.nseindia.com/corporate/FORTIS_08072026144456_OUTCOMEOFBM.pdf) | MD & CEO: not a change: division or subsidiary seat; MD & CEO: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **GRASIM** | CEO/MD | 2026-01-16 | [Appointment of Mr. Sachin Sahay as Chief Executive Officer of Birla Opus Paints, and as Senior Management Personnel of…](https://nsearchives.nseindia.com/corporate/GRASIM_16012026112645_SEIntimation_ChangeinSMP_16012026.pdf) | CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **HDFCLIFE** | CEO/MD | 2026-04-21 | [HDFC Life Insurance Company Limited has informed the Exchange regarding Appointment of Ms Vibha Padalkar as Managing Di…](https://nsearchives.nseindia.com/corporate/PRASAD_21042026195755_BMoutcome.pdf) | MD & CEO: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **JUBLPHARMA** | CEO/MD | 2026-05-22 | [Jubilant Pharmova Limited has informed the Exchange regarding Appointment of Mr. Priyavrat Bhartia as Managing Director…](https://nsearchives.nseindia.com/corporate/JUBLPHARMA_22052026145717_MDJMDSIGNED.pdf) | MD: not a change: deputy or joint seat; MD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **KFINTECH** | CEO/MD | 2026-02-25 | [KFin Technologies Limited has informed the Exchange regarding a press release dated February 25, 2026, titled "MF Centr…](https://nsearchives.nseindia.com/corporate/KFINTECHNSE_25022026160728_Intimation.pdf) | CEO: not a change: not the chief executive; CEO: not a change: not this company | Read 2026-11-26: a press release about MF Central, a joint venture — not the company's own seat. |
| **LICI** | CEO/MD | 2025-12-01 | [Life Insurance Corporation of India has informed the Exchange regarding Appointment of Mr Ramakrishnan Chander as Manag…](https://nsearchives.nseindia.com/corporate/LIC_BOARD_01122025214032_Intimation_MDRC_01122025.pdf) | MD: not a change: not the chief executive — one of several Managing Directors serving under the CEO & MD (R. Doraiswamy) | Read 2026-11-26: one of several Managing Directors serving under the chief executive (LIC's CEO & MD, SBI's Chairman). |
| **MANYAVAR** | CEO/MD | 2026-07-25 | [Vedant Fashions Limited has informed the Exchange regarding Appointment of Mr. Ravi Modi as Chairman & Managing Directo…](https://nsearchives.nseindia.com/corporate/MANYAVAR_25072026190133_OutcomeofBM25072026FinalSigned.pdf) | CMD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **OSWALPUMPS** | CEO/MD | 2026-08-08 | [Oswal Pumps Limited has informed the Exchange regarding Appointment of Mr Vivek Gupta as Chairman & Managing Director o…](https://nsearchives.nseindia.com/corporate/OSWALPUMPS_08082026194624_SELetterReAppVGAppCFOOPL08082026.pdf) | CMD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **PARADEEP** | CEO/MD | 2026-02-02 | [Paradeep Phosphates Limited has informed the Exchange regarding Appointment of Mr N Suresh Krishnan as Managing Directo…](https://nsearchives.nseindia.com/corporate/PPLTD_02022026190907_Outcome02022026.pdf) | MD: not a change: deputy or joint seat; MD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **PRICOLLTD** | CEO/MD | 2026-05-14 | [Pricol Limited has informed the Exchange regarding Appointment of Mr.Vikram Mohan as Chairman & Managing Director of th…](https://nsearchives.nseindia.com/corporate/PRICOLLTD_14052026201017_sedisclosure.pdf) | CMD: not a change: same person, new title | Read 2026-11-26: the Managing Director became Chairman & Managing Director; he already held the MD seat. |
| **PRSMJOHNSN** | CEO/MD | 2026-03-02 | [Prism Johnson Limited has informed the Exchange regarding appointment of Mr. Sanjaykumar Shivajee Roy as an Additional…](https://nsearchives.nseindia.com/corporate/PRSMJOHNSN_02032026082607_SEIntimationApptOfSanjayRoy.pdf) | CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **PURVA** | CEO/MD | 2026-02-12 | [Puravankara Limited has informed the Exchange regarding Appointment of Mr Ashish Ravi Puravankara as Managing Director…](https://nsearchives.nseindia.com/corporate/PURVA_12022026183646_SEINTIMATIONsd.pdf) | CFO: before the window (2025-09-24); Executive Chairman: not a change: re-appointment; MD: not a change: re-appointment | Read 2026-11-26: two headlines: (1) re-appointment of the same Managing Director; (2) the headline says Chief Financial Officer but the filing text appoints Mr. Amit Narain Ahuja as Chief Risk Officer — the exchange headline is wrong. |
| **RATEGAIN** | CEO/MD | 2026-07-31 | [Rategain Travel Technologies Limited has informed the Exchange regarding Appointment of Mr. Bhanu Chopra as Chairman &…](https://nsearchives.nseindia.com/corporate/RATEGAIN_31072026112239_RG_Outcome_Reappointment.pdf) | judge read, no change | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **RAYMOND** | CEO/MD | 2026-07-06 | [Raymond Limited has informed the Exchange regarding a press release dated July 06, 2026, titled "Raymond Limited Appoin…](https://nsearchives.nseindia.in/corporate/RAYMOND_06072026113315_RLSEintimationPRsigned.pdf) | CEO: not a change: division or subsidiary seat | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **RELAXO** | CEO/MD | 2026-03-26 | [Relaxo Footwears Limited has informed the Exchange regarding Outcome of Board Meeting - Appointment of Co-Chief Executi…](https://nsearchives.nseindia.com/corporate/RELAXO_26032026180044_Signed_STX_Intimation_-_Restructuring.pdf) | CEO: not a change: deputy or joint seat | Read 2026-12-02: two promoter-family executives were re-designated Co-Chief Executive Officers from 1 April 2026; a joint seat, no outgoing chief executive named; the report lists a company's single chief executive. |
| **RKFORGE** | CEO/MD | 2026-05-01 | [Ramkrishna Forgings Limited has informed the Exchange regarding Appointment of Mr Mr. Naresh Jalan as Managing Director…](https://nsearchives.nseindia.com/corporate/RKFORGE_01052026175232_BMOutcom1May26.pdf) | MD: not a change: deputy or joint seat; MD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **SAFARI** | CEO/MD | 2026-02-10 | [Safari Industries (India) Limited has informed the Exchange regarding Appointment of Mr. Sudhir Jatia as Chairman & Man…](https://nsearchives.nseindia.com/corporate/SAFARI_10022026143542_BMOUTCOMEOTHERMATTERS.pdf) | CMD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **SANOFI** | CEO/MD | 2026-04-02 | [Sanofi India Limited has informed the Exchange regarding 'Intimation Regarding Receipt Of Central Government Approval F…](https://nsearchives.nseindia.in/corporate/COSECSANOFI_02042026195933_Intimation_-Approval_Signed.pdf) | MD: not a change: other: the appointment of Deepak Arora as Managing Director was announced and took effect on 2025-10-27, before the period; the 202… | Read 2026-11-26: the filing only reports government approval for an appointment that took effect before the window. |
| **SBIN** | CEO/MD | 2026-01-28 | [State Bank of India has informed the Exchange about Assumption of Charge by Shri Ashwini Kumar Tewari, Managing Directo…](https://nsearchives.nseindia.com/corporate/SBIN_28012026113842_BSE_NSE_AKT_28012026.pdf) | CFO: not a change: other: DMD (Finance) is a Deputy Managing Director seat, not the Chief Financial Officer — the filings name a separate Chief Finan… | Read 2026-11-26: one of several Managing Directors serving under the chief executive (LIC's CEO & MD, SBI's Chairman). |
| **SOBHA** | CEO/MD | 2026-05-04 | [Sobha Limited has informed the Exchange regarding Appointment of Mr. Jagadish Nangineni as Managing Director of the com…](https://nsearchives.nseindia.com/corporate/SOBHA_04052026175724_SOBHA_Outcome_of_BM_Q4_FY2026.pdf) | MD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **STLTECH** | CEO/MD | 2026-04-29 | [Sterlite Technologies Limited has informed the Exchange regarding Appointment of Mr Ankit Agarwal as Managing Director…](https://nsearchives.nseindia.com/corporate/STLTECH_29042026140807_SEintimationAppointmentsigned.pdf) | MD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **UNOMINDA** | CEO/MD | 2026-04-19 | [UNO Minda Limited has informed the Exchange regarding Appointment of Mr Vivek Shripad Joshi as CEO-LPS Domain of the co…](https://nsearchives.nseindia.com/corporate/MINDAIND1_19042026150053_Outcome_SMP_App_VivekJoshi.pdf) | CEO: not a change: division or subsidiary seat; CEO: not a change: other senior management | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |
| **V2RETAIL** | CEO/MD | 2026-05-28 | [V2 Retail Limited has informed the Exchange regarding Appointment of Mr Ram Chandra Agarwal as Chairman & Managing Dire…](https://nsearchives.nseindia.com/corporate/V2RETAIL_28052026190338_Covering_MD_Appointment.pdf) | CMD: not a change: re-appointment | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **VGUARD** | CEO/MD | 2026-07-29 | [V-Guard Industries Limited has informed the Exchange regarding Appointment of Mr Mithun K Chittilappilly as Chairman &…](https://nsearchives.nseindia.com/corporate/VGUARD4321_29072026133228_OutcomeIntimation.pdf) | MD: not a change: re-appointment; MD: not a change: same person, new title | Read 2026-11-26: the same person re-appointed for a further term; the exchange headline says "Appointment". |
| **WELENT** | CEO/MD | 2026-05-14 | [Welspun Enterprises Limited has informed the Exchange regarding Appointment of Mr Sandeep Garg as Managing Director of…](https://nsearchives.nseindia.com/corporate/WELENT_14052026204256_Upload.pdf) | CEO: not a change: other: took effect 2025-11-11, before the period starting 2025-11-26; this CEO also reported to the Managing Director, who remains… | Read 2026-11-26: the same Managing Director given an added interim role; the other seats named are divisions. |
| **WIPRO** | CEO/MD | 2026-04-01 | [Wipro Limited has informed the Exchange regarding Resignation of Ms Suzanne Dann as Chief Executive Officer for America…](https://nsearchives.nseindia.com/corporate/Wipro_Secretarial_01042026174222_Reg30SEIntimation.pdf) | CEO: not a change: division or subsidiary seat; CEO: not a change: other senior management | Read 2026-11-26: the seat is of a division, business or region (Pantaloons, Birla Opus Paints, Defence, a domain, a market unit, North America), not the company's chief executive. |

## E8 — reported changes whose name or quote was not matched

| Company | Seat | Names in documents | Quote in documents | Quote |
|---|---|---|---|---|
| **KOTAKBANK** | MD & CEO | True | True | We wish to inform you that Mr. Ashok Vaswani, Managing Director & CEO of the Bank, has informed the Board of the Bank that, for personal re… |
| **KPIL** | CEO | True | True | approved to elevate Mr . Amit Uplenchwar (DIN: 06862760) as a Joint Managing Director & CEO (designate) of the Company. |
| **NAZARA** | MD | True | True | The Board has approved re -designation of Mr. Nitish Mittersain from Managing Director to Founder and Non -Executive Director effective fro… |
| **SUMICHEM** | MD | True | True | At the Meeting of the Board of Directors of the Company held today i.e. on 26th May, 2026, the Board has decided to promote Dr. Suresh Rama… |
| **JPPOWER** | ownership | True | False | 24% voting right earlier held by JAL shall stand transferred to APL. |

## E9 — the ownership timelines

The reading is shown the register's quarter-end figures, so agreement here confirms that each timeline arrives at the exchange's end point; it is not an independent proof of every step. The steps themselves carry their source filing.

| Company | Legs | Dated steps read | Shown in the report | Exchange rows | Last promoter holding in the documents | NSE register (latest) | Gap | Reviewed |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **ANTHEM** | 0 | 0 | 0 | 3 | — | 71.4% | — | — |
| **APLAPOLLO** | 6 | 9 | 6 | 2 | — | 28.18% | — | — |
| **APTUS** | 2 | 9 | 5 | 1 | 23.86% | 23.86% | 0.0 | — |
| **ASTERDM** | 1 | 6 | 3 | 4 | 53.79% | 53.79% | 0.0 | — |
| **AVALON** | 2 | 5 | 4 | 5 | 40.35% | 40.35% | 0.0 | — |
| **AWL** | 5 | 8 | 7 | 5 | 56.94% | 56.94% | 0.0 | — |
| **CASTROLIND** | 2 | 21 | 10 | 3 | 51% | 51% | 0.0 | — |
| **EDELWEISS** | 2 | 5 | 3 | 9 | — | 31.54% | — | — |
| **EPL** | 2 | 4 | 3 | 7 | 0% | 0% | 0.0 | — |
| **IIFLCAPS** | 5 | 19 | 10 | 7 | 25.8% | 25.8% | 0.0 | — |
| **INDIASHLTR** | 2 | 12 | 6 | 5 | 45.91% | 45.91% | 0.0 | — |
| **JPPOWER** | 2 | 6 | 5 | 2 | — | 24% | — | — |
| **JSWDULUX** | 5 | 25 | 13 | 2 | 61.2% | 61.2% | 0.0 | — |
| **KPITTECH** | 1 | 7 | 6 | 3 | 38.6% | 38.6% | 0.0 | — |
| **MANAPPURAM** | 3 | 17 | 13 | 3 | 41.66% | 41.66% | 0.0 | — |
| **RBA** | 5 | 29 | 12 | 4 | 41.73% | 41.73% | 0.0 | — |
| **RBLBANK** | 3 | 30 | 12 | 4 | 59.88% | 59.88% | 0.0 | — |
| **RKFORGE** | 3 | 13 | 9 | 8 | 39.82% | 40.93% | 1.11 | — |
| **SAMMAANCAP** | 3 | 31 | 12 | 5 | 33.32% | 33.32% | 0.0 | — |
| **SHILPAMED** | 2 | 13 | 4 | 2 | 40.13% | 40.13% | 0.0 | — |
| **SIEMENS** | 3 | 4 | 2 | 3 | 75% | 75% | 0.0 | — |
| **STARCEMENT** | 1 | 8 | 6 | 3 | 58.11% | 58.11% | 0.0 | — |
| **SUNPHARMA** | 1 | 11 | 6 | 2 | 52.68% | 52.68% | 0.0 | — |
| **VIPIND** | 4 | 7 | 5 | 11 | 42.35% | 42.35% | 0.0 | — |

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
| **IIFLCAPS** | completed | — | 51% | 25.8% | 76.8% | 25.8% (2026-11-04) | 51.0 | yes | Preferential issue + Open offer + Share purchase (buyout) | yes | Read 2026-12-02: 51% is what Fairfax holds on completion of the purchase from the promoters (38.04% on 19 November 2026); the register row of 4 November 2026 still shows the earlier promoters alone (25.8%). |
| **INDIASHLTR** | completed | 1.44% | — | 45.91% | 45.91% | 45.91% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **JPPOWER** | completed | 0% | 24% | — | 24% | 24.0% (2026-09-30) | 0.0 | yes | Insolvency resolution + Share purchase (buyout) | no | — |
| **JSWDULUX** | completed | 9% | 61.2% | — | 61.2% | 61.2% (2026-09-30) | 0.0 | yes | Open offer + Share purchase (buyout) | no ≠ route | Read 2026-12-02: the open offer was made in 2025, before the window whose filings are read; the documents of the window state its result (about 0.44% tendered). |
| **KPITTECH** | completed | 0.82% | — | 38.6% | 38.6% | 38.6% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **MANAPPURAM** | completed | — | 9.89% | 31.77% | 41.66% | 41.66% (2026-09-30) | 0.0 | yes | Preferential issue + Open offer | no ≠ route | Read 2026-12-02: the open offer followed the March 2025 agreement, before the window; the new promoter group agrees with the register (41.66%). |
| **RBA** | completed | 0% | 41.78% | — | 41.78% | 41.73% (2026-09-30) | 0.05 | yes | Preferential issue + Open offer + Share purchase (buyout) | yes | — |
| **RBLBANK** | completed | — | 60% | — | 60% | 59.88% (2026-09-30) | 0.12 | yes | Open offer + Preferential issue | yes | — |
| **RKFORGE** | completed | 3.57% | — | 40.93% | 40.93% | 40.93% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **SAMMAANCAP** | completed | — | 33.32% | — | 33.32% | 33.32% (2026-10-30) | 0.0 | yes | Preferential issue + Open offer + Warrants / convertibles | yes | — |
| **SHILPAMED** | completed | 4.09% | — | 40.13% | 40.13% | 40.13% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **SIEMENS** | in progress | 0% | — | 75% | 75% | 75.0% (2026-09-30) | — | yes | Other + Reclassification | no | — |
| **STARCEMENT** | in progress | 6.05% | — | 52.06% | 52.06% | 58.11% (2026-09-30) | — | yes | Reclassification | no | — |
| **SUNPHARMA** | completed | 1.8% | — | 52.68% | 52.68% | 52.68% (2026-09-30) | 0.0 | yes | Reclassification | no | — |
| **VIPIND** | completed | — | 22.92% | 17.11% | 40.03% | 42.35% (2026-09-30) | 2.32 | yes | Share purchase (buyout) + Block / bulk deal + Open offer | no ≠ route | Read 2026-12-02: the open offer followed the July 2025 agreement, before the window; the 2.32-point gap to the register is other promoter-group holders outside the two named (42.35% in total, as the basis line says). |

## E12 — the share prices beside the timelines

The price beside each step is the NSE close from the exchange's own daily price file, read under the symbol the company carried on that day. It is compared here with a second, independent source where that source has the same session — Yahoo's daily bars, fetched for the volume skill. A difference usually means a split or bonus after the second source was fetched (it restates earlier prices; the exchange file does not).

No session differs by more than 1%.
