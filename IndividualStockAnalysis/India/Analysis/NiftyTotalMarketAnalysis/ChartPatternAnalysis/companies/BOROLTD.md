# BOROLTD — BOROSIL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 19 sessions; pivot ₹338.60 is 6.6% above the last close ₹317.75.** Does not qualify — fails depth, vs market, base length, consolidation.

![weekly chart with the general market](../charts/BOROLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 999). It ranks 999 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +2.4%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-07-22 (6.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹213.73 on 2026-03-23, with the Nifty 500 in a correction, and is +48.7% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.19x the average day of the 10 weeks before them — lighter — week by week 0.16x → 0.18x → 0.21x (rising), while the price went -2.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (998,361 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 160,006 | 0.16x | -5.0% |
| 2026-12-04 | 5 | 177,912 | 0.18x | +2.9% |
| 2026-12-11 | 5 | 211,245 | 0.21x | -0.7% |
| **The 3 weeks** | 14 | 184,700 | **0.19x** | **-2.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹317.75 | ₹346.95 | ₹213.73 | 8.4% | ₹296.27 | ₹260.14 | 889,785 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹346.95 | 2026-11-16 | ₹346.95 |
| 1st bottom | 2026-11-27 | ₹305.60 |
| middle of the W | 2026-12-08 | ₹338.60 |
| 2nd bottom +1.0% | 2026-12-11 | ₹308.65 |
| Pivot | 2026-12-08 | ₹338.60 |
| Last close | 2026-12-11 | ₹317.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.8% under the year's high ₹349.80 (2025-11-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.3% from ₹213.73 (2026-03-23) to ₹346.95 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 9.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 28.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 11.9% from the peak ₹346.95 (2026-11-16) to the low ₹305.60 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.9% against the Nifty 500's 1.4% over the same weeks: 8.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-11-16 to 2026-12-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹308.65 (2026-12-11) is +1.0% against the first ₹305.60 (2026-11-27) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹338.60 (2026-12-08) is 2.4% below the peak ₹346.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹338.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.9% down from the top, 0.8 months from the start (2026-11-16) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-16 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 99 (first third = 100); -3.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.4% under its 52-week high (2026-11-20) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +46.1%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-16 | Second base forming for 19 sessions; pivot ₹346.95 is 9.2% above the last close ₹317.75 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation |
| Saucer with handle | 2025-11-04 | Breakout on 2026-11-16 over the pivot ₹334.00 on volume +467.0% vs normal; last close ₹317.75, -4.9% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, vs market, shakeout, rs recovery |
| Base on top of base | 2026-07-13 | Breakout on 2026-09-30 over the pivot ₹289.00 on volume +69.2% vs normal; last close ₹317.75, +9.9% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, on top, rs recovery |
| Cup with handle | 2026-08-25 | Breakout on 2026-09-28 over the pivot ₹274.86 on volume +142.4% vs normal; last close ₹317.75, +15.6% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, handle drop, consolidation, rs recovery |
| Double bottom | 2026-08-25 | Breakout on 2026-09-28 over the pivot ₹274.86 on volume +142.4% vs normal; last close ₹317.75, +15.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs recovery |
| Ascending base | 2026-04-01 | Breakout on 2026-09-23 over the pivot ₹266.00 on volume -69.7% vs normal; last close ₹317.75, +19.5% from the pivot | no | clear uptrend, prior uptrend, market pullbacks, breakout volume, rs recovery |
| Cup with handle | 2026-07-13 | Breakout on 2026-08-20 over the pivot ₹255.00 on volume +103.3% vs normal; last close ₹317.75, +24.6% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Double bottom | 2026-07-13 | Breakout on 2026-08-20 over the pivot ₹255.00 on volume +103.3% vs normal; last close ₹317.75, +24.6% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs recovery, rs outperform |
| Cup with handle | 2026-04-17 | Breakout on 2026-07-13 over the pivot ₹252.00 on volume +468.3% vs normal; last close ₹317.75, +26.1% from the pivot | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-04-17 | Breakout on 2026-07-13 over the pivot ₹252.00 on volume +468.3% vs normal; last close ₹317.75, +26.1% from the pivot | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, rs recovery, rs outperform |
| Flat base | 2026-03-11 | Breakout on 2026-04-16 over the pivot ₹264.00 on volume -51.7% vs normal; last close ₹317.75, +20.4% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
