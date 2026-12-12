# INDORAMA — INDO RAMA SYNTHETICS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-04 over the pivot ₹72.44 on volume +216.7% vs normal; last close ₹75.84, +4.7% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, short advance, market new lows, consolidation.

**§11:** +4.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/INDORAMA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,079). It ranks 1,079 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +51.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-06-20 (23.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.23x the average day of the 10 weeks before them — lighter — week by week 0.24x → 0.27x → 0.11x (mixed), while the price went +1.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,374,624 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 329,646 | 0.24x | +2.0% |
| 2026-12-04 | 5 | 364,594 | 0.27x | -0.5% |
| 2026-12-08 (in progress) | 2 | 148,824 | 0.11x | -0.3% |
| **The 3 weeks** | 11 | 312,655 | **0.23x** | **+1.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹75.84 | ₹112.30 | ₹29.00 | 32.5% | ₹79.67 | ₹66.58 | 627,393 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-29 | ₹53.24 |
| top +24% | 2026-08-03 | ₹64.85 |
| 2nd base low | 2026-08-18 | ₹54.10 |
| Pivot | 2026-09-03 | ₹72.44 |
| Breakout | 2026-09-04 | ₹72.96 |
| Last close | 2026-12-08 | ₹75.84 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-03): the left peak is 29.9% under the year's high ₹75.00 (2025-11-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-03): up 81.4% from ₹29.00 (2026-03-23) to ₹52.60 (2026-07-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 16.7%, 9.2%, 18.7%, 8.8%, 15.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 29.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-08-07, 2026-08-21, 2026-09-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-29 over ₹52.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +23.5% over that pivot, to ₹64.85 on 2026-08-03 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹54.10 is 3.0% above the first base's pivot ₹52.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 24 sessions (4.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-04 the stock did not close at a 52-week high; the Nifty 500 stood 3.5% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +216.7% against the 50-day average on 2026-09-04 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹72.96, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.6% down from the top, 0.5 months from the start (2026-08-03) to the low (2026-08-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-08-03 to 2026-09-03 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-07), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 110 then 121 (first third = 100); +18.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-03) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-03: the stock +94.4%, the Nifty 500 +0.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +40.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-04 | Breakout on 2026-08-31 over the pivot ₹65.82 on volume +342.0% vs normal; last close ₹75.84, +15.2% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, no wedge, consolidation |
| Cup with handle | 2026-07-03 | Breakout on 2026-07-29 over the pivot ₹52.50 on volume +105.9% vs normal; last close ₹75.84, +44.5% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, consolidation |
| Double bottom | 2026-07-03 | Breakout on 2026-07-29 over the pivot ₹52.50 on volume +105.9% vs normal; last close ₹75.84, +44.5% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation |
| Base on top of base | 2026-07-03 | Breakout on 2026-07-29 over the pivot ₹52.60 on volume +105.9% vs normal; last close ₹75.84, +44.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-05-27 | Breakout on 2026-07-03 over the pivot ₹49.52 on volume +1364.6% vs normal; last close ₹75.84, +53.2% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-05-26 | Breakout on 2026-07-03 over the pivot ₹49.80 on volume +1364.6% vs normal; last close ₹75.84, +52.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery, rs outperform |
| Flat base | 2026-04-20 | Breakout on 2026-05-26 over the pivot ₹40.92 on volume +719.7% vs normal; last close ₹75.84, +85.3% from the pivot | no | clear uptrend, flat depth, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
