# SONATSOFTW — Sonata Software Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 232 sessions; pivot ₹359.50 is 63.8% above the last close ₹219.48.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, wide loose, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SONATSOFTW.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -37.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1999-07-28 (27.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.96x the average day of the 10 weeks before them — about the same — week by week 0.75x → 1.18x → 0.93x (mixed), while the price went -6.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,227,106 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 916,920 | 0.75x | -5.1% |
| 2026-12-11 | 5 | 1,452,426 | 1.18x | +1.6% |
| 2026-12-15 (in progress) | 2 | 1,143,146 | 0.93x | -2.7% |
| **The 3 weeks** | 12 | 1,177,752 | **0.96x** | **-6.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹219.48 | ₹374.50 | ₹207.15 | 41.4% | ₹232.77 | ₹267.54 | 1,276,019 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹374.50 | 2026-01-07 | ₹374.50 |
| 1st bottom | 2026-03-30 | ₹207.15 |
| middle of the W | 2026-08-05 | ₹359.50 |
| 2nd bottom +3.0% | 2026-12-15 | ₹213.30 |
| Pivot | 2026-08-05 | ₹359.50 |
| Last close | 2026-12-15 | ₹219.48 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.9% under the year's high ₹634.05 (2025-01-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.8% from ₹286.40 (2025-04-07) to ₹374.50 (2026-01-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-20) traded 26.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 6 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05, 2026-06-19, 2026-07-17, 2026-10-16); 1 such down week(s) (2026-07-03) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 44.7% from the peak ₹374.50 (2026-01-07) to the low ₹207.15 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 44.7% against the Nifty 500's 14.5% over the same weeks: 3.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.2 months, 2026-01-07 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹213.30 (2026-12-15) is +3.0% against the first ₹207.15 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹359.50 (2026-08-05) is 4.0% below the peak ₹374.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹359.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 44.7% down from the top, 11.2 months from the start (2026-01-07) to the second bottom (2026-12-15) — too deep and too long | ❌ **fail** |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 46.4 weeks, 2026-01-07 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-03-13, 2026-07-03); 6 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-06), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 88 (first third = 100); -39.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 41.2% over 51 weeks (2025-12-26 → 2026-12-15) and has improved for 0 weeks since; still 41.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -15.7%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-11 | Right side of the W forming for 24 sessions; pivot ₹241.79 is 10.2% above the last close ₹219.48 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-11 | Flat base forming for 24 sessions; pivot ₹264.50 is 20.5% above the last close ₹219.48 | no | clear uptrend, prior uptrend, flat length, flat depth, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-06-16 | Breakout on 2026-08-03 over the pivot ₹329.50 on volume +80.2% vs normal; last close ₹219.48, -33.4% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, on top, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-06-18 | Breakout on 2026-07-13 over the pivot ₹294.00 on volume +864.1% vs normal; last close ₹219.48, -25.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-05-08 | Breakout on 2026-06-16 over the pivot ₹292.40 on volume +1292.9% vs normal; last close ₹219.48, -24.9% from the pivot | no | clear uptrend, vs market, base length, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-16 over the pivot ₹307.90 on volume +1292.9% vs normal; last close ₹219.48, -28.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-16 | Breakout on 2026-05-08 over the pivot ₹291.40 on volume +2228.2% vs normal; last close ₹219.48, -24.7% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, consolidation, rs recovery, rs outperform |
| Cup with handle | 2025-11-13 | Breakout on 2026-01-07 over the pivot ₹370.85 on volume +337.2% vs normal; last close ₹219.48, -40.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, rs outperform |
| Double bottom | 2025-11-13 | Breakout on 2026-01-07 over the pivot ₹370.85 on volume +337.2% vs normal; last close ₹219.48, -40.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
