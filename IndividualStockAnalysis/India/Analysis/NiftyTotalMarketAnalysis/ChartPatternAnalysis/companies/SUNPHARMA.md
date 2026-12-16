# SUNPHARMA — Sun Pharmaceutical Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 94 sessions; pivot ₹2,047.90 is 0.3% above the last close ₹2,042.60.** Does not qualify — fails flat depth, rs in base.

![weekly chart with the general market](../charts/SUNPHARMA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +15.0%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-08 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.31x the average day of the 10 weeks before them — heavier — week by week 1.25x → 0.88x → 2.52x (mixed), while the price went +7.5%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,013,555 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,520,070 | 1.25x | -1.4% |
| 2026-12-11 | 5 | 1,769,978 | 0.88x | +2.9% |
| 2026-12-15 (in progress) | 2 | 5,081,183 | 2.52x | +6.0% |
| **The 3 weeks** | 12 | 2,634,384 | **1.31x** | **+7.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,042.60 | ₹2,047.90 | ₹1,583.70 | 0.3% | ₹1,870.63 | ₹1,872.93 | 2,195,571 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −16% | 2026-10-22 | ₹1,719.10 |
| base high ₹2,047.90 | 2026-12-15 | ₹2,047.90 |
| Pivot | 2026-12-15 | ₹2,047.90 |
| Last close | 2026-12-15 | ₹2,042.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.2% from ₹1,548.00 (2025-09-26) to ₹2,046.90 (2026-07-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.4%; the stock's usual weekly range 4.0%); ranges 3.9%, 3.1%, 4.2%, 5.2%, 3.3%, 4.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 65.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 94 sessions (18.8 weeks) from 2026-07-31 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.1% from the base's high ₹2,047.90 to its low ₹1,719.10 (2026-10-22) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +17.0% from the double bottom pivot ₹1,749.20 (breakout 2026-04-29) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.0% down from the top, 2.7 months from the start (2026-07-31) to the low (2026-10-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.8 weeks, 2026-07-31 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 98 (first third = 100); -0.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.1% under its 52-week high (2026-03-27), back from a 15.9% fall — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +13.1%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-30 | Breakout on 2026-12-14 over the pivot ₹1,970.00 on volume +165.0% vs normal; last close ₹2,042.60, +3.7% from the pivot | no | second length, market new lows, consolidation, rs outperform |
| Cup with handle | 2026-07-31 | Breakout on 2026-11-30 over the pivot ₹1,943.90 on volume +141.6% vs normal; last close ₹2,042.60, +5.1% from the pivot | no | rounded, upper half, no wedge, rs in base, rs outperform |
| Base on top of base | 2026-11-08 | Breakout on 2026-11-30 over the pivot ₹1,943.90 on volume +141.6% vs normal; last close ₹2,042.60, +5.1% from the pivot | no | prior uptrend, second length, market new lows, consolidation, rs outperform |
| Double bottom | 2026-07-31 | Breakout on 2026-11-08 over the pivot ₹1,891.50 on volume -45.7% vs normal; last close ₹2,042.60, +8.0% from the pivot | no | depth, handle length, upper half, above 10wk, breakout volume, rs in base |
| Cup with handle | 2026-08-31 | Breakout on 2026-11-06 over the pivot ₹1,855.00 on volume +27.4% vs normal; last close ₹2,042.60, +10.1% from the pivot | no | prior uptrend, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base, rs outperform |
| Double bottom | 2026-08-31 | Breakout on 2026-11-06 over the pivot ₹1,855.00 on volume +27.4% vs normal; last close ₹2,042.60, +10.1% from the pivot | no | prior uptrend, base length, breakout volume, rs in base, rs outperform |
| Base on top of base | 2026-07-09 | Breakout on 2026-07-27 over the pivot ₹1,966.50 on volume +137.1% vs normal; last close ₹2,042.60, +3.9% from the pivot | no | prior uptrend, second length, market new lows, consolidation |
| Base on top of base | 2026-05-18 | Breakout on 2026-07-09 over the pivot ₹1,929.50 on volume +62.5% vs normal; last close ₹2,042.60, +5.9% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, market new lows |
| Cup with handle | 2025-12-01 | Breakout on 2026-05-06 over the pivot ₹1,843.00 on volume -18.2% vs normal; last close ₹2,042.60, +10.8% from the pivot | no | clear uptrend, prior uptrend, rounded, handle length, upper half, above 10wk, handle drop, breakout volume, rs recovery |
| Double bottom | 2025-12-01 | Breakout on 2026-05-06 over the pivot ₹1,843.00 on volume -18.2% vs normal; last close ₹2,042.60, +10.8% from the pivot | no | clear uptrend, prior uptrend, second bottom, breakout volume, rs recovery |
| Base on top of base | 2025-11-28 | Breakout on 2026-05-06 over the pivot ₹1,849.00 on volume -18.2% vs normal; last close ₹2,042.60, +10.5% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend, breakout volume, rs recovery |
| Double bottom | 2026-03-11 | Breakout on 2026-04-29 over the pivot ₹1,749.20 on volume +157.6% vs normal; last close ₹2,042.60, +16.8% from the pivot | no | prior uptrend, base length, rs in base, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
