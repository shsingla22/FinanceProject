# AIAENG — AIA Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 28 sessions; pivot ₹3,747.00 is 20.6% above the last close ₹3,107.20.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, heavy selling, rs recovery, rs outperform.

![weekly chart with the general market](../charts/AIAENG.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -17.5%, Nifty 500 +1.6%, Nifty Midcap 150 +2.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-12-14 (21.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.57x the average day of the 10 weeks before them — heavier — week by week 1.22x → 0.66x → 2.77x (mixed), while the price went -9.5%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (126,047 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 154,014 | 1.22x | -1.4% |
| 2026-12-04 | 5 | 82,709 | 0.66x | -5.3% |
| 2026-12-11 | 5 | 348,901 | 2.77x | -3.1% |
| **The 3 weeks** | 14 | 198,150 | **1.57x** | **-9.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,107.20 | ₹5,180.00 | ₹3,082.70 | 40.0% | ₹3,414.02 | ₹4,075.51 | 153,723 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹3,747.00 | 2026-11-03 | ₹3,747.00 |
| low −18% | 2026-11-09 | ₹3,082.70 |
| Pivot | 2026-11-03 | ₹3,747.00 |
| Last close | 2026-12-11 | ₹3,107.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.7% under the year's high ₹5,180.00 (2026-06-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.4% from ₹3,220.00 (2025-11-07) to ₹3,747.00 (2026-11-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 20.7%, 4.1%, 9.1%, 4.6%, 7.1%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 36.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 2 such down week(s) (2026-11-13, 2026-12-11) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 28 sessions (5.6 weeks) from 2026-11-03 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.7% from the base's high ₹3,747.00 to its low ₹3,082.70 (2026-11-09) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.7% down from the top, 0.2 months from the start (2026-11-03) to the low (2026-11-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-11-03 to 2026-12-11 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-11-13, 2026-12-11); 0 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 105 then 97 (first third = 100); -5.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 38.6% over 24 weeks (2026-06-25 → 2026-12-11) and has improved for 0 weeks since; still 38.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -28.0%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -21.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-29 | Breakout on 2026-06-22 over the pivot ₹4,775.00 on volume +143.1% vs normal; last close ₹3,107.20, -34.9% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation |
| Base on top of base | 2025-11-20 | Breakout on 2026-05-27 over the pivot ₹4,206.10 on volume +1404.5% vs normal; last close ₹3,107.20, -26.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
