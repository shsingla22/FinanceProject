# AIIL — Authum Investment & Infrastructure Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 24 sessions; pivot ₹572.70 is 8.4% above the last close ₹528.30.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, rs in base, rs outperform.

![weekly chart with the general market](../charts/AIIL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +4.0%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-04-23 (2.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.43x the average day of the 10 weeks before them — lighter — week by week 0.37x → 0.35x → 0.80x (mixed), while the price went -4.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (200,507 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 74,695 | 0.37x | +0.8% |
| 2026-12-11 | 5 | 69,997 | 0.35x | -4.0% |
| 2026-12-15 (in progress) | 2 | 159,962 | 0.80x | -1.2% |
| **The 3 weeks** | 12 | 86,949 | **0.43x** | **-4.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹528.30 | ₹683.00 | ₹400.00 | 22.7% | ₹545.19 | ₹539.90 | 175,962 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹604.00 | 2026-11-11 | ₹604.00 |
| 1st bottom | 2026-11-23 | ₹544.40 |
| middle of the W | 2026-12-07 | ₹572.70 |
| 2nd bottom -4.1% | 2026-12-14 | ₹522.10 |
| Pivot | 2026-12-07 | ₹572.70 |
| Last close | 2026-12-15 | ₹528.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.6% under the year's high ₹683.00 (2026-01-13) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 51.0% from ₹400.00 (2026-03-09) to ₹604.00 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 79.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.6% from the peak ₹604.00 (2026-11-11) to the low ₹522.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.6% against the Nifty 500's 1.4% over the same weeks: 9.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-11 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹522.10 (2026-12-14) is -4.1% against the first ₹544.40 (2026-11-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹572.70 (2026-12-07) is 5.2% below the peak ₹604.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹572.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.6% down from the top, 1.1 months from the start (2026-11-11) to the second bottom (2026-12-14) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-11 to 2026-12-15 — a square box (4–7 weeks, 13.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 93 (first third = 100); -10.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.5% over 7 weeks (2026-01-16 → 2026-03-06) and has improved for 41 weeks since; still 18.8% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -5.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-08 | Second base forming for 26 sessions; pivot ₹604.00 is 14.3% above the last close ₹528.30 (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs in base, rs outperform |
| Double bottom | 2026-08-06 | Breakout on 2026-11-08 over the pivot ₹575.25 on volume -43.6% vs normal; last close ₹528.30, -8.2% from the pivot | no | clear uptrend, vs market, second bottom, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Cup with handle | 2026-06-15 | Breakout on 2026-08-06 over the pivot ₹584.85 on volume +323.3% vs normal; last close ₹528.30, -9.7% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, no wedge, rs recovery |
| Base on top of base | 2026-06-15 | Breakout on 2026-08-06 over the pivot ₹584.85 on volume +323.3% vs normal; last close ₹528.30, -9.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Flat base | 2026-05-21 | Breakout on 2026-06-15 over the pivot ₹547.00 on volume +950.1% vs normal; last close ₹528.30, -3.4% from the pivot | no | clear uptrend, flat length, flat depth, consolidation, rs recovery |
| Cup with handle | 2026-03-25 | Breakout on 2026-05-21 over the pivot ₹522.45 on volume -0.5% vs normal; last close ₹528.30, +1.1% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, handle drop, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-04-28 | Breakout on 2026-05-21 over the pivot ₹522.45 on volume -0.5% vs normal; last close ₹528.30, +1.1% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2025-10-13 | Breakout on 2026-01-13 over the pivot ₹640.52 on volume +588.3% vs normal; last close ₹528.30, -17.5% from the pivot — since fallen below the base's last low | no | vs market, shakeout, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
