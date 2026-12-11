# OLAELEC — Ola Electric Mobility Ltd.

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-11*

**Sep 2026: EPS a loss now, sales -39.0% on the same quarter a year earlier; EPS — a year over 3 years; return on equity -43.2%.** Does not qualify — fails eps latest, excl one offs, operations, margin steady, pat vs sales, sales growth, eps each year, annual growth, roe.

**A cyclical with the first hint of an earnings slowdown** — where the document says its rallies falter.

![quarterly EPS, sales and annual EPS](../charts/OLAELEC.png)

**The company.** Nifty Total Market member (rank 396). Industry: 2/3 Wheelers (Automobiles).

## The market cycle, weeding out, and the P/E (§2)

**A cyclical stock** — 2/3 Wheelers, one of the industries the document names (steel, chemicals, paper, rubber, autos, machinery). "Rallies in cyclical stocks tend to be more short lived and falter on the first hint of recession or earnings slowdown"; they "usually lack in initial bull market". **The first hint of a slowdown is here:** Sep 2026 EPS a loss now on a year earlier.

**Annual growth against its earlier rate:** a loss in Mar 2023: no earlier growth rate to drop from.

**P/E:** none — a loss over the four quarters to Sep 2026 (EPS ₹-3.67).

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹1,214 cr | +39.1% | -31% | ₹-495 cr | a loss now | ₹-1.10 | a loss now |
| Dec 2024 | ₹1,045 cr | -19.4% | -44% | ₹-564 cr | a loss now | ₹-1.26 | a loss now |
| Mar 2025 | ₹611 cr | -61.8% | -114% | ₹-870 cr | a loss now | ₹-1.94 | a loss now |
| Jun 2025 | ₹828 cr | -49.6% | -29% | ₹-428 cr | a loss now | ₹-0.95 | a loss now |
| Sep 2025 | ₹690 cr | -43.2% | -29% | ₹-418 cr | a loss now | ₹-0.93 | a loss now |
| Dec 2025 | ₹470 cr | -55.0% | -58% | ₹-487 cr | a loss now | ₹-1.08 | a loss now |
| Mar 2026 | ₹265 cr | -56.6% | -106% | ₹-500 cr | a loss now | ₹-1.11 | a loss now |
| Jun 2026 | ₹455 cr | -45.0% | -36% | ₹-336 cr | a loss now | ₹-0.71 | a loss now |
| Sep 2026 | ₹421 cr | -39.0% | -52% | ₹-362 cr | a loss now | ₹-0.77 | a loss now |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹1 cr | ₹-199 cr | ₹-0.53 | — | -10.1% |
| Mar 2022 | ₹373 cr | ₹-784 cr | ₹-2.09 | a loss now | -41.0% |
| Mar 2023 | ₹2,631 cr | ₹-1,472 cr | ₹-3.92 | a loss now | -122.5% |
| Mar 2024 | ₹5,010 cr | ₹-1,584 cr | ₹-4.22 | a loss now | — |
| Mar 2025 | ₹4,514 cr | ₹-2,276 cr | ₹-5.07 | a loss now | -108.7% |
| Mar 2026 | ₹2,253 cr | ₹-1,833 cr | ₹-4.08 | a loss now | -43.2% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 72 days before 2026-12-11 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹-0.77 against ₹-0.93 in Sep 2025 — a loss now | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: a loss now | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 a loss now; Jun 2026 a loss now; Sep 2026 a loss now | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹-362 cr against ₹-418 cr, per share a loss now (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹-218 cr against ₹-203 cr — a loss now; other income ₹27 cr of a profit before tax of ₹-362 cr | ❌ **fail** |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: -52% against -29% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin -52% against -29% a year earlier — deteriorating | ❌ **fail** |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: sales -39.0%; PAT a loss now | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 470.1 crore against 449.5 crore a year earlier: +4.6%; EPS a loss now | ✅ pass |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | a loss in one of the quarters compared: no growth rate to compare | — n/a |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹421 cr against ₹690 cr — -39.0% | ❌ **fail** |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | a loss in a quarter compared: no growth rate | — n/a |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | no earlier growth rate to fall from | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry 2/3 Wheelers: 4 other companies strong now — ATHERENERG (turnaround), BAJAJ-AUTO (+64.5%), TVSMOTOR (+50.2%), HEROMOTOCO (+42.2%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹-3.92 → Mar 2024 ₹-4.22 → Mar 2025 ₹-5.07 → Mar 2026 ₹-4.08 | ❌ **fail** |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | a loss in Mar 2023: no growth rate | ❌ **fail** |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | -43.2% (Mar 2026: profit ₹-1,833 cr on average equity ₹4,247 cr) | ❌ **fail** |
| Annual (§2) | The really superior situations had ROE of 25–50%. | -43.2% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. | a loss in one of the 4 years | ❌ **fail** |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | a loss in Mar 2023: no earlier growth rate to drop from | — n/a |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | a cyclical: 2/3 Wheelers | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
