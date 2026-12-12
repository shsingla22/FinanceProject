# PNB — Punjab National Bank

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-12*

**Sep 2026: EPS +15.0%, revenue +8.5% on the same quarter a year earlier; EPS +73.9% a year over 3 years; return on equity 13.0%.** Does not qualify — fails eps latest, excl one offs, sales growth, eps each year, roe, growth slowing.

**Annual growth slowing (§2, a red flag):** the latest year's growth is half the earlier rate or less.

A bank or finance company: its *revenue*, *financing profit* and *financing margin* are read as sales, operating profit and operating margin.

![quarterly EPS, sales and annual EPS](../charts/PNB.png)

**The company.** Nifty Total Market member (rank 75). Industry: Public Sector Bank (Banks).

## The market cycle, weeding out, and the P/E (§2)

**A growth stock** — EPS compounded +73.9% a year over 3 years; not in a cyclical industry, and no loss turned to profit. "Three of the 4 big market winners were growth stocks."

**Annual growth slowing — a red flag:** EPS +130.0% a year from Mar 2023 to Mar 2025, then -0.5% in Mar 2026 — half the earlier rate or less, and under 25%.

**P/E 7.5** — the close of 2026-12-08 (₹150.10) ÷ the EPS of the four quarters to Sep 2026 (₹19.89); under the 25–50 at which most of the biggest winners began; a year ago 7.8. The P/E is shown, not judged: "primary consideration should be given to rate of increase of earnings and not P/E". **A lower P/E that the earnings explain:** the earnings are decelerating, as at the document's Gillette and Coca-Cola — "so low P/E was justified".

## Quarterly results

| Quarter | Revenue | vs a year earlier | Financing margin | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹30,447 cr | +13.4% | 7% | ₹4,739 cr | +138.1% | ₹4.10 | +126.5% |
| Dec 2024 | ₹31,895 cr | +14.5% | 11% | ₹4,811 cr | +97.1% | ₹4.18 | +89.1% |
| Mar 2025 | ₹32,523 cr | +13.4% | 5% | ₹5,011 cr | +49.0% | ₹4.34 | +42.8% |
| Jun 2025 | ₹32,572 cr | +11.8% | 5% | ₹2,167 cr | -45.7% | ₹1.84 | -49.0% |
| Sep 2025 | ₹32,513 cr | +6.8% | 7% | ₹5,121 cr | +8.1% | ₹4.46 | +8.8% |
| Dec 2025 | ₹32,889 cr | +3.1% | 4% | ₹5,577 cr | +15.9% | ₹4.83 | +15.6% |
| Mar 2026 | ₹32,798 cr | +0.8% | 9% | ₹5,602 cr | +11.8% | ₹4.87 | +12.2% |
| Jun 2026 | ₹33,589 cr | +3.1% | 8% | ₹5,835 cr | +169.3% | ₹5.06 | +175.0% |
| Sep 2026 | ₹35,267 cr | +8.5% | 11% | ₹5,918 cr | +15.6% | ₹5.13 | +15.0% |

## Annual results

| Year | Revenue | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹81,935 cr | ₹2,695 cr | ₹2.45 | +276.9% | 3.3% |
| Mar 2022 | ₹76,242 cr | ₹3,908 cr | ₹3.51 | +43.3% | 4.1% |
| Mar 2023 | ₹86,845 cr | ₹3,359 cr | ₹3.04 | -13.4% | 3.3% |
| Mar 2024 | ₹109,065 cr | ₹9,157 cr | ₹8.27 | +172.0% | 8.5% |
| Mar 2025 | ₹124,010 cr | ₹18,553 cr | ₹16.08 | +94.4% | 15.2% |
| Mar 2026 | ₹130,772 cr | ₹18,467 cr | ₹16.00 | -0.5% | 13.0% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 73 days before 2026-12-12 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹5.13 against ₹4.46 in Sep 2025 — +15.0% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: +15.0% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 +12.2%; Jun 2026 +175.0%; Sep 2026 +15.0% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹5,898 cr against ₹5,125 cr, per share +15.0% (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹3,964 cr against ₹2,356 cr — +68.3%; other income ₹3,524 cr of a profit before tax of ₹7,488 cr | ✅ pass |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 11% against 7% a year earlier | ✅ pass |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 11% against 7% a year earlier | ✅ pass |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT +15.6% against sales +8.5% (PAT margin 16.8% against 15.8%) | ✅ pass |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 1,149.7 crore against 1,149.1 crore a year earlier: +0.1%; EPS +15.0% | ✅ pass |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | Sep 2026 +15.0% against an average of +67.6% over the 3 quarters before (+15.6%, +12.2%, +175.0%) | ❌ **fail** |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹35,267 cr against ₹32,513 cr — +8.5% | ❌ **fail** |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | EPS +15.6% → +12.2% → +175.0% → +15.0%; sales +3.1% → +0.8% → +3.1% → +8.5% | ❌ **fail** |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +15.6%; the last two: Jun 2026 +175.0%, Sep 2026 +15.0% | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Public Sector Bank: 1 other company strong now — MAHABANK (+28.1%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹3.04 → Mar 2024 ₹8.27 → Mar 2025 ₹16.08 → Mar 2026 ₹16.00 | ❌ **fail** |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded +73.9% a year over 3 years (Mar 2023 ₹3.04 → Mar 2026 ₹16.00) | ✅ pass |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 13.0% (Mar 2026: profit ₹18,393 cr on average equity ₹141,556 cr) | ❌ **fail** |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 13.0% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.251 on average from its trend (trend +75.9% a year) | ❌ **fail** |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | EPS +130.0% a year from Mar 2023 to Mar 2025, then -0.5% in Mar 2026 — half the earlier rate or less, and under 25% | ❌ **fail** |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | EPS compounded +73.9% a year over 3 years | ✅ pass |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
