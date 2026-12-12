# ADANIPOWER — Adani Power Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 70 sessions; pivot ₹217.40 is 16.3% above the last close ₹186.94.** Does not qualify — fails clear uptrend, flat depth, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ADANIPOWER.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +27.4%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2009-08-20 (17.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 6.88x the average day of the 10 weeks before them — heavier — week by week 1.07x → 0.96x → 33.31x (mixed), while the price went -11.8%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (20,049,981 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 21,398,112 | 1.07x | -3.2% |
| 2026-12-04 | 5 | 19,175,658 | 0.96x | -4.0% |
| 2026-12-08 (in progress) | 2 | 667,793,016 | 33.31x | -5.1% |
| **The 3 weeks** | 11 | 137,914,252 | **6.88x** | **-11.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹186.94 | ₹254.20 | ₹128.10 | 26.5% | ₹196.71 | ₹209.38 | 46,655,966 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹217.40 | 2026-08-27 | ₹217.40 |
| low −19% | 2026-10-23 | ₹175.31 |
| Pivot | 2026-08-27 | ₹217.40 |
| Last close | 2026-12-08 | ₹186.94 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.5% under the year's high ₹254.20 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 86.3% from ₹116.70 (2025-08-29) to ₹217.40 (2026-08-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 8.4%, 3.4%, 4.7%, 5.6%, 7.1%, 10.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 51.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-08) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 70 sessions (14.0 weeks) from 2026-08-27 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 19.4% from the base's high ₹217.40 to its low ₹175.31 (2026-10-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +48.5% from the double bottom pivot ₹146.43 (breakout 2026-03-12) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.4% down from the top, 1.9 months from the start (2026-08-27) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.0 weeks, 2026-08-27 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-08); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09, 2026-12-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 93 (first third = 100); -14.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.3% over 28 weeks (2026-05-29 → 2026-12-08) and has improved for 0 weeks since; still 28.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -17.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-20 | Second base forming for 12 sessions; pivot ₹216.16 is 15.6% above the last close ₹186.94 | no | clear uptrend, on top, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-08-27 | Breakout on 2026-11-19 over the pivot ₹209.49 on volume -1.6% vs normal; last close ₹186.94, -10.8% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, upper half, breakout volume, rs in base, rs recovery, rs outperform |
| Flat base | 2026-05-05 | Breakout on 2026-05-26 over the pivot ₹234.60 on volume +83.6% vs normal; last close ₹186.94, -20.3% from the pivot — since fallen below the base's last low | no | flat length, consolidation |
| Double bottom | 2025-09-23 | Breakout on 2026-04-10 over the pivot ₹174.39 on volume +74.9% vs normal; last close ₹186.94, +7.2% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2026-02-04 | Breakout on 2026-04-02 over the pivot ₹158.20 on volume +133.0% vs normal; last close ₹186.94, +18.2% from the pivot (the same base also meets the base on top of base and flat base rules) | no | on top |
| Double bottom | 2026-02-05 | Breakout on 2026-03-12 over the pivot ₹146.43 on volume +346.0% vs normal; last close ₹186.94, +27.7% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs recovery |
| Double bottom | 2025-10-21 | Breakout on 2026-02-04 over the pivot ₹153.16 on volume +454.3% vs normal; last close ₹186.94, +22.1% from the pivot | no | vs market, second bottom, rs in base, rs recovery |
| Flat base | 2026-01-01 | Breakout on 2026-02-04 over the pivot ₹153.16 on volume +454.3% vs normal; last close ₹186.94, +22.1% from the pivot | no | clear uptrend, flat length, flat depth, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
