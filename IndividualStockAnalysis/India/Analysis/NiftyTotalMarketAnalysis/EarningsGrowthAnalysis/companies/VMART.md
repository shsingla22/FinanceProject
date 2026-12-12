# VMART — V-Mart Retail Ltd.

*Earnings-growth skill · results to Sep 2026 (standalone figures) · as of 2026-12-12*

**Sep 2026: EPS a loss now, sales +18.1% on the same quarter a year earlier; EPS — a year over 3 years; return on equity 14.1%.** Does not qualify — fails eps latest, excl one offs, pat vs sales, sales growth, group, eps each year, roe.

**One quarter of major deceleration** (the latest): the document waits for a second before turning negative.

![quarterly EPS, sales and annual EPS](../charts/VMART.png)

**The company.** Nifty Total Market member (rank 762). Industry: Diversified Retail (Retailing).

## The market cycle, weeding out, and the P/E (§2)

**A turnaround** — a loss in Mar 2024, a profit in Mar 2026. "One in four [of the big winners] was a cyclical or turnaround."

**Annual growth against its earlier rate:** a loss in Mar 2023: no earlier growth rate to drop from.

**P/E 47.3** — the close of 2026-12-11 (₹781.30) ÷ the EPS of the four quarters to Sep 2026 (₹16.50 with exceptional items taken out; ₹16.38 as reported); in the range at which most of the biggest winners began; a year ago 58.6. The P/E is shown, not judged: "primary consideration should be given to rate of increase of earnings and not P/E". **A lower P/E that the earnings explain:** the earnings are decelerating, as at the document's Gillette and Coca-Cola — "so low P/E was justified".

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹661 cr | +20.4% | 6% | ₹-57 cr | a loss now | ₹-7.14 | a loss now |
| Dec 2024 | ₹1,027 cr | +15.5% | 17% | ₹72 cr | +157.1% | ₹9.04 | +153.2% |
| Mar 2025 | ₹780 cr | +16.6% | 9% | ₹19 cr | a loss a year ago, a profit now | ₹2.34 | a loss a year ago, a profit now |
| Jun 2025 | ₹885 cr | +12.6% | 14% | ₹34 cr | +183.3% | ₹4.23 | +176.5% |
| Sep 2025 | ₹807 cr | +22.1% | 9% | ₹-9 cr | a loss now | ₹-1.12 | a loss now |
| Dec 2025 | ₹1,126 cr | +9.6% | 19% | ₹88 cr | +22.2% | ₹11.08 | +22.6% |
| Mar 2026 | ₹971 cr | +24.5% | 11% | ₹11 cr | -42.1% | ₹1.42 | -39.3% |
| Jun 2026 | ₹1,089 cr | +23.1% | 15% | ₹47 cr | +38.2% | ₹5.93 | +40.2% |
| Sep 2026 | ₹953 cr | +18.1% | 9% | ₹-16 cr | a loss now | ₹-2.05 | a loss now |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹1,075 cr | ₹-6 cr | ₹-0.79 | -111.6% | -0.9% |
| Mar 2022 | ₹1,666 cr | ₹12 cr | ₹1.47 | a loss a year ago, a profit now | 1.4% |
| Mar 2023 | ₹2,465 cr | ₹-8 cr | ₹-0.99 | -167.3% | -0.9% |
| Mar 2024 | ₹2,786 cr | ₹-97 cr | ₹-12.23 | a loss now | -12.2% |
| Mar 2025 | ₹3,254 cr | ₹46 cr | ₹5.78 | a loss a year ago, a profit now | 5.9% |
| Mar 2026 | ₹3,789 cr | ₹124 cr | ₹15.61 | +170.1% | 14.1% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 73 days before 2026-12-12 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹-2.05 against ₹-1.12 in Sep 2025 — a loss now | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: a loss now | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 -39.3%; Jun 2026 +40.2%; Sep 2026 a loss now | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹-16 cr against ₹-9 cr, per share a loss now (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹86 cr against ₹72 cr — +19.4%; other income ₹3 cr of a profit before tax of ₹-21 cr | ✅ pass |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 9% against 9% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 9% against 9% a year earlier | ✅ pass |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: sales +18.1%; PAT a loss now | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | the share count cannot be read closely enough (a quarterly profit under ₹20 crore, or a loss) | — n/a |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | a loss in one of the quarters compared: no growth rate to compare | — n/a |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹953 cr against ₹807 cr — +18.1% | ❌ **fail** |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | a loss in a quarter compared: no growth rate | — n/a |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +176.5%; the last two: Jun 2026 +40.2%, Sep 2026 a loss now — one quarter of major deceleration (the latest): wait for the next | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Diversified Retail: 0 other companies strong now | ❌ **fail** |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹-0.99 → Mar 2024 ₹-12.23 → Mar 2025 ₹5.78 → Mar 2026 ₹15.61 | ❌ **fail** |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | a loss in Mar 2023: no growth rate | — n/a |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 14.1% (Mar 2026: profit ₹124 cr on average equity ₹880 cr) | ❌ **fail** |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 14.1% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. | a loss in one of the 4 years | ❌ **fail** |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | a loss in Mar 2023: no earlier growth rate to drop from | — n/a |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | a turnaround: a loss in Mar 2024, a profit in Mar 2026 | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
