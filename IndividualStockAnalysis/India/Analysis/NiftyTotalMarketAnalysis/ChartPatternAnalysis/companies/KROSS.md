# KROSS — KROSS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 35 sessions; pivot ₹316.00 is 15.6% above the last close ₹273.35.** Does not qualify — fails vs market, base length, rs in base, rs recovery.

![weekly chart with the general market](../charts/KROSS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,236). It ranks 1,236 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +61.4%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-09-16 (2.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.24x the average day of the 10 weeks before them — lighter — week by week 0.17x → 0.29x → 0.25x (mixed), while the price went -1.8%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,333,548 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 406,701 | 0.17x | -1.6% |
| 2026-12-04 | 5 | 670,929 | 0.29x | +3.6% |
| 2026-12-08 (in progress) | 2 | 588,258 | 0.25x | -3.6% |
| **The 3 weeks** | 11 | 559,815 | **0.24x** | **-1.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹273.35 | ₹326.40 | ₹150.52 | 16.2% | ₹281.43 | ₹231.52 | 1,928,416 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹326.40 | 2026-10-19 | ₹326.40 |
| 1st bottom | 2026-11-02 | ₹265.40 |
| middle of the W | 2026-11-09 | ₹316.00 |
| 2nd bottom +0.4% | 2026-11-25 | ₹266.35 |
| Pivot | 2026-11-09 | ₹316.00 |
| Last close | 2026-12-08 | ₹273.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 116.8% from ₹150.52 (2026-04-02) to ₹326.40 (2026-10-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.1%; the stock's usual weekly range 8.6%); ranges 5.5%, 8.0%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 40.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.7% from the peak ₹326.40 (2026-10-19) to the low ₹265.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.7% against the Nifty 500's 2.8% over the same weeks: 6.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.6 months, 2026-10-19 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹266.35 (2026-11-25) is +0.4% against the first ₹265.40 (2026-11-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹316.00 (2026-11-09) is 3.2% below the peak ₹326.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹316.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.7% down from the top, 1.2 months from the start (2026-10-19) to the second bottom (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.0 weeks, 2026-10-19 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 87 (first third = 100); -21.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.3% over 7 weeks (2026-10-23 → 2026-12-08) and has improved for 0 weeks since; still 21.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +50.7%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-19 | Second base forming for 35 sessions; pivot ₹326.40 is 19.4% above the last close ₹273.35 (the same base also meets the flat base rules) | no | market new lows, rs in base, rs recovery |
| Base on top of base | 2026-09-23 | Breakout on 2026-10-19 over the pivot ₹283.00 on volume +1279.1% vs normal; last close ₹273.35, -3.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, second length, consolidation |
| Cup with handle | 2026-07-20 | Breakout on 2026-09-10 over the pivot ₹223.17 on volume +808.0% vs normal; last close ₹273.35, +22.5% from the pivot (another base of the same kind, from 2026-05-13, broke out the same day) | no | vs market, rounded, base length, upper half |
| Base on top of base | 2026-07-20 | Breakout on 2026-09-10 over the pivot ₹224.00 on volume +808.0% vs normal; last close ₹273.35, +22.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Flat base | 2026-06-22 | Breakout on 2026-07-20 over the pivot ₹201.50 on volume +2564.7% vs normal; last close ₹273.35, +35.7% from the pivot | no | clear uptrend, flat length, consolidation, rs outperform |
| Ascending base | 2026-04-01 | Breakout on 2026-05-07 over the pivot ₹199.49 on volume +4303.8% vs normal; last close ₹273.35, +37.0% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Cup with handle | 2026-01-08 | Breakout on 2026-02-03 over the pivot ₹205.90 on volume -61.3% vs normal; last close ₹273.35, +32.8% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
