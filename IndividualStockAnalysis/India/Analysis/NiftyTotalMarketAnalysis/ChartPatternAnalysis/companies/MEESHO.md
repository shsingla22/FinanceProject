# MEESHO — Meesho Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 18 sessions; pivot ₹276.10 is 0.5% above the last close ₹274.75.** Does not qualify — fails second length, market new lows, consolidation.

![weekly chart with the general market](../charts/MEESHO.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +61.5%, Nifty 500 +3.8%, Nifty Midcap 150 +5.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-12-10 (1.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹125.56 on 2026-03-16, with the Nifty 500 in a correction, and is +118.8% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.80x the average day of the 10 weeks before them — heavier — week by week 0.87x → 3.01x → 0.62x (mixed), while the price went +5.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (23,093,966 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 20,201,661 | 0.87x | -0.6% |
| 2026-12-04 | 5 | 69,492,793 | 3.01x | +4.0% |
| 2026-12-08 (in progress) | 2 | 14,332,238 | 0.62x | +2.3% |
| **The 3 weeks** | 11 | 41,539,553 | **1.80x** | **+5.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹274.75 | ₹276.10 | ₹125.56 | 0.5% | ₹245.04 | ₹211.16 | 24,073,357 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹233.53 |
| top +11% | 2026-11-12 | ₹259.00 |
| 2nd base low | 2026-11-26 | ₹248.80 |
| Pivot | 2026-12-08 | ₹276.10 |
| Last close | 2026-12-08 | ₹274.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-12): the left peak is 3.5% under the year's high ₹254.40 (2025-12-18); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-12): up 95.5% from ₹125.56 (2026-03-16) to ₹245.50 (2026-10-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 5.6%; the stock's usual weekly range 9.4%); ranges 11.8%, 5.5%, 6.5%, 7.4%, 3.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 61.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-05 over ₹232.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.4% over that pivot, to ₹259.00 on 2026-11-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹248.80 is 7.0% above the first base's pivot ₹232.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 18 sessions (3.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 3.9% down from the top, 0.5 months from the start (2026-11-12) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-12 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 105 (first third = 100); +4.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-12-08) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +63.6%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +11.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-22 | Breakout on 2026-11-11 over the pivot ₹245.50 on volume +54.6% vs normal; last close ₹274.75, +11.9% from the pivot | no | flat depth |
| Cup with handle | 2026-10-12 | Breakout on 2026-11-05 over the pivot ₹232.50 on volume -35.1% vs normal; last close ₹274.75, +18.2% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume, consolidation |
| Base on top of base | 2026-08-20 | Breakout on 2026-09-09 over the pivot ₹216.67 on volume +80.9% vs normal; last close ₹274.75, +26.8% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Flat base | 2026-07-09 | Breakout on 2026-08-20 over the pivot ₹200.00 on volume +50.7% vs normal; last close ₹274.75, +37.4% from the pivot | no | clear uptrend |
| Double bottom | 2026-07-09 | Breakout on 2026-08-17 over the pivot ₹193.20 on volume -79.0% vs normal; last close ₹274.75, +42.2% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
