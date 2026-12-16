# RELTD — RAVINDRA ENERGY LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 23 sessions; pivot ₹140.49 is 4.7% above the last close ₹134.12.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, rs recovery, rs outperform.

![weekly chart with the general market](../charts/RELTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,022). It ranks 1,022 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -13.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-07-30 (2.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.29x the average day of the 10 weeks before them — lighter — week by week 0.22x → 0.39x → 0.24x (mixed), while the price went -1.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (198,406 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 43,809 | 0.22x | -3.3% |
| 2026-12-11 | 5 | 76,633 | 0.39x | +5.1% |
| 2026-12-15 (in progress) | 2 | 46,814 | 0.24x | -2.8% |
| **The 3 weeks** | 12 | 57,986 | **0.29x** | **-1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹134.12 | ₹196.45 | ₹117.07 | 31.7% | ₹135.77 | ₹149.95 | 168,953 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹147.60 | 2026-11-12 | ₹147.60 |
| 1st bottom | 2026-11-18 | ₹130.51 |
| middle of the W | 2026-11-26 | ₹140.49 |
| 2nd bottom -1.8% | 2026-12-04 | ₹128.10 |
| Pivot | 2026-11-26 | ₹140.49 |
| Last close | 2026-12-15 | ₹134.12 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.9% under the year's high ₹196.45 (2026-07-09) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.1% from ₹117.07 (2026-06-01) to ₹147.60 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 7.5%, 6.5%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 34.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.2% from the peak ₹147.60 (2026-11-12) to the low ₹128.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.2% against the Nifty 500's 1.4% over the same weeks: 9.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-12 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹128.10 (2026-12-04) is -1.8% against the first ₹130.51 (2026-11-18) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹140.49 (2026-11-26) is 4.8% below the peak ₹147.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹140.49 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.2% down from the top, 0.7 months from the start (2026-11-12) to the second bottom (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — a square box (4–7 weeks, 13.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 99 (first third = 100); -5.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.3% over 20 weeks (2026-07-17 → 2026-12-04) and has improved for 2 weeks since; still 27.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -8.7%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 23 sessions; pivot ₹147.60 is 10.1% above the last close ₹134.12 | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |
| Base on top of base | 2026-06-19 | Breakout on 2026-07-07 over the pivot ₹179.80 on volume +124.3% vs normal; last close ₹134.12, -25.4% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation |
| Double bottom | 2025-12-24 | Breakout on 2026-06-19 over the pivot ₹157.00 on volume +1074.9% vs normal; last close ₹134.12, -14.6% from the pivot | no | clear uptrend, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-06-04 | Breakout on 2026-06-19 over the pivot ₹150.00 on volume +1074.9% vs normal; last close ₹134.12, -10.6% from the pivot | no | clear uptrend, on top, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-29 | Breakout on 2026-06-04 over the pivot ₹137.39 on volume +712.0% vs normal; last close ₹134.12, -2.4% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
