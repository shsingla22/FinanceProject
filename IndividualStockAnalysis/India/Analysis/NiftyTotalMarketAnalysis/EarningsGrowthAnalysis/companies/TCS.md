# TCS — Tata Consultancy Services Ltd.

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-09*

**Sep 2026: EPS +15.0%, sales +11.2% on the same quarter a year earlier; EPS +5.7% a year over 3 years; return on equity 48.7%.** Does not qualify — fails eps latest, excl one offs, sales growth, annual growth.

![quarterly EPS, sales and annual EPS](../charts/TCS.png)

**The company.** Nifty Total Market member (rank 6). Industry: Computers - Software & Consulting (IT - Software).

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹64,259 cr | +7.7% | 26% | ₹11,955 cr | +5.1% | ₹32.92 | +6.2% |
| Dec 2024 | ₹63,973 cr | +5.6% | 27% | ₹12,444 cr | +12.1% | ₹34.22 | +12.0% |
| Mar 2025 | ₹64,479 cr | +5.3% | 26% | ₹12,293 cr | -1.7% | ₹33.79 | -1.7% |
| Jun 2025 | ₹63,437 cr | +1.3% | 27% | ₹12,819 cr | +5.9% | ₹35.27 | +6.0% |
| Sep 2025 | ₹65,799 cr | +2.4% | 27% | ₹12,131 cr | +1.5% | ₹33.37 | +1.4% |
| Dec 2025 | ₹67,087 cr | +4.9% | 27% | ₹10,720 cr | -13.9% | ₹29.45 | -13.9% |
| Mar 2026 | ₹70,698 cr | +9.6% | 27% | ₹13,784 cr | +12.1% | ₹37.92 | +12.2% |
| Jun 2026 | ₹72,275 cr | +13.9% | 26% | ₹13,420 cr | +4.7% | ₹36.90 | +4.6% |
| Sep 2026 | ₹73,188 cr | +11.2% | 26% | ₹13,934 cr | +14.9% | ₹38.37 | +15.0% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹164,177 cr | ₹32,562 cr | ₹87.67 | +1.7% | 38.0% |
| Mar 2022 | ₹191,754 cr | ₹38,449 cr | ₹104.75 | +19.5% | 43.7% |
| Mar 2023 | ₹225,458 cr | ₹42,303 cr | ₹115.19 | +10.0% | 46.9% |
| Mar 2024 | ₹240,893 cr | ₹46,099 cr | ₹126.88 | +10.1% | 50.8% |
| Mar 2025 | ₹255,324 cr | ₹48,797 cr | ₹134.20 | +5.8% | 52.4% |
| Mar 2026 | ₹267,021 cr | ₹49,454 cr | ₹136.01 | +1.3% | 48.7% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 70 days before 2026-12-09 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹38.37 against ₹33.37 in Sep 2025 — +15.0% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: +15.0% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 +12.2%; Jun 2026 +4.6%; Sep 2026 +15.0% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹13,884 cr against ₹12,930 cr, per share +7.4% (exceptional items after tax ₹0 cr in Sep 2026, ₹-855 cr in Sep 2025) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹18,815 cr against ₹17,978 cr — +4.7%; other income ₹1,337 cr of a profit before tax of ₹18,638 cr | ✅ pass |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 26% against 27% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 26% against 27% a year earlier | ✅ pass |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT +14.9% against sales +11.2% (PAT margin 19.0% against 18.4%) | ✅ pass |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 361.8 crore against 361.9 crore a year earlier: -0.0%; EPS +15.0% | ✅ pass |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | Sep 2026 +15.0% against an average of +1.0% over the 3 quarters before (-13.9%, +12.2%, +4.6%) | ✅ pass |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹73,188 cr against ₹65,799 cr — +11.2% | ❌ **fail** |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | EPS -13.9% → +12.2% → +4.6% → +15.0%; sales +4.9% → +9.6% → +13.9% → +11.2% | ❌ **fail** |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +12.2%; the last two: Jun 2026 +4.6%, Sep 2026 +15.0% | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Computers - Software & Consulting: 1 other company strong now — RATEGAIN (+45.8%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹115.19 → Mar 2024 ₹126.88 → Mar 2025 ₹134.20 → Mar 2026 ₹136.01 | ✅ pass |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded +5.7% a year over 3 years (Mar 2023 ₹115.19 → Mar 2026 ₹136.01) | ❌ **fail** |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 48.7% (Mar 2026: profit ₹49,210 cr on average equity ₹100,998 cr) | ✅ pass |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 48.7% | ✅ pass |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.021 on average from its trend (trend +5.7% a year) | ✅ pass |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
