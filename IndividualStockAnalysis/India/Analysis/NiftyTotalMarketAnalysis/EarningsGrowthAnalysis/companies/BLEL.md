# BLEL — BEHARI LAL ENGINEERING L

*Earnings-growth skill · results to Sep 2026 (standalone figures) · as of 2026-12-12*

**Sep 2026: EPS +17.8%, sales +21.3% on the same quarter a year earlier; EPS +30.9% a year over 3 years; return on equity 23.7%.** Does not qualify — fails eps latest, excl one offs.

**A cyclical with the first hint of an earnings slowdown** — where the document says its rallies falter.

![quarterly EPS, sales and annual EPS](../charts/BLEL.png)

**The company.** Not in the Nifty Total Market: one of the 1,250 largest listed companies by market value (rank 1192). Industry: Iron & Steel Products (Industrial Products).

## The market cycle, weeding out, and the P/E (§2)

**A cyclical stock** — Iron & Steel Products, one of the industries the document names (steel, chemicals, paper, rubber, autos, machinery). "Rallies in cyclical stocks tend to be more short lived and falter on the first hint of recession or earnings slowdown"; they "usually lack in initial bull market". **The first hint of a slowdown is here:** Sep 2026 EPS growth +17.8%, below +24.6% the quarter before.

**Annual growth against its earlier rate:** EPS +35.6% a year from Mar 2023 to Mar 2025, then +22.1% in Mar 2026.

**P/E:** none — under four consecutive quarters of EPS on file.

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Jun 2025 | ₹128 cr | no figure | 18% | ₹15 cr | no figure | ₹3.95 | no figure |
| Sep 2025 | ₹127 cr | no figure | 15% | ₹14 cr | no figure | ₹3.49 | no figure |
| Mar 2026 | ₹131 cr | no figure | 18% | ₹21 cr | no figure | ₹5.48 | no figure |
| Jun 2026 | ₹152 cr | +18.8% | 18% | ₹19 cr | +26.7% | ₹4.92 | +24.6% |
| Sep 2026 | ₹154 cr | +21.3% | 16% | ₹17 cr | +21.4% | ₹4.11 | +17.8% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2023 | ₹462 cr | ₹29 cr | ₹7.38 | — | 24.2% |
| Mar 2024 | ₹445 cr | ₹36 cr | ₹9.17 | +24.3% | 22.9% |
| Mar 2025 | ₹507 cr | ₹53 cr | ₹13.56 | +47.9% | 24.3% |
| Mar 2026 | ₹533 cr | ₹65 cr | ₹16.56 | +22.1% | 23.7% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 73 days before 2026-12-12 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹4.11 against ₹3.49 in Sep 2025 — +17.8% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: +17.8% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. | only 2 quarter(s) with a year-earlier quarter | — n/a |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹17 cr against ₹14 cr, per share +17.8% (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹24 cr against ₹19 cr — +26.3%; other income ₹4 cr of a profit before tax of ₹23 cr | ✅ pass |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 16% against 15% a year earlier | ✅ pass |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 16% against 15% a year earlier | ✅ pass |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT +21.4% against sales +21.3% (PAT margin 11.0% against 11.0%) | ✅ pass |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | the share count cannot be read closely enough (a quarterly profit under ₹20 crore, or a loss) | — n/a |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | only 2 quarter(s) of growth on file | — n/a |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹154 cr against ₹127 cr — +21.3% | ✅ pass |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | under 4 quarters of growth on file | — n/a |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | only 2 quarter(s) of growth on file | — n/a |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Iron & Steel Products: 12 other companies strong now — AEROFLEX (+150.9%), MANINDS (+121.7%), JAYNECOIND (+119.4%), SAMBHV (+99.0%), SHYAMMETL (+88.4%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹7.38 → Mar 2024 ₹9.17 → Mar 2025 ₹13.56 → Mar 2026 ₹16.56 | ✅ pass |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded +30.9% a year over 3 years (Mar 2023 ₹7.38 → Mar 2026 ₹16.56) | ✅ pass |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 23.7% (Mar 2026: profit ₹65 cr on average equity ₹274 cr) | ✅ pass |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 23.7% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.037 on average from its trend (trend +32.5% a year) | ✅ pass |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | EPS +35.6% a year from Mar 2023 to Mar 2025, then +22.1% in Mar 2026 | ✅ pass |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | a cyclical: Iron & Steel Products | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
