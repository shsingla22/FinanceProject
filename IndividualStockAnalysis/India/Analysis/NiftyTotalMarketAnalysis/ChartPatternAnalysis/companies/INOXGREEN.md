# INOXGREEN — Inox Green Energy Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 26 sessions; pivot ₹127.88 is 15.5% above the last close ₹110.70.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/INOXGREEN.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -46.0%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-11-23 (4.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.64x the average day of the 10 weeks before them — lighter — week by week 1.11x → 0.56x → 0.35x (falling), while the price went -0.5%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,018,864 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 5,546,028 | 1.11x | +0.6% |
| 2026-12-04 | 5 | 2,807,625 | 0.56x | -0.0% |
| 2026-12-11 | 5 | 1,739,212 | 0.35x | -1.1% |
| **The 3 weeks** | 14 | 3,208,450 | **0.64x** | **-0.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹110.70 | ₹215.71 | ₹100.26 | 48.7% | ₹114.41 | ₹158.83 | 5,309,123 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹127.88 | 2026-11-05 | ₹127.88 |
| low −17% | 2026-12-03 | ₹105.78 |
| Pivot | 2026-11-05 | ₹127.88 |
| Last close | 2026-12-11 | ₹110.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 53.8% under the year's high ₹277.02 (2025-11-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.5% from ₹100.26 (2026-10-30) to ₹127.88 (2026-11-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.7%; the stock's usual weekly range 9.4%); ranges 21.5%, 8.3%, 9.2%, 12.2%, 7.0%, 9.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 54.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 26 sessions (5.2 weeks) from 2026-11-05 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.3% from the base's high ₹127.88 to its low ₹105.78 (2026-12-03) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -31.8% from the double bottom pivot ₹187.44 (breakout 2026-06-12) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.3% down from the top, 0.9 months from the start (2026-11-05) to the low (2026-12-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.2 weeks, 2026-11-05 to 2026-12-11 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 92 (first third = 100); -10.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 48.3% over 50 weeks (2025-12-26 → 2026-12-11) and has improved for 0 weeks since; still 48.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -38.0%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-05 | Breakout on 2026-06-22 over the pivot ₹202.45 on volume +9.2% vs normal; last close ₹110.70, -45.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume, consolidation, rs recovery |
| Double bottom | 2026-05-07 | Breakout on 2026-06-12 over the pivot ₹187.44 on volume +95.8% vs normal; last close ₹110.70, -40.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs recovery, rs outperform |
| Flat base | 2026-03-20 | Breakout on 2026-04-21 over the pivot ₹166.81 on volume +106.0% vs normal; last close ₹110.70, -33.6% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, flat depth, sideways, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
