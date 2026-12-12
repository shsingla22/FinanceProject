# LALPATHLAB — Dr. Lal Path Labs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 20 sessions; pivot ₹2,079.00 is 3.2% above the last close ₹2,014.70.** Does not qualify — fails depth, rounded, base length, above 10wk, no wedge, rs in base.

![weekly chart with the general market](../charts/LALPATHLAB.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +32.4%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-12-23 (11.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹1,272.60 on 2026-03-23, with the Nifty 500 in a correction, and is +58.3% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.30x the average day of the 10 weeks before them — heavier — week by week 0.93x → 1.62x → 1.21x (mixed), while the price went +0.4%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (337,261 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 313,589 | 0.93x | -1.1% |
| 2026-12-04 | 5 | 547,219 | 1.62x | +0.4% |
| 2026-12-08 (in progress) | 2 | 408,832 | 1.21x | +1.2% |
| **The 3 weeks** | 11 | 437,101 | **1.30x** | **+0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,014.70 | ₹2,079.00 | ₹1,272.60 | 3.1% | ₹1,953.49 | ₹1,841.34 | 336,087 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,038.60 | 2026-09-16 | ₹2,038.60 |
| cup low −12% ₹1,797.80 | 2026-10-26 | ₹1,797.80 |
| Pivot | 2026-11-09 | ₹2,079.00 |
| Last close | 2026-12-08 | ₹2,014.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 60.2% from ₹1,272.60 (2026-03-23) to ₹2,038.60 (2026-09-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 10.2%, 5.1%, 4.4%, 4.9%, 4.6%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 59.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.8% from the left peak ₹2,038.60 (2026-09-16) to the low ₹1,797.80 (2026-10-26) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.8% against the Nifty 500's 6.6% over the same weeks: 1.8x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹1,878.07) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-09-16 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,940.00 on 2026-11-20, 2.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,940.00 against the base's midpoint ₹1,918.20 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,940.00 against the 10-week average ₹1,940.02 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.7% from the pivot ₹2,079.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,079.00 is -2.0% ABOVE the left peak ₹2,038.60 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.8% down from the top, 1.3 months from the start (2026-09-16) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.4 weeks, 2026-09-16 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 96 (first third = 100); -0.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 9.6% under its 52-week high (2026-10-01) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +30.3%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-27 | Second base forming for 93 sessions; pivot ₹2,079.00 is 3.2% above the last close ₹2,014.70 (the same base also meets the base on top of base and flat base rules) | no | clear uptrend |
| Double bottom | 2026-09-16 | Breakout on 2026-11-04 over the pivot ₹2,027.60 on volume +170.3% vs normal; last close ₹2,014.70, -0.6% from the pivot | no | depth, base length |
| Base on top of base | 2026-05-19 | Breakout on 2026-07-27 over the pivot ₹1,803.00 on volume +321.9% vs normal; last close ₹2,014.70, +11.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2025-11-19 | Breakout on 2026-05-04 over the pivot ₹1,474.00 on volume +2503.1% vs normal; last close ₹2,014.70, +36.7% from the pivot | no | vs market, handle length, upper half, above 10wk, handle drop, rs outperform |
| Flat base | 2026-01-01 | Breakout on 2026-05-04 over the pivot ₹1,520.00 on volume +2503.1% vs normal; last close ₹2,014.70, +32.5% from the pivot | no | clear uptrend, flat depth, rs outperform |
| Base on top of base | 2026-02-10 | Breakout on 2026-05-04 over the pivot ₹1,474.00 on volume +2503.1% vs normal; last close ₹2,014.70, +36.7% from the pivot | no | clear uptrend, on top, rs outperform |
| Double bottom | 2026-02-11 | Breakout on 2026-04-22 over the pivot ₹1,449.00 on volume +304.3% vs normal; last close ₹2,014.70, +39.0% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom, rs outperform |
| Double bottom | 2026-01-01 | Breakout on 2026-02-10 over the pivot ₹1,455.00 on volume -14.5% vs normal; last close ₹2,014.70, +38.5% from the pivot | no | clear uptrend, depth, base length, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
