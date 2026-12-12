# SUNPHARMA — Sun Pharmaceutical Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 92 sessions; pivot ₹2,046.90 is 6.2% above the last close ₹1,927.00.** Does not qualify — fails flat depth, rs in base, rs outperform.

![weekly chart with the general market](../charts/SUNPHARMA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +6.7%, Nifty 500 +1.6%, Nifty 100 +0.4%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-08 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.06x the average day of the 10 weeks before them — about the same — week by week 1.01x → 1.26x → 0.88x (mixed), while the price went +2.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,002,073 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,030,953 | 1.01x | +0.8% |
| 2026-12-04 | 5 | 2,520,070 | 1.26x | -1.4% |
| 2026-12-11 | 5 | 1,769,978 | 0.88x | +2.9% |
| **The 3 weeks** | 14 | 2,112,432 | **1.06x** | **+2.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,927.00 | ₹2,046.90 | ₹1,583.70 | 5.9% | ₹1,842.37 | ₹1,866.33 | 2,091,102 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,046.90 | 2026-07-31 | ₹2,046.90 |
| low −16% | 2026-10-22 | ₹1,719.10 |
| Pivot | 2026-07-31 | ₹2,046.90 |
| Last close | 2026-12-11 | ₹1,927.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.2% from ₹1,548.00 (2025-09-26) to ₹2,046.90 (2026-07-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.4%; the stock's usual weekly range 4.0%); ranges 10.8%, 3.9%, 3.1%, 4.2%, 5.2%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 65.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 92 sessions (18.4 weeks) from 2026-07-31 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.0% from the base's high ₹2,046.90 to its low ₹1,719.10 (2026-10-22) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -3.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +17.0% from the double bottom pivot ₹1,749.20 (breakout 2026-04-29) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.0% down from the top, 2.7 months from the start (2026-07-31) to the low (2026-10-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.4 weeks, 2026-07-31 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 97 (first third = 100); -6.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.9% over 4 weeks (2026-03-27 → 2026-04-24) and has improved for 33 weeks since; still 6.8% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +7.4%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-30 | Second base forming for 10 sessions; pivot ₹1,970.00 is 2.2% above the last close ₹1,927.00 | no | second length, market new lows, consolidation, rs outperform |
| Cup with handle | 2026-07-31 | Breakout on 2026-11-30 over the pivot ₹1,943.90 on volume +141.6% vs normal; last close ₹1,927.00, -0.9% from the pivot | no | rounded, upper half, no wedge, rs in base, rs outperform |
| Base on top of base | 2026-11-08 | Breakout on 2026-11-30 over the pivot ₹1,943.90 on volume +141.6% vs normal; last close ₹1,927.00, -0.9% from the pivot | no | prior uptrend, second length, market new lows, consolidation, rs outperform |
| Double bottom | 2026-07-31 | Breakout on 2026-11-08 over the pivot ₹1,891.50 on volume -45.7% vs normal; last close ₹1,927.00, +1.9% from the pivot | no | depth, handle length, upper half, above 10wk, breakout volume, rs in base |
| Cup with handle | 2026-08-31 | Breakout on 2026-11-06 over the pivot ₹1,855.00 on volume +27.4% vs normal; last close ₹1,927.00, +3.9% from the pivot | no | prior uptrend, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base, rs outperform |
| Double bottom | 2026-08-31 | Breakout on 2026-11-06 over the pivot ₹1,855.00 on volume +27.4% vs normal; last close ₹1,927.00, +3.9% from the pivot | no | prior uptrend, base length, breakout volume, rs in base, rs outperform |
| Base on top of base | 2026-07-09 | Breakout on 2026-07-27 over the pivot ₹1,966.50 on volume +137.1% vs normal; last close ₹1,927.00, -2.0% from the pivot | no | prior uptrend, second length, market new lows, consolidation |
| Base on top of base | 2026-05-18 | Breakout on 2026-07-09 over the pivot ₹1,929.50 on volume +62.5% vs normal; last close ₹1,927.00, -0.1% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, market new lows |
| Cup with handle | 2025-12-01 | Breakout on 2026-05-06 over the pivot ₹1,843.00 on volume -18.2% vs normal; last close ₹1,927.00, +4.6% from the pivot | no | clear uptrend, prior uptrend, rounded, handle length, upper half, above 10wk, handle drop, breakout volume, rs recovery |
| Double bottom | 2025-12-01 | Breakout on 2026-05-06 over the pivot ₹1,843.00 on volume -18.2% vs normal; last close ₹1,927.00, +4.6% from the pivot | no | clear uptrend, prior uptrend, second bottom, breakout volume, rs recovery |
| Base on top of base | 2025-11-28 | Breakout on 2026-05-06 over the pivot ₹1,849.00 on volume -18.2% vs normal; last close ₹1,927.00, +4.2% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend, breakout volume, rs recovery |
| Double bottom | 2026-03-11 | Breakout on 2026-04-29 over the pivot ₹1,749.20 on volume +157.6% vs normal; last close ₹1,927.00, +10.2% from the pivot | no | prior uptrend, base length, rs in base, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
