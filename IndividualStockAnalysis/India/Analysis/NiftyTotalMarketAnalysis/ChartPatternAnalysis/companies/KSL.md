# KSL — KALYANI STEELS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 52 sessions; pivot ₹920.00 is 9.6% above the last close ₹839.05.** Does not qualify — fails vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/KSL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 902). It ranks 902 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +8.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-05-19 (16.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.22x the average day of the 10 weeks before them — lighter — week by week 0.25x → 0.20x → 0.21x (mixed), while the price went -0.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (97,870 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 24,509 | 0.25x | -2.1% |
| 2026-12-04 | 5 | 19,989 | 0.20x | +1.0% |
| 2026-12-08 (in progress) | 2 | 20,259 | 0.21x | +0.9% |
| **The 3 weeks** | 11 | 21,682 | **0.22x** | **-0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹839.05 | ₹1,032.90 | ₹574.00 | 18.8% | ₹864.00 | ₹876.44 | 64,840 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,032.90 | 2026-09-23 | ₹1,032.90 |
| 1st bottom | 2026-10-23 | ₹814.75 |
| middle of the W | 2026-10-28 | ₹920.00 |
| 2nd bottom -1.8% | 2026-12-01 | ₹800.00 |
| Pivot | 2026-10-28 | ₹920.00 |
| Last close | 2026-12-08 | ₹839.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 79.9% from ₹574.00 (2026-03-30) to ₹1,032.90 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 6.4%, 3.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 11.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 22.5% from the peak ₹1,032.90 (2026-09-23) to the low ₹800.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.5% against the Nifty 500's 6.6% over the same weeks: 3.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-23 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹800.00 (2026-12-01) is -1.8% against the first ₹814.75 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹920.00 (2026-10-28) is 10.9% below the peak ₹1,032.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹920.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.5% down from the top, 2.3 months from the start (2026-09-23) to the second bottom (2026-12-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.4 weeks, 2026-09-23 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 89 then 81 (first third = 100); -19.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.7% over 7 weeks (2026-10-09 → 2026-11-27) and has improved for 2 weeks since; still 19.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +5.8%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-13 | Second base forming for 103 sessions; pivot ₹1,032.90 is 23.1% above the last close ₹839.05 (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, rs recovery, rs outperform |
| Ascending base | 2026-05-27 | Breakout on 2026-09-23 over the pivot ₹992.60 on volume +643.2% vs normal; last close ₹839.05, -15.5% from the pivot — since fallen below the base's last low | no | clear uptrend, three pullbacks, market pullbacks |
| Cup with handle | 2026-07-13 | Breakout on 2026-09-03 over the pivot ₹939.70 on volume +217.6% vs normal; last close ₹839.05, -10.7% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, above 10wk |
| Double bottom | 2026-07-13 | Breakout on 2026-09-03 over the pivot ₹921.95 on volume +217.6% vs normal; last close ₹839.05, -9.0% from the pivot | no | vs market, base length, second bottom |
| Flat base | 2026-05-07 | Breakout on 2026-07-09 over the pivot ₹919.00 on volume +649.4% vs normal; last close ₹839.05, -8.7% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-05-07 | Breakout on 2026-06-30 over the pivot ₹868.90 on volume +128.1% vs normal; last close ₹839.05, -3.4% from the pivot | no | clear uptrend, vs market, base length, rs in base, rs recovery |
| Flat base | 2026-01-01 | Breakout on 2026-02-04 over the pivot ₹777.65 on volume +1115.1% vs normal; last close ₹839.05, +7.9% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
