# VIYASH — Viyash Scientific Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹259.00 is 12.0% above the last close ₹231.28.** Does not qualify — fails clear uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/VIYASH.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +7.0%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-03-10 (10.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹178.13 on 2026-03-23, with the Nifty 500 in a correction, and is +29.8% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.69x the average day of the 10 weeks before them — lighter — week by week 0.51x → 0.93x → 0.42x (mixed), while the price went -0.9%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,629,830 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,352,710 | 0.51x | -2.1% |
| 2026-12-04 | 5 | 2,452,060 | 0.93x | +1.0% |
| 2026-12-08 (in progress) | 2 | 1,092,773 | 0.42x | +0.3% |
| **The 3 weeks** | 11 | 1,805,153 | **0.69x** | **-0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹231.28 | ₹298.00 | ₹178.13 | 22.4% | ₹229.63 | ₹250.08 | 2,369,841 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹259.00 | 2026-11-13 | ₹259.00 |
| low −14% | 2026-12-02 | ₹222.80 |
| Pivot | 2026-11-13 | ₹259.00 |
| Last close | 2026-12-08 | ₹231.28 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.1% under the year's high ₹298.00 (2026-07-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.4% from ₹178.13 (2026-03-23) to ₹259.00 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 9.5%, 8.8%, 5.5%, 6.1%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 21.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.0% from the base's high ₹259.00 to its low ₹222.80 (2026-12-02) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +7.9% from the double bottom pivot ₹240.00 (breakout 2026-05-20) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.0% down from the top, 0.6 months from the start (2026-11-13) to the low (2026-12-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-13 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 93 (first third = 100); -11.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.6% over 23 weeks (2026-07-03 → 2026-12-08) and has improved for 0 weeks since; still 24.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -8.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-20 | Breakout on 2026-07-01 over the pivot ₹278.90 on volume +113.5% vs normal; last close ₹231.28, -17.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | short advance, market new lows |
| Double bottom | 2026-05-27 | Breakout on 2026-06-22 over the pivot ₹270.90 on volume +133.9% vs normal; last close ₹231.28, -14.6% from the pivot | no | vs market, base length, consolidation, rs in base |
| Double bottom | 2025-11-19 | Breakout on 2026-05-20 over the pivot ₹240.00 on volume +2626.0% vs normal; last close ₹231.28, -3.6% from the pivot | no | vs market |
| Cup with handle | 2026-02-26 | Breakout on 2026-05-06 over the pivot ₹216.48 on volume +268.0% vs normal; last close ₹231.28, +6.8% from the pivot | no | base length, upper half |
| Flat base | 2025-12-23 | Breakout on 2026-02-12 over the pivot ₹222.80 on volume +162.2% vs normal; last close ₹231.28, +3.8% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Cup with handle | 2025-12-23 | Breakout on 2026-02-03 over the pivot ₹211.39 on volume +45.4% vs normal; last close ₹231.28, +9.4% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
