# GRANULES — Granules India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-03-25 over the pivot ₹610.00 on volume +271.6% vs normal; last close ₹826.65, +35.5% from the pivot (another base of the same kind, from 2025-12-23, broke out the same day).** Qualifies — every core rule passes.

**§11:** +35.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/GRANULES.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +47.4%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-06-20 (21.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.94x the average day of the 10 weeks before them — about the same — week by week 1.07x → 0.70x → 1.07x (mixed), while the price went +0.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,266,775 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,350,152 | 1.07x | +0.4% |
| 2026-12-04 | 5 | 883,742 | 0.70x | -0.2% |
| 2026-12-11 | 5 | 1,358,846 | 1.07x | +0.4% |
| **The 3 weeks** | 14 | 1,186,682 | **0.94x** | **+0.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹826.65 | ₹923.65 | ₹531.80 | 10.5% | ₹818.72 | ₹827.79 | 1,290,664 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-20 | ₹599.05 |
| top +1% | 2026-02-20 | ₹602.00 |
| 2nd base low | 2026-03-04 | ₹547.40 |
| Pivot | 2026-03-24 | ₹610.00 |
| Breakout | 2026-03-25 | ₹629.05 |
| Last close | 2026-12-11 | ₹826.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-07): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-07): up 48.6% from ₹422.00 (2025-04-09) to ₹627.00 (2026-01-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 7.7%, 4.6%, 6.9%, 7.5%, 6.7%, 11.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-13) traded 64.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-03-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-02-20 over ₹595.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.1% over that pivot, to ₹602.00 on 2026-02-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹547.40 is 8.1% under the first base's pivot ₹595.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 22 sessions (4.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 7 new three-month low(s) during the second base (the last on 2026-03-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-03-25 the stock closed at a 52-week high; the Nifty 500 stood 10.9% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +271.6% against the 50-day average on 2026-03-25 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹629.05, +3.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.1% down from the top, 0.4 months from the start (2026-02-20) to the low (2026-03-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-02-20 to 2026-03-24 — a square box (4–7 weeks, 9.1% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-02-20, 2026-03-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 111 (first third = 100); +12.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-03-24) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-03-24: the stock +11.6%, the Nifty 500 -10.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +19.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-30 | Handle forming for 13 sessions; pivot ₹862.70 is 4.4% above the last close ₹826.65 | no | depth, vs market, rounded, base length, upper half, above 10wk, no wedge, rs in base, rs outperform |
| Double bottom | 2026-09-15 | Right side of the W forming for 61 sessions; pivot ₹862.70 is 4.4% above the last close ₹826.65 (another base of the same kind, from 2026-10-30, forming too) | no | vs market, second bottom, upper half, above 10wk, no wedge, rs in base, rs outperform |
| Base on top of base | 2026-07-09 | Second base forming for 108 sessions; pivot ₹923.65 is 11.7% above the last close ₹826.65 (the same base also meets the base on top of base and flat base rules) | no | rs outperform |
| Cup with handle | 2026-07-16 | Breakout on 2026-09-08 over the pivot ₹883.00 on volume +115.6% vs normal; last close ₹826.65, -6.4% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-07-16 | Breakout on 2026-09-08 over the pivot ₹883.00 on volume +115.6% vs normal; last close ₹826.65, -6.4% from the pivot | no | depth, vs market, base length |
| Flat base | 2026-05-29 | Breakout on 2026-06-30 over the pivot ₹804.30 on volume +9.3% vs normal; last close ₹826.65, +2.8% from the pivot | no | flat length, breakout volume |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-06 over the pivot ₹730.80 on volume +359.5% vs normal; last close ₹826.65, +13.1% from the pivot | no | second length, market new lows, consolidation |
| Cup with handle | 2026-01-07 | Breakout on 2026-02-20 over the pivot ₹595.60 on volume +45.8% vs normal; last close ₹826.65, +38.8% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, consolidation |
| Double bottom | 2026-01-07 | Breakout on 2026-02-20 over the pivot ₹595.60 on volume +45.8% vs normal; last close ₹826.65, +38.8% from the pivot | no | base length, second bottom, shakeout, upper half, above 10wk |
| Base on top of base | 2025-10-09 | Breakout on 2025-12-22 over the pivot ₹597.50 on volume +68.2% vs normal; last close ₹826.65, +38.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
