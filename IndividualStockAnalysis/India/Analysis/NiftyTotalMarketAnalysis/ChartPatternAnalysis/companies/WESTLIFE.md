# WESTLIFE — Westlife Foodworld Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 23 sessions; pivot ₹723.60 is 14.7% above the last close ₹630.85 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, market new lows.

![weekly chart with the general market](../charts/WESTLIFE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +12.9%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-06-05 (3.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹398.40 on 2026-03-23, with the Nifty 500 in a correction, and is +58.4% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.27x the average day of the 10 weeks before them — lighter — week by week 0.46x → 0.23x → 0.16x (falling), while the price went -4.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (490,621 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 225,330 | 0.46x | -7.0% |
| 2026-12-04 | 5 | 112,400 | 0.23x | +1.2% |
| 2026-12-11 | 5 | 80,359 | 0.16x | +1.8% |
| **The 3 weeks** | 14 | 133,223 | **0.27x** | **-4.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹630.85 | ₹723.60 | ₹398.40 | 12.8% | ₹616.46 | ₹550.75 | 419,038 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹644.35 |
| top +7% | 2026-11-09 | ₹677.85 |
| 2nd base low | 2026-12-03 | ₹602.05 |
| Pivot | 2026-11-19 | ₹723.60 |
| Last close | 2026-12-11 | ₹630.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-07): the left peak is 21.4% under the year's high ₹775.00 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-07): up 52.8% from ₹398.40 (2026-03-23) to ₹608.95 (2026-08-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 7.9%, 11.2%, 12.8%, 6.3%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 39.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-05 over ₹636.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.6% over that pivot, to ₹677.85 on 2026-11-09 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹602.05 is 5.3% under the first base's pivot ₹636.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 23 sessions (4.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.2% down from the top, 0.8 months from the start (2026-11-09) to the low (2026-12-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-09 to 2026-12-11 — a square box (4–7 weeks, 11.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 95 (first third = 100); -6.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.8% under its 52-week high (2026-11-08) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +43.8%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-07 | Breakout on 2026-11-05 over the pivot ₹636.00 on volume -18.0% vs normal; last close ₹630.85, -0.8% from the pivot | no | clear uptrend, vs market, rounded, shakeout, upper half, above 10wk, no wedge, handle drop, breakout volume, three bottoms |
| Base on top of base | 2026-08-05 | Breakout on 2026-11-05 over the pivot ₹636.00 on volume -18.0% vs normal; last close ₹630.85, -0.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume, three bottoms |
| Cup with handle | 2026-02-05 | Breakout on 2026-08-04 over the pivot ₹540.10 on volume -8.0% vs normal; last close ₹630.85, +16.8% from the pivot | no | clear uptrend, prior uptrend, rounded, shakeout, upper half, above 10wk, no wedge, handle drop, breakout volume, rs recovery |
| Flat base | 2026-03-30 | Breakout on 2026-08-04 over the pivot ₹540.10 on volume -8.0% vs normal; last close ₹630.85, +16.8% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery |
| Base on top of base | 2026-07-01 | Breakout on 2026-07-21 over the pivot ₹512.40 on volume +1691.2% vs normal; last close ₹630.85, +23.1% from the pivot | no | clear uptrend, prior uptrend, on top, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-05-12 | Breakout on 2026-07-01 over the pivot ₹501.85 on volume -30.1% vs normal; last close ₹630.85, +25.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, above 10wk, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
