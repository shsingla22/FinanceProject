# JKCEMENT — J.K. Cement Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 101 sessions; pivot ₹5,790.00 is 13.3% above the last close ₹5,112.00.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JKCEMENT.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -7.9%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-03-14 (20.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.57x the average day of the 10 weeks before them — lighter — week by week 0.59x → 0.62x → 0.36x (mixed), while the price went -6.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (63,685 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 37,691 | 0.59x | -5.0% |
| 2026-12-11 | 5 | 39,486 | 0.62x | -3.2% |
| 2026-12-15 (in progress) | 2 | 23,226 | 0.36x | +1.6% |
| **The 3 weeks** | 12 | 36,028 | **0.57x** | **-6.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,112.00 | ₹6,105.00 | ₹4,671.50 | 16.3% | ₹5,119.58 | ₹5,185.11 | 52,835 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹5,790.00 | 2026-07-22 | ₹5,790.00 |
| low −19% | 2026-09-16 | ₹4,676.00 |
| Pivot | 2026-07-22 | ₹5,790.00 |
| Last close | 2026-12-15 | ₹5,112.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.5% under the year's high ₹7,565.50 (2025-08-20) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.9% from ₹4,671.50 (2026-06-12) to ₹5,790.00 (2026-07-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 6.3%, 8.5%, 4.6%, 7.8%, 4.3%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 52.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-10-01) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 101 sessions (20.2 weeks) from 2026-07-22 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 19.2% from the base's high ₹5,790.00 to its low ₹4,676.00 (2026-09-16) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +1.6% from the cup with handle pivot ₹5,699.00 (breakout 2026-02-04) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.2% down from the top, 1.8 months from the start (2026-07-22) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.2 weeks, 2026-07-22 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-01); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 97 (first third = 100); -14.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.9% over 35 weeks (2026-04-10 → 2026-12-11) and has improved for 1 weeks since; still 17.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -1.2%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-20 | Second base forming for 17 sessions; pivot ₹5,595.00 is 9.4% above the last close ₹5,112.00 | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-07-22 | Breakout on 2026-11-20 over the pivot ₹5,352.20 on volume +120.4% vs normal; last close ₹5,112.00, -4.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, shakeout, upper half, no wedge, rs recovery, rs outperform |
| Base on top of base | 2026-11-05 | Breakout on 2026-11-20 over the pivot ₹5,352.20 on volume +120.4% vs normal; last close ₹5,112.00, -4.5% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-07-22 | Breakout on 2026-11-05 over the pivot ₹5,229.00 on volume +217.6% vs normal; last close ₹5,112.00, -2.2% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, upper half, above 10wk, rs recovery, rs outperform |
| Cup with handle | 2026-09-24 | Breakout on 2026-11-03 over the pivot ₹5,035.00 on volume +80.3% vs normal; last close ₹5,112.00, +1.5% from the pivot | no | clear uptrend, prior uptrend, depth, rounded, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-09-24 | Breakout on 2026-11-03 over the pivot ₹5,035.00 on volume +80.3% vs normal; last close ₹5,112.00, +1.5% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom, upper half, above 10wk, rs recovery, rs outperform |
| Cup with handle | 2026-01-20 | Breakout on 2026-02-04 over the pivot ₹5,699.00 on volume -62.3% vs normal; last close ₹5,112.00, -10.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-11-27 | Breakout on 2026-01-07 over the pivot ₹5,767.00 on volume +59.2% vs normal; last close ₹5,112.00, -11.4% from the pivot | no | clear uptrend, depth, vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
