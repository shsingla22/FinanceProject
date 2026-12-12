# ATGL — Adani Total Gas Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 104 sessions; pivot ₹674.80 is 23.9% above the last close ₹544.50.** Does not qualify — fails clear uptrend, vs market, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ATGL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -9.5%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-11-05 (8.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.25x the average day of the 10 weeks before them — lighter — week by week 0.28x → 0.24x → 0.21x (falling), while the price went -3.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,526,314 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 429,920 | 0.28x | -3.0% |
| 2026-12-04 | 5 | 362,544 | 0.24x | -0.2% |
| 2026-12-08 (in progress) | 2 | 318,735 | 0.21x | -0.4% |
| **The 3 weeks** | 11 | 379,079 | **0.25x** | **-3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹544.50 | ₹859.85 | ₹462.80 | 36.7% | ₹556.51 | ₹634.75 | 511,202 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹750.00 | 2026-07-10 | ₹750.00 |
| 1st bottom | 2026-09-15 | ₹576.40 |
| middle of the W | 2026-09-18 | ₹674.80 |
| 2nd bottom -2.8% | 2026-10-08 | ₹560.00 |
| Pivot | 2026-09-18 | ₹674.80 |
| Last close | 2026-12-08 | ₹544.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.8% under the year's high ₹859.85 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.1% from ₹462.80 (2026-03-09) to ₹750.00 (2026-07-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 9.2%, 3.9%, 4.1%, 5.6%, 3.0%, 2.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 10.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.3% from the peak ₹750.00 (2026-07-10) to the low ₹560.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.3% against the Nifty 500's 9.2% over the same weeks: 2.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 5.0 months, 2026-07-10 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹560.00 (2026-10-08) is -2.8% against the first ₹576.40 (2026-09-15) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹674.80 (2026-09-18) is 10.0% below the peak ₹750.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹674.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 25.3% down from the top, 3.0 months from the start (2026-07-10) to the second bottom (2026-10-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.8 weeks, 2026-07-10 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04, 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 83 (first third = 100); -27.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.3% over 28 weeks (2026-05-29 → 2026-12-08) and has improved for 0 weeks since; still 34.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -25.8%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 19 sessions; pivot ₹594.50 is 9.2% above the last close ₹544.50 | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-26 over the pivot ₹684.90 on volume +283.7% vs normal; last close ₹544.50, -20.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-03-12 | Breakout on 2026-04-28 over the pivot ₹649.50 on volume +166.7% vs normal; last close ₹544.50, -16.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, no wedge, consolidation, rs recovery |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-28 over the pivot ₹651.00 on volume +166.7% vs normal; last close ₹544.50, -16.4% from the pivot | no | clear uptrend, prior uptrend, short advance, consolidation, rs recovery |
| Double bottom | 2026-01-01 | Breakout on 2026-03-11 over the pivot ₹538.20 on volume +2570.8% vs normal; last close ₹544.50, +1.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Flat base | 2026-02-09 | Breakout on 2026-03-11 over the pivot ₹564.80 on volume +2570.8% vs normal; last close ₹544.50, -3.6% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
