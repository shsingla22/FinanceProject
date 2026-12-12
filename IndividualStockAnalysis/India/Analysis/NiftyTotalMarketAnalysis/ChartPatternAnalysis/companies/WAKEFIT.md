# WAKEFIT — Wakefit Innovations Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 21 sessions; pivot ₹142.12 is 5.0% above the last close ₹135.38.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/WAKEFIT.png)

**The market around it.** It ranks 869 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -29.6%, Nifty 500 +2.1%, Nifty Microcap 250 +11.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-12-15 (1.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.39x the average day of the 10 weeks before them — lighter — week by week 0.57x → 0.31x → 0.31x (mixed), while the price went +0.6%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (306,946 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 174,860 | 0.57x | +2.6% |
| 2026-12-04 | 5 | 95,616 | 0.31x | -0.1% |
| 2026-12-11 | 5 | 95,866 | 0.31x | -1.9% |
| **The 3 weeks** | 14 | 118,346 | **0.39x** | **+0.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹135.38 | ₹224.00 | ₹111.40 | 39.6% | ₹135.61 | ₹133.42 | 246,459 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹142.12 | 2026-11-12 | ₹142.12 |
| low −8% | 2026-11-13 | ₹131.41 |
| Pivot | 2026-11-12 | ₹142.12 |
| Last close | 2026-12-11 | ₹135.38 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.6% under the year's high ₹224.00 (2026-02-12) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.6% from ₹111.40 (2026-06-08) to ₹142.12 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 5 (range ≤ 6.0%; the stock's usual weekly range 9.9%); ranges 7.9%, 4.1%, 5.8%, 5.5%, 5.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 67.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 7.5% from the base's high ₹142.12 to its low ₹131.41 (2026-11-13) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 7.5% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.5% down from the top, 0.0 months from the start (2026-11-12) to the low (2026-11-13) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-12 to 2026-12-11 — a square box (4–7 weeks, 7.5% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 99 (first third = 100); -1.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 44.5% over 17 weeks (2026-02-13 → 2026-06-12) and has improved for 26 weeks since; still 38.9% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +19.0%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-22 | Second base forming for 99 sessions; pivot ₹159.95 is 18.1% above the last close ₹135.38 | no | clear uptrend, prior uptrend |
| Ascending base | 2026-06-10 | Breakout on 2026-07-22 over the pivot ₹137.45 on volume +1515.7% vs normal; last close ₹135.38, -1.5% from the pivot | no | clear uptrend, prior uptrend, market pullbacks, rs recovery, rs outperform |
| Flat base | 2026-06-19 | Breakout on 2026-07-13 over the pivot ₹132.29 on volume -7.0% vs normal; last close ₹135.38, +2.3% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
