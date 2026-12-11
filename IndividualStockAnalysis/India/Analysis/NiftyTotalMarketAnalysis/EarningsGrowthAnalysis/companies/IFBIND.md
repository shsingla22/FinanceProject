# IFBIND — IFB Industries Ltd.

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-11*

**Sep 2026: EPS -24.5%, sales +15.0% on the same quarter a year earlier; EPS +112.5% a year over 3 years; return on equity 15.7%.** Does not qualify — fails eps latest, excl one offs, operations, margin steady, pat vs sales, sales growth, roe, growth slowing.

**One quarter of major deceleration** (the latest): the document waits for a second before turning negative.

**Annual growth slowing (§2, a red flag):** the latest year's growth is half the earlier rate or less.

![quarterly EPS, sales and annual EPS](../charts/IFBIND.png)

**The company.** Nifty Total Market member (rank 837). Industry: Household Appliances (Consumer Durables).

## The market cycle, weeding out, and the P/E (§2)

**A growth stock** — EPS compounded +112.5% a year over 3 years; not in a cyclical industry, and no loss turned to profit. "Three of the 4 big market winners were growth stocks."

**Annual growth slowing — a red flag:** EPS +182.0% a year from Mar 2023 to Mar 2025, then +20.7% in Mar 2026 — half the earlier rate or less, and under 25%.

**P/E 29.8** — the close of 2026-12-08 (₹1,161.60) ÷ the EPS of the four quarters to Sep 2026 (₹39.02 with exceptional items taken out; ₹36.52 as reported); in the range at which most of the biggest winners began; a year ago 51.2. The P/E is shown, not judged: "primary consideration should be given to rate of increase of earnings and not P/E". **A lower P/E that the earnings explain:** the earnings are decelerating, as at the document's Gillette and Coca-Cola — "so low P/E was justified".

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹1,219 cr | +10.7% | 5% | ₹31 cr | +40.9% | ₹7.75 | +46.0% |
| Dec 2024 | ₹1,270 cr | +9.4% | 7% | ₹31 cr | +82.4% | ₹7.67 | +78.0% |
| Mar 2025 | ₹1,334 cr | +22.4% | 4% | ₹19 cr | +58.3% | ₹4.66 | +57.4% |
| Jun 2025 | ₹1,338 cr | +5.4% | 5% | ₹26 cr | -31.6% | ₹6.46 | -30.2% |
| Sep 2025 | ₹1,370 cr | +12.4% | 7% | ₹51 cr | +64.5% | ₹12.53 | +61.7% |
| Dec 2025 | ₹1,413 cr | +11.3% | 5% | ₹24 cr | -22.6% | ₹5.91 | -22.9% |
| Mar 2026 | ₹1,498 cr | +12.3% | 5% | ₹43 cr | +126.3% | ₹10.53 | +126.0% |
| Jun 2026 | ₹1,585 cr | +18.5% | 6% | ₹43 cr | +65.4% | ₹10.62 | +64.4% |
| Sep 2026 | ₹1,576 cr | +15.0% | 5% | ₹38 cr | -25.5% | ₹9.46 | -24.5% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹2,801 cr | ₹64 cr | ₹15.82 | +134.0% | 9.5% |
| Mar 2022 | ₹3,415 cr | ₹-48 cr | ₹-11.89 | -175.2% | -7.1% |
| Mar 2023 | ₹4,195 cr | ₹15 cr | ₹3.69 | a loss a year ago, a profit now | 2.3% |
| Mar 2024 | ₹4,438 cr | ₹50 cr | ₹12.43 | +236.9% | 7.2% |
| Mar 2025 | ₹5,092 cr | ₹119 cr | ₹29.35 | +136.1% | 15.3% |
| Mar 2026 | ₹5,619 cr | ₹144 cr | ₹35.43 | +20.7% | 15.7% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 72 days before 2026-12-11 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹9.46 against ₹12.53 in Sep 2025 — -24.5% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: -24.5% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 +126.0%; Jun 2026 +64.4%; Sep 2026 -24.5% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹38 cr against ₹51 cr, per share -24.5% (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹84 cr against ₹98 cr — -14.3%; other income ₹7 cr of a profit before tax of ₹54 cr | ❌ **fail** |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 5% against 7% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 5% against 7% a year earlier — deteriorating | ❌ **fail** |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT -25.5% against sales +15.0% (PAT margin 2.4% against 3.7%) | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 4.1 crore against 4.1 crore a year earlier: -0.0%; EPS -24.5% | ✅ pass |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | Sep 2026 -24.5% against an average of +55.8% over the 3 quarters before (-22.9%, +126.0%, +64.4%) | ❌ **fail** |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹1,576 cr against ₹1,370 cr — +15.0% | ❌ **fail** |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | EPS -22.9% → +126.0% → +64.4% → -24.5%; sales +11.3% → +12.3% → +18.5% → +15.0% | ❌ **fail** |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +126.0%; the last two: Jun 2026 +64.4%, Sep 2026 -24.5% — one quarter of major deceleration (the latest): wait for the next | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Household Appliances: 6 other companies strong now — ORIENTELEC (+122.8%), TTKPRESTIG (+72.9%), VGUARD (+70.7%), SYMPHONY (+40.7%), STOVEKRAFT (+36.6%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹3.69 → Mar 2024 ₹12.43 → Mar 2025 ₹29.35 → Mar 2026 ₹35.43 | ✅ pass |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded +112.5% a year over 3 years (Mar 2023 ₹3.69 → Mar 2026 ₹35.43) | ✅ pass |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 15.7% (Mar 2026: profit ₹144 cr on average equity ₹918 cr) | ❌ **fail** |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 15.7% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.257 on average from its trend (trend +114.8% a year) | ❌ **fail** |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | EPS +182.0% a year from Mar 2023 to Mar 2025, then +20.7% in Mar 2026 — half the earlier rate or less, and under 25% | ❌ **fail** |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | EPS compounded +112.5% a year over 3 years | ✅ pass |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
