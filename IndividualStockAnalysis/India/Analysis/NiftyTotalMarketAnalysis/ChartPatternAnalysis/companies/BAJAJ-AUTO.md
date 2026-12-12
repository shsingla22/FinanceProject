# BAJAJ-AUTO — Bajaj Auto Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-07-22 over the pivot ₹10,834.00 on volume +276.7% vs normal; last close ₹10,250.00, -5.4% from the pivot.** Qualifies — every core rule passes.

**§11:** -5.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BAJAJ-AUTO.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +12.8%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-05-26 (18.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.45x the average day of the 10 weeks before them — heavier — week by week 1.30x → 1.50x → 1.61x (rising), while the price went -4.8%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (341,012 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 442,130 | 1.30x | -2.6% |
| 2026-12-04 | 5 | 511,788 | 1.50x | -4.4% |
| 2026-12-08 (in progress) | 2 | 547,728 | 1.61x | +2.2% |
| **The 3 weeks** | 11 | 492,992 | **1.45x** | **-4.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹10,250.00 | ₹12,470.00 | ₹8,624.00 | 17.8% | ₹10,389.20 | ₹10,718.65 | 396,362 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹10,834.00 | 2026-05-27 | ₹10,834.00 |
| low −12% | 2026-06-30 | ₹9,501.00 |
| Pivot | 2026-05-27 | ₹10,834.00 |
| Breakout | 2026-07-22 | ₹10,998.50 |
| Last close | 2026-12-08 | ₹10,250.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 37.9% from ₹7,858.50 (2025-08-07) to ₹10,834.00 (2026-05-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.6%; the stock's usual weekly range 4.4%); ranges 2.7%, 5.4%, 5.1%, 5.0%, 4.5%, 8.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-10) traded 58.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-07-24); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 38 sessions (7.6 weeks) from 2026-05-27 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 12.3% from the base's high ₹10,834.00 to its low ₹9,501.00 (2026-06-30) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +17.1% from the cup with handle pivot ₹9,254.50 (breakout 2025-12-30) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +276.7% against the 50-day average on 2026-07-22 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹10,998.50, +1.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.3% down from the top, 1.1 months from the start (2026-05-27) to the low (2026-06-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.6 weeks, 2026-05-27 to 2026-07-21 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-06-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 97 (first third = 100); -3.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.3% under its 52-week high (2026-05-22) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-21: the stock +8.9%, the Nifty 500 -0.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-01 | Handle forming for 18 sessions; pivot ₹11,173.00 is 9.0% above the last close ₹10,250.00 | no | vs market, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-11-12 | Right side of the W forming for 18 sessions; pivot ₹10,931.00 is 6.6% above the last close ₹10,250.00 | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-12 | Flat base forming for 18 sessions; pivot ₹11,173.00 is 9.0% above the last close ₹10,250.00 | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-08-03 | Breakout on 2026-08-25 over the pivot ₹11,863.00 on volume -57.0% vs normal; last close ₹10,250.00, -13.6% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-05-27 | Breakout on 2026-07-13 over the pivot ₹10,268.00 on volume +148.1% vs normal; last close ₹10,250.00, -0.2% from the pivot | no | vs market, base length, second bottom, rs in base |
| Base on top of base | 2026-05-07 | Breakout on 2026-05-27 over the pivot ₹10,785.00 on volume -17.1% vs normal; last close ₹10,250.00, -5.0% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-02-25 | Breakout on 2026-05-07 over the pivot ₹10,477.50 on volume +309.2% vs normal; last close ₹10,250.00, -2.2% from the pivot (the same base also meets the flat base rules) | no | on top |
| Cup with handle | 2026-02-26 | Breakout on 2026-04-30 over the pivot ₹9,976.00 on volume +259.0% vs normal; last close ₹10,250.00, +2.7% from the pivot | no | base length |
| Base on top of base | 2026-01-07 | Breakout on 2026-02-18 over the pivot ₹9,941.00 on volume +5.9% vs normal; last close ₹10,250.00, +3.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, breakout volume |
| Base on top of base | 2025-09-08 | Breakout on 2026-01-01 over the pivot ₹9,490.00 on volume -6.1% vs normal; last close ₹10,250.00, +8.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume, three bottoms |
| Cup with handle | 2025-09-08 | Breakout on 2025-12-30 over the pivot ₹9,254.50 on volume +33.1% vs normal; last close ₹10,250.00, +10.8% from the pivot | no | clear uptrend, depth, vs market, rounded, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2025-09-08 | Breakout on 2025-12-30 over the pivot ₹9,254.50 on volume +33.1% vs normal; last close ₹10,250.00, +10.8% from the pivot | no | clear uptrend, depth, vs market, second bottom, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
