# GABRIEL — Gabriel India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 23 sessions; pivot ₹1,599.50 is 8.9% above the last close ₹1,469.10.** Does not qualify — fails vs market, base length, second bottom, consolidation, rs in base.

![weekly chart with the general market](../charts/GABRIEL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +50.5%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-04-20 (21.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.38x the average day of the 10 weeks before them — lighter — week by week 0.37x → 0.42x → 0.28x (mixed), while the price went -5.0%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (724,754 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 266,508 | 0.37x | -6.5% |
| 2026-12-11 | 5 | 303,556 | 0.42x | +1.0% |
| 2026-12-15 (in progress) | 2 | 206,387 | 0.28x | +0.6% |
| **The 3 weeks** | 12 | 271,924 | **0.38x** | **-5.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,469.10 | ₹1,690.00 | ₹795.70 | 13.1% | ₹1,467.53 | ₹1,356.67 | 508,949 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,690.00 | 2026-11-12 | ₹1,690.00 |
| 1st bottom | 2026-11-18 | ₹1,470.10 |
| middle of the W | 2026-11-19 | ₹1,599.50 |
| 2nd bottom -4.9% | 2026-12-04 | ₹1,398.20 |
| Pivot | 2026-11-19 | ₹1,599.50 |
| Last close | 2026-12-15 | ₹1,469.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 112.4% from ₹795.70 (2026-03-30) to ₹1,690.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 12.2%, 7.6%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 14.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.3% from the peak ₹1,690.00 (2026-11-12) to the low ₹1,398.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.3% against the Nifty 500's 1.4% over the same weeks: 12.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-12 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,398.20 (2026-12-04) is -4.9% against the first ₹1,470.10 (2026-11-18) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,599.50 (2026-11-19) is 5.4% below the peak ₹1,690.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,599.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.3% down from the top, 0.7 months from the start (2026-11-12) to the second bottom (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 93 (first third = 100); -7.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.2% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +28.2%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Second base forming for 23 sessions; pivot ₹1,690.00 is 15.0% above the last close ₹1,469.10 (the same base also meets the flat base rules) | no | market new lows, consolidation, rs in base |
| Cup with handle | 2026-10-19 | Breakout on 2026-11-12 over the pivot ₹1,468.00 on volume +1679.1% vs normal; last close ₹1,469.10, +0.1% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base |
| Base on top of base | 2026-09-22 | Breakout on 2026-11-12 over the pivot ₹1,557.80 on volume +1679.1% vs normal; last close ₹1,469.10, -5.7% from the pivot (the same base also meets the flat base rules) | no | on top |
| Double bottom | 2026-08-05 | Breakout on 2026-09-22 over the pivot ₹1,467.90 on volume +1323.5% vs normal; last close ₹1,469.10, +0.1% from the pivot | no | vs market, base length, consolidation, rs in base |
| Base on top of base | 2026-06-29 | Breakout on 2026-07-15 over the pivot ₹1,292.30 on volume +413.5% vs normal; last close ₹1,469.10, +13.7% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-19 over the pivot ₹1,174.40 on volume +273.0% vs normal; last close ₹1,469.10, +25.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, consolidation, rs recovery |
| Double bottom | 2025-12-18 | Breakout on 2026-05-05 over the pivot ₹1,064.20 on volume +599.2% vs normal; last close ₹1,469.10, +38.0% from the pivot | no | clear uptrend, vs market, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
