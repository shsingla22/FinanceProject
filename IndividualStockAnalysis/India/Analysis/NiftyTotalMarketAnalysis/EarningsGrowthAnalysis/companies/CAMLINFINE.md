# CAMLINFINE — CAMLIN FINE SCIENCES LTD

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-12*

**Sep 2026: EPS a loss now, sales +9.1% on the same quarter a year earlier; EPS -23.7% a year over 3 years; return on equity 2.9%.** Does not qualify — fails eps latest, excl one offs, operations, margin steady, pat vs sales, sales growth, eps each year, annual growth, roe.

**A cyclical with the first hint of an earnings slowdown** — where the document says its rallies falter.

![quarterly EPS, sales and annual EPS](../charts/CAMLINFINE.png)

**The company.** Not in the Nifty Total Market: one of the 1,250 largest listed companies by market value (rank 1204). Industry: Specialty Chemicals (Chemicals & Petrochemicals).

## The market cycle, weeding out, and the P/E (§2)

**A cyclical stock** — Specialty Chemicals, one of the industries the document names (steel, chemicals, paper, rubber, autos, machinery). "Rallies in cyclical stocks tend to be more short lived and falter on the first hint of recession or earnings slowdown"; they "usually lack in initial bull market". **The first hint of a slowdown is here:** Sep 2026 EPS a loss now on a year earlier.

**Annual growth against its earlier rate:** a loss in Mar 2025: no earlier growth rate to drop from.

**P/E:** none — a loss over the four quarters to Sep 2026 (EPS ₹-2.28).

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹417 cr | +2.7% | 12% | ₹-116 cr | a loss now | ₹-5.85 | a loss now |
| Dec 2024 | ₹431 cr | +11.7% | 13% | ₹-7 cr | a loss now | ₹-0.24 | a loss now |
| Mar 2025 | ₹432 cr | +14.6% | 14% | ₹0 cr | a loss now | ₹-0.04 | a loss now |
| Jun 2025 | ₹408 cr | +7.1% | 5% | ₹-11 cr | a loss now | ₹-0.53 | a loss now |
| Sep 2025 | ₹450 cr | +7.9% | 8% | ₹-15 cr | a loss now | ₹-0.76 | a loss now |
| Dec 2025 | ₹441 cr | +2.3% | 5% | ₹-37 cr | a loss now | ₹-1.89 | a loss now |
| Mar 2026 | ₹425 cr | -1.6% | 5% | ₹86 cr | a loss a year ago, a profit now | ₹4.59 | a loss a year ago, a profit now |
| Jun 2026 | ₹520 cr | +27.5% | 2% | ₹-34 cr | a loss now | ₹-1.65 | a loss now |
| Sep 2026 | ₹491 cr | +9.1% | 0% | ₹-30 cr | a loss now | ₹-1.45 | a loss now |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹1,187 cr | ₹65 cr | ₹3.90 | +59.8% | 9.7% |
| Mar 2022 | ₹1,412 cr | ₹60 cr | ₹3.78 | -3.1% | 8.8% |
| Mar 2023 | ₹1,682 cr | ₹40 cr | ₹3.24 | -14.3% | 6.6% |
| Mar 2024 | ₹1,454 cr | ₹-105 cr | ₹-5.41 | -267.0% | -11.0% |
| Mar 2025 | ₹1,629 cr | ₹-158 cr | ₹-7.40 | a loss now | -15.7% |
| Mar 2026 | ₹1,723 cr | ₹24 cr | ₹1.44 | a loss a year ago, a profit now | 2.9% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 73 days before 2026-12-12 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹-1.45 against ₹-0.76 in Sep 2025 — a loss now | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: a loss now | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 a loss a year ago, a profit now; Jun 2026 a loss now; Sep 2026 a loss now | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹-25 cr against ₹-1 cr, per share a loss now (exceptional items after tax ₹-3 cr in Sep 2026, ₹-13 cr in Sep 2025) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹2 cr against ₹35 cr — -94.3%; other income ₹2 cr of a profit before tax of ₹-37 cr | ❌ **fail** |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 0% against 8% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 0% against 8% a year earlier — deteriorating | ❌ **fail** |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: sales +9.1%; PAT a loss now | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | the share count cannot be read closely enough (a quarterly profit under ₹20 crore, or a loss) | — n/a |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | a loss in one of the quarters compared: no growth rate to compare | — n/a |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹491 cr against ₹450 cr — +9.1% | ❌ **fail** |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | a loss in a quarter compared: no growth rate | — n/a |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | no earlier growth rate to fall from | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Specialty Chemicals: 20 other companies strong now — YASHO (+593.1%), LXCHEM (+412.5%), DEEPAKNTR (+235.2%), PRASOLCHEM (+117.6%), TATVA (+116.3%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹3.24 → Mar 2024 ₹-5.41 → Mar 2025 ₹-7.40 → Mar 2026 ₹1.44 | ❌ **fail** |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded -23.7% a year over 3 years (Mar 2023 ₹3.24 → Mar 2026 ₹1.44) | ❌ **fail** |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 2.9% (Mar 2026: profit ₹28 cr on average equity ₹972 cr) | ❌ **fail** |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 2.9% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. | a loss in one of the 4 years | ❌ **fail** |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | a loss in Mar 2025: no earlier growth rate to drop from | — n/a |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | a cyclical: Specialty Chemicals | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
