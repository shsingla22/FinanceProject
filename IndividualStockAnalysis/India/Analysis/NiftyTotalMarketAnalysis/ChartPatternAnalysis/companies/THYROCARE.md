# THYROCARE — Thyrocare Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 16 sessions; pivot ₹536.35 is 6.8% above the last close ₹502.10.** Does not qualify — fails clear uptrend, depth, vs market, base length, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/THYROCARE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +16.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-05-09 (10.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.46x the average day of the 10 weeks before them — lighter — week by week 0.49x → 0.51x → 0.24x (mixed), while the price went -3.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (809,921 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 400,061 | 0.49x | +0.9% |
| 2026-12-11 | 5 | 413,811 | 0.51x | -5.1% |
| 2026-12-15 (in progress) | 2 | 192,624 | 0.24x | +0.8% |
| **The 3 weeks** | 12 | 371,217 | **0.46x** | **-3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹502.10 | ₹662.00 | ₹342.55 | 24.1% | ₹497.64 | ₹532.72 | 803,172 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹558.15 | 2026-11-23 | ₹558.15 |
| 1st bottom | 2026-11-27 | ₹513.10 |
| middle of the W | 2026-11-30 | ₹536.35 |
| 2nd bottom -3.2% | 2026-12-11 | ₹496.50 |
| Pivot | 2026-11-30 | ₹536.35 |
| Last close | 2026-12-15 | ₹502.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.7% under the year's high ₹662.00 (2026-08-12) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.9% from ₹342.55 (2026-03-23) to ₹558.15 (2026-11-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 6.6%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 17.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 11.0% from the peak ₹558.15 (2026-11-23) to the low ₹496.50 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.0% against the Nifty 500's 1.4% over the same weeks: 7.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.7 months, 2026-11-23 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹496.50 (2026-12-11) is -3.2% against the first ₹513.10 (2026-11-27) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹536.35 (2026-11-30) is 3.9% below the peak ₹558.15 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹536.35 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.0% down from the top, 0.6 months from the start (2026-11-23) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-23 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 95 (first third = 100); -4.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.2% over 17 weeks (2026-08-14 → 2026-12-11) and has improved for 1 weeks since; still 21.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -6.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-20 | Second base forming for 17 sessions; pivot ₹558.15 is 11.2% above the last close ₹502.10 (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-29 | Breakout on 2026-11-20 over the pivot ₹520.80 on volume +1702.6% vs normal; last close ₹502.10, -3.6% from the pivot | no | clear uptrend, flat length, consolidation, rs recovery |
| Base on top of base | 2026-06-08 | Breakout on 2026-08-10 over the pivot ₹617.45 on volume -55.9% vs normal; last close ₹502.10, -18.7% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and base on top of base and flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Double bottom | 2026-06-09 | Breakout on 2026-07-27 over the pivot ₹574.90 on volume +506.2% vs normal; last close ₹502.10, -12.7% from the pivot | no | depth, vs market, base length |
| Cup with handle | 2026-06-09 | Breakout on 2026-06-23 over the pivot ₹553.70 on volume +51.9% vs normal; last close ₹502.10, -9.3% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, shakeout, upper half, consolidation |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-08 over the pivot ₹530.00 on volume +151.6% vs normal; last close ₹502.10, -5.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, consolidation |
| Flat base | 2026-02-18 | Breakout on 2026-05-06 over the pivot ₹439.00 on volume +178.7% vs normal; last close ₹502.10, +14.4% from the pivot | no | clear uptrend, flat depth, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
