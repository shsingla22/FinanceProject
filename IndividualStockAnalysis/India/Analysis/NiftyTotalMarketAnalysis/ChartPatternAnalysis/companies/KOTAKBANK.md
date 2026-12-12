# KOTAKBANK — Kotak Mahindra Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-10-07 over the pivot ₹435.60 on volume +153.2% vs normal; last close ₹518.80, +19.1% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend.

**§11:** +19.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/KOTAKBANK.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +21.1%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-12-20 (31.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.74x the average day of the 10 weeks before them — lighter — week by week 0.64x → 0.87x → 0.60x (mixed), while the price went +0.6%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (23,285,344 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 14,951,327 | 0.64x | -3.1% |
| 2026-12-04 | 5 | 20,298,220 | 0.87x | +6.0% |
| 2026-12-08 (in progress) | 2 | 13,949,556 | 0.60x | -2.1% |
| **The 3 weeks** | 11 | 17,199,593 | **0.74x** | **+0.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹518.80 | ₹537.05 | ₹345.50 | 3.4% | ₹481.41 | ₹426.58 | 23,893,355 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-21 | ₹402.80 |
| top +7% | 2026-08-27 | ₹427.70 |
| 2nd base low | 2026-09-29 | ₹394.70 |
| Pivot | 2026-10-01 | ₹435.60 |
| Breakout | 2026-10-07 | ₹440.00 |
| Last close | 2026-12-08 | ₹518.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-25): the left peak is 8.7% under the year's high ₹453.20 (2025-10-20); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-25): up 19.8% from ₹345.50 (2026-04-02) to ₹413.80 (2026-06-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 2.4%, 3.9%, 2.7%, 5.3%, 9.8%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 68.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-01, 2026-10-09); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-21 over ₹400.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.9% over that pivot, to ₹427.70 on 2026-08-27 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹394.70 is 1.3% under the first base's pivot ₹400.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 27 sessions (5.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-10-07 the stock did not close at a 52-week high; the Nifty 500 stood 8.5% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +153.2% against the 50-day average on 2026-10-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹440.00, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.7% down from the top, 1.1 months from the start (2026-08-27) to the low (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.4 weeks, 2026-08-27 to 2026-10-06 — a square box (4–7 weeks, 7.7% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-08-28, 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 106 (first third = 100); +8.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-10-06) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-06: the stock +20.6%, the Nifty 500 +6.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2026-02-09 | Breakout on 2026-08-26 over the pivot ₹413.80 on volume +45.4% vs normal; last close ₹518.80, +25.4% from the pivot | no | prior uptrend, handle length, upper half, above 10wk, no wedge, rs in base, rs outperform |
| Flat base | 2026-06-25 | Breakout on 2026-08-26 over the pivot ₹413.80 on volume +45.4% vs normal; last close ₹518.80, +25.4% from the pivot | no | clear uptrend, prior uptrend, rs outperform |
| Cup with handle | 2026-06-25 | Breakout on 2026-08-21 over the pivot ₹400.00 on volume +3.8% vs normal; last close ₹518.80, +29.7% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
