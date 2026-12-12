# ABSLAMC — Aditya Birla Sun Life AMC Ltd.

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-12*

**Sep 2026: EPS -8.6%, sales +5.0% on the same quarter a year earlier; EPS +17.7% a year over 3 years; return on equity 25.1%.** Does not qualify — fails eps latest, excl one offs, operations, margin steady, pat vs sales, sales growth, group, annual growth.

![quarterly EPS, sales and annual EPS](../charts/ABSLAMC.png)

**The company.** Nifty Total Market member (rank 290). Industry: Asset Management Company (Capital Markets).

## The market cycle, weeding out, and the P/E (§2)

**Neither a growth stock nor a cyclical or turnaround** — EPS compounded +17.7% a year over 3 years — under the 25% of a growth stock.

**Annual growth against its earlier rate:** EPS +24.8% a year from Mar 2023 to Mar 2025, then +4.6% in Mar 2026 — the earlier rate was under 25%: no growth stock's rate to drop from.

**P/E 25.6** — the close of 2026-12-08 (₹876.85) ÷ the EPS of the four quarters to Sep 2026 (₹34.22 with exceptional items taken out; ₹34.15 as reported); in the range at which most of the biggest winners began; a year ago 21.6. The P/E is shown, not judged: "primary consideration should be given to rate of increase of earnings and not P/E".

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹424 cr | +26.6% | 59% | ₹242 cr | +36.0% | ₹8.41 | +36.1% |
| Dec 2024 | ₹445 cr | +30.5% | 62% | ₹224 cr | +7.2% | ₹7.78 | +7.0% |
| Mar 2025 | ₹429 cr | +17.2% | 57% | ₹228 cr | +9.6% | ₹7.91 | +9.4% |
| Jun 2025 | ₹447 cr | +15.5% | 59% | ₹277 cr | +17.4% | ₹9.60 | +17.4% |
| Sep 2025 | ₹461 cr | +8.7% | 61% | ₹241 cr | -0.4% | ₹8.36 | -0.6% |
| Dec 2025 | ₹478 cr | +7.4% | 61% | ₹270 cr | +20.5% | ₹9.33 | +19.9% |
| Mar 2026 | ₹458 cr | +6.8% | 58% | ₹187 cr | -18.0% | ₹6.48 | -18.1% |
| Jun 2026 | ₹463 cr | +3.6% | 56% | ₹309 cr | +11.6% | ₹10.70 | +11.5% |
| Sep 2026 | ₹484 cr | +5.0% | 55% | ₹221 cr | -8.3% | ₹7.64 | -8.6% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹1,202 cr | ₹526 cr | ₹18.27 | +6.4% | 34.8% |
| Mar 2022 | ₹1,405 cr | ₹673 cr | ₹23.36 | +27.9% | 34.5% |
| Mar 2023 | ₹1,349 cr | ₹596 cr | ₹20.71 | -11.3% | 25.3% |
| Mar 2024 | ₹1,636 cr | ₹780 cr | ₹27.09 | +30.8% | 27.4% |
| Mar 2025 | ₹1,982 cr | ₹931 cr | ₹32.26 | +19.1% | 27.0% |
| Mar 2026 | ₹2,056 cr | ₹975 cr | ₹33.76 | +4.6% | 25.1% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 73 days before 2026-12-12 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹7.64 against ₹8.36 in Sep 2025 — -8.6% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: -8.6% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 -18.1%; Jun 2026 +11.5%; Sep 2026 -8.6% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹221 cr against ₹241 cr, per share -8.6% (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹268 cr against ₹283 cr — -5.3%; other income ₹42 cr of a profit before tax of ₹296 cr | ❌ **fail** |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 55% against 61% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 55% against 61% a year earlier — deteriorating | ❌ **fail** |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT -8.3% against sales +5.0% (PAT margin 45.7% against 52.3%) | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 28.9 crore against 28.8 crore a year earlier: +0.3%; EPS -8.6% | ✅ pass |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | Sep 2026 -8.6% against an average of +4.4% over the 3 quarters before (+19.9%, -18.1%, +11.5%) | ❌ **fail** |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹484 cr against ₹461 cr — +5.0% | ❌ **fail** |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | EPS +19.9% → -18.1% → +11.5% → -8.6%; sales +7.4% → +6.8% → +3.6% → +5.0% | ❌ **fail** |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +19.9%; the last two: Jun 2026 +11.5%, Sep 2026 -8.6% | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Asset Management Company: 0 other companies strong now | ❌ **fail** |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹20.71 → Mar 2024 ₹27.09 → Mar 2025 ₹32.26 → Mar 2026 ₹33.76 | ✅ pass |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded +17.7% a year over 3 years (Mar 2023 ₹20.71 → Mar 2026 ₹33.76) | ❌ **fail** |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 25.1% (Mar 2026: profit ₹975 cr on average equity ₹3,884 cr) | ✅ pass |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 25.1% | ✅ pass |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.056 on average from its trend (trend +17.8% a year) | ✅ pass |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | EPS +24.8% a year from Mar 2023 to Mar 2025, then +4.6% in Mar 2026 — the earlier rate was under 25%: no growth stock's rate to drop from | ✅ pass |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | EPS compounded +17.7% a year over 3 years — under the 25% of a growth stock | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
