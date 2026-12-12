# BAJEL — BAJEL PROJECTS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 80 sessions; pivot ₹175.68 is 19.8% above the last close ₹146.62.** Does not qualify — fails clear uptrend, vs market, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BAJEL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,177). It ranks 1,177 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -18.1%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-12-19 (3.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.47x the average day of the 10 weeks before them — lighter — week by week 0.45x → 0.45x → 0.56x (rising), while the price went -6.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (272,326 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 122,988 | 0.45x | -2.2% |
| 2026-12-04 | 5 | 123,414 | 0.45x | -5.4% |
| 2026-12-08 (in progress) | 2 | 153,840 | 0.56x | +0.8% |
| **The 3 weeks** | 11 | 128,791 | **0.47x** | **-6.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹146.62 | ₹215.50 | ₹135.10 | 32.0% | ₹156.59 | ₹176.40 | 260,665 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹201.00 | 2026-08-13 | ₹201.00 |
| 1st bottom | 2026-10-23 | ₹145.25 |
| middle of the W | 2026-10-27 | ₹175.68 |
| 2nd bottom -0.2% | 2026-12-03 | ₹145.00 |
| Pivot | 2026-10-27 | ₹175.68 |
| Last close | 2026-12-08 | ₹146.62 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.5% under the year's high ₹255.90 (2025-08-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 48.8% from ₹135.10 (2026-03-30) to ₹201.00 (2026-08-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 7.6%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 24.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 27.9% from the peak ₹201.00 (2026-08-13) to the low ₹145.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.9% against the Nifty 500's 9.4% over the same weeks: 3.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.8 months, 2026-08-13 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹145.00 (2026-12-03) is -0.2% against the first ₹145.25 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹175.68 (2026-10-27) is 12.6% below the peak ₹201.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹175.68 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.9% down from the top, 3.7 months from the start (2026-08-13) to the second bottom (2026-12-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.0 weeks, 2026-08-13 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 81 (first third = 100); -24.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.4% over 27 weeks (2026-06-05 → 2026-12-08) and has improved for 0 weeks since; still 32.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -23.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -17.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-27 | Flat base forming for 30 sessions; pivot ₹175.68 is 19.8% above the last close ₹146.62 | no | clear uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-06-22 | Breakout on 2026-08-06 over the pivot ₹190.70 on volume +139.4% vs normal; last close ₹146.62, -23.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, consolidation, rs in base, rs recovery |
| Double bottom | 2025-09-19 | Breakout on 2026-04-23 over the pivot ₹182.39 on volume -72.7% vs normal; last close ₹146.62, -19.6% from the pivot | no | clear uptrend, vs market, base length, middle, breakout volume, wide loose, rs recovery, rs outperform |
| Double bottom | 2025-12-26 | Breakout on 2026-03-17 over the pivot ₹175.00 on volume +5041.8% vs normal; last close ₹146.62, -16.2% from the pivot | no | clear uptrend, vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
