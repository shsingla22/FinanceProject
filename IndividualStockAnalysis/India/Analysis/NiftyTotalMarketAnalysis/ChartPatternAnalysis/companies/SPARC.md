# SPARC — Sun Pharma Advanced Research Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 20 sessions; pivot ₹219.49 is 21.8% above the last close ₹180.22.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SPARC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +11.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-07-18 (19.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.32x the average day of the 10 weeks before them — lighter — week by week 0.26x → 0.35x → 0.36x (rising), while the price went -5.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,701,556 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 445,125 | 0.26x | -1.7% |
| 2026-12-04 | 5 | 600,320 | 0.35x | -3.7% |
| 2026-12-08 (in progress) | 2 | 606,553 | 0.36x | +0.1% |
| **The 3 weeks** | 11 | 545,019 | **0.32x** | **-5.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹180.22 | ₹289.00 | ₹108.00 | 37.6% | ₹186.27 | ₹205.13 | 1,564,128 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹219.49 | 2026-11-09 | ₹219.49 |
| low −18% | 2026-12-04 | ₹179.00 |
| Pivot | 2026-11-09 | ₹219.49 |
| Last close | 2026-12-08 | ₹180.22 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.1% under the year's high ₹289.00 (2026-07-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.2% from ₹108.00 (2026-03-23) to ₹219.49 (2026-11-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 5 (range ≤ 6.1%; the stock's usual weekly range 10.1%); ranges 11.2%, 9.4%, 3.0%, 6.0%, 3.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 12.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-09 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.4% from the base's high ₹219.49 to its low ₹179.00 (2026-12-04) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -16.1% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -1.4% from the cup with handle pivot ₹222.59 (breakout 2026-06-12) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.4% down from the top, 0.8 months from the start (2026-11-09) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-09 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 90 (first third = 100); -14.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.5% over 22 weeks (2026-07-10 → 2026-12-08) and has improved for 0 weeks since; still 34.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -11.5%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-16 | Breakout on 2026-07-06 over the pivot ₹253.17 on volume +36.9% vs normal; last close ₹180.22, -28.8% from the pivot — since fallen below the base's last low (the same base also meets the high tight flag and high tight flag rules) | no | second length, market new lows, breakout volume, consolidation |
| Cup with handle | 2026-05-26 | Breakout on 2026-06-12 over the pivot ₹222.59 on volume +17.5% vs normal; last close ₹180.22, -19.0% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume, consolidation |
| Base on top of base | 2026-05-08 | Breakout on 2026-05-22 over the pivot ₹189.45 on volume +739.7% vs normal; last close ₹180.22, -4.9% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Base on top of base | 2026-04-09 | Breakout on 2026-05-07 over the pivot ₹163.20 on volume +228.5% vs normal; last close ₹180.22, +10.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, second length, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-02-03 | Breakout on 2026-04-08 over the pivot ₹133.70 on volume +82.0% vs normal; last close ₹180.22, +34.8% from the pivot | no | clear uptrend, rounded, base length, shakeout, upper half, above 10wk, no wedge, handle drop, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
