# KNRCON — KNR Constructions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 27 sessions; pivot ₹114.87 is 14.5% above the last close ₹100.31.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/KNRCON.png)

**The market around it.** It ranks 974 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -34.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-02-18 (18.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.57x the average day of the 10 weeks before them — lighter — week by week 0.44x → 0.68x → 0.62x (mixed), while the price went -2.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (913,594 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 405,066 | 0.44x | -1.5% |
| 2026-12-11 | 5 | 620,660 | 0.68x | -2.3% |
| 2026-12-15 (in progress) | 2 | 565,026 | 0.62x | +1.1% |
| **The 3 weeks** | 12 | 521,557 | **0.57x** | **-2.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹100.31 | ₹186.00 | ₹96.14 | 46.1% | ₹103.78 | ₹118.89 | 776,736 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹114.87 | 2026-11-06 | ₹114.87 |
| low −16% | 2026-12-15 | ₹97.00 |
| Pivot | 2026-11-06 | ₹114.87 |
| Last close | 2026-12-15 | ₹100.31 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 38.9% under the year's high ₹187.93 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.5% from ₹96.14 (2026-10-26) to ₹114.87 (2026-11-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 5.5%, 6.6%, 5.6%, 3.8%, 5.0%, 4.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 33.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 27 sessions (5.4 weeks) from 2026-11-06 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 15.6% from the base's high ₹114.87 to its low ₹97.00 (2026-12-15) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -13.3% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.6% down from the top, 1.3 months from the start (2026-11-06) to the low (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.4 weeks, 2026-11-06 to 2026-12-15 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 90 (first third = 100); -13.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 45.6% over 50 weeks (2025-12-26 → 2026-12-11) and has improved for 1 weeks since; still 44.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -21.2%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-07 | Breakout on 2026-06-18 over the pivot ₹136.50 on volume +191.5% vs normal; last close ₹100.31, -26.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
