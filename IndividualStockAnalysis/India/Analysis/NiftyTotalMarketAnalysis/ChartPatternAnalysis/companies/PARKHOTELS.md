# PARKHOTELS — PARKHOTELS

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 238 sessions; pivot ₹134.80 is 33.0% above the last close ₹101.38.** Does not qualify — fails clear uptrend, prior uptrend, base length, heavy selling, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PARKHOTELS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,136). It ranks 1,136 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -25.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-02-12 (2.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.86x the average day of the 10 weeks before them — about the same — week by week 1.01x → 0.74x → 0.85x (mixed), while the price went -0.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (158,904 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 161,092 | 1.01x | +0.2% |
| 2026-12-04 | 5 | 117,326 | 0.74x | -1.6% |
| 2026-12-08 (in progress) | 2 | 134,991 | 0.85x | +0.7% |
| **The 3 weeks** | 11 | 136,453 | **0.86x** | **-0.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹101.38 | ₹139.90 | ₹93.20 | 27.5% | ₹102.04 | ₹111.85 | 154,316 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹139.90 | 2025-12-22 | ₹139.90 |
| 1st bottom | 2026-03-30 | ₹95.10 |
| middle of the W | 2026-05-06 | ₹134.80 |
| 2nd bottom -2.0% | 2026-10-26 | ₹93.20 |
| Pivot | 2026-05-06 | ₹134.80 |
| Last close | 2026-12-08 | ₹101.38 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.2% under the year's high ₹206.20 (2025-01-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.2% from ₹126.91 (2025-12-11) to ₹139.90 (2025-12-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 6.5%, 4.6%, 8.3%, 4.2%, 4.1%, 3.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 22.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 33.4% from the peak ₹139.90 (2025-12-22) to the low ₹93.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.4% against the Nifty 500's 14.8% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.5 months, 2025-12-22 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹93.20 (2026-10-26) is -2.0% against the first ₹95.10 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹134.80 (2026-05-06) is 3.6% below the peak ₹139.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹134.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 33.4% down from the top, 10.1 months from the start (2025-12-22) to the second bottom (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 47.6 weeks, 2025-12-22 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 3 down week(s) on 2x+ the 10-week average volume (2026-03-20, 2026-03-27, 2026-10-01); 1 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-27, 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-10-09 ₹99.41 and 2026-11-16 ₹101.25, head 2026-10-26 ₹93.20 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 86 (first third = 100); -26.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.0% over 51 weeks (2025-12-19 → 2026-12-08) and has improved for 0 weeks since; still 27.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -10.5%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-16 | Flat base forming for 36 sessions; pivot ₹108.50 is 7.0% above the last close ₹101.38 | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-06 | Breakout on 2026-07-09 over the pivot ₹126.06 on volume -52.3% vs normal; last close ₹101.38, -19.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2025-12-22 | Breakout on 2026-02-10 over the pivot ₹130.64 on volume +178.2% vs normal; last close ₹101.38, -22.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
