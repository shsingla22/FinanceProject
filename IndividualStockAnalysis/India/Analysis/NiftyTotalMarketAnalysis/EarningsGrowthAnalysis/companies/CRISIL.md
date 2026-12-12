# CRISIL — CRISIL Ltd.

*Earnings-growth skill · results to Sep 2026 (consolidated figures) · as of 2026-12-12*

**Sep 2026: EPS +5.9%, sales +20.2% on the same quarter a year earlier; EPS +10.7% a year over 3 years; return on equity 27.4%.** Does not qualify — fails eps latest, excl one offs, pat vs sales, annual growth.

**One quarter of major deceleration** (the latest): the document waits for a second before turning negative.

![quarterly EPS, sales and annual EPS](../charts/CRISIL.png)

**The company.** Nifty Total Market member (rank 261). Industry: Other Financial Services (Finance).

## The market cycle, weeding out, and the P/E (§2)

**Neither a growth stock nor a cyclical or turnaround** — EPS compounded +10.7% a year over 3 years — under the 25% of a growth stock.

**Annual growth against its earlier rate:** EPS +10.0% a year from Dec 2022 to Dec 2024, then +12.0% in Dec 2025 — the earlier rate was under 25%: no growth stock's rate to drop from.

**P/E 31.8** — the close of 2026-12-08 (₹3,898.10) ÷ the EPS of the four quarters to Sep 2026 (₹122.49); in the range at which most of the biggest winners began; a year ago 42.4. The P/E is shown, not judged: "primary consideration should be given to rate of increase of earnings and not P/E". **A lower P/E that the earnings explain:** the earnings are decelerating, as at the document's Gillette and Coca-Cola — "so low P/E was justified".

## Quarterly results

| Quarter | Sales | vs a year earlier | OPM | Net profit | vs a year earlier | EPS | vs a year earlier |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sep 2024 | ₹812 cr | +10.3% | 28% | ₹172 cr | +13.2% | ₹23.46 | +12.8% |
| Dec 2024 | ₹913 cr | -0.5% | 31% | ₹225 cr | +7.1% | ₹30.72 | +6.9% |
| Mar 2025 | ₹813 cr | +10.2% | 29% | ₹160 cr | +15.9% | ₹21.86 | +16.0% |
| Jun 2025 | ₹843 cr | +5.8% | 28% | ₹172 cr | +14.7% | ₹23.46 | +14.3% |
| Sep 2025 | ₹911 cr | +12.2% | 29% | ₹193 cr | +12.2% | ₹26.41 | +12.6% |
| Dec 2025 | ₹1,082 cr | +18.5% | 31% | ₹242 cr | +7.6% | ₹33.02 | +7.5% |
| Mar 2026 | ₹1,058 cr | +30.1% | 30% | ₹233 cr | +45.6% | ₹31.90 | +45.9% |
| Jun 2026 | ₹1,075 cr | +27.5% | 29% | ₹216 cr | +25.6% | ₹29.60 | +26.2% |
| Sep 2026 | ₹1,095 cr | +20.2% | 28% | ₹205 cr | +6.2% | ₹27.97 | +5.9% |

## Annual results

| Year | Sales | Net profit | EPS | EPS vs the year before | Return on equity |
|---|---:|---:|---:|---:|---:|
| Dec 2020 | ₹1,982 cr | ₹355 cr | ₹48.87 | +2.7% | 28.6% |
| Dec 2021 | ₹2,301 cr | ₹466 cr | ₹63.92 | +30.8% | 32.2% |
| Dec 2022 | ₹2,769 cr | ₹564 cr | ₹77.25 | +20.9% | 33.5% |
| Dec 2023 | ₹3,140 cr | ₹658 cr | ₹90.06 | +16.6% | 33.1% |
| Dec 2024 | ₹3,260 cr | ₹684 cr | ₹93.54 | +3.9% | 28.8% |
| Dec 2025 | ₹3,649 cr | ₹766 cr | ₹104.75 | +12.0% | 27.4% |

## The rules, one by one

