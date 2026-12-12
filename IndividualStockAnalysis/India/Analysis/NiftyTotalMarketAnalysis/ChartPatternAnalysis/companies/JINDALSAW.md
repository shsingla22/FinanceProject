# JINDALSAW — Jindal Saw Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹265.20 is 12.6% above the last close ₹235.61.** Does not qualify — fails clear uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JINDALSAW.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +43.7%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-04-29 (23.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.42x the average day of the 10 weeks before them — lighter — week by week 0.44x → 0.46x → 0.27x (mixed), while the price went -4.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,659,427 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 728,994 | 0.44x | -3.0% |
| 2026-12-04 | 5 | 758,619 | 0.46x | -1.6% |
| 2026-12-08 (in progress) | 2 | 442,407 | 0.27x | +0.2% |
| **The 3 weeks** | 11 | 690,353 | **0.42x** | **-4.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹235.61 | ₹320.00 | ₹153.00 | 26.4% | ₹250.38 | ₹263.38 | 1,437,268 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹265.20 | 2026-11-17 | ₹265.20 |
| low −13% | 2026-12-04 | ₹231.55 |
| Pivot | 2026-11-17 | ₹265.20 |
| Last close | 2026-12-08 | ₹235.61 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.1% under the year's high ₹320.00 (2026-09-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 73.3% from ₹153.00 (2025-12-09) to ₹265.20 (2026-11-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 4 (range ≤ 5.1%; the stock's usual weekly range 8.6%); ranges 8.8%, 4.7%, 5.1%, 2.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 23.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-17 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.7% from the base's high ₹265.20 to its low ₹231.55 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +6.3% from the double bottom pivot ₹249.45 (breakout 2026-06-03) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.7% down from the top, 0.6 months from the start (2026-11-17) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-17 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 96 (first third = 100); -5.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.9% over 13 weeks (2026-09-11 → 2026-12-08) and has improved for 0 weeks since; still 28.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -0.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-10 | Breakout on 2026-10-14 over the pivot ₹296.55 on volume +35.1% vs normal; last close ₹235.61, -20.5% from the pivot | no | vs market, base length, second bottom, breakout volume, consolidation |
| Base on top of base | 2026-07-10 | Breakout on 2026-08-10 over the pivot ₹278.95 on volume +20.3% vs normal; last close ₹235.61, -15.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Base on top of base | 2026-06-04 | Breakout on 2026-07-09 over the pivot ₹269.91 on volume +71.1% vs normal; last close ₹235.61, -12.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows, consolidation |
| Base on top of base | 2026-04-20 | Breakout on 2026-06-04 over the pivot ₹252.70 on volume +244.9% vs normal; last close ₹235.61, -6.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-04-23 | Breakout on 2026-06-03 over the pivot ₹249.45 on volume +31.1% vs normal; last close ₹235.61, -5.5% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Flat base | 2026-03-12 | Breakout on 2026-04-15 over the pivot ₹211.00 on volume -8.7% vs normal; last close ₹235.61, +11.7% from the pivot | no | clear uptrend, flat length, flat depth, breakout volume, consolidation, rs recovery |
| Flat base | 2026-01-21 | Breakout on 2026-02-11 over the pivot ₹196.00 on volume -39.9% vs normal; last close ₹235.61, +20.2% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
