# GARFIBRES — GARWARE TECH FIBRES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 85 sessions; pivot ₹852.00 is 20.3% above the last close ₹708.15.** Does not qualify — fails vs market, second bottom, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GARFIBRES.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 666). Its size segment is the Nifty Microcap 250. Over the last year: the stock +3.7%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-04-03 (19.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.40x the average day of the 10 weeks before them — heavier — week by week 0.84x → 2.16x → 0.61x (mixed), while the price went -2.0%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (43,582 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 36,807 | 0.84x | +1.7% |
| 2026-12-04 | 5 | 94,176 | 2.16x | -2.0% |
| 2026-12-08 (in progress) | 2 | 26,502 | 0.61x | -1.7% |
| **The 3 weeks** | 11 | 61,010 | **1.40x** | **-2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹708.15 | ₹863.40 | ₹579.75 | 18.0% | ₹735.11 | ₹744.90 | 43,140 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹863.40 | 2026-08-06 | ₹863.40 |
| 1st bottom | 2026-08-17 | ₹739.05 |
| middle of the W | 2026-09-01 | ₹852.00 |
| 2nd bottom +1.5% | 2026-09-29 | ₹750.00 |
| Pivot | 2026-09-01 | ₹852.00 |
| Last close | 2026-12-08 | ₹708.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.0% under the year's high ₹918.65 (2025-07-30); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 48.9% from ₹579.75 (2026-03-30) to ₹863.40 (2026-08-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 8.9%, 3.9%, 6.5%, 6.9%, 4.5%, 3.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 42.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 1 such down week(s) (2026-12-04) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.4% from the peak ₹863.40 (2026-08-06) to the low ₹739.05 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.4% against the Nifty 500's 0.8% over the same weeks: 19.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.1 months, 2026-08-06 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹750.00 (2026-09-29) is +1.5% against the first ₹739.05 (2026-08-17) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹852.00 (2026-09-01) is 1.3% below the peak ₹863.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹852.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.4% down from the top, 1.8 months from the start (2026-08-06) to the second bottom (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.0 weeks, 2026-08-06 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-04); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-07), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 88 (first third = 100); -14.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.7% over 12 weeks (2026-09-18 → 2026-12-08) and has improved for 0 weeks since; still 18.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +8.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -14.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-01 | Right side of the W forming for 67 sessions; pivot ₹840.00 is 18.6% above the last close ₹708.15 | no | depth, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-10-30 | Right side of the W forming for 27 sessions; pivot ₹743.90 is 5.0% above the last close ₹708.15 | no | vs market, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-08-06 | Second base forming for 85 sessions; pivot ₹863.40 is 21.9% above the last close ₹708.15 (the same base also meets the flat base rules) | no | clear uptrend, on top, rs recovery, rs outperform |
| Cup with handle | 2026-08-06 | Breakout on 2026-09-01 over the pivot ₹827.00 on volume +20.7% vs normal; last close ₹708.15, -14.4% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume, consolidation |
| Base on top of base | 2026-06-19 | Breakout on 2026-08-06 over the pivot ₹818.65 on volume +220.4% vs normal; last close ₹708.15, -13.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-06-19 | Breakout on 2026-08-05 over the pivot ₹784.30 on volume +6.0% vs normal; last close ₹708.15, -9.7% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs in base |
| Flat base | 2026-05-07 | Breakout on 2026-06-19 over the pivot ₹705.95 on volume +6285.7% vs normal; last close ₹708.15, +0.3% from the pivot | no | clear uptrend, prior uptrend, sideways, rs recovery |
| Ascending base | 2026-03-18 | Breakout on 2026-06-12 over the pivot ₹691.50 on volume -38.7% vs normal; last close ₹708.15, +2.4% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume, rs recovery |
| Flat base | 2025-12-29 | Breakout on 2026-02-03 over the pivot ₹704.85 on volume +510.2% vs normal; last close ₹708.15, +0.5% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
