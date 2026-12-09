# CEATLTD — Ceat Ltd.

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-09*

**Sep 2026: EPS -39.8%, sales +26.2% on the same quarter a year earlier; EPS +55.4% a year over 3 years; return on equity 14.8%.** Does not qualify — fails eps latest, excl one offs, operations, margin steady, pat vs sales, decelerating, eps each year, roe.

![quarterly EPS, sales and annual EPS](../charts/CEATLTD.png)

**The company.** Nifty Total Market member (rank 498). Industry: Tyres & Rubber Products (Auto Components).

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹3,305 cr | +8.3% | 11% | ₹121 cr | -41.8% | ₹30.13 | -41.4% |
| Dec 2024 | ₹3,300 cr | +11.4% | 10% | ₹97 cr | -46.4% | ₹24.01 | -46.5% |
| Mar 2025 | ₹3,421 cr | +14.3% | 11% | ₹99 cr | -2.9% | ₹24.60 | -8.3% |
| Jun 2025 | ₹3,529 cr | +10.5% | 11% | ₹112 cr | -27.3% | ₹27.69 | -27.3% |
| Sep 2025 | ₹3,773 cr | +14.2% | 13% | ₹186 cr | +53.7% | ₹45.98 | +52.6% |
| Dec 2025 | ₹4,157 cr | +26.0% | 14% | ₹155 cr | +59.8% | ₹38.51 | +60.4% |
| Mar 2026 | ₹4,219 cr | +23.3% | 14% | ₹244 cr | +146.5% | ₹60.32 | +145.2% |
| Jun 2026 | ₹4,318 cr | +22.4% | 8% | ₹4 cr | -96.4% | ₹0.99 | -96.4% |
| Sep 2026 | ₹4,762 cr | +26.2% | 10% | ₹112 cr | -39.8% | ₹27.69 | -39.8% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹7,610 cr | ₹432 cr | ₹106.81 | +86.8% | 13.9% |
| Mar 2022 | ₹9,363 cr | ₹71 cr | ₹17.60 | -83.5% | 2.2% |
| Mar 2023 | ₹11,315 cr | ₹182 cr | ₹46.02 | +161.5% | 5.5% |
| Mar 2024 | ₹11,943 cr | ₹635 cr | ₹158.87 | +245.2% | 17.2% |
| Mar 2025 | ₹13,218 cr | ₹471 cr | ₹116.85 | -26.4% | 11.2% |
| Mar 2026 | ₹15,678 cr | ₹697 cr | ₹172.56 | +47.7% | 14.8% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 70 days before 2026-12-09 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹27.69 against ₹45.98 in Sep 2025 — -39.8% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: -39.8% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 +145.2%; Jun 2026 -96.4%; Sep 2026 -39.8% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹121 cr against ₹186 cr, per share -34.9% (exceptional items after tax ₹-9 cr in Sep 2026, ₹0 cr in Sep 2025) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹457 cr against ₹503 cr — -9.1%; other income ₹-8 cr of a profit before tax of ₹169 cr | ❌ **fail** |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 10% against 13% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 10% against 13% a year earlier — deteriorating | ❌ **fail** |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT -39.8% against sales +26.2% (PAT margin 2.4% against 4.9%) | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 4.0 crore against 4.0 crore a year earlier: -0.0%; EPS -39.8% | ✅ pass |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | Sep 2026 -39.8% against an average of +36.4% over the 3 quarters before (+60.4%, +145.2%, -96.4%) | ❌ **fail** |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹4,762 cr against ₹3,773 cr — +26.2% | ✅ pass |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | EPS +60.4% → +145.2% → -96.4% → -39.8%; sales +26.0% → +23.3% → +22.4% → +26.2% | ❌ **fail** |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +145.2%; the last two: Jun 2026 -96.4%, Sep 2026 -39.8% — two quarters of major deceleration | ❌ **fail** |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Tyres & Rubber Products: 1 other company strong now — TVSSRICHAK (+299.9%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹46.02 → Mar 2024 ₹158.87 → Mar 2025 ₹116.85 → Mar 2026 ₹172.56 | ❌ **fail** |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded +55.4% a year over 3 years (Mar 2023 ₹46.02 → Mar 2026 ₹172.56) | ✅ pass |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 14.8% (Mar 2026: profit ₹698 cr on average equity ₹4,707 cr) | ❌ **fail** |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 14.8% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.274 on average from its trend (trend +44.2% a year) | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
