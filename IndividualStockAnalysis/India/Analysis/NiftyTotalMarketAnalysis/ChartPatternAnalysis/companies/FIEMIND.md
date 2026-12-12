# FIEMIND — Fiem Industries Ltd

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-03 over the pivot ₹2,325.00 on volume +266.2% vs normal; last close ₹2,022.60, -13.0% from the pivot — since fallen below the base's last low.** Qualifies — every core rule passes.

**§11:** -13.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/FIEMIND.png)

**The market around it.** It ranks 820 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -10.7%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-10-19 (20.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.54x the average day of the 10 weeks before them — lighter — week by week 0.66x → 0.53x → 0.32x (falling), while the price went -5.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (102,128 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 67,620 | 0.66x | -3.5% |
| 2026-12-04 | 5 | 54,406 | 0.53x | -0.9% |
| 2026-12-08 (in progress) | 2 | 32,768 | 0.32x | -1.1% |
| **The 3 weeks** | 11 | 55,277 | **0.54x** | **-5.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,022.60 | ₹2,674.80 | ₹1,642.00 | 24.4% | ₹1,941.64 | ₹2,115.55 | 96,971 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,325.00 | 2026-05-08 | ₹2,325.00 |
| low −11% | 2026-05-20 | ₹2,080.00 |
| Pivot | 2026-05-08 | ₹2,325.00 |
| Breakout | 2026-06-03 | ₹2,347.00 |
| Last close | 2026-12-08 | ₹2,022.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.8% under the year's high ₹2,555.30 (2026-02-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 68.1% from ₹1,371.20 (2025-04-15) to ₹2,305.00 (2026-04-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 5.1%, 6.2%, 6.4%, 7.9%, 4.6%, 7.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-30) traded 37.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 28 sessions (5.6 weeks) from 2026-04-22 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 10.5% from the base's high ₹2,325.00 to its low ₹2,080.00 (2026-05-20) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -0.4% from the double bottom pivot ₹2,315.30 (breakout 2026-02-04) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +266.2% against the 50-day average on 2026-06-03 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,347.00, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.8% down from the top, 0.9 months from the start (2026-04-22) to the low (2026-05-20) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-04-22 to 2026-06-02 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-04-30, 2026-05-22), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 103 (first third = 100); +4.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.8% under its 52-week high (2025-12-19) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-02: the stock +1.3%, the Nifty 500 -4.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-17 | Handle forming for 6 sessions; pivot ₹2,144.00 is 6.0% above the last close ₹2,022.60 | no | clear uptrend, depth, vs market, rounded, base length, upper half, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-11-16 | Second base forming for 16 sessions; pivot ₹2,247.30 is 11.1% above the last close ₹2,022.60 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-16 | Breakout on 2026-11-13 over the pivot ₹1,970.00 on volume +1453.2% vs normal; last close ₹2,022.60, +2.7% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-06-15 | Breakout on 2026-08-05 over the pivot ₹2,423.90 on volume +676.9% vs normal; last close ₹2,022.60, -16.6% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| Base on top of base | 2026-06-15 | Breakout on 2026-08-05 over the pivot ₹2,423.90 on volume +676.9% vs normal; last close ₹2,022.60, -16.6% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and flat base rules) | no | market new lows |
| Double bottom | 2026-06-15 | Breakout on 2026-07-21 over the pivot ₹2,322.80 on volume -10.1% vs normal; last close ₹2,022.60, -12.9% from the pivot | no | depth, vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹2,379.00 on volume +167.9% vs normal; last close ₹2,022.60, -15.0% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, above 10wk |
| Base on top of base | 2025-12-19 | Breakout on 2026-02-10 over the pivot ₹2,445.00 on volume +131.9% vs normal; last close ₹2,022.60, -17.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | on top |
| Double bottom | 2025-12-22 | Breakout on 2026-02-04 over the pivot ₹2,315.30 on volume +108.6% vs normal; last close ₹2,022.60, -12.6% from the pivot | no | vs market, base length, second bottom, consolidation |
| Base on top of base | 2025-11-17 | Breakout on 2025-12-19 over the pivot ₹2,378.10 on volume +87.4% vs normal; last close ₹2,022.60, -14.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
