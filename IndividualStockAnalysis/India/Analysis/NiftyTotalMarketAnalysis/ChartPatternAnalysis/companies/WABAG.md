# WABAG — Va Tech Wabag Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 21 sessions; pivot ₹2,129.00 is 14.9% above the last close ₹1,853.10.** Does not qualify — fails flat length, flat depth, consolidation, rs recovery.

![weekly chart with the general market](../charts/WABAG.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +35.6%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-10-13 (16.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.60x the average day of the 10 weeks before them — lighter — week by week 0.48x → 0.80x → 0.51x (mixed), while the price went -0.7%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (527,656 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 253,402 | 0.48x | -3.5% |
| 2026-12-04 | 5 | 423,703 | 0.80x | +2.3% |
| 2026-12-11 | 5 | 267,366 | 0.51x | +0.6% |
| **The 3 weeks** | 14 | 319,211 | **0.60x** | **-0.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,853.10 | ₹2,319.00 | ₹1,033.00 | 20.1% | ₹1,875.51 | ₹1,922.64 | 467,545 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,129.00 | 2026-11-12 | ₹2,129.00 |
| low −17% | 2026-11-27 | ₹1,760.10 |
| Pivot | 2026-11-12 | ₹2,129.00 |
| Last close | 2026-12-11 | ₹1,853.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.2% under the year's high ₹2,319.00 (2026-09-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 106.1% from ₹1,033.00 (2026-01-27) to ₹2,129.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 8.7%, 6.8%, 6.6%, 3.8%, 4.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 50.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.3% from the base's high ₹2,129.00 to its low ₹1,760.10 (2026-11-27) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +34.3% from the cup with handle pivot ₹1,584.90 (breakout 2026-06-05) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.3% down from the top, 0.5 months from the start (2026-11-12) to the low (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-12 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 94 (first third = 100); -11.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.5% over 11 weeks (2026-09-11 → 2026-11-27) and has improved for 2 weeks since; still 23.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +21.6%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-13 | Breakout on 2026-09-11 over the pivot ₹2,253.50 on volume +204.2% vs normal; last close ₹1,853.10, -17.8% from the pivot — since fallen below the base's last low | no | flat depth |
| Ascending base | 2024-10-25 | Breakout on 2026-07-10 over the pivot ₹2,217.00 on volume +100.0% vs normal; last close ₹1,853.10, -16.4% from the pivot — since fallen below the base's last low | no | three pullbacks, market pullbacks, three bottoms |
| Cup with handle | 2026-04-28 | Breakout on 2026-06-05 over the pivot ₹1,584.90 on volume +7.6% vs normal; last close ₹1,853.10, +16.9% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, no wedge, breakout volume |
| Saucer with handle | 2025-09-22 | Breakout on 2026-06-05 over the pivot ₹1,584.90 on volume +7.6% vs normal; last close ₹1,853.10, +16.9% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, shakeout, no wedge, breakout volume |
| Base on top of base | 2026-04-21 | Breakout on 2026-06-05 over the pivot ₹1,584.90 on volume +7.6% vs normal; last close ₹1,853.10, +16.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Flat base | 2026-02-12 | Breakout on 2026-04-10 over the pivot ₹1,346.50 on volume -14.4% vs normal; last close ₹1,853.10, +37.6% from the pivot | no | clear uptrend, flat depth, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-02-12 | Breakout on 2026-04-08 over the pivot ₹1,318.80 on volume +21.0% vs normal; last close ₹1,853.10, +40.5% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-03-11 | Breakout on 2026-04-08 over the pivot ₹1,290.00 on volume +21.0% vs normal; last close ₹1,853.10, +43.7% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
