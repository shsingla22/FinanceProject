# SUZLON — Suzlon Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 270 sessions; pivot ₹60.45 is 73.3% above the last close ₹34.88.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, wide loose, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SUZLON.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -34.7%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-10-19 (21.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.65x the average day of the 10 weeks before them — lighter — week by week 0.59x → 0.71x → 0.59x (mixed), while the price went -5.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (77,452,775 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 45,890,428 | 0.59x | -1.6% |
| 2026-12-04 | 5 | 55,316,286 | 0.71x | -3.2% |
| 2026-12-08 (in progress) | 2 | 45,938,970 | 0.59x | -0.9% |
| **The 3 weeks** | 11 | 50,183,735 | **0.65x** | **-5.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹34.88 | ₹60.45 | ₹33.15 | 42.3% | ₹37.16 | ₹45.77 | 73,135,142 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹61.50 | 2025-11-06 | ₹61.50 |
| 1st bottom | 2026-03-09 | ₹38.19 |
| middle of the W | 2026-06-19 | ₹60.45 |
| 2nd bottom -4.9% | 2026-10-08 | ₹36.31 |
| Pivot | 2026-06-19 | ₹60.45 |
| Last close | 2026-12-08 | ₹34.88 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.2% under the year's high ₹74.30 (2025-05-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.3% from ₹46.15 (2025-04-07) to ₹61.50 (2025-11-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 15.7%, 4.4%, 6.6%, 4.7%, 6.9%, 2.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 25.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 41.0% from the peak ₹61.50 (2025-11-06) to the low ₹36.31 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 41.0% against the Nifty 500's 14.8% over the same weeks: 2.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 13.0 months, 2025-11-06 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹36.31 (2026-10-08) is -4.9% against the first ₹38.19 (2026-03-09) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹60.45 (2026-06-19) is 1.7% below the peak ₹61.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹60.45 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 41.0% down from the top, 11.0 months from the start (2025-11-06) to the second bottom (2026-10-08) — too deep and too long | ❌ **fail** |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 54.0 weeks, 2025-11-06 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-30); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-02-27, 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 110 then 84 (first third = 100); -41.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 43.9% over 25 weeks (2026-06-19 → 2026-12-08) and has improved for 0 weeks since; still 43.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -35.9%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 19 sessions; pivot ₹39.59 is 13.5% above the last close ₹34.88 | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-29 | Breakout on 2026-06-17 over the pivot ₹59.24 on volume +48.3% vs normal; last close ₹34.88, -41.1% from the pivot — since fallen below the base's last low | no | clear uptrend, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
