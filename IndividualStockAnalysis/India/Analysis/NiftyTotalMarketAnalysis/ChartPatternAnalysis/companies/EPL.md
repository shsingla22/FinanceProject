# EPL — EPL Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 77 sessions; pivot ₹255.75 is 15.7% above the last close ₹221.10.** Does not qualify — fails vs market, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/EPL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +10.0%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-02-11 (24.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.54x the average day of the 10 weeks before them — lighter — week by week 0.43x → 0.45x → 0.71x (rising), while the price went -6.0%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,308,021 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 560,690 | 0.43x | +0.2% |
| 2026-12-04 | 5 | 590,130 | 0.45x | -1.6% |
| 2026-12-11 | 5 | 924,567 | 0.71x | -4.6% |
| **The 3 weeks** | 14 | 701,160 | **0.54x** | **-6.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹221.10 | ₹274.03 | ₹176.40 | 19.3% | ₹228.96 | ₹232.43 | 1,003,889 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹274.03 | 2026-08-21 | ₹274.03 |
| 1st bottom | 2026-09-01 | ₹237.50 |
| middle of the W | 2026-09-07 | ₹255.75 |
| 2nd bottom -4.0% | 2026-09-16 | ₹228.00 |
| Pivot | 2026-09-07 | ₹255.75 |
| Last close | 2026-12-11 | ₹221.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.3% from ₹176.40 (2026-03-16) to ₹274.03 (2026-08-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 12.2%, 8.8%, 4.1%, 5.4%, 4.5%, 8.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 13.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.8% from the peak ₹274.03 (2026-08-21) to the low ₹228.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.8% against the Nifty 500's 4.8% over the same weeks: 3.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.7 months, 2026-08-21 to 2026-12-11 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹228.00 (2026-09-16) is -4.0% against the first ₹237.50 (2026-09-01) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹255.75 (2026-09-07) is 6.7% below the peak ₹274.03 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹255.75 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.8% down from the top, 0.9 months from the start (2026-08-21) to the second bottom (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.4 weeks, 2026-08-21 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-09-04); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 91 (first third = 100); -19.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.2% over 16 weeks (2026-08-21 → 2026-12-11) and has improved for 0 weeks since; still 19.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +1.9%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-12 | Right side of the W forming for 21 sessions; pivot ₹239.80 is 8.5% above the last close ₹221.10 | no | clear uptrend, depth, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-12 | Flat base forming for 21 sessions; pivot ₹242.54 is 9.7% above the last close ₹221.10 | no | clear uptrend, flat length, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-05-08 | Breakout on 2026-08-20 over the pivot ₹259.83 on volume +594.4% vs normal; last close ₹221.10, -14.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, shakeout, no wedge |
| Base on top of base | 2026-04-13 | Breakout on 2026-08-20 over the pivot ₹259.83 on volume +594.4% vs normal; last close ₹221.10, -14.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-02-17 | Breakout on 2026-04-08 over the pivot ₹219.92 on volume +98.4% vs normal; last close ₹221.10, +0.5% from the pivot | no | clear uptrend, rounded, base length, shakeout, consolidation, rs recovery |
| Double bottom | 2025-08-22 | Breakout on 2026-02-10 over the pivot ₹222.15 on volume -27.3% vs normal; last close ₹221.10, -0.5% from the pivot | no | clear uptrend, vs market, breakout volume, rs recovery, rs outperform |
| Flat base | 2025-11-13 | Breakout on 2025-12-12 over the pivot ₹213.05 on volume +98.6% vs normal; last close ₹221.10, +3.8% from the pivot | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
