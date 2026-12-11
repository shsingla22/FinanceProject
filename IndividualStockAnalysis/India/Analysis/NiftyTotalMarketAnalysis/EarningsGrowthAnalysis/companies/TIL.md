# TIL — TIL LTD

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-11*

**Sep 2026: EPS a loss now, sales +146.5% on the same quarter a year earlier; EPS — a year over 3 years; return on equity -32.0%.** Does not qualify — fails eps latest, excl one offs, pat vs sales, group, eps each year, annual growth, roe.

**A cyclical with the first hint of an earnings slowdown** — where the document says its rallies falter.

![quarterly EPS, sales and annual EPS](../charts/TIL.png)

**The company.** Not in the Nifty Total Market: one of the 1,250 largest listed companies by market value (rank 1175). Industry: Construction Vehicles (Agricultural, Commercial & Construction Vehicles).

## The market cycle, weeding out, and the P/E (§2)

**A cyclical stock** — Construction Vehicles, one of the industries the document names (steel, chemicals, paper, rubber, autos, machinery). "Rallies in cyclical stocks tend to be more short lived and falter on the first hint of recession or earnings slowdown"; they "usually lack in initial bull market". **The first hint of a slowdown is here:** Sep 2026 EPS a loss now on a year earlier.

**Annual growth against its earlier rate:** a loss in Mar 2023: no earlier growth rate to drop from.

**P/E:** none — a loss over the four quarters to Sep 2026 (EPS ₹-2.51).

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹68 cr | +238.9% | 4% | ₹-2 cr | a loss now | ₹-0.32 | a loss now |
| Dec 2024 | ₹79 cr | +556.2% | 3% | ₹-4 cr | -103.5% | ₹-0.55 | -101.9% |
| Mar 2025 | ₹102 cr | +223.0% | 12% | ₹10 cr | -94.2% | ₹1.44 | -94.2% |
| Jun 2025 | ₹63 cr | -6.1% | -11% | ₹-6 cr | a loss now | ₹-0.92 | a loss now |
| Sep 2025 | ₹78 cr | +15.7% | 0% | ₹-8 cr | a loss now | ₹-1.14 | a loss now |
| Dec 2025 | ₹73 cr | -7.5% | 2% | ₹-7 cr | a loss now | ₹-1.01 | a loss now |
| Mar 2026 | ₹109 cr | +7.2% | 9% | ₹-10 cr | -202.2% | ₹-1.39 | -196.5% |
| Jun 2026 | ₹117 cr | +86.2% | 7% | ₹-5 cr | a loss now | ₹-0.76 | a loss now |
| Sep 2026 | ₹193 cr | +146.5% | 6% | ₹-1 cr | a loss now | ₹-0.18 | a loss now |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹313 cr | ₹-68 cr | ₹-18.56 | a loss now | -25.7% |
| Mar 2022 | ₹66 cr | ₹-431 cr | ₹-116.85 | a loss now | -2972.4% |
| Mar 2023 | ₹44 cr | ₹-91 cr | ₹-24.67 | a loss now | — |
| Mar 2024 | ₹67 cr | ₹254 cr | ₹37.45 | a loss a year ago, a profit now | — |
| Mar 2025 | ₹315 cr | ₹3 cr | ₹0.42 | -98.9% | 5.2% |
| Mar 2026 | ₹323 cr | ₹-31 cr | ₹-4.30 | -1123.8% | -32.0% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 72 days before 2026-12-11 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹-0.18 against ₹-1.14 in Sep 2025 — a loss now | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: a loss now | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 -196.5%; Jun 2026 a loss now; Sep 2026 a loss now | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹-1 cr against ₹-8 cr, per share a loss now (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹13 cr against ₹0 cr — +15537.5%; other income ₹5 cr of a profit before tax of ₹-1 cr | ✅ pass |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 6% against 0% a year earlier | ✅ pass |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 6% against 0% a year earlier | ✅ pass |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: sales +146.5%; PAT a loss now | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | the share count cannot be read closely enough (a quarterly profit under ₹20 crore, or a loss) | — n/a |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | a loss in one of the quarters compared: no growth rate to compare | — n/a |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹193 cr against ₹78 cr — +146.5% | ✅ pass |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | a loss in a quarter compared: no growth rate | — n/a |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | no earlier growth rate to fall from | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Construction Vehicles: 0 other companies strong now | ❌ **fail** |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹-24.67 → Mar 2024 ₹37.45 → Mar 2025 ₹0.42 → Mar 2026 ₹-4.30 | ❌ **fail** |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | a loss in Mar 2023: no growth rate | ❌ **fail** |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | -32.0% (Mar 2026: profit ₹-31 cr on average equity ₹97 cr) | ❌ **fail** |
| Annual (§2) | The really superior situations had ROE of 25–50%. | -32.0% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. | a loss in one of the 4 years | ❌ **fail** |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | a loss in Mar 2023: no earlier growth rate to drop from | — n/a |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | a cyclical: Construction Vehicles | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
