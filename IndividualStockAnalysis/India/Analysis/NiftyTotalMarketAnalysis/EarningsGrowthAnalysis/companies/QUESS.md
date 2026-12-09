# QUESS — Quess Corp Ltd.

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-09*

**Sep 2026: EPS +44.5%, sales +14.7% on the same quarter a year earlier; EPS -42.6% a year over 3 years; return on equity 19.7%.** Does not qualify — fails sales growth, eps each year, annual growth.

![quarterly EPS, sales and annual EPS](../charts/QUESS.png)

**The company.** Nifty Total Market member (rank 826). Industry: Diversified Commercial Services (Commercial Services & Supplies).

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹3,705 cr | -22.0% | 2% | ₹51 cr | -28.2% | ₹3.40 | -29.6% |
| Dec 2024 | ₹4,019 cr | -17.0% | 2% | ₹42 cr | -34.4% | ₹2.80 | -34.9% |
| Mar 2025 | ₹3,656 cr | +3.4% | 2% | ₹-95 cr | -196.9% | ₹-6.41 | -200.8% |
| Jun 2025 | ₹3,651 cr | +1.8% | 2% | ₹51 cr | +4.1% | ₹3.42 | +3.6% |
| Sep 2025 | ₹3,832 cr | +3.4% | 2% | ₹52 cr | +2.0% | ₹3.46 | +1.8% |
| Dec 2025 | ₹3,930 cr | -2.2% | 2% | ₹55 cr | +31.0% | ₹3.68 | +31.4% |
| Mar 2026 | ₹3,892 cr | +6.5% | 2% | ₹64 cr | a loss a year ago, a profit now | ₹4.30 | a loss a year ago, a profit now |
| Jun 2026 | ₹4,182 cr | +14.5% | 2% | ₹82 cr | +60.8% | ₹5.48 | +60.2% |
| Sep 2026 | ₹4,396 cr | +14.7% | 2% | ₹75 cr | +44.2% | ₹5.00 | +44.5% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹10,991 cr | ₹-432 cr | ₹-30.15 | -271.6% | 2.5% |
| Mar 2022 | ₹10,837 cr | ₹74 cr | ₹3.92 | a loss a year ago, a profit now | 10.1% |
| Mar 2023 | ₹13,692 cr | ₹251 cr | ₹16.30 | +315.8% | 8.9% |
| Mar 2024 | ₹17,158 cr | ₹223 cr | ₹15.14 | -7.1% | 10.4% |
| Mar 2025 | ₹13,695 cr | ₹280 cr | ₹18.71 | +23.6% | 2.4% |
| Mar 2026 | ₹14,967 cr | ₹46 cr | ₹3.08 | -83.5% | 19.7% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 70 days before 2026-12-09 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹5.00 against ₹3.46 in Sep 2025 — +44.5% | ✅ pass |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: +44.5% | ✅ pass |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 a loss a year ago, a profit now; Jun 2026 +60.2%; Sep 2026 +44.5% | ✅ pass |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹75 cr against ₹52 cr, per share +44.5% (no exceptional items in either quarter) | ✅ pass |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹86 cr against ₹77 cr — +11.7%; other income ₹2 cr of a profit before tax of ₹65 cr | ✅ pass |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 2% against 2% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 2% against 2% a year earlier | ✅ pass |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT +44.2% against sales +14.7% (PAT margin 1.7% against 1.4%) | ✅ pass |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 15.0 crore against 15.0 crore a year earlier: -0.2%; EPS +44.5% | ✅ pass |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | a loss in one of the quarters compared: no growth rate to compare | — n/a |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹4,396 cr against ₹3,832 cr — +14.7% | ❌ **fail** |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | a loss in a quarter compared: no growth rate | — n/a |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +31.4%; the last two: Jun 2026 +60.2%, Sep 2026 +44.5% | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Diversified Commercial Services: 4 other companies strong now — SMARTWORKS (turnaround), IBULLSLTD (+828.6%), WEWORK (+210.6%), IGIL (+43.3%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹16.30 → Mar 2024 ₹15.14 → Mar 2025 ₹18.71 → Mar 2026 ₹3.08 | ❌ **fail** |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded -42.6% a year over 3 years (Mar 2023 ₹16.30 → Mar 2026 ₹3.08) | ❌ **fail** |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 19.7% (Mar 2026: profit ₹222 cr on average equity ₹1,126 cr) | ✅ pass |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 19.7% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.433 on average from its trend (trend -38.0% a year) | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
