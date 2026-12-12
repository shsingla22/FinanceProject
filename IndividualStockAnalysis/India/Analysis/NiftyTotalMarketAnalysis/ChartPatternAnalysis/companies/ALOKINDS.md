# ALOKINDS — Alok Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 42 sessions; pivot ₹8.64 is 8.8% above the last close ₹7.94.** Does not qualify — fails clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ALOKINDS.png)

**The market around it.** It ranks 943 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -52.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-02-19 (6.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.29x the average day of the 10 weeks before them — lighter — week by week 0.30x → 0.34x → 0.17x (mixed), while the price went +0.1%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (19,673,668 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 5,807,088 | 0.30x | -0.5% |
| 2026-12-04 | 5 | 6,601,856 | 0.34x | +1.0% |
| 2026-12-08 (in progress) | 2 | 3,300,436 | 0.17x | -0.4% |
| **The 3 weeks** | 11 | 5,712,591 | **0.29x** | **+0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹7.94 | ₹17.69 | ₹6.92 | 55.1% | ₹8.20 | ₹10.03 | 16,005,033 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹9.47 | 2026-10-08 | ₹9.47 |
| 1st bottom | 2026-10-23 | ₹7.81 |
| middle of the W | 2026-11-05 | ₹8.64 |
| 2nd bottom -1.9% | 2026-11-25 | ₹7.66 |
| Pivot | 2026-11-05 | ₹8.64 |
| Last close | 2026-12-08 | ₹7.94 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 48.7% under the year's high ₹18.45 (2025-10-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.8% from ₹6.92 (2026-10-01) to ₹9.47 (2026-10-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.2%; the stock's usual weekly range 7.1%); ranges 4.9%, 5.4%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 9.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.1% from the peak ₹9.47 (2026-10-08) to the low ₹7.66 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.1% against the Nifty 500's 3.8% over the same weeks: 5.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.0 months, 2026-10-08 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹7.66 (2026-11-25) is -1.9% against the first ₹7.81 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹8.64 (2026-11-05) is 8.8% below the peak ₹9.47 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹8.64 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.1% down from the top, 1.6 months from the start (2026-10-08) to the second bottom (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.4 weeks, 2026-10-08 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 89 then 86 (first third = 100); -20.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 54.9% over 38 weeks (2025-12-26 → 2026-09-18) and has improved for 12 weeks since; still 52.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -33.7%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-08 | Flat base forming for 42 sessions; pivot ₹9.47 is 19.3% above the last close ₹7.94 | no | clear uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
