# ZEEL — Zee Entertainment Enterprises Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Ascending base: Ascending base forming for 33 sessions; pivot ₹76.15 is 12.3% above the last close ₹67.79 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ZEEL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -26.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-09-09 (28.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.48x the average day of the 10 weeks before them — lighter — week by week 0.44x → 0.30x → 1.06x (mixed), while the price went +1.1%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (19,061,572 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 8,395,088 | 0.44x | +2.9% |
| 2026-12-11 | 5 | 5,702,152 | 0.30x | -2.0% |
| 2026-12-15 (in progress) | 2 | 20,215,448 | 1.06x | +0.3% |
| **The 3 weeks** | 12 | 9,243,092 | **0.48x** | **+1.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹67.79 | ₹118.35 | ₹60.60 | 42.7% | ₹68.71 | ₹87.79 | 17,786,931 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-10-29 | ₹70.83 |
| −14% | 2026-11-04 | ₹60.60 |
| high 2 | 2026-11-05 | ₹69.19 |
| −8% | 2026-11-06 | ₹63.31 |
| high 3 | 2026-11-12 | ₹76.15 |
| −15% | 2026-11-26 | ₹64.84 |
| Pivot | 2026-11-12 | ₹76.15 |
| Last close | 2026-12-15 | ₹67.79 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.2% under the year's high ₹118.35 (2026-06-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.1% from ₹63.78 (2026-10-27) to ₹70.83 (2026-10-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 10.8%, 4.2%, 5.5%, 6.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 124.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 14.4% (2026-10-29 → 2026-11-04); 8.5% (2026-11-05 → 2026-11-06); 14.9% (2026-11-12 → 2026-11-26) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹60.60 → ₹63.31 → ₹64.84 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: +3.8%; +1.0%; +0.9% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a base on top of base broke out on 2026-06-04, -29.0% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 6.4 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.4% down from the top, 0.2 months from the start (2026-10-29) to the low (2026-11-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.6 weeks, 2026-10-29 to 2026-12-15 — a square box (4–7 weeks, 14.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 93 (first third = 100); -7.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 44.2% over 27 weeks (2026-06-05 → 2026-12-11) and has improved for 1 weeks since; still 43.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -37.5%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-06 | Breakout on 2026-06-04 over the pivot ₹99.80 on volume +265.6% vs normal; last close ₹67.79, -32.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, rs recovery |
| Cup with handle | 2026-02-13 | Breakout on 2026-05-06 over the pivot ₹94.35 on volume +105.5% vs normal; last close ₹67.79, -28.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, base length, shakeout, no wedge, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
