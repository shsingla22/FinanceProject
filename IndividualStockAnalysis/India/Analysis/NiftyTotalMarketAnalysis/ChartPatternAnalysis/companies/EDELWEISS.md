# EDELWEISS — Edelweiss Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹139.80 is 19.8% above the last close ₹116.67.** Does not qualify — fails flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/EDELWEISS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +5.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-12-12 (19.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.55x the average day of the 10 weeks before them — lighter — week by week 0.80x → 0.45x → 0.31x (falling), while the price went -10.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,468,070 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,381,777 | 0.80x | -6.2% |
| 2026-12-04 | 5 | 2,484,512 | 0.45x | -3.4% |
| 2026-12-08 (in progress) | 2 | 1,691,889 | 0.31x | -1.3% |
| **The 3 weeks** | 11 | 3,030,314 | **0.55x** | **-10.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹116.67 | ₹146.00 | ₹98.00 | 20.1% | ₹125.68 | ₹124.05 | 4,184,788 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹139.80 | 2026-11-13 | ₹139.80 |
| low −17% | 2026-12-07 | ₹115.93 |
| Pivot | 2026-11-13 | ₹139.80 |
| Last close | 2026-12-08 | ₹116.67 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.2% under the year's high ₹146.00 (2026-09-23); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 42.7% from ₹98.00 (2025-12-09) to ₹139.80 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.1%; the stock's usual weekly range 8.5%); ranges 9.5%, 8.6%, 8.0%, 6.9%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 21.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.1% from the base's high ₹139.80 to its low ₹115.93 (2026-12-07) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -14.8% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +12.4% from the double bottom pivot ₹124.34 (breakout 2026-08-13) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.1% down from the top, 0.8 months from the start (2026-11-13) to the low (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-13 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 86 (first third = 100); -16.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.9% over 10 weeks (2026-10-01 → 2026-12-08) and has improved for 0 weeks since; still 23.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +8.4%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-22 | Breakout on 2026-09-03 over the pivot ₹133.90 on volume +274.9% vs normal; last close ₹116.67, -12.9% from the pivot (the same base also meets the flat base rules) (another base of the same kind, from 2026-08-20, broke out the same day) | no | on top, market new lows |
| Double bottom | 2026-06-23 | Breakout on 2026-08-13 over the pivot ₹124.34 on volume +152.4% vs normal; last close ₹116.67, -6.2% from the pivot | no | vs market, base length, rs in base |
| Cup with handle | 2026-02-18 | Breakout on 2026-06-22 over the pivot ₹129.29 on volume +211.2% vs normal; last close ₹116.67, -9.8% from the pivot | no | handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-04-29 | Breakout on 2026-06-22 over the pivot ₹126.38 on volume +211.2% vs normal; last close ₹116.67, -7.7% from the pivot | no | vs market, base length |
| Flat base | 2026-04-29 | Breakout on 2026-06-22 over the pivot ₹129.29 on volume +211.2% vs normal; last close ₹116.67, -9.8% from the pivot | no | flat depth |
| Base on top of base | 2025-10-24 | Breakout on 2026-02-11 over the pivot ₹123.50 on volume +1026.1% vs normal; last close ₹116.67, -5.5% from the pivot | no | clear uptrend, on top |
| Double bottom | 2025-10-27 | Breakout on 2026-02-10 over the pivot ₹116.60 on volume +1394.2% vs normal; last close ₹116.67, +0.1% from the pivot | no | clear uptrend, vs market, second bottom, upper half, above 10wk, handle drop |
| Flat base | 2026-01-05 | Breakout on 2026-02-10 over the pivot ₹116.60 on volume +1394.2% vs normal; last close ₹116.67, +0.1% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-01-05 | Breakout on 2026-02-09 over the pivot ₹111.22 on volume +23.9% vs normal; last close ₹116.67, +4.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
