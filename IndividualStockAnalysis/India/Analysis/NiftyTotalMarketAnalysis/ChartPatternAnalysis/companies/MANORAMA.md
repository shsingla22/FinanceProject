# MANORAMA — Manorama Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹2,161.00 is 21.9% above the last close ₹1,773.20.** Does not qualify — fails flat length, flat depth, sideways, consolidation, rs in base, rs recovery.

![weekly chart with the general market](../charts/MANORAMA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +32.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-07-01 (4.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.74x the average day of the 10 weeks before them — lighter — week by week 0.75x → 0.64x → 0.96x (mixed), while the price went -4.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (158,302 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 119,148 | 0.75x | -3.3% |
| 2026-12-11 | 5 | 100,842 | 0.64x | +0.4% |
| 2026-12-15 (in progress) | 2 | 152,122 | 0.96x | -2.0% |
| **The 3 weeks** | 12 | 117,016 | **0.74x** | **-4.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,773.20 | ₹2,161.00 | ₹1,060.60 | 17.9% | ₹1,856.80 | ₹1,770.55 | 145,280 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,161.00 | 2026-11-12 | ₹2,161.00 |
| low −19% | 2026-12-07 | ₹1,746.00 |
| Pivot | 2026-11-12 | ₹2,161.00 |
| Last close | 2026-12-15 | ₹1,773.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.8% from ₹1,060.60 (2026-01-22) to ₹2,161.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 12.1%, 6.8%, 3.6%, 8.7%, 5.3%, 3.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 50.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 19.2% from the base's high ₹2,161.00 to its low ₹1,746.00 (2026-12-07) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.2% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +31.6% from the cup with handle pivot ₹1,641.70 (breakout 2026-07-27) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.2% down from the top, 0.8 months from the start (2026-11-12) to the low (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 92 (first third = 100); -12.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.6% over 10 weeks (2026-10-09 → 2026-12-15) and has improved for 0 weeks since; still 21.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +15.8%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-17 | Breakout on 2026-09-08 over the pivot ₹2,043.00 on volume +16.0% vs normal; last close ₹1,773.20, -13.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-08-17 | Breakout on 2026-09-04 over the pivot ₹1,988.70 on volume +1.3% vs normal; last close ₹1,773.20, -10.8% from the pivot | no | vs market, base length, second bottom, breakout volume, consolidation |
| Cup with handle | 2026-05-05 | Breakout on 2026-08-14 over the pivot ₹1,706.90 on volume +4493.8% vs normal; last close ₹1,773.20, +3.9% from the pivot | no | clear uptrend, vs market, rounded, shakeout |
| Base on top of base | 2026-07-27 | Breakout on 2026-08-14 over the pivot ₹1,706.90 on volume +4493.8% vs normal; last close ₹1,773.20, +3.9% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Cup with handle | 2026-07-01 | Breakout on 2026-07-27 over the pivot ₹1,641.70 on volume +71.3% vs normal; last close ₹1,773.20, +8.0% from the pivot | no | depth, vs market, rounded, base length, upper half, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
