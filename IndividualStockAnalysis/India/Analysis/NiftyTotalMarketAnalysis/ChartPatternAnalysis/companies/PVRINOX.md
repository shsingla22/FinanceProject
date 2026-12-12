# PVRINOX — PVR INOX Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹1,747.00 is 6.1% above the last close ₹1,646.90.** Does not qualify — fails flat length, consolidation.

![weekly chart with the general market](../charts/PVRINOX.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +51.0%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-01-04 (20.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.80x the average day of the 10 weeks before them — about the same — week by week 0.79x → 1.04x → 0.57x (mixed), while the price went -0.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (889,347 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 705,425 | 0.79x | +1.6% |
| 2026-12-04 | 5 | 928,529 | 1.04x | +0.1% |
| 2026-12-11 | 5 | 506,696 | 0.57x | -2.0% |
| **The 3 weeks** | 14 | 714,130 | **0.80x** | **-0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,646.90 | ₹1,747.00 | ₹907.40 | 5.7% | ₹1,551.60 | ₹1,251.14 | 910,431 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,747.00 | 2026-11-19 | ₹1,747.00 |
| low −7% | 2026-11-26 | ₹1,626.00 |
| Pivot | 2026-11-19 | ₹1,747.00 |
| Last close | 2026-12-11 | ₹1,646.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 92.5% from ₹907.40 (2026-03-30) to ₹1,747.00 (2026-11-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 7.4%, 6.4%, 4.6%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 71.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-19 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 6.9% from the base's high ₹1,747.00 to its low ₹1,626.00 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 6.9% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +69.2% from the double bottom pivot ₹1,032.40 (breakout 2026-07-24) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.9% down from the top, 0.2 months from the start (2026-11-19) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-19 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 98 (first third = 100); -0.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.0% under its 52-week high (2026-11-27) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +74.2%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-21 | Breakout on 2026-10-12 over the pivot ₹1,374.80 on volume +71.7% vs normal; last close ₹1,646.90, +19.8% from the pivot | no | second length, consolidation |
| Base on top of base | 2026-08-04 | Breakout on 2026-09-18 over the pivot ₹1,284.50 on volume +78.6% vs normal; last close ₹1,646.90, +28.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Flat base | 2026-02-11 | Breakout on 2026-07-27 over the pivot ₹1,113.75 on volume +527.4% vs normal; last close ₹1,646.90, +47.9% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Base on top of base | 2026-04-29 | Breakout on 2026-07-27 over the pivot ₹1,110.00 on volume +527.4% vs normal; last close ₹1,646.90, +48.4% from the pivot | no | clear uptrend, prior uptrend, market new lows, rs recovery |
| Double bottom | 2026-05-11 | Breakout on 2026-07-24 over the pivot ₹1,032.40 on volume +742.9% vs normal; last close ₹1,646.90, +59.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs recovery |
| Double bottom | 2026-02-11 | Breakout on 2026-04-28 over the pivot ₹1,040.00 on volume +132.9% vs normal; last close ₹1,646.90, +58.4% from the pivot | no | clear uptrend, base length, second bottom, rs recovery, rs outperform |
| Cup with handle | 2026-03-11 | Breakout on 2026-04-22 over the pivot ₹985.00 on volume -28.9% vs normal; last close ₹1,646.90, +67.2% from the pivot | no | clear uptrend, prior uptrend, base length, shakeout, upper half, above 10wk, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
