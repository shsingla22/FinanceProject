# LLOYDSENT — Lloyds Enterprises Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹68.98 is 21.9% above the last close ₹56.57.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/LLOYDSENT.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -0.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-10-17 (2.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.44x the average day of the 10 weeks before them — lighter — week by week 0.37x → 0.53x → 0.38x (mixed), while the price went -6.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,507,659 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,314,775 | 0.37x | -0.4% |
| 2026-12-11 | 5 | 1,862,685 | 0.53x | -3.6% |
| 2026-12-15 (in progress) | 2 | 1,322,448 | 0.38x | -2.4% |
| **The 3 weeks** | 12 | 1,544,350 | **0.44x** | **-6.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹56.57 | ₹84.70 | ₹40.69 | 33.2% | ₹62.05 | ₹70.72 | 2,757,309 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹68.98 | 2026-11-13 | ₹68.98 |
| low −19% | 2026-12-14 | ₹56.15 |
| Pivot | 2026-11-13 | ₹68.98 |
| Last close | 2026-12-15 | ₹56.57 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.6% under the year's high ₹84.70 (2026-08-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 69.5% from ₹40.69 (2026-03-30) to ₹68.98 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 8.8%, 10.3%, 4.1%, 5.5%, 6.4%, 4.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 36.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.6% from the base's high ₹68.98 to its low ₹56.15 (2026-12-14) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -13.4% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.6% down from the top, 1.0 months from the start (2026-11-13) to the low (2026-12-14) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-13 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 89 (first third = 100); -16.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.5% over 11 weeks (2026-10-01 → 2026-12-15) and has improved for 0 weeks since; still 34.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -18.5%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -14.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-18 | Breakout on 2026-07-20 over the pivot ₹81.50 on volume +247.4% vs normal; last close ₹56.57, -30.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Flat base | 2026-05-12 | Breakout on 2026-06-18 over the pivot ₹76.79 on volume +183.6% vs normal; last close ₹56.57, -26.3% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
