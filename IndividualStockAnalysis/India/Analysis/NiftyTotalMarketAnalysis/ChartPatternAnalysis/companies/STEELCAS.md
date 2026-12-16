# STEELCAS — STEELCAST LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-04-08 over the pivot ₹254.80 on volume +250.3% vs normal; last close ₹337.70, +32.5% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +32.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/STEELCAS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 934). It ranks 934 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +56.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-11-23 (5.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.32x the average day of the 10 weeks before them — lighter — week by week 0.25x → 0.30x → 0.52x (rising), while the price went -3.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (174,013 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 43,044 | 0.25x | +0.8% |
| 2026-12-11 | 5 | 52,589 | 0.30x | -2.3% |
| 2026-12-15 (in progress) | 2 | 89,938 | 0.52x | -2.4% |
| **The 3 weeks** | 12 | 54,837 | **0.32x** | **-3.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹337.70 | ₹399.00 | ₹176.02 | 15.4% | ₹353.99 | ₹332.44 | 93,218 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-03 | ₹242.55 |
| top +13% | 2026-02-03 | ₹254.80 |
| 2nd base low | 2026-03-02 | ₹208.31 |
| Pivot | 2026-02-03 | ₹254.80 |
| Breakout | 2026-04-08 | ₹262.59 |
| Last close | 2026-12-15 | ₹337.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-10-30): the left peak is 8.7% under the year's high ₹255.80 (2025-07-30); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-10-30): up 64.3% from ₹142.11 (2025-04-07) to ₹233.50 (2025-10-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 11.3%, 8.3%, 10.8%, 7.0%, 9.0%, 18.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-06) traded 34.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-06, 2026-04-10); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-02-03 over ₹225.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.2% over that pivot, to ₹254.80 on 2026-02-03 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹208.31 is 7.4% under the first base's pivot ₹225.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 42 sessions (8.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-04-08 the stock closed at a 52-week high; the Nifty 500 stood 8.1% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +250.3% against the 50-day average on 2026-04-08 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹262.59, +3.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.2% down from the top, 0.9 months from the start (2026-02-03) to the low (2026-03-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.4 weeks, 2026-02-03 to 2026-04-07 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-02-06, 2026-03-06), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 113 (first third = 100); +19.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-04-07) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-04-07: the stock +13.9%, the Nifty 500 -6.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +13.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-19 | Right side of the W forming for 18 sessions; pivot ₹370.75 is 9.8% above the last close ₹337.70 | no | vs market, base length, second bottom, consolidation, rs in base, rs recovery |
| Base on top of base | 2026-09-25 | Second base forming for 55 sessions; pivot ₹399.00 is 18.2% above the last close ₹337.70 (the same base also meets the flat base rules) | no | on top, rs in base, rs recovery |
| Base on top of base | 2026-08-13 | Breakout on 2026-09-25 over the pivot ₹365.00 on volume +641.6% vs normal; last close ₹337.70, -7.5% from the pivot (the same base also meets the flat base rules) | no | on top, consolidation |
| Cup with handle | 2026-06-24 | Breakout on 2026-08-13 over the pivot ₹345.50 on volume +164.8% vs normal; last close ₹337.70, -2.3% from the pivot | no | vs market, rounded, base length |
| Base on top of base | 2026-06-22 | Breakout on 2026-08-13 over the pivot ₹345.50 on volume +164.8% vs normal; last close ₹337.70, -2.3% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-06-24 | Breakout on 2026-08-04 over the pivot ₹329.35 on volume +88.3% vs normal; last close ₹337.70, +2.5% from the pivot | no | vs market, base length, second bottom, consolidation |
| Double bottom | 2026-04-29 | Breakout on 2026-06-22 over the pivot ₹302.00 on volume +10.6% vs normal; last close ₹337.70, +11.8% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-04-13 | Breakout on 2026-04-28 over the pivot ₹304.00 on volume +185.2% vs normal; last close ₹337.70, +11.1% from the pivot | no | second length, market new lows, consolidation |
| Double bottom | 2026-02-03 | Breakout on 2026-04-08 over the pivot ₹249.00 on volume +250.3% vs normal; last close ₹337.70, +35.6% from the pivot (another base of the same kind, from 2025-07-30, broke out the same day) | no | vs market, base length, second bottom |
| Double bottom | 2025-10-30 | Breakout on 2026-02-03 over the pivot ₹225.00 on volume +705.3% vs normal; last close ₹337.70, +50.1% from the pivot | no | vs market, second bottom, upper half, above 10wk, handle drop, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
