# FEDERALBNK — Federal Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-20 over the pivot ₹371.70 on volume +20.8% vs normal; last close ₹359.00, -3.4% from the pivot.** Does not qualify — fails flat depth, breakout volume.

**§11:** -3.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/FEDERALBNK.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +38.9%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-08 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.25x the average day of the 10 weeks before them — heavier — week by week 1.18x → 1.57x → 0.60x (mixed), while the price went -3.9%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (7,783,729 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 9,198,852 | 1.18x | -3.6% |
| 2026-12-04 | 5 | 12,248,728 | 1.57x | -1.1% |
| 2026-12-08 (in progress) | 2 | 4,686,132 | 0.60x | +0.9% |
| **The 3 weeks** | 11 | 9,764,665 | **1.25x** | **-3.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹359.00 | ₹378.05 | ₹242.30 | 5.0% | ₹349.47 | ₹337.71 | 8,496,605 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹371.70 | 2026-08-03 | ₹371.70 |
| low −16% | 2026-10-01 | ₹313.75 |
| Pivot | 2026-08-03 | ₹371.70 |
| Breakout | 2026-11-20 | ₹373.50 |
| Last close | 2026-12-08 | ₹359.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 100.8% from ₹185.11 (2025-08-04) to ₹371.70 (2026-08-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 6.0%, 10.0%, 4.0%, 3.7%, 9.0%, 4.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 83.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-10-23); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 76 sessions (15.2 weeks) from 2026-08-03 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 15.6% from the base's high ₹371.70 to its low ₹313.75 (2026-10-01) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -3.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +35.7% from the double bottom pivot ₹273.90 (breakout 2026-04-07) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +20.8% against the 50-day average on 2026-11-20 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹373.50, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.6% down from the top, 1.9 months from the start (2026-08-03) to the low (2026-10-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.2 weeks, 2026-08-03 to 2026-11-19 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 102 (first third = 100); +1.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.1% under its 52-week high (2026-10-23) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-19: the stock +25.7%, the Nifty 500 +5.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-03 | Breakout on 2026-11-11 over the pivot ₹355.50 on volume +106.2% vs normal; last close ₹359.00, +1.0% from the pivot | no | rounded, shakeout, upper half, above 10wk |
| Base on top of base | 2026-06-30 | Breakout on 2026-07-17 over the pivot ₹336.50 on volume +261.8% vs normal; last close ₹359.00, +6.7% from the pivot | no | second length, market new lows, consolidation |
| Base on top of base | 2026-01-29 | Breakout on 2026-06-05 over the pivot ₹303.80 on volume -30.1% vs normal; last close ₹359.00, +18.2% from the pivot (the same base also meets the base on top of base and flat base rules) | no | breakout volume |
| Ascending base | 2025-12-22 | Breakout on 2026-06-05 over the pivot ₹302.00 on volume -30.1% vs normal; last close ₹359.00, +18.9% from the pivot | no | three pullbacks, market pullbacks, breakout volume |
| Double bottom | 2026-02-27 | Breakout on 2026-04-07 over the pivot ₹273.90 on volume -8.0% vs normal; last close ₹359.00, +31.1% from the pivot | no | base length, second bottom, shakeout, upper half, above 10wk, breakout volume, consolidation |
| Flat base | 2025-12-22 | Breakout on 2026-01-19 over the pivot ₹278.40 on volume +242.3% vs normal; last close ₹359.00, +29.0% from the pivot | no | flat length, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
