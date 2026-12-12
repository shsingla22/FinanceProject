# SJS — SJS ENTERPRISES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-07-27 over the pivot ₹2,365.50 on volume +62.0% vs normal; last close ₹2,134.60, -9.8% from the pivot.** Qualifies — every core rule passes.

**§11:** -9.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SJS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 682). Its size segment is the Nifty Microcap 250. Over the last year: the stock +28.0%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-11-15 (5.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.66x the average day of the 10 weeks before them — lighter — week by week 0.50x → 1.00x → 0.45x (mixed), while the price went -4.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (178,116 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 88,797 | 0.50x | -6.9% |
| 2026-12-04 | 5 | 178,387 | 1.00x | +0.2% |
| 2026-12-11 | 5 | 80,408 | 0.45x | +2.7% |
| **The 3 weeks** | 14 | 117,797 | **0.66x** | **-4.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,134.60 | ₹2,590.00 | ₹1,503.00 | 17.6% | ₹2,062.78 | ₹2,200.27 | 155,901 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −11% | 2026-07-17 | ₹2,104.00 |
| base high ₹2,365.50 | 2026-07-24 | ₹2,365.50 |
| Pivot | 2026-07-24 | ₹2,365.50 |
| Breakout | 2026-07-27 | ₹2,419.30 |
| Last close | 2026-12-11 | ₹2,134.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 102.5% from ₹1,129.30 (2025-06-13) to ₹2,286.70 (2026-06-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 6.8%, 6.5%, 6.8%, 6.3%, 4.4%, 9.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 51.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 27 sessions (5.4 weeks) from 2026-06-17 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 11.1% from the base's high ₹2,365.50 to its low ₹2,104.00 (2026-07-17) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +32.3% from the double bottom pivot ₹1,728.80 (breakout 2025-12-23) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +62.0% against the 50-day average on 2026-07-27 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,419.30, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.0% down from the top, 1.0 months from the start (2026-06-17) to the low (2026-07-17) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.4 weeks, 2026-06-17 to 2026-07-24 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-06-19), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 104 (first third = 100); +6.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-07-24) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-24: the stock +40.5%, the Nifty 500 -2.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-19 | Flat base forming for 16 sessions; pivot ₹2,270.30 is 6.4% above the last close ₹2,134.60 | no | clear uptrend, flat length, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-01-02 | Breakout on 2026-02-12 over the pivot ₹1,869.00 on volume +71.7% vs normal; last close ₹2,134.60, +14.2% from the pivot (the same base also meets the flat base rules) | no | on top, consolidation |
| Cup with handle | 2026-01-02 | Breakout on 2026-02-05 over the pivot ₹1,779.00 on volume -22.3% vs normal; last close ₹2,134.60, +20.0% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation |
| Base on top of base | 2025-11-04 | Breakout on 2026-01-02 over the pivot ₹1,814.00 on volume +177.5% vs normal; last close ₹2,134.60, +17.7% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2025-11-19 | Breakout on 2025-12-23 over the pivot ₹1,728.80 on volume -25.1% vs normal; last close ₹2,134.60, +23.5% from the pivot | no | depth, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
