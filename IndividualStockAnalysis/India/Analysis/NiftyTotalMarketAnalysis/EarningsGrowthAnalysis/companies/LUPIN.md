# LUPIN — Lupin Ltd.

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-12*

**Sep 2026: EPS -21.9%, sales +11.1% on the same quarter a year earlier; EPS +131.1% a year over 3 years; return on equity 26.9%.** Does not qualify — fails eps latest, excl one offs, operations, margin steady, pat vs sales, sales growth, decelerating.

![quarterly EPS, sales and annual EPS](../charts/LUPIN.png)

**The company.** Nifty Total Market member (rank 123). Industry: Pharmaceuticals (Pharmaceuticals & Biotechnology).

## The market cycle, weeding out, and the P/E (§2)

**A growth stock** — EPS compounded +131.1% a year over 3 years; not in a cyclical industry, and no loss turned to profit. "Three of the 4 big market winners were growth stocks."

**Annual growth against its earlier rate:** EPS +175.8% a year from Mar 2023 to Mar 2025, then +62.3% in Mar 2026.

**P/E 17.1** — the close of 2026-12-08 (₹2,105.40) ÷ the EPS of the four quarters to Sep 2026 (₹123.24 with exceptional items taken out; ₹113.88 as reported); under the 25–50 at which most of the biggest winners began; a year ago 21.9. The P/E is shown, not judged: "primary consideration should be given to rate of increase of earnings and not P/E". **A lower P/E that the earnings explain:** the earnings are decelerating, as at the document's Gillette and Coca-Cola — "so low P/E was justified".

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹5,673 cr | +12.6% | 24% | ₹859 cr | +73.5% | ₹18.69 | +73.7% |
| Dec 2024 | ₹5,768 cr | +11.0% | 24% | ₹859 cr | +38.8% | ₹18.74 | +39.1% |
| Mar 2025 | ₹5,667 cr | +14.2% | 23% | ₹782 cr | +112.5% | ₹16.92 | +114.4% |
| Jun 2025 | ₹6,268 cr | +11.9% | 28% | ₹1,221 cr | +51.5% | ₹26.69 | +51.8% |
| Sep 2025 | ₹7,048 cr | +24.2% | 33% | ₹1,485 cr | +72.9% | ₹32.36 | +73.1% |
| Dec 2025 | ₹7,168 cr | +24.3% | 32% | ₹1,181 cr | +37.5% | ₹25.73 | +37.3% |
| Mar 2026 | ₹7,475 cr | +31.9% | 33% | ₹1,469 cr | +87.9% | ₹31.94 | +88.8% |
| Jun 2026 | ₹8,277 cr | +32.1% | 30% | ₹1,417 cr | +16.1% | ₹30.95 | +16.0% |
| Sep 2026 | ₹7,827 cr | +11.1% | 26% | ₹1,155 cr | -22.2% | ₹25.26 | -21.9% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Mar 2021 | ₹15,163 cr | ₹1,228 cr | ₹26.81 | a loss a year ago, a profit now | 9.2% |
| Mar 2022 | ₹16,405 cr | ₹-1,528 cr | ₹-33.62 | -225.4% | -11.8% |
| Mar 2023 | ₹16,642 cr | ₹448 cr | ₹9.45 | a loss a year ago, a profit now | 3.5% |
| Mar 2024 | ₹20,011 cr | ₹1,936 cr | ₹42.01 | +344.6% | 14.3% |
| Mar 2025 | ₹22,708 cr | ₹3,306 cr | ₹71.88 | +71.1% | 20.8% |
| Mar 2026 | ₹27,958 cr | ₹5,355 cr | ₹116.65 | +62.3% | 26.9% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 73 days before 2026-12-12 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹25.26 against ₹32.36 in Sep 2025 — -21.9% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: -21.9% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 +88.8%; Jun 2026 +16.0%; Sep 2026 -21.9% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹1,155 cr against ₹1,478 cr, per share -21.9% (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹2,044 cr against ₹2,341 cr — -12.7%; other income ₹127 cr of a profit before tax of ₹1,580 cr | ❌ **fail** |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 26% against 33% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 26% against 33% a year earlier — deteriorating | ❌ **fail** |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT -22.2% against sales +11.1% (PAT margin 14.8% against 21.1%) | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 45.7 crore against 45.7 crore a year earlier: +0.1%; EPS -21.9% | ✅ pass |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | Sep 2026 -21.9% against an average of +47.3% over the 3 quarters before (+37.3%, +88.8%, +16.0%) | ❌ **fail** |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹7,827 cr against ₹7,048 cr — +11.1% | ❌ **fail** |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | EPS +37.3% → +88.8% → +16.0% → -21.9%; sales +24.3% → +31.9% → +32.1% → +11.1% | ❌ **fail** |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +88.8%; the last two: Jun 2026 +16.0%, Sep 2026 -21.9% — two quarters of major deceleration | ❌ **fail** |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Pharmaceuticals: 36 other companies strong now — PPLPHARMA (turnaround), PANACEABIO (turnaround), SOLARA (turnaround), SHUKRAMED (+620.0%), ONESOURCE (+444.6%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Mar 2023 ₹9.45 → Mar 2024 ₹42.01 → Mar 2025 ₹71.88 → Mar 2026 ₹116.65 | ✅ pass |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded +131.1% a year over 3 years (Mar 2023 ₹9.45 → Mar 2026 ₹116.65) | ✅ pass |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 26.9% (Mar 2026: profit ₹5,333 cr on average equity ₹19,826 cr) | ✅ pass |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 26.9% | ✅ pass |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.252 on average from its trend (trend +124.3% a year) | ❌ **fail** |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | EPS +175.8% a year from Mar 2023 to Mar 2025, then +62.3% in Mar 2026 | ✅ pass |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | EPS compounded +131.1% a year over 3 years | ✅ pass |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
