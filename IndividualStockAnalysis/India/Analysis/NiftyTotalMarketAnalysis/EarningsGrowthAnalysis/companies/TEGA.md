# TEGA — Tega Industries Ltd.

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-12*

**Sep 2026: EPS -215.9%, sales +950.4% on the same quarter a year earlier; EPS -11.9% a year over 3 years; return on equity 6.0%.** Does not qualify — fails eps latest, excl one offs, margin steady, pat vs sales, decelerating, eps each year, annual growth, roe.

**A cyclical with the first hint of an earnings slowdown** — where the document says its rallies falter.

![quarterly EPS, sales and annual EPS](../charts/TEGA.png)

**The company.** Nifty Total Market member (rank 435). Industry: Industrial Products (Industrial Manufacturing).

## The market cycle, weeding out, and the P/E (§2)

**A cyclical stock** — Industrial Products, one of the industries the document names (steel, chemicals, paper, rubber, autos, machinery). "Rallies in cyclical stocks tend to be more short lived and falter on the first hint of recession or earnings slowdown"; they "usually lack in initial bull market". **The first hint of a slowdown is here:** Sep 2026 EPS -215.9% on a year earlier.

**Annual growth against its earlier rate:** EPS +4.2% a year from Mar 2023 to Mar 2025, then -36.9% in Mar 2026 — the earlier rate was under 25%: no growth stock's rate to drop from.

**P/E:** none — a loss over the four quarters to Sep 2026 (EPS ₹-13.93).

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹353 cr | -6.4% | 10% | ₹7 cr | -85.1% | ₹1.09 | -84.7% |
| Dec 2024 | ₹409 cr | +20.3% | 22% | ₹54 cr | +50.0% | ₹8.15 | +52.1% |
| Mar 2025 | ₹536 cr | +5.7% | 28% | ₹102 cr | +14.6% | ₹15.32 | +13.9% |
| Jun 2025 | ₹356 cr | +4.7% | 16% | ₹35 cr | -5.4% | ₹5.31 | -3.8% |
| Sep 2025 | ₹405 cr | +14.7% | 17% | ₹45 cr | +542.9% | ₹6.75 | +519.3% |
| Dec 2025 | ₹404 cr | -1.2% | 11% | ₹20 cr | -63.0% | ₹2.62 | -67.9% |
| Mar 2026 | ₹527 cr | -1.7% | 11% | ₹43 cr | -57.8% | ₹5.68 | -62.9% |
| Jun 2026 | ₹1,723 cr | +384.0% | 3% | ₹-108 cr | -408.6% | ₹-14.41 | -371.4% |
| Sep 2026 | ₹4,254 cr | +950.4% | 12% | ₹-59 cr | -231.1% | ₹-7.82 | -215.9% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹806 cr | ₹136 cr | ₹20.58 | +108.3% | 25.7% |
| Mar 2022 | ₹952 cr | ₹117 cr | ₹17.63 | -14.3% | 17.4% |
| Mar 2023 | ₹1,214 cr | ₹184 cr | ₹27.73 | +57.3% | 20.6% |
| Mar 2024 | ₹1,493 cr | ₹194 cr | ₹29.14 | +5.1% | 17.3% |
| Mar 2025 | ₹1,639 cr | ₹200 cr | ₹30.08 | +3.2% | 15.4% |
| Mar 2026 | ₹1,692 cr | ₹143 cr | ₹18.99 | -36.9% | 6.0% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 73 days before 2026-12-12 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹-7.82 against ₹6.75 in Sep 2025 — -215.9% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: -215.9% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 -62.9%; Jun 2026 -371.4%; Sep 2026 -215.9% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹-59 cr against ₹45 cr, per share -215.9% (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹489 cr against ₹69 cr — +608.7%; other income ₹44 cr of a profit before tax of ₹73 cr | ✅ pass |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 12% against 17% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 12% against 17% a year earlier — deteriorating | ❌ **fail** |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT -231.1% against sales +950.4% (PAT margin -1.4% against 11.1%) | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 7.5 crore against 6.7 crore a year earlier: +13.2%; EPS -215.9% | ❌ **fail** |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | a loss in one of the quarters compared: no growth rate to compare | — n/a |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹4,254 cr against ₹405 cr — +950.4% | ✅ pass |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | a loss in a quarter compared: no growth rate | — n/a |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +519.3%; the last two: Jun 2026 -371.4%, Sep 2026 -215.9% — two quarters of major deceleration | ❌ **fail** |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Industrial Products: 12 other companies strong now — KABRAEXTRU (+1166.7%), CPPLUS (+153.4%), SPECTRUM (+114.4%), RAYMOND (+96.5%), MARINE (+89.2%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹27.73 → Mar 2024 ₹29.14 → Mar 2025 ₹30.08 → Mar 2026 ₹18.99 | ❌ **fail** |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded -11.9% a year over 3 years (Mar 2023 ₹27.73 → Mar 2026 ₹18.99) | ❌ **fail** |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 6.0% (Mar 2026: profit ₹143 cr on average equity ₹2,402 cr) | ❌ **fail** |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 6.0% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.127 on average from its trend (trend -10.5% a year) | ❌ **fail** |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | EPS +4.2% a year from Mar 2023 to Mar 2025, then -36.9% in Mar 2026 — the earlier rate was under 25%: no growth stock's rate to drop from | ✅ pass |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | a cyclical: Industrial Products | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
