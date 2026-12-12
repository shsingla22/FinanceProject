# SIMPLEXINF — SIMPLEX INFRASTRUCTURES L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 20 sessions; pivot ₹306.00 is 12.4% above the last close ₹272.20.** Does not qualify — fails vs market, base length, second bottom, rs in base.

![weekly chart with the general market](../charts/SIMPLEXINF.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,182). It ranks 1,182 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -0.9%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-03-09 (22.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.68x the average day of the 10 weeks before them — lighter — week by week 0.95x → 0.58x → 0.56x (falling), while the price went -9.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (262,720 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 250,034 | 0.95x | -2.2% |
| 2026-12-04 | 5 | 152,455 | 0.58x | +2.8% |
| 2026-12-11 | 5 | 147,296 | 0.56x | -9.6% |
| **The 3 weeks** | 14 | 178,492 | **0.68x** | **-9.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹272.20 | ₹308.60 | ₹137.00 | 11.8% | ₹277.01 | ₹260.97 | 271,121 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹308.60 | 2026-11-13 | ₹308.60 |
| 1st bottom | 2026-11-18 | ₹280.50 |
| middle of the W | 2026-11-20 | ₹306.00 |
| 2nd bottom -5.7% | 2026-12-10 | ₹264.60 |
| Pivot | 2026-11-20 | ₹306.00 |
| Last close | 2026-12-11 | ₹272.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.0% under the year's high ₹318.00 (2025-11-18); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 125.3% from ₹137.00 (2026-03-30) to ₹308.60 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 6.9%; the stock's usual weekly range 11.4%); ranges 14.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 53.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.3% from the peak ₹308.60 (2026-11-13) to the low ₹264.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.3% against the Nifty 500's 1.4% over the same weeks: 10.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.9 months, 2026-11-13 to 2026-12-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹264.60 (2026-12-10) is -5.7% against the first ₹280.50 (2026-11-18) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹306.00 (2026-11-20) is 0.8% below the peak ₹308.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹306.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.3% down from the top, 0.9 months from the start (2026-11-13) to the second bottom (2026-12-10) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-13 to 2026-12-11 — a square box (4–7 weeks, 14.3% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 90 (first third = 100); -10.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 10.9% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +9.6%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Second base forming for 21 sessions; pivot ₹308.60 is 13.4% above the last close ₹272.20 (the same base also meets the flat base rules) | no | on top, market new lows, rs in base |
| Base on top of base | 2026-10-19 | Breakout on 2026-11-12 over the pivot ₹294.65 on volume +434.8% vs normal; last close ₹272.20, -7.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation |
| Flat base | 2026-08-31 | Breakout on 2026-10-19 over the pivot ₹282.59 on volume +529.8% vs normal; last close ₹272.20, -3.7% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-08-31 | Breakout on 2026-10-14 over the pivot ₹263.00 on volume +656.7% vs normal; last close ₹272.20, +3.5% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
