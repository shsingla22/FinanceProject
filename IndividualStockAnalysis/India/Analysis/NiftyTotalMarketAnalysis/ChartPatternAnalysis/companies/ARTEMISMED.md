# ARTEMISMED — ARTEMIS MED SERVICE LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-07-29 over the pivot ₹295.00 on volume +1303.6% vs normal; last close ₹339.65, +15.1% from the pivot.** Qualifies — every core rule passes.

**§11:** +15.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ARTEMISMED.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 787). It ranks 787 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +23.7%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-01-23 (6.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹203.35 on 2026-03-30, with the Nifty 500 in a correction, and is +67.0% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.20x the average day of the 10 weeks before them — lighter — week by week 0.20x → 0.21x → 0.17x (mixed), while the price went -0.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (747,275 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 148,078 | 0.20x | -4.2% |
| 2026-12-04 | 5 | 158,395 | 0.21x | +0.9% |
| 2026-12-08 (in progress) | 2 | 125,811 | 0.17x | +3.1% |
| **The 3 weeks** | 11 | 148,719 | **0.20x** | **-0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹339.65 | ₹378.80 | ₹203.35 | 10.3% | ₹317.18 | ₹304.53 | 681,305 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹295.00 | 2026-05-26 | ₹295.00 |
| low −14% | 2026-06-11 | ₹253.20 |
| Pivot | 2026-05-26 | ₹295.00 |
| Breakout | 2026-07-29 | ₹298.60 |
| Last close | 2026-12-08 | ₹339.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.8% under the year's high ₹297.50 (2025-11-18); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.1% from ₹203.35 (2026-03-30) to ₹295.00 (2026-05-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 7.2%, 3.6%, 8.1%, 6.2%, 4.6%, 11.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 41.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-10, 2026-07-31); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 44 sessions (8.8 weeks) from 2026-05-26 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.2% from the base's high ₹295.00 to its low ₹253.20 (2026-06-11) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +1303.6% against the 50-day average on 2026-07-29 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹298.60, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.2% down from the top, 0.5 months from the start (2026-05-26) to the low (2026-06-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.8 weeks, 2026-05-26 to 2026-07-28 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-06-05), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 101 (first third = 100); -0.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.4% under its 52-week high (2026-05-15) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-28: the stock +18.4%, the Nifty 500 +1.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-25 | Handle forming for 15 sessions; pivot ₹350.40 is 3.2% above the last close ₹339.65 | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Flat base | 2026-11-17 | Flat base forming for 15 sessions; pivot ₹350.40 is 3.2% above the last close ₹339.65 | no | flat length, consolidation |
| Base on top of base | 2026-08-05 | Breakout on 2026-09-07 over the pivot ₹339.30 on volume +119.6% vs normal; last close ₹339.65, +0.1% from the pivot | no | market new lows |
| Cup with handle | 2026-05-26 | Breakout on 2026-07-29 over the pivot ₹284.00 on volume +1303.6% vs normal; last close ₹339.65, +19.6% from the pivot | no | vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