Core rules must all pass for the company to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| Data · core | The latest quarter (the rules judge the latest reported results; results are due 45 days after a quarter). | the latest quarter on file is Sep 2026, ended 73 days before 2026-12-12 | ✅ pass |
| Quarterly (§1) · core | Large percentage earnings increase per share in the latest quarter, compared with the same quarter of the last year: 40% to 400% or more when stocks show the biggest moves; minimum growth should be between 25%–50%. | Sep 2026: EPS ₹27.97 against ₹26.41 in Sep 2025 — +5.9% | ❌ **fail** |
| Quarterly (§1) | 40% to 400% or more is the EPS increase when stocks show the biggest moves (three of four of the best 600 showed more than 70% in the latest quarter before they took off). | Sep 2026: +5.9% | ❌ **fail** |
| Quarterly (§1) | The increase each winner reported in the latest quarter or the 2 before its major price advance. (All three at the 25% minimum.) | Mar 2026 +45.9%; Jun 2026 +26.2%; Sep 2026 +5.9% | ❌ **fail** |
| Quarterly (§1) · core | Focus on profit after tax per share, and eliminate any one-offs from the earnings (look at the operations earnings as well). | profit without exceptional items ₹205 cr against ₹193 cr, per share +5.9% (no exceptional items in either quarter) | ❌ **fail** |
| Quarterly (§1) · core | Eliminate one-offs: look at the operations earnings as well (operating profit, before other income). (Core: operating profit higher than a year ago.) | Sep 2026: operating profit ₹302 cr against ₹263 cr — +14.8%; other income ₹26 cr of a profit before tax of ₹276 cr | ✅ pass |
| Quarterly (§1) | The operating profit margin should keep increasing. | Sep 2026: 28% against 29% a year earlier | ❌ **fail** |
| Quarterly (§1) · core | Deteriorating profit margin is a red flag and should be avoided (operating profit margin). | Sep 2026: operating margin 28% against 29% a year earlier | ✅ pass |
| Quarterly (§1) · core | The PAT should at least increase as much as the sales (the PAT margin should not fall). | Sep 2026: PAT +6.2% against sales +20.2% (PAT margin 18.7% against 21.2%) | ❌ **fail** |
| Quarterly (§1) | Earnings per share should increase and not just total earnings: diluting shareholders without a drastic rise in EPS is not good. | shares (profit ÷ EPS) 7.3 crore against 7.3 crore a year earlier: +0.3%; EPS +5.9% | ✅ pass |
| Quarterly (§1) | Look for accelerating quarterly earnings growth: an improvement from the company's prior rate of growth (a company growing at 15% suddenly growing at 40–50%). | Sep 2026 +5.9% against an average of +26.5% over the 3 quarters before (+7.5%, +45.9%, +26.2%) | ❌ **fail** |
| Quarterly (§1) · core | Insist on sales growth and also earnings growth (Waste Management: earnings up 75% on sales up 5%; the stock fell 50% months later). (Skill: 20%+.) | Sep 2026: sales ₹1,095 cr against ₹911 cr — +20.2% | ✅ pass |
| Quarterly (§1) | If both sales and earnings growth have accelerated for the last 3 quarters you should not get impatient and sell, hold on. | EPS +7.5% → +45.9% → +26.2% → +5.9%; sales +18.5% → +30.1% → +27.5% → +20.2% | ❌ **fail** |
| Quarterly (§1) · core | 2 quarters of major earnings deceleration can be trouble (growing at 50% and suddenly 15%) — but wait for 2 quarters before turning negative; 1 quarter can go bad for anyone. | best growth of the 4 quarters before: +45.9%; the last two: Jun 2026 +26.2%, Sep 2026 +5.9% — one quarter of major deceleration (the latest): wait for the next | ✅ pass |
| Quarterly (§1) · core | Check the earnings of other companies in the industry group: if you can't find at least one other impressive stock displaying strong earnings in the group, chances are you have chosen the wrong stock. (Strong: EPS up 25%+ on sales up 20%+.) | industry Other Financial Services: 2 other companies strong now — ARCIL (+37.8%), KISSHT (+33.5%) | ✅ pass |
| Annual (§2) · core | Look for earnings per share that have increased in each of the last 3 years (not a flash in the pan). | Dec 2022 ₹77.25 → Dec 2023 ₹90.06 → Dec 2024 ₹93.54 → Dec 2025 ₹104.75 | ✅ pass |
| Annual (§2) · core | Select stocks with 25–50% and higher annual earnings growth rate (the median of outstanding stocks at their early emerging stage: about 36%). | EPS compounded +10.7% a year over 3 years (Dec 2022 ₹77.25 → Dec 2025 ₹104.75) | ❌ **fail** |
| Annual (§2) · core | Look for big return on equity: all the really great stocks had ROE of at least 17%. | 27.4% (Dec 2025: profit ₹766 cr on average equity ₹2,799 cr) | ✅ pass |
| Annual (§2) | The really superior situations had ROE of 25–50%. | 27.4% | ✅ pass |
| Annual (§2) | Stability of the past 3 years' earnings is also an important factor in choosing the big winners. (Skill: EPS within about ±10% of its 4-year trend.) | log EPS deviates 0.019 on average from its trend (trend +10.0% a year) | ✅ pass |
| Weeding out (§2) · core | A growth stock of the previous cycle might not remain a growth stock of this cycle: if the growth rates drop from the earlier rates that is a red flag (annual growth of 30% dropping to 10–15%). | EPS +10.0% a year from Dec 2022 to Dec 2024, then +12.0% in Dec 2025 — the earlier rate was under 25%: no growth stock's rate to drop from | ✅ pass |
| Market cycle (§2) | Three of the 4 big market winners were growth stocks, one in four was a cyclical or turnaround (rallies in cyclical stocks tend to be more short-lived). | EPS compounded +10.7% a year over 3 years — under the 25% of a growth stock | ❌ **fail** |

*Source: the company's reported results (quarterly and annual profit and loss, balance sheet), stored in `QuarterlyResults/`, `ProfitStatement/` and `BalanceSheet/` under `IndividualStockAnalysis/India/`.*
