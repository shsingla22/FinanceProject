# SMLMAH — SML Mahindra Ltd.

*Earnings-growth skill · results to Sep 2026 (standalone figures) · as of 2026-12-12*

**Sep 2026: EPS -44.4%, sales +20.7% on the same quarter a year earlier; EPS +100.4% a year over 3 years; return on equity 35.5%.** Does not qualify — fails eps latest, excl one offs, operations, margin steady, pat vs sales, decelerating, group.

**A cyclical with the first hint of an earnings slowdown** — where the document says its rallies falter.

![quarterly EPS, sales and annual EPS](../charts/SMLMAH.png)

**The company.** Nifty Total Market member (rank 586). Industry: Commercial Vehicles (Agricultural, Commercial & Construction Vehicles).

## The market cycle, weeding out, and the P/E (§2)

**A cyclical stock** — Commercial Vehicles, one of the industries the document names (steel, chemicals, paper, rubber, autos, machinery). "Rallies in cyclical stocks tend to be more short lived and falter on the first hint of recession or earnings slowdown"; they "usually lack in initial bull market". **The first hint of a slowdown is here:** Sep 2026 EPS -44.4% on a year earlier.

**Annual growth against its earlier rate:** EPS +147.6% a year from Mar 2023 to Mar 2025, then +31.3% in Mar 2026.

**P/E 49.4** — the close of 2026-12-08 (₹4,596.30) ÷ the EPS of the four quarters to Sep 2026 (₹93.08); in the range at which most of the biggest winners began; a year ago 38.7. The P/E is shown, not judged: "primary consideration should be given to rate of increase of earnings and not P/E".

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹550 cr | +10.2% | 8% | ₹22 cr | +4.8% | ₹13.80 | +3.4% |
| Dec 2024 | ₹332 cr | -14.0% | 6% | ₹1 cr | -66.7% | ₹0.34 | -80.0% |
| Mar 2025 | ₹771 cr | +13.4% | 12% | ₹53 cr | +1.9% | ₹33.51 | +1.2% |
| Jun 2025 | ₹846 cr | +13.4% | 12% | ₹67 cr | +45.7% | ₹42.38 | +44.3% |
| Sep 2025 | ₹555 cr | +0.9% | 8% | ₹21 cr | -4.5% | ₹13.32 | -3.5% |
| Dec 2025 | ₹539 cr | +62.3% | 8% | ₹18 cr | +1700.0% | ₹11.10 | +3164.7% |
| Mar 2026 | ₹898 cr | +16.5% | 10% | ₹54 cr | +1.9% | ₹34.30 | +2.4% |
| Jun 2026 | ₹958 cr | +13.2% | 10% | ₹64 cr | -4.5% | ₹40.27 | -5.0% |
| Sep 2026 | ₹670 cr | +20.7% | 4% | ₹12 cr | -42.9% | ₹7.41 | -44.4% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹591 cr | ₹-133 cr | ₹-84.49 | a loss now | -41.6% |
| Mar 2022 | ₹924 cr | ₹-100 cr | ₹-63.14 | a loss now | -48.1% |
| Mar 2023 | ₹1,822 cr | ₹20 cr | ₹12.56 | a loss a year ago, a profit now | 11.8% |
| Mar 2024 | ₹2,196 cr | ₹108 cr | ₹68.28 | +443.6% | 46.8% |
| Mar 2025 | ₹2,399 cr | ₹122 cr | ₹77.01 | +12.8% | 36.6% |
| Mar 2026 | ₹2,838 cr | ₹160 cr | ₹101.11 | +31.3% | 35.5% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 73 days before 2026-12-12 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹7.41 against ₹13.32 in Sep 2025 — -44.4% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: -44.4% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 +2.4%; Jun 2026 -5.0%; Sep 2026 -44.4% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹12 cr against ₹21 cr, per share -44.4% (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹29 cr against ₹42 cr — -31.0%; other income ₹2 cr of a profit before tax of ₹16 cr | ❌ **fail** |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 4% against 8% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 4% against 8% a year earlier — deteriorating | ❌ **fail** |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT -42.9% against sales +20.7% (PAT margin 1.8% against 3.8%) | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | the share count cannot be read closely enough (a quarterly profit under ₹20 crore, or a loss) | — n/a |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | Sep 2026 -44.4% against an average of +1054.0% over the 3 quarters before (+3164.7%, +2.4%, -5.0%) | ❌ **fail** |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹670 cr against ₹555 cr — +20.7% | ✅ pass |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | EPS +3164.7% → +2.4% → -5.0% → -44.4%; sales +62.3% → +16.5% → +13.2% → +20.7% | ❌ **fail** |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +3164.7%; the last two: Jun 2026 -5.0%, Sep 2026 -44.4% — two quarters of major deceleration | ❌ **fail** |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Commercial Vehicles: 0 other companies strong now | ❌ **fail** |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹12.56 → Mar 2024 ₹68.28 → Mar 2025 ₹77.01 → Mar 2026 ₹101.11 | ✅ pass |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded +100.4% a year over 3 years (Mar 2023 ₹12.56 → Mar 2026 ₹101.11) | ✅ pass |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 35.5% (Mar 2026: profit ₹160 cr on average equity ₹450 cr) | ✅ pass |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 35.5% | ✅ pass |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.355 on average from its trend (trend +89.2% a year) | ❌ **fail** |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | EPS +147.6% a year from Mar 2023 to Mar 2025, then +31.3% in Mar 2026 | ✅ pass |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | a cyclical: Commercial Vehicles | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
