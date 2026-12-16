# NBCC — NBCC (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 239 sessions; pivot ₹114.29 is 54.8% above the last close ₹73.82.** Does not qualify — fails vs market, base length, second bottom, wide loose, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NBCC.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -31.7%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2012-04-12 (14.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.78x the average day of the 10 weeks before them — about the same — week by week 0.61x → 0.72x → 1.37x (rising), while the price went -2.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (7,727,150 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 4,718,539 | 0.61x | -2.0% |
| 2026-12-11 | 5 | 5,566,167 | 0.72x | -0.1% |
| 2026-12-15 (in progress) | 2 | 10,613,494 | 1.37x | -0.2% |
| **The 3 weeks** | 12 | 6,054,210 | **0.78x** | **-2.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹73.82 | ₹125.85 | ₹67.02 | 41.3% | ₹74.72 | ₹87.11 | 7,647,799 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹125.85 | 2025-12-29 | ₹125.85 |
| 1st bottom | 2026-03-30 | ₹77.18 |
| middle of the W | 2026-06-18 | ₹114.29 |
| 2nd bottom -4.2% | 2026-10-08 | ₹73.90 |
| Pivot | 2026-06-18 | ₹114.29 |
| Last close | 2026-12-15 | ₹73.82 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.7% under the year's high ₹130.70 (2025-06-09); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 77.8% from ₹70.80 (2025-03-03) to ₹125.85 (2025-12-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 6.7%, 4.7%, 7.6%, 5.2%, 4.2%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 38.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 41.3% from the peak ₹125.85 (2025-12-29) to the low ₹73.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 41.3% against the Nifty 500's 14.8% over the same weeks: 2.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.5 months, 2025-12-29 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹73.90 (2026-10-08) is -4.2% against the first ₹77.18 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹114.29 (2026-06-18) is 9.2% below the peak ₹125.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹114.29 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 41.3% down from the top, 9.3 months from the start (2025-12-29) to the second bottom (2026-10-08) — too deep and too long | ❌ **fail** |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 47.8 weeks, 2025-12-29 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-06, 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 81 (first third = 100); -40.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 40.6% over 51 weeks (2025-12-26 → 2026-12-15) and has improved for 0 weeks since; still 40.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -31.2%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 24 sessions; pivot ₹82.80 is 12.2% above the last close ₹73.82 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-06-01 | Breakout on 2026-06-16 over the pivot ₹108.88 on volume +17.7% vs normal; last close ₹73.82, -32.2% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, breakout volume, consolidation, rs recovery |
| Flat base | 2026-05-08 | Breakout on 2026-06-01 over the pivot ₹102.67 on volume +244.6% vs normal; last close ₹73.82, -28.1% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, consolidation, rs recovery, rs outperform |
| Cup with handle | 2025-09-22 | Breakout on 2025-12-26 over the pivot ₹119.81 on volume +288.4% vs normal; last close ₹73.82, -38.4% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, rounded, handle length, upper half, above 10wk, rs outperform |
| Double bottom | 2025-10-31 | Breakout on 2025-12-26 over the pivot ₹119.64 on volume +288.4% vs normal; last close ₹73.82, -38.3% from the pivot | no | depth, vs market, base length, rs in base, rs outperform |
| Base on top of base | 2025-10-30 | Breakout on 2025-12-26 over the pivot ₹119.81 on volume +288.4% vs normal; last close ₹73.82, -38.4% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows, rs in base, rs outperform |
| Cup with handle | 2025-10-31 | Breakout on 2025-12-22 over the pivot ₹116.24 on volume +14.8% vs normal; last close ₹73.82, -36.5% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, upper half, above 10wk, breakout volume, rs in base, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
