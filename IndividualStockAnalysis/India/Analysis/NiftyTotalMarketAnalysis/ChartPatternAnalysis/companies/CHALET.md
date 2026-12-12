# CHALET — Chalet Hotels Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 67 sessions; pivot ₹904.40 is 4.0% above the last close ₹869.90.** Does not qualify — fails clear uptrend, rs in base.

![weekly chart with the general market](../charts/CHALET.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -1.1%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-02-07 (7.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹691.35 on 2026-03-30, with the Nifty 500 in a correction, and is +25.8% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.20x the average day of the 10 weeks before them — heavier — week by week 2.79x → 2.00x → 1.53x (falling), while the price went +5.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (142,410 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 397,696 | 2.79x | +4.3% |
| 2026-12-04 | 5 | 284,738 | 2.00x | +3.2% |
| 2026-12-08 (in progress) | 2 | 217,380 | 1.53x | -1.9% |
| **The 3 weeks** | 11 | 313,566 | **2.20x** | **+5.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹869.90 | ₹939.95 | ₹691.35 | 7.4% | ₹834.94 | ₹834.02 | 177,626 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹939.95 | 2026-09-01 | ₹939.95 |
| 1st bottom | 2026-09-16 | ₹828.15 |
| middle of the W | 2026-09-23 | ₹904.40 |
| 2nd bottom -3.0% | 2026-10-13 | ₹803.05 |
| Pivot | 2026-09-23 | ₹904.40 |
| Last close | 2026-12-08 | ₹869.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.2% under the year's high ₹1,070.10 (2025-09-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.0% from ₹691.35 (2026-03-30) to ₹939.95 (2026-09-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 4.7%, 4.2%, 3.8%, 8.0%, 5.5%, 4.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 41.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27, 2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.6% from the peak ₹939.95 (2026-09-01) to the low ₹803.05 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.6% against the Nifty 500's 7.4% over the same weeks: 2.0x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.2 months, 2026-09-01 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹803.05 (2026-10-13) is -3.0% against the first ₹828.15 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹904.40 (2026-09-23) is 3.8% below the peak ₹939.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹904.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.6% down from the top, 1.4 months from the start (2026-09-01) to the second bottom (2026-10-13) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.4 weeks, 2026-09-01 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18, 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 93 (first third = 100); -7.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 8.1% under its 52-week high (2026-09-25) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +15.9%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-26 | Second base forming for 71 sessions; pivot ₹939.95 is 8.1% above the last close ₹869.90 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, rs in base |
| Base on top of base | 2026-07-16 | Breakout on 2026-08-25 over the pivot ₹879.95 on volume +532.1% vs normal; last close ₹869.90, -1.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery, rs outperform |
| Cup with handle | 2026-07-16 | Breakout on 2026-08-24 over the pivot ₹869.00 on volume +49.3% vs normal; last close ₹869.90, +0.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Cup with handle | 2026-02-03 | Breakout on 2026-06-22 over the pivot ₹820.05 on volume -4.2% vs normal; last close ₹869.90, +6.1% from the pivot | no | clear uptrend, handle length, upper half, above 10wk, handle drop, breakout volume, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-04-22 | Breakout on 2026-06-22 over the pivot ₹810.00 on volume -4.2% vs normal; last close ₹869.90, +7.4% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Ascending base | 2025-02-28 | Breakout on 2026-06-22 over the pivot ₹820.05 on volume -4.2% vs normal; last close ₹869.90, +6.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
