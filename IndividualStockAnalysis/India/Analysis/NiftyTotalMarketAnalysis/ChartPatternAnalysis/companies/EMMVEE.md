# EMMVEE — Emmvee Photovoltaic Power Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 22 sessions; pivot ₹276.50 is 13.8% above the last close ₹242.90.** Does not qualify — fails clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/EMMVEE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +20.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-11-18 (1.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.54x the average day of the 10 weeks before them — lighter — week by week 0.59x → 0.42x → 0.69x (mixed), while the price went -9.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,975,781 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,761,795 | 0.59x | -0.6% |
| 2026-12-11 | 5 | 1,261,900 | 0.42x | -2.3% |
| 2026-12-15 (in progress) | 2 | 2,065,262 | 0.69x | -6.9% |
| **The 3 weeks** | 12 | 1,604,083 | **0.54x** | **-9.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹242.90 | ₹371.55 | ₹171.51 | 34.6% | ₹258.47 | ₹305.29 | 2,601,341 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹280.58 | 2026-11-13 | ₹280.58 |
| 1st bottom | 2026-11-23 | ₹250.75 |
| middle of the W | 2026-11-27 | ₹276.50 |
| 2nd bottom -3.8% | 2026-12-15 | ₹241.20 |
| Pivot | 2026-11-27 | ₹276.50 |
| Last close | 2026-12-15 | ₹242.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.5% under the year's high ₹371.55 (2026-07-16) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 63.6% from ₹171.51 (2025-12-18) to ₹280.58 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 6.3%; the stock's usual weekly range 10.5%); ranges 8.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 46.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.0% from the peak ₹280.58 (2026-11-13) to the low ₹241.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.0% against the Nifty 500's 1.4% over the same weeks: 9.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-13 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹241.20 (2026-12-15) is -3.8% against the first ₹250.75 (2026-11-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹276.50 (2026-11-27) is 1.5% below the peak ₹280.58 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹276.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.0% down from the top, 1.1 months from the start (2026-11-13) to the second bottom (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-13 to 2026-12-15 — a square box (4–7 weeks, 14.0% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27, 2026-12-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 93 (first third = 100); -14.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.8% over 24 weeks (2026-07-03 → 2026-12-15) and has improved for 0 weeks since; still 34.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -27.9%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 22 sessions; pivot ₹280.58 is 15.5% above the last close ₹242.90 | no | clear uptrend, flat length, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-07-16 | Breakout on 2026-09-10 over the pivot ₹339.60 on volume +109.8% vs normal; last close ₹242.90, -28.5% from the pivot — since fallen below the base's last low | no | vs market, base length, upper half, above 10wk |
| Base on top of base | 2026-05-29 | Breakout on 2026-06-12 over the pivot ₹343.50 on volume +7.6% vs normal; last close ₹242.90, -29.3% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-04-29 | Breakout on 2026-05-27 over the pivot ₹302.50 on volume +61.6% vs normal; last close ₹242.90, -19.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | short advance, second length, market new lows, consolidation |
| Double bottom | 2026-04-29 | Breakout on 2026-05-25 over the pivot ₹284.90 on volume +173.9% vs normal; last close ₹242.90, -14.7% from the pivot | no | vs market, base length, consolidation |
| Base on top of base | 2026-03-18 | Breakout on 2026-04-15 over the pivot ₹245.00 on volume +287.6% vs normal; last close ₹242.90, -0.9% from the pivot (the same base also meets the flat base rules) | no | second length, consolidation |
| Cup with handle | 2025-12-03 | Breakout on 2026-03-18 over the pivot ₹230.00 on volume +50.7% vs normal; last close ₹242.90, +5.6% from the pivot | no | vs market, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
