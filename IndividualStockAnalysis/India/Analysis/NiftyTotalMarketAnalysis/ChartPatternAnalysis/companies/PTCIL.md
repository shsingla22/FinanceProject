# PTCIL — PTC Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-01 over the pivot ₹26,085.00 on volume -13.4% vs normal; last close ₹24,875.00, -4.6% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails market new lows, breakout volume.

**§11:** -4.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PTCIL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +31.6%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-06-09 (3.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹14,499.00 on 2026-04-02, with the Nifty 500 in a correction, and is +71.6% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.22x the average day of the 10 weeks before them — heavier — week by week 1.38x → 3.49x → 1.15x (mixed), while the price went -2.3%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (29,315 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 40,543 | 1.38x | +8.5% |
| 2026-12-11 | 5 | 102,227 | 3.49x | -9.7% |
| 2026-12-15 (in progress) | 2 | 33,610 | 1.15x | -0.3% |
| **The 3 weeks** | 12 | 65,089 | **2.22x** | **-2.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹24,875.00 | ₹27,890.00 | ₹14,499.00 | 10.8% | ₹24,789.00 | ₹21,508.10 | 40,550 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-07 | ₹24,685.00 |
| top +7% | 2026-10-12 | ₹25,875.00 |
| 2nd base low | 2026-10-26 | ₹23,095.00 |
| Pivot | 2026-10-13 | ₹26,085.00 |
| Breakout | 2026-12-01 | ₹26,200.00 |
| Last close | 2026-12-15 | ₹24,875.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-04): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-04): up 80.0% from ₹13,400.00 (2025-09-05) to ₹24,125.00 (2026-09-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 7.5%, 5.9%, 6.2%, 5.7%, 7.0%, 9.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 62.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-07 over ₹24,125.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.3% over that pivot, to ₹25,875.00 on 2026-10-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹23,095.00 is 4.3% under the first base's pivot ₹24,125.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 34 sessions (6.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-01 the stock closed at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -13.4% against the 50-day average on 2026-12-01 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹26,200.00, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.7% down from the top, 0.5 months from the start (2026-10-12) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.8 weeks, 2026-10-12 to 2026-11-30 — a square box (4–7 weeks, 10.7% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 96 (first third = 100); -6.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.1% under its 52-week high (2026-10-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-30: the stock +56.9%, the Nifty 500 +7.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-13 | Breakout on 2026-11-27 over the pivot ₹25,415.00 on volume +273.6% vs normal; last close ₹24,875.00, -2.1% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, no wedge, rs in base |
| Double bottom | 2026-10-13 | Breakout on 2026-11-27 over the pivot ₹25,415.00 on volume +273.6% vs normal; last close ₹24,875.00, -2.1% from the pivot | no | depth, vs market, base length, rs in base |
| Base on top of base | 2026-09-03 | Breakout on 2026-10-07 over the pivot ₹24,125.00 on volume +239.9% vs normal; last close ₹24,875.00, +3.1% from the pivot (the same base also meets the flat base rules) | no | short advance |
| Base on top of base | 2026-06-02 | Breakout on 2026-08-17 over the pivot ₹19,851.00 on volume +1562.7% vs normal; last close ₹24,875.00, +25.3% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-02-12 | Breakout on 2026-06-01 over the pivot ₹17,400.00 on volume +1623.8% vs normal; last close ₹24,875.00, +43.0% from the pivot | no | rounded, upper half, above 10wk, rs outperform |
| Flat base | 2026-05-06 | Breakout on 2026-06-01 over the pivot ₹17,400.00 on volume +1623.8% vs normal; last close ₹24,875.00, +43.0% from the pivot | no | clear uptrend, flat length, consolidation, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
