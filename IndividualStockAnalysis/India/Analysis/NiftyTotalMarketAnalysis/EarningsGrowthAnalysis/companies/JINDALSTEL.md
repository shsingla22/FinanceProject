# JINDALSTEL — Jindal Steel Ltd.

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-12*

**Sep 2026: EPS +21.2%, sales +42.7% on the same quarter a year earlier; EPS +2.0% a year over 3 years; return on equity 6.9%.** Does not qualify — fails eps latest, excl one offs, margin steady, pat vs sales, eps each year, annual growth, roe.

![quarterly EPS, sales and annual EPS](../charts/JINDALSTEL.png)

**The company.** Nifty Total Market member (rank 85). Industry: Iron & Steel (Ferrous Metals).

## The market cycle, weeding out, and the P/E (§2)

**A cyclical stock** — Iron & Steel, one of the industries the document names (steel, chemicals, paper, rubber, autos, machinery). "Rallies in cyclical stocks tend to be more short lived and falter on the first hint of recession or earnings slowdown"; they "usually lack in initial bull market". No hint of an earnings slowdown in the latest quarter.

**Annual growth against its earlier rate:** EPS -5.9% a year from Mar 2023 to Mar 2025, then +19.7% in Mar 2026 — the earlier rate was under 25%: no growth stock's rate to drop from.

**P/E 35.1** — the close of 2026-12-11 (₹1,109.00) ÷ the EPS of the four quarters to Sep 2026 (₹31.60 with exceptional items taken out; ₹27.98 as reported); in the range at which most of the biggest winners began; a year ago 28.7. The P/E is shown, not judged: "primary consideration should be given to rate of increase of earnings and not P/E".

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹11,213 cr | -8.5% | 20% | ₹860 cr | -38.1% | ₹8.44 | -37.9% |
| Dec 2024 | ₹11,751 cr | +0.4% | 19% | ₹951 cr | -50.7% | ₹9.32 | -50.7% |
| Mar 2025 | ₹13,183 cr | -2.3% | 17% | ₹-304 cr | -132.6% | ₹-3.33 | -136.3% |
| Jun 2025 | ₹12,294 cr | -9.7% | 24% | ₹1,496 cr | +11.8% | ₹14.65 | +11.5% |
| Sep 2025 | ₹11,686 cr | +4.2% | 18% | ₹635 cr | -26.2% | ₹6.26 | -25.8% |
| Dec 2025 | ₹13,027 cr | +10.9% | 13% | ₹189 cr | -80.1% | ₹1.87 | -79.9% |
| Mar 2026 | ₹16,218 cr | +23.0% | 18% | ₹1,041 cr | a loss a year ago, a profit now | ₹10.24 | a loss a year ago, a profit now |
| Jun 2026 | ₹15,482 cr | +25.9% | 17% | ₹844 cr | -43.6% | ₹8.28 | -43.5% |
| Sep 2026 | ₹16,679 cr | +42.7% | 15% | ₹771 cr | +21.4% | ₹7.59 | +21.2% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹34,579 cr | ₹4,267 cr | ₹35.62 | a loss a year ago, a profit now | 11.4% |
| Mar 2022 | ₹51,166 cr | ₹6,766 cr | ₹56.40 | +58.3% | 17.1% |
| Mar 2023 | ₹53,212 cr | ₹3,974 cr | ₹31.11 | -44.8% | 8.5% |
| Mar 2024 | ₹50,354 cr | ₹5,943 cr | ₹58.21 | +87.1% | 14.3% |
| Mar 2025 | ₹49,765 cr | ₹2,846 cr | ₹27.57 | -52.6% | 6.1% |
| Mar 2026 | ₹53,225 cr | ₹3,361 cr | ₹33.01 | +19.7% | 6.9% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 73 days before 2026-12-12 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹7.59 against ₹6.26 in Sep 2025 — +21.2% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: +21.2% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 a loss a year ago, a profit now; Jun 2026 -43.5%; Sep 2026 +21.2% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹774 cr against ₹638 cr, per share +21.2% (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹2,571 cr against ₹2,081 cr — +23.5%; other income ₹25 cr of a profit before tax of ₹1,084 cr | ✅ pass |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 15% against 18% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 15% against 18% a year earlier — deteriorating | ❌ **fail** |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT +21.4% against sales +42.7% (PAT margin 4.6% against 5.4%) | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 102.0 crore against 101.9 crore a year earlier: +0.1%; EPS +21.2% | ✅ pass |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | a loss in one of the quarters compared: no growth rate to compare | — n/a |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹16,679 cr against ₹11,686 cr — +42.7% | ✅ pass |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | a loss in a quarter compared: no growth rate | — n/a |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +11.5%; the last two: Jun 2026 -43.5%, Sep 2026 +21.2% | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Iron & Steel: 3 other companies strong now — JSWSTEEL (+225.2%), JAIBALAJI (+193.1%), SANDUMA (+87.7%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹31.11 → Mar 2024 ₹58.21 → Mar 2025 ₹27.57 → Mar 2026 ₹33.01 | ❌ **fail** |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded +2.0% a year over 3 years (Mar 2023 ₹31.11 → Mar 2026 ₹33.01) | ❌ **fail** |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 6.9% (Mar 2026: profit ₹3,367 cr on average equity ₹49,042 cr) | ❌ **fail** |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 6.9% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.230 on average from its trend (trend -5.5% a year) | ❌ **fail** |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | EPS -5.9% a year from Mar 2023 to Mar 2025, then +19.7% in Mar 2026 — the earlier rate was under 25%: no growth stock's rate to drop from | ✅ pass |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | a cyclical: Iron & Steel | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
