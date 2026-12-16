# DBL — Dilip Buildcon Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 151 sessions; pivot ₹474.70 is 27.1% above the last close ₹373.45.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/DBL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -19.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-08-11 (10.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.56x the average day of the 10 weeks before them — lighter — week by week 0.32x → 0.91x → 0.29x (mixed), while the price went -4.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (278,586 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 88,184 | 0.32x | -0.4% |
| 2026-12-11 | 5 | 252,291 | 0.91x | -0.7% |
| 2026-12-15 (in progress) | 2 | 81,327 | 0.29x | -3.1% |
| **The 3 weeks** | 12 | 155,419 | **0.56x** | **-4.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹373.45 | ₹497.00 | ₹352.80 | 24.9% | ₹388.80 | ₹410.57 | 249,701 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹497.00 | 2026-05-11 | ₹497.00 |
| 1st bottom | 2026-07-24 | ₹381.55 |
| middle of the W | 2026-08-05 | ₹474.70 |
| 2nd bottom +2.2% | 2026-09-07 | ₹390.00 |
| Pivot | 2026-08-05 | ₹474.70 |
| Last close | 2026-12-15 | ₹373.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.0% under the year's high ₹585.00 (2025-09-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.1% from ₹382.05 (2026-03-27) to ₹497.00 (2026-05-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 7.9%); ranges 6.0%, 8.4%, 6.1%, 4.6%, 5.5%, 4.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 14.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-24, 2026-07-31, 2026-09-11); 1 such down week(s) (2026-11-20) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.2% from the peak ₹497.00 (2026-05-11) to the low ₹381.55 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.2% against the Nifty 500's 3.7% over the same weeks: 6.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.2 months, 2026-05-11 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹390.00 (2026-09-07) is +2.2% against the first ₹381.55 (2026-07-24) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹474.70 (2026-08-05) is 4.5% below the peak ₹497.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹474.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.2% down from the top, 3.9 months from the start (2026-05-11) to the second bottom (2026-09-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 30.2 weeks, 2026-05-11 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-17), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 88 (first third = 100); -21.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.5% over 32 weeks (2026-05-08 → 2026-12-15) and has improved for 0 weeks since; still 25.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -13.5%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-13 | Right side of the W forming for 22 sessions; pivot ₹414.70 is 11.0% above the last close ₹373.45 | no | clear uptrend, prior uptrend, depth, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-13 | Flat base forming for 22 sessions; pivot ₹414.95 is 11.1% above the last close ₹373.45 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-02-11 | Breakout on 2026-04-28 over the pivot ₹461.65 on volume +29.6% vs normal; last close ₹373.45, -19.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-03-11 | Breakout on 2026-04-27 over the pivot ₹463.30 on volume -36.9% vs normal; last close ₹373.45, -19.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, shakeout, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
