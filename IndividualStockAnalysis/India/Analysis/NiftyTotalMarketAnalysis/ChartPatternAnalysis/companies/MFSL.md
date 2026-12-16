# MFSL — Max Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-02-09 over the pivot ₹1,752.20 on volume +45.6% vs normal; last close ₹1,412.40, -19.4% from the pivot — since fallen below the base's last low.** Qualifies — every core rule passes.

**§11:** -19.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MFSL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -16.5%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-05-17 (26.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.49x the average day of the 10 weeks before them — lighter — week by week 0.58x → 0.41x → 0.48x (mixed), while the price went -0.9%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,428,533 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 825,959 | 0.58x | -1.2% |
| 2026-12-11 | 5 | 580,540 | 0.41x | -2.3% |
| 2026-12-15 (in progress) | 2 | 678,856 | 0.48x | +2.6% |
| **The 3 weeks** | 12 | 699,184 | **0.49x** | **-0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,412.40 | ₹1,892.50 | ₹1,172.60 | 25.4% | ₹1,344.59 | ₹1,476.50 | 1,099,645 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,752.20 | 2026-01-07 | ₹1,752.20 |
| low −11% | 2026-01-30 | ₹1,561.40 |
| Pivot | 2026-01-07 | ₹1,752.20 |
| Breakout | 2026-02-09 | ₹1,753.20 |
| Last close | 2026-12-15 | ₹1,412.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 84.4% from ₹950.00 (2025-03-17) to ₹1,751.40 (2025-11-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 3.9%, 6.5%, 5.0%, 5.1%, 5.2%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 70.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 50 sessions (10.0 weeks) from 2025-11-27 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 10.9% from the base's high ₹1,752.20 to its low ₹1,561.40 (2026-01-30) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +10.6% from the double bottom pivot ₹1,582.90 (breakout 2025-08-12) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +45.6% against the 50-day average on 2026-02-09 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,753.20, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.8% down from the top, 2.1 months from the start (2025-11-27) to the low (2026-01-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.0 weeks, 2025-11-27 to 2026-02-06 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 100 (first third = 100); +2.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-02-06) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-02-06: the stock +15.5%, the Nifty 500 +2.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-21 | Handle forming for 15 sessions; pivot ₹1,538.80 is 8.9% above the last close ₹1,412.40 | no | clear uptrend, prior uptrend, vs market, upper half, handle drop, rs recovery, rs outperform |
| Flat base | 2026-11-25 | Flat base forming for 15 sessions; pivot ₹1,538.80 is 8.9% above the last close ₹1,412.40 | no | clear uptrend, flat length, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-02-23 | Breakout on 2026-05-25 over the pivot ₹1,722.40 on volume -40.1% vs normal; last close ₹1,412.40, -18.0% from the pivot — since fallen below the base's last low | no | rounded, upper half, above 10wk, breakout volume |
| Flat base | 2026-04-16 | Breakout on 2026-05-25 over the pivot ₹1,722.40 on volume -40.1% vs normal; last close ₹1,412.40, -18.0% from the pivot — since fallen below the base's last low | no | breakout volume |
| Double bottom | 2026-01-07 | Breakout on 2026-02-03 over the pivot ₹1,667.60 on volume -8.3% vs normal; last close ₹1,412.40, -15.3% from the pivot | no | depth, base length, second bottom, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
