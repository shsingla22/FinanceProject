# TSFINV — TSF Investments Ltd.

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-12*

**Sep 2026: EPS +49.3%, sales +26.8% on the same quarter a year earlier; EPS +30.0% a year over 3 years; return on equity 9.0%.** Does not qualify — fails eps each year, roe.

![quarterly EPS, sales and annual EPS](../charts/TSFINV.png)

**The company.** Nifty Total Market member (rank 575). Industry: Investment Company (Finance).

## The market cycle, weeding out, and the P/E (§2)

**A growth stock** — EPS compounded +30.0% a year over 3 years; not in a cyclical industry, and no loss turned to profit. "Three of the 4 big market winners were growth stocks."

**Annual growth against its earlier rate:** EPS +31.7% a year from Mar 2023 to Mar 2025, then +26.6% in Mar 2026.

**P/E 18.6** — the close of 2026-12-11 (₹450.05) ÷ the EPS of the four quarters to Sep 2026 (₹24.14); under the 25–50 at which most of the biggest winners began; a year ago 21.8. The P/E is shown, not judged: "primary consideration should be given to rate of increase of earnings and not P/E".

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹30 cr | +25.0% | 70% | ₹89 cr | -2.2% | ₹4.00 | -2.0% |
| Dec 2024 | ₹33 cr | +32.0% | 72% | ₹106 cr | +3.9% | ₹4.76 | +3.3% |
| Mar 2025 | ₹49 cr | -77.5% | 76% | ₹107 cr | -60.2% | ₹4.82 | -60.3% |
| Jun 2025 | ₹179 cr | +316.3% | 26% | ₹158 cr | +43.6% | ₹7.13 | +43.5% |
| Sep 2025 | ₹250 cr | +733.3% | 20% | ₹103 cr | +15.7% | ₹4.52 | +13.0% |
| Dec 2025 | ₹258 cr | +681.8% | 19% | ₹105 cr | -0.9% | ₹4.64 | -2.5% |
| Mar 2026 | ₹298 cr | +508.2% | 19% | ₹164 cr | +53.3% | ₹7.25 | +50.4% |
| Jun 2026 | ₹306 cr | +70.9% | 23% | ₹125 cr | -20.9% | ₹5.50 | -22.9% |
| Sep 2026 | ₹317 cr | +26.8% | 21% | ₹153 cr | +48.5% | ₹6.75 | +49.3% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹59 cr | ₹74 cr | ₹4.35 | -5.4% | 3.7% |
| Mar 2022 | ₹85 cr | ₹161 cr | ₹7.35 | +69.0% | 6.3% |
| Mar 2023 | ₹91 cr | ₹238 cr | ₹10.70 | +45.6% | 7.2% |
| Mar 2024 | ₹291 cr | ₹533 cr | ₹24.00 | +124.3% | 12.7% |
| Mar 2025 | ₹155 cr | ₹412 cr | ₹18.55 | -22.7% | 7.9% |
| Mar 2026 | ₹1,027 cr | ₹530 cr | ₹23.49 | +26.6% | 9.0% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 73 days before 2026-12-12 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹6.75 against ₹4.52 in Sep 2025 — +49.3% | ✅ pass |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: +49.3% | ✅ pass |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 +50.4%; Jun 2026 -22.9%; Sep 2026 +49.3% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹150 cr against ₹100 cr, per share +49.3% (no exceptional items in either quarter) | ✅ pass |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹68 cr against ₹50 cr — +36.0%; other income ₹3 cr of a profit before tax of ₹61 cr | ✅ pass |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 21% against 20% a year earlier | ✅ pass |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 21% against 20% a year earlier | ✅ pass |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT +48.5% against sales +26.8% (PAT margin 48.3% against 41.2%) | ✅ pass |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 22.2 crore against 22.1 crore a year earlier: +0.4%; EPS +49.3% | ✅ pass |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | Sep 2026 +49.3% against an average of +8.3% over the 3 quarters before (-2.5%, +50.4%, -22.9%) | ✅ pass |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹317 cr against ₹250 cr — +26.8% | ✅ pass |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | EPS -2.5% → +50.4% → -22.9% → +49.3%; sales +681.8% → +508.2% → +70.9% → +26.8% | ❌ **fail** |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +50.4%; the last two: Jun 2026 -22.9%, Sep 2026 +49.3% — the earlier quarter decelerated, the latest did not | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Investment Company: 6 other companies strong now — PILANIINVS (+781.6%), SCILAL (+177.8%), NSIL (+112.9%), JSWHL (+94.8%), TVSHLTD (+43.3%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹10.70 → Mar 2024 ₹24.00 → Mar 2025 ₹18.55 → Mar 2026 ₹23.49 | ❌ **fail** |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded +30.0% a year over 3 years (Mar 2023 ₹10.70 → Mar 2026 ₹23.49) | ✅ pass |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 9.0% (Mar 2026: profit ₹522 cr on average equity ₹5,820 cr) | ❌ **fail** |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 9.0% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.188 on average from its trend (trend +23.4% a year) | ❌ **fail** |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | EPS +31.7% a year from Mar 2023 to Mar 2025, then +26.6% in Mar 2026 | ✅ pass |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | EPS compounded +30.0% a year over 3 years | ✅ pass |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
