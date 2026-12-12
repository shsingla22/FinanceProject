# JMFINANCIL — JM Financial Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹116.41 is 6.0% above the last close ₹109.79.** Does not qualify — fails clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JMFINANCIL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -22.5%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-10-10 (20.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.77x the average day of the 10 weeks before them — about the same — week by week 0.62x → 0.73x → 0.94x (rising), while the price went -1.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,189,228 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,363,192 | 0.62x | +1.8% |
| 2026-12-04 | 5 | 1,590,736 | 0.73x | -4.2% |
| 2026-12-11 | 5 | 2,063,240 | 0.94x | +1.5% |
| **The 3 weeks** | 14 | 1,694,475 | **0.77x** | **-1.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹109.79 | ₹151.90 | ₹103.00 | 27.7% | ₹112.12 | ₹121.46 | 1,962,310 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹116.41 | 2026-11-11 | ₹116.41 |
| low −9% | 2026-12-11 | ₹106.00 |
| Pivot | 2026-11-11 | ₹116.41 |
| Last close | 2026-12-11 | ₹109.79 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.9% under the year's high ₹168.40 (2025-11-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.0% from ₹103.00 (2026-10-26) to ₹116.41 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 5.4%, 6.0%, 4.1%, 6.5%, 4.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 102.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.9% from the base's high ₹116.41 to its low ₹106.00 (2026-12-11) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.9% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -9.4% from the double bottom pivot ₹128.50 (breakout 2026-08-06) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.9% down from the top, 1.0 months from the start (2026-11-11) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-11 to 2026-12-11 — a square box (4–7 weeks, 8.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 96 (first third = 100); -6.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.4% over 30 weeks (2026-05-08 → 2026-12-04) and has improved for 1 weeks since; still 27.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -5.1%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-06 | Breakout on 2026-09-03 over the pivot ₹133.50 on volume +74.5% vs normal; last close ₹109.79, -17.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-05-08 | Breakout on 2026-09-03 over the pivot ₹133.50 on volume +74.5% vs normal; last close ₹109.79, -17.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, second bottom, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-08-06 | Breakout on 2026-09-03 over the pivot ₹133.50 on volume +74.5% vs normal; last close ₹109.79, -17.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |
| Double bottom | 2026-07-06 | Breakout on 2026-08-06 over the pivot ₹128.50 on volume +52.4% vs normal; last close ₹109.79, -14.6% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, rs recovery, rs outperform |
| Double bottom | 2025-12-31 | Breakout on 2026-05-08 over the pivot ₹144.90 on volume -1.3% vs normal; last close ₹109.79, -24.2% from the pivot | no | clear uptrend, vs market, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-02-18 | Breakout on 2026-04-09 over the pivot ₹128.99 on volume +56.3% vs normal; last close ₹109.79, -14.9% from the pivot | no | clear uptrend, base length, consolidation, rs recovery, rs outperform |
| Ascending base | 2025-03-21 | Breakout on 2026-03-18 over the pivot ₹125.50 on volume +89.7% vs normal; last close ₹109.79, -12.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery, rs outperform |
| Cup with handle | 2025-12-31 | Breakout on 2026-02-18 over the pivot ₹142.00 on volume +129.8% vs normal; last close ₹109.79, -22.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
