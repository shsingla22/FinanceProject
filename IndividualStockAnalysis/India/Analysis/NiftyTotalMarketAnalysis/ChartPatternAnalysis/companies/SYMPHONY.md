# SYMPHONY — SYMPHONY LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 20 sessions; pivot ₹546.00 is 6.8% above the last close ₹511.05.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SYMPHONY.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 914). It ranks 914 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -42.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-06-15 (15.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.40x the average day of the 10 weeks before them — lighter — week by week 0.44x → 0.28x → 0.61x (mixed), while the price went -4.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (75,671 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 33,122 | 0.44x | -2.3% |
| 2026-12-11 | 5 | 21,106 | 0.28x | -0.7% |
| 2026-12-15 (in progress) | 2 | 46,352 | 0.61x | -1.8% |
| **The 3 weeks** | 12 | 30,320 | **0.40x** | **-4.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹511.05 | ₹970.45 | ₹476.05 | 47.3% | ₹524.00 | ₹603.48 | 67,816 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹568.45 | 2026-11-17 | ₹568.45 |
| 1st bottom | 2026-11-26 | ₹521.35 |
| middle of the W | 2026-11-27 | ₹546.00 |
| 2nd bottom -2.5% | 2026-12-15 | ₹508.45 |
| Pivot | 2026-11-27 | ₹546.00 |
| Last close | 2026-12-15 | ₹511.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 41.4% under the year's high ₹970.45 (2026-02-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.4% from ₹476.05 (2026-10-28) to ₹568.45 (2026-11-17) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 54.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.6% from the peak ₹568.45 (2026-11-17) to the low ₹508.45 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.6% against the Nifty 500's 1.4% over the same weeks: 7.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.9 months, 2026-11-17 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹508.45 (2026-12-15) is -2.5% against the first ₹521.35 (2026-11-26) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹546.00 (2026-11-27) is 3.9% below the peak ₹568.45 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹546.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.6% down from the top, 0.9 months from the start (2026-11-17) to the second bottom (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-17 to 2026-12-15 — a square box (4–7 weeks, 10.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 94 (first third = 100); -6.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 47.0% over 46 weeks (2026-02-01 → 2026-12-15) and has improved for 0 weeks since; still 47.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -24.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-17 | Flat base forming for 20 sessions; pivot ₹568.45 is 11.2% above the last close ₹511.05 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-11-06 | Breakout on 2026-02-04 over the pivot ₹940.50 on volume -25.8% vs normal; last close ₹511.05, -45.7% from the pivot | no | clear uptrend, prior uptrend, vs market, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
