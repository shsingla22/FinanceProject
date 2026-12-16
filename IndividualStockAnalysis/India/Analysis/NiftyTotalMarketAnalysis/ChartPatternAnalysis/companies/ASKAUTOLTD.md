# ASKAUTOLTD — ASK Automotive Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹659.70 is 3.6% above the last close ₹636.60.** Does not qualify — fails flat length.

![weekly chart with the general market](../charts/ASKAUTOLTD.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +35.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-11-15 (3.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹375.30 on 2026-03-09, with the Nifty 500 in a correction, and is +69.6% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.68x the average day of the 10 weeks before them — lighter — week by week 0.51x → 0.70x → 1.07x (rising), while the price went +1.8%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (253,470 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 130,361 | 0.51x | -2.4% |
| 2026-12-11 | 5 | 176,618 | 0.70x | +3.0% |
| 2026-12-15 (in progress) | 2 | 271,824 | 1.07x | +1.2% |
| **The 3 weeks** | 12 | 173,212 | **0.68x** | **+1.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹636.60 | ₹687.70 | ₹375.30 | 7.4% | ₹610.25 | ₹569.74 | 204,530 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −9% | 2026-12-04 | ₹599.00 |
| base high ₹659.70 | 2026-12-14 | ₹659.70 |
| Pivot | 2026-12-14 | ₹659.70 |
| Last close | 2026-12-15 | ₹636.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.6% under the year's high ₹687.70 (2026-08-06); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 74.8% from ₹375.30 (2026-03-09) to ₹656.05 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 6.9%, 6.7%, 5.6%, 8.5%, 6.3%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 57.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.2% from the base's high ₹659.70 to its low ₹599.00 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.2% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +40.8% from the double bottom pivot ₹466.10 (breakout 2026-06-19) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.7% down from the top, 0.7 months from the start (2026-11-12) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — a square box (4–7 weeks, 8.7% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 98 (first third = 100); -2.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 8.4% under its 52-week high (2026-09-18) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +40.8%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-09 | Breakout on 2026-07-23 over the pivot ₹498.00 on volume +182.6% vs normal; last close ₹636.60, +27.8% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-05-06 | Breakout on 2026-07-09 over the pivot ₹479.80 on volume +176.4% vs normal; last close ₹636.60, +32.7% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs recovery |
| Base on top of base | 2026-06-19 | Breakout on 2026-07-09 over the pivot ₹479.80 on volume +176.4% vs normal; last close ₹636.60, +32.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Double bottom | 2026-05-06 | Breakout on 2026-06-19 over the pivot ₹466.10 on volume +28.6% vs normal; last close ₹636.60, +36.6% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, breakout volume, rs recovery |
| Base on top of base | 2026-05-04 | Breakout on 2026-06-19 over the pivot ₹468.05 on volume +28.6% vs normal; last close ₹636.60, +36.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume, rs recovery |
| Ascending base | 2026-02-03 | Breakout on 2026-06-19 over the pivot ₹469.65 on volume +28.6% vs normal; last close ₹636.60, +35.5% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, breakout volume, rs recovery |
| Flat base | 2026-04-01 | Breakout on 2026-05-04 over the pivot ₹455.95 on volume +110.1% vs normal; last close ₹636.60, +39.6% from the pivot | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
