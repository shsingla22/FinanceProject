# INDIACEM — India Cements Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 99 sessions; pivot ₹358.80 is 26.5% above the last close ₹283.60.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/INDIACEM.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -31.9%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-05-31 (26.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.25x the average day of the 10 weeks before them — lighter — week by week 0.19x → 0.40x → 0.13x (mixed), while the price went -13.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,651,330 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 515,225 | 0.19x | -4.3% |
| 2026-12-04 | 5 | 1,071,267 | 0.40x | -3.3% |
| 2026-12-11 | 5 | 345,909 | 0.13x | -6.3% |
| **The 3 weeks** | 14 | 653,341 | **0.25x** | **-13.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹283.60 | ₹485.80 | ₹280.75 | 41.6% | ₹314.92 | ₹354.41 | 2,614,672 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹416.40 | 2026-07-22 | ₹416.40 |
| 1st bottom | 2026-10-19 | ₹286.50 |
| middle of the W | 2026-10-22 | ₹358.80 |
| 2nd bottom -2.0% | 2026-12-11 | ₹280.75 |
| Pivot | 2026-10-22 | ₹358.80 |
| Last close | 2026-12-11 | ₹283.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.3% under the year's high ₹485.80 (2026-01-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.3% from ₹329.75 (2025-07-21) to ₹416.40 (2026-07-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 7.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 11.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 32.6% from the peak ₹416.40 (2026-07-22) to the low ₹280.75 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 32.6% against the Nifty 500's 10.0% over the same weeks: 3.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.7 months, 2026-07-22 to 2026-12-11 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹280.75 (2026-12-11) is -2.0% against the first ₹286.50 (2026-10-19) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹358.80 (2026-10-22) is 13.8% below the peak ₹416.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹358.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 32.6% down from the top, 4.7 months from the start (2026-07-22) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.8 weeks, 2026-07-22 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 87 then 83 (first third = 100); -34.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 42.6% over 47 weeks (2026-01-16 → 2026-12-11) and has improved for 0 weeks since; still 42.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -26.3%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -17.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-22 | Right side of the W forming for 36 sessions; pivot ₹355.45 is 25.3% above the last close ₹283.60 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-06-15 | Breakout on 2026-07-17 over the pivot ₹401.05 on volume +394.5% vs normal; last close ₹283.60, -29.3% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, rs recovery, rs outperform |
| Base on top of base | 2025-12-17 | Breakout on 2026-01-05 over the pivot ₹451.35 on volume +5.4% vs normal; last close ₹283.60, -37.2% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation |
| Double bottom | 2025-10-30 | Breakout on 2025-12-17 over the pivot ₹424.00 on volume +745.3% vs normal; last close ₹283.60, -33.1% from the pivot | no | vs market, base length |
| Ascending base | 2025-09-04 | Breakout on 2025-12-17 over the pivot ₹430.45 on volume +745.3% vs normal; last close ₹283.60, -34.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
