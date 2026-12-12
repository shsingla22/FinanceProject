# CONCOR — Container Corporation of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹462.20 is 14.3% above the last close ₹404.55.** Does not qualify — fails clear uptrend, prior uptrend, flat length, sideways, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/CONCOR.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -20.8%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-05-07 (29.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.44x the average day of the 10 weeks before them — heavier — week by week 1.74x → 1.06x → 1.59x (mixed), while the price went -7.7%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,140,347 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,985,748 | 1.74x | -4.0% |
| 2026-12-04 | 5 | 1,210,324 | 1.06x | -1.6% |
| 2026-12-11 | 5 | 1,814,908 | 1.59x | -2.2% |
| **The 3 weeks** | 14 | 1,647,797 | **1.44x** | **-7.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹404.55 | ₹543.70 | ₹399.60 | 25.6% | ₹427.51 | ₹466.93 | 1,205,261 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹462.20 | 2026-11-11 | ₹462.20 |
| low −14% | 2026-12-11 | ₹399.60 |
| Pivot | 2026-11-11 | ₹462.20 |
| Last close | 2026-12-11 | ₹404.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.1% under the year's high ₹551.00 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.3% from ₹404.25 (2026-10-26) to ₹462.20 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.0%; the stock's usual weekly range 5.1%); ranges 5.6%, 3.1%, 5.8%, 6.3%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 98.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-11) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.5% from the base's high ₹462.20 to its low ₹399.60 (2026-12-11) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.2% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -5.9% from the cup with handle pivot ₹491.05 (breakout 2026-07-14) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.5% down from the top, 1.0 months from the start (2026-11-11) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-11 to 2026-12-11 — a square box (4–7 weeks, 13.5% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 91 (first third = 100); -10.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.8% over 31 weeks (2026-05-08 → 2026-12-11) and has improved for 0 weeks since; still 27.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -8.1%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-28 | Breakout on 2026-08-13 over the pivot ₹531.70 on volume +136.7% vs normal; last close ₹404.55, -23.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-14 over the pivot ₹491.05 on volume +697.2% vs normal; last close ₹404.55, -17.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-05-08 | Breakout on 2026-07-14 over the pivot ₹491.05 on volume +697.2% vs normal; last close ₹404.55, -17.6% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
