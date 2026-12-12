# HOMEFIRST — Home First Finance Company India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 54 sessions; pivot ₹1,128.30 is 19.0% above the last close ₹948.30.** Does not qualify — fails vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/HOMEFIRST.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -13.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-02-03 (5.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.01x the average day of the 10 weeks before them — about the same — week by week 1.31x → 0.99x → 0.43x (falling), while the price went -9.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (234,164 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 306,712 | 1.31x | -4.9% |
| 2026-12-04 | 5 | 232,428 | 0.99x | -4.2% |
| 2026-12-08 (in progress) | 2 | 100,270 | 0.43x | -1.0% |
| **The 3 weeks** | 11 | 235,411 | **1.01x** | **-9.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹948.30 | ₹1,317.70 | ₹893.70 | 28.0% | ₹1,038.87 | ₹1,124.36 | 222,183 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,273.90 | 2026-09-21 | ₹1,273.90 |
| 1st bottom | 2026-10-23 | ₹981.10 |
| middle of the W | 2026-10-30 | ₹1,128.30 |
| 2nd bottom -4.0% | 2026-12-07 | ₹942.25 |
| Pivot | 2026-10-30 | ₹1,128.30 |
| Last close | 2026-12-08 | ₹948.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.3% under the year's high ₹1,317.70 (2026-01-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 42.5% from ₹893.70 (2026-03-30) to ₹1,273.90 (2026-09-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 19.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.0% from the peak ₹1,273.90 (2026-09-21) to the low ₹942.25 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.0% against the Nifty 500's 6.6% over the same weeks: 4.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.6 months, 2026-09-21 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹942.25 (2026-12-07) is -4.0% against the first ₹981.10 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,128.30 (2026-10-30) is 11.4% below the peak ₹1,273.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,128.30 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.0% down from the top, 2.5 months from the start (2026-09-21) to the second bottom (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.8 weeks, 2026-09-21 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 82 (first third = 100); -21.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.2% over 12 weeks (2026-09-18 → 2026-12-08) and has improved for 0 weeks since; still 28.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -9.4%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -20.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-30 | Flat base forming for 27 sessions; pivot ₹1,128.30 is 19.0% above the last close ₹948.30 | no | clear uptrend, prior uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-07-20 | Breakout on 2026-09-07 over the pivot ₹1,220.00 on volume +58.0% vs normal; last close ₹948.30, -22.3% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom |
| Cup with handle | 2026-02-25 | Breakout on 2026-07-13 over the pivot ₹1,241.20 on volume +69.3% vs normal; last close ₹948.30, -23.6% from the pivot — since fallen below the base's last low (another base of the same kind, from 2026-05-06, broke out the same day) | no | clear uptrend, shakeout, no wedge |
| Base on top of base | 2026-06-25 | Breakout on 2026-07-13 over the pivot ₹1,241.20 on volume +69.3% vs normal; last close ₹948.30, -23.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation |
| Double bottom | 2026-05-06 | Breakout on 2026-06-16 over the pivot ₹1,134.10 on volume -37.3% vs normal; last close ₹948.30, -16.4% from the pivot | no | clear uptrend, vs market, base length, breakout volume, consolidation, rs recovery |
| Flat base | 2025-11-20 | Breakout on 2026-01-27 over the pivot ₹1,249.80 on volume +2551.3% vs normal; last close ₹948.30, -24.1% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
