# KIRLOSENG — Kirloskar Oil Eng Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-29 over the pivot ₹2,317.10 on volume +1076.4% vs normal; last close ₹1,552.60, -33.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, flat depth.

**§11:** -33.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/KIRLOSENG.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +38.2%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-12-24 (16.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.71x the average day of the 10 weeks before them — lighter — week by week 1.01x → 0.42x → 0.70x (mixed), while the price went -12.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (642,930 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 649,009 | 1.01x | +0.5% |
| 2026-12-11 | 5 | 268,529 | 0.42x | -8.0% |
| 2026-12-15 (in progress) | 2 | 446,888 | 0.70x | -5.1% |
| **The 3 weeks** | 12 | 456,788 | **0.71x** | **-12.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,552.60 | ₹2,720.00 | ₹1,058.50 | 42.9% | ₹1,737.79 | ₹2,018.09 | 509,603 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,317.10 | 2026-09-09 | ₹2,317.10 |
| low −17% | 2026-09-16 | ₹1,934.00 |
| Pivot | 2026-09-09 | ₹2,317.10 |
| Breakout | 2026-09-29 | ₹2,402.00 |
| Last close | 2026-12-15 | ₹1,552.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.4% under the year's high ₹2,720.00 (2026-06-23) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 168.8% from ₹855.80 (2025-09-08) to ₹2,300.50 (2026-08-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.1%; the stock's usual weekly range 8.6%); ranges 5.7%, 10.5%, 7.4%, 12.9%, 6.3%, 15.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 56.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-01); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 38 sessions (7.6 weeks) from 2026-08-05 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.5% from the base's high ₹2,317.10 to its low ₹1,934.00 (2026-09-16) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +1076.4% against the 50-day average on 2026-09-29 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,402.00, +3.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.9% down from the top, 1.4 months from the start (2026-08-05) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.6 weeks, 2026-08-05 to 2026-09-28 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-08-07, 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 104 then 106 (first third = 100); +5.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.2% over 7 weeks (2026-06-25 → 2026-08-14) and has improved for 7 weeks since; still 10.4% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-28: the stock +61.2%, the Nifty 500 +5.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-01 | Breakout on 2026-06-22 over the pivot ₹2,052.70 on volume +318.2% vs normal; last close ₹1,552.60, -24.4% from the pivot — since fallen below the base's last low | no | flat length, consolidation |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-27 over the pivot ₹1,775.00 on volume +44.8% vs normal; last close ₹1,552.60, -12.5% from the pivot | no | market new lows |
| Flat base | 2026-03-06 | Breakout on 2026-04-15 over the pivot ₹1,530.00 on volume +181.4% vs normal; last close ₹1,552.60, +1.5% from the pivot | no | flat length, flat depth, consolidation |
| Base on top of base | 2025-12-22 | Breakout on 2026-02-12 over the pivot ₹1,329.00 on volume +770.7% vs normal; last close ₹1,552.60, +16.8% from the pivot | no | on top |
| Cup with handle | 2025-11-20 | Breakout on 2025-12-16 over the pivot ₹1,180.00 on volume +627.9% vs normal; last close ₹1,552.60, +31.6% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half, consolidation |
| Saucer with handle | 2024-12-10 | Breakout on 2025-12-16 over the pivot ₹1,194.95 on volume +627.9% vs normal; last close ₹1,552.60, +29.9% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, rounded, vs market |
| Base on top of base | 2025-11-19 | Breakout on 2025-12-16 over the pivot ₹1,194.95 on volume +627.9% vs normal; last close ₹1,552.60, +29.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, second length, market new lows, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
