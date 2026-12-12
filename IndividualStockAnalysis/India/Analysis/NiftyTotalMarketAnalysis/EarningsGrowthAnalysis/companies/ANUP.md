# ANUP — The Anup Engineering Ltd.

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-12*

**Sep 2026: EPS -79.5%, sales -21.5% on the same quarter a year earlier; EPS — a year over 3 years; return on equity 16.9%.** Does not qualify — fails eps latest, excl one offs, operations, margin steady, pat vs sales, sales growth, roe.

**A cyclical with the first hint of an earnings slowdown** — where the document says its rallies falter.

![quarterly EPS, sales and annual EPS](../charts/ANUP.png)

**The company.** Nifty Total Market member (rank 979). Industry: Industrial Products (Industrial Manufacturing).

## The market cycle, weeding out, and the P/E (§2)

**A cyclical stock** — Industrial Products, one of the industries the document names (steel, chemicals, paper, rubber, autos, machinery). "Rallies in cyclical stocks tend to be more short lived and falter on the first hint of recession or earnings slowdown"; they "usually lack in initial bull market". **The first hint of a slowdown is here:** Sep 2026 EPS -79.5% on a year earlier.

**Annual growth against its earlier rate:** only 2 consecutive year(s) of EPS on file.

**P/E 57.1** — the close of 2026-12-11 (₹1,714.80) ÷ the EPS of the four quarters to Sep 2026 (₹30.04 with exceptional items taken out; ₹29.55 as reported); above the 25–50 at which most of the biggest winners began; a year ago 37.0. The P/E is shown, not judged: "primary consideration should be given to rate of increase of earnings and not P/E".

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹193 cr | +38.1% | 22% | ₹33 cr | +49.8% | ₹16.26 | +48.2% |
| Dec 2024 | ₹172 cr | no figure | 23% | ₹30 cr | no figure | ₹15.09 | no figure |
| Mar 2025 | ₹222 cr | no figure | 22% | ₹32 cr | no figure | ₹15.75 | no figure |
| Jun 2025 | ₹175 cr | +20.0% | 23% | ₹26 cr | +9.3% | ₹13.11 | +8.6% |
| Sep 2025 | ₹232 cr | +20.3% | 22% | ₹32 cr | -1.5% | ₹16.00 | -1.6% |
| Dec 2025 | ₹207 cr | +20.5% | 21% | ₹26 cr | -15.5% | ₹12.74 | -15.6% |
| Mar 2026 | ₹208 cr | -6.2% | 18% | ₹27 cr | -15.9% | ₹13.25 | -15.9% |
| Jun 2026 | ₹125 cr | -28.5% | 8% | ₹1 cr | -97.8% | ₹0.28 | -97.9% |
| Sep 2026 | ₹182 cr | -21.5% | 10% | ₹7 cr | -79.5% | ₹3.28 | -79.5% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2020 | ₹245 cr | ₹43 cr | ₹21.06 | — | 13.3% |
| Mar 2021 | ₹279 cr | ₹54 cr | ₹27.17 | +29.0% | 16.4% |
| Mar 2022 | ₹288 cr | ₹62 cr | ₹31.34 | +15.3% | 17.0% |
| Mar 2023 | ₹411 cr | ₹51 cr | ₹25.97 | -17.1% | 12.3% |
| Mar 2025 | ₹733 cr | ₹118 cr | ₹59.07 | — | 19.3% |
| Mar 2026 | ₹822 cr | ₹110 cr | ₹55.11 | -6.7% | 16.9% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 73 days before 2026-12-12 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹3.28 against ₹16.00 in Sep 2025 — -79.5% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: -79.5% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 -15.9%; Jun 2026 -97.9%; Sep 2026 -79.5% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹7 cr against ₹32 cr, per share -79.5% (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹17 cr against ₹51 cr — -66.1%; other income ₹1 cr of a profit before tax of ₹9 cr | ❌ **fail** |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 10% against 22% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 10% against 22% a year earlier — deteriorating | ❌ **fail** |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT -79.5% against sales -21.5% (PAT margin 3.6% against 13.8%) | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | the share count cannot be read closely enough (a quarterly profit under ₹20 crore, or a loss) | — n/a |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | Sep 2026 -79.5% against an average of -43.1% over the 3 quarters before (-15.6%, -15.9%, -97.9%) | ❌ **fail** |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹182 cr against ₹232 cr — -21.5% | ❌ **fail** |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | EPS -15.6% → -15.9% → -97.9% → -79.5%; sales +20.5% → -6.2% → -28.5% → -21.5% | ❌ **fail** |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +8.6%; the last two: Jun 2026 -97.9%, Sep 2026 -79.5% | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Industrial Products: 12 other companies strong now — KABRAEXTRU (+1166.7%), CPPLUS (+153.4%), SPECTRUM (+114.4%), RAYMOND (+96.5%), MARINE (+89.2%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | only 2 consecutive year(s) of EPS on file | — n/a |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | under 4 years of EPS | — n/a |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 16.9% (Mar 2026: profit ₹110 cr on average equity ₹652 cr) | ❌ **fail** |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 16.9% | ❌ **fail** |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. | only 2 year(s) of EPS | — n/a |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | only 2 consecutive year(s) of EPS on file | — n/a |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | a cyclical: Industrial Products | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
