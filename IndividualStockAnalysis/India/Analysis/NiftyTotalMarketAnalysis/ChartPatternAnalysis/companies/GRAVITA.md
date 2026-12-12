# GRAVITA — Gravita India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 234 sessions; pivot ₹1,870.00 is 25.7% above the last close ₹1,487.30.** Does not qualify — fails clear uptrend, base length, second bottom, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GRAVITA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -16.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-11-16 (16.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.62x the average day of the 10 weeks before them — lighter — week by week 0.59x → 0.55x → 0.86x (mixed), while the price went +0.4%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (227,670 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 135,438 | 0.59x | -0.8% |
| 2026-12-04 | 5 | 125,167 | 0.55x | +0.8% |
| 2026-12-08 (in progress) | 2 | 194,710 | 0.86x | +0.4% |
| **The 3 weeks** | 11 | 141,546 | **0.62x** | **+0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,487.30 | ₹1,913.60 | ₹1,266.90 | 22.3% | ₹1,460.11 | ₹1,609.31 | 207,674 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,913.60 | 2025-12-29 | ₹1,913.60 |
| 1st bottom | 2026-04-02 | ₹1,266.90 |
| middle of the W | 2026-07-13 | ₹1,870.00 |
| 2nd bottom +2.6% | 2026-10-26 | ₹1,300.00 |
| Pivot | 2026-07-13 | ₹1,870.00 |
| Last close | 2026-12-08 | ₹1,487.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.3% under the year's high ₹2,369.95 (2024-12-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.7% from ₹1,379.65 (2025-04-07) to ₹1,913.60 (2025-12-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 5 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 11.9%, 4.2%, 4.7%, 4.2%, 4.7%, 4.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-13) traded 99.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-10, 2026-05-08, 2026-07-10, 2026-10-09); 2 such down week(s) (2026-04-02, 2026-07-31) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 33.8% from the peak ₹1,913.60 (2025-12-29) to the low ₹1,266.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.8% against the Nifty 500's 14.8% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.3 months, 2025-12-29 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,300.00 (2026-10-26) is +2.6% against the first ₹1,266.90 (2026-04-02) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,870.00 (2026-07-13) is 2.3% below the peak ₹1,913.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,870.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 33.8% down from the top, 9.9 months from the start (2025-12-29) to the second bottom (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 46.8 weeks, 2025-12-29 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-03-27); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 108 then 96 (first third = 100); -20.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.9% over 22 weeks (2026-07-10 → 2026-12-08) and has improved for 0 weeks since; still 22.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -3.7%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-12 | Flat base forming for 40 sessions; pivot ₹1,555.70 is 4.6% above the last close ₹1,487.30 | no | clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform |
| Flat base | 2026-05-07 | Breakout on 2026-07-10 over the pivot ₹1,853.00 on volume +124.6% vs normal; last close ₹1,487.30, -19.7% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |
| Double bottom | 2026-05-07 | Breakout on 2026-07-07 over the pivot ₹1,784.60 on volume +21.3% vs normal; last close ₹1,487.30, -16.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2025-12-29 | Breakout on 2026-02-10 over the pivot ₹1,689.20 on volume +117.7% vs normal; last close ₹1,487.30, -12.0% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
