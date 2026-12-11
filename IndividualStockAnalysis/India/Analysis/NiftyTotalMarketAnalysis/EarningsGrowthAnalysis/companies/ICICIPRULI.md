# ICICIPRULI — ICICI Prudential Life Insurance Company Ltd.

*Earnings-growth skill · results to Sep 2026 (standalone figures) · as of 2026-12-11*

**Sep 2026: EPS +24.6%, sales +0.8% on the same quarter a year earlier; EPS +25.2% a year over 3 years; return on equity 10.1%.** Does not qualify — fails eps latest, excl one offs, sales growth, group, roe.

**One quarter of major deceleration** (the latest): the document waits for a second before turning negative.

![quarterly EPS, sales and annual EPS](../charts/ICICIPRULI.png)

**The company.** Nifty Total Market member (rank 166). Industry: Life Insurance (Insurance).

## The market cycle, weeding out, and the P/E (§2)

**A growth stock** — EPS compounded +25.2% a year over 3 years; not in a cyclical industry, and no loss turned to profit. "Three of the 4 big market winners were growth stocks."

**Annual growth against its earlier rate:** EPS +20.5% a year from Mar 2023 to Mar 2025, then +35.2% in Mar 2026 — the earlier rate was under 25%: no growth stock's rate to drop from.

**P/E 38.5** — the close of 2026-12-08 (₹467.00) ÷ the EPS of the four quarters to Sep 2026 (₹12.14); in the range at which most of the biggest winners began; a year ago 70.0. The P/E is shown, not judged: "primary consideration should be given to rate of increase of earnings and not P/E". **A lower P/E that the earnings explain:** the earnings are decelerating, as at the document's Gillette and Coca-Cola — "so low P/E was justified".

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹25,157 cr | +44.7% | 1% | ₹252 cr | +3.3% | ₹1.74 | +2.4% |
| Dec 2024 | ₹4,536 cr | -82.8% | 6% | ₹326 cr | +43.6% | ₹2.25 | +42.4% |
| Mar 2025 | ₹15,687 cr | -30.2% | 3% | ₹386 cr | +121.8% | ₹2.67 | +120.7% |
| Jun 2025 | ₹25,400 cr | +0.0% | 1% | ₹302 cr | +34.2% | ₹2.09 | +34.0% |
| Sep 2025 | ₹11,935 cr | -52.6% | -0% | ₹299 cr | +18.7% | ₹2.07 | +19.0% |
| Dec 2025 | ₹22,833 cr | +403.4% | 3% | ₹390 cr | +19.6% | ₹2.70 | +20.0% |
| Mar 2026 | ₹3,299 cr | -79.0% | -19% | ₹609 cr | +57.8% | ₹4.20 | +57.3% |
| Jun 2026 | ₹28,513 cr | +12.3% | 1% | ₹386 cr | +27.8% | ₹2.66 | +27.3% |
| Sep 2026 | ₹12,031 cr | +0.8% | 3% | ₹374 cr | +25.1% | ₹2.58 | +24.6% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹83,182 cr | ₹956 cr | ₹6.66 | -10.4% | 11.7% |
| Mar 2022 | ₹63,564 cr | ₹759 cr | ₹5.28 | -20.7% | 8.3% |
| Mar 2023 | ₹50,478 cr | ₹813 cr | ₹5.65 | +7.0% | 8.4% |
| Mar 2024 | ₹89,683 cr | ₹851 cr | ₹5.90 | +4.4% | 6.5% |
| Mar 2025 | ₹70,778 cr | ₹1,186 cr | ₹8.20 | +39.0% | 7.3% |
| Mar 2026 | ₹63,357 cr | ₹1,608 cr | ₹11.09 | +35.2% | 10.1% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 72 days before 2026-12-11 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹2.58 against ₹2.07 in Sep 2025 — +24.6% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: +24.6% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 +57.3%; Jun 2026 +27.3%; Sep 2026 +24.6% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹374 cr against ₹299 cr, per share +24.6% (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹382 cr against ₹-6 cr — a loss a year ago, a profit now; other income ₹64 cr of a profit before tax of ₹446 cr | ✅ pass |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 3% against -0% a year earlier | ✅ pass |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 3% against -0% a year earlier | ✅ pass |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT +25.1% against sales +0.8% (PAT margin 3.1% against 2.5%) | ✅ pass |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 145.0 crore against 144.4 crore a year earlier: +0.4%; EPS +24.6% | ✅ pass |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | Sep 2026 +24.6% against an average of +34.9% over the 3 quarters before (+20.0%, +57.3%, +27.3%) | ❌ **fail** |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹12,031 cr against ₹11,935 cr — +0.8% | ❌ **fail** |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | EPS +20.0% → +57.3% → +27.3% → +24.6%; sales +403.4% → -79.0% → +12.3% → +0.8% | ❌ **fail** |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +57.3%; the last two: Jun 2026 +27.3%, Sep 2026 +24.6% — one quarter of major deceleration (the latest): wait for the next | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Life Insurance: 0 other companies strong now | ❌ **fail** |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹5.65 → Mar 2024 ₹5.90 → Mar 2025 ₹8.20 → Mar 2026 ₹11.09 | ✅ pass |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded +25.2% a year over 3 years (Mar 2023 ₹5.65 → Mar 2026 ₹11.09) | ✅ pass |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 10.1% (Mar 2026: profit ₹1,608 cr on average equity ₹15,938 cr) | ❌ **fail** |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 10.1% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.065 on average from its trend (trend +26.5% a year) | ✅ pass |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | EPS +20.5% a year from Mar 2023 to Mar 2025, then +35.2% in Mar 2026 — the earlier rate was under 25%: no growth stock's rate to drop from | ✅ pass |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | EPS compounded +25.2% a year over 3 years | ✅ pass |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
