# KSB — KSB Ltd.

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-12*

**Sep 2026: EPS -10.3%, sales +18.9% on the same quarter a year earlier; EPS +14.0% a year over 3 years; return on equity 17.1%.** Does not qualify — fails eps latest, excl one offs, operations, margin steady, pat vs sales, sales growth, group, annual growth.

**A cyclical with the first hint of an earnings slowdown** — where the document says its rallies falter.

![quarterly EPS, sales and annual EPS](../charts/KSB.png)

**The company.** Nifty Total Market member (rank 480). Industry: Compressors, Pumps & Diesel Engines (Industrial Products).

## The market cycle, weeding out, and the P/E (§2)

**A cyclical stock** — Compressors, Pumps & Diesel Engines, one of the industries the document names (steel, chemicals, paper, rubber, autos, machinery). "Rallies in cyclical stocks tend to be more short lived and falter on the first hint of recession or earnings slowdown"; they "usually lack in initial bull market". **The first hint of a slowdown is here:** Sep 2026 EPS -10.3% on a year earlier.

**Annual growth against its earlier rate:** EPS +16.4% a year from Dec 2022 to Dec 2024, then +9.3% in Dec 2025 — the earlier rate was under 25%: no growth stock's rate to drop from.

**P/E 43.3** — the close of 2026-12-11 (₹636.25) ÷ the EPS of the four quarters to Sep 2026 (₹14.69 with exceptional items taken out; ₹13.71 as reported); in the range at which most of the biggest winners began; a year ago 49.0. The P/E is shown, not judged: "primary consideration should be given to rate of increase of earnings and not P/E".

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹616 cr | +9.2% | 14% | ₹62 cr | +24.0% | ₹3.55 | +23.3% |
| Dec 2024 | ₹726 cr | +20.4% | 14% | ₹73 cr | +32.7% | ₹4.20 | +32.9% |
| Mar 2025 | ₹595 cr | +9.4% | 11% | ₹52 cr | +15.6% | ₹2.96 | +15.6% |
| Jun 2025 | ₹667 cr | +3.3% | 14% | ₹70 cr | +2.9% | ₹4.05 | +3.6% |
| Sep 2025 | ₹650 cr | +5.5% | 13% | ₹68 cr | +9.7% | ₹3.88 | +9.3% |
| Dec 2025 | ₹784 cr | +8.0% | 17% | ₹81 cr | +11.0% | ₹4.65 | +10.7% |
| Mar 2026 | ₹601 cr | +1.0% | 8% | ₹40 cr | -23.1% | ₹2.29 | -22.6% |
| Jun 2026 | ₹691 cr | +3.6% | 12% | ₹57 cr | -18.6% | ₹3.29 | -18.8% |
| Sep 2026 | ₹773 cr | +18.9% | 11% | ₹61 cr | -10.3% | ₹3.48 | -10.3% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Dec 2020 | ₹1,208 cr | ₹94 cr | ₹5.39 | -6.9% | 10.9% |
| Dec 2021 | ₹1,497 cr | ₹149 cr | ₹8.59 | +59.4% | 15.7% |
| Dec 2022 | ₹1,822 cr | ₹183 cr | ₹10.50 | +22.2% | 17.0% |
| Dec 2023 | ₹2,247 cr | ₹209 cr | ₹12.00 | +14.3% | 17.1% |
| Dec 2024 | ₹2,533 cr | ₹247 cr | ₹14.22 | +18.5% | 17.7% |
| Dec 2025 | ₹2,696 cr | ₹270 cr | ₹15.54 | +9.3% | 17.1% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 73 days before 2026-12-12 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹3.48 against ₹3.88 in Sep 2025 — -10.3% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: -10.3% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 -22.6%; Jun 2026 -18.8%; Sep 2026 -10.3% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹61 cr against ₹68 cr, per share -10.3% (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹82 cr against ₹85 cr — -3.5%; other income ₹16 cr of a profit before tax of ₹80 cr | ❌ **fail** |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 11% against 13% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 11% against 13% a year earlier — deteriorating | ❌ **fail** |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT -10.3% against sales +18.9% (PAT margin 7.9% against 10.5%) | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 17.5 crore against 17.5 crore a year earlier: +0.0%; EPS -10.3% | ✅ pass |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | Sep 2026 -10.3% against an average of -10.2% over the 3 quarters before (+10.7%, -22.6%, -18.8%) | ❌ **fail** |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹773 cr against ₹650 cr — +18.9% | ❌ **fail** |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | EPS +10.7% → -22.6% → -18.8% → -10.3%; sales +8.0% → +1.0% → +3.6% → +18.9% | ❌ **fail** |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +10.7%; the last two: Jun 2026 -18.8%, Sep 2026 -10.3% | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Compressors, Pumps & Diesel Engines: 0 other companies strong now | ❌ **fail** |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Dec 2022 ₹10.50 → Dec 2023 ₹12.00 → Dec 2024 ₹14.22 → Dec 2025 ₹15.54 | ✅ pass |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded +14.0% a year over 3 years (Dec 2022 ₹10.50 → Dec 2025 ₹15.54) | ❌ **fail** |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 17.1% (Dec 2025: profit ₹270 cr on average equity ₹1,582 cr) | ✅ pass |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 17.1% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.014 on average from its trend (trend +14.4% a year) | ✅ pass |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | EPS +16.4% a year from Dec 2022 to Dec 2024, then +9.3% in Dec 2025 — the earlier rate was under 25%: no growth stock's rate to drop from | ✅ pass |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | a cyclical: Compressors, Pumps & Diesel Engines | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
