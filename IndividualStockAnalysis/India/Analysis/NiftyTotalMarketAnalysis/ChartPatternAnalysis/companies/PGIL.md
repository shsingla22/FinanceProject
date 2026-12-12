# PGIL — Pearl Global Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-18 over the pivot ₹1,413.30 on volume +254.9% vs normal; last close ₹1,533.50, +8.5% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +8.5% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PGIL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +84.5%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-02-15 (19.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.12x the average day of the 10 weeks before them — about the same — week by week 1.16x → 1.29x → 0.62x (mixed), while the price went +6.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (215,355 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 250,261 | 1.16x | +0.4% |
| 2026-12-04 | 5 | 278,295 | 1.29x | +4.8% |
| 2026-12-08 (in progress) | 2 | 132,579 | 0.62x | +1.6% |
| **The 3 weeks** | 11 | 241,607 | **1.12x** | **+6.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,533.50 | ₹1,567.90 | ₹675.00 | 2.2% | ₹1,356.05 | ₹1,157.00 | 205,588 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-23 | ₹1,300.80 |
| top +9% | 2026-09-25 | ₹1,355.00 |
| 2nd base low | 2026-10-28 | ₹1,163.20 |
| Pivot | 2026-11-09 | ₹1,413.30 |
| Breakout | 2026-11-18 | ₹1,414.70 |
| Last close | 2026-12-08 | ₹1,533.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-07): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-07): up 115.6% from ₹589.05 (2025-09-05) to ₹1,269.80 (2026-08-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.1%; the stock's usual weekly range 8.4%); ranges 10.4%, 10.8%, 6.5%, 15.2%, 7.2%, 12.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 39.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-09-23 over ₹1,247.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.6% over that pivot, to ₹1,355.00 on 2026-09-25 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,163.20 is 6.8% under the first base's pivot ₹1,247.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 36 sessions (7.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-18 the stock closed at a 52-week high; the Nifty 500 stood 1.9% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +254.9% against the 50-day average on 2026-11-18 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,414.70, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.2% down from the top, 1.1 months from the start (2026-09-25) to the low (2026-10-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.2 weeks, 2026-09-25 to 2026-11-17 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-25, 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 97 (first third = 100); -2.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.3% under its 52-week high (2026-09-25) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-17: the stock +71.1%, the Nifty 500 +6.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-23 | Second base forming for 11 sessions; pivot ₹1,567.90 is 2.2% above the last close ₹1,533.50 | no | second length, market new lows, consolidation |
| Double bottom | 2026-08-07 | Breakout on 2026-09-23 over the pivot ₹1,247.50 on volume +149.4% vs normal; last close ₹1,533.50, +22.9% from the pivot | no | depth, vs market, base length, second bottom, upper half, above 10wk |
| Base on top of base | 2026-08-07 | Breakout on 2026-09-23 over the pivot ₹1,269.80 on volume +149.4% vs normal; last close ₹1,533.50, +20.8% from the pivot (the same base also meets the flat base rules) | no | three bottoms |
| Base on top of base | 2026-06-24 | Breakout on 2026-08-06 over the pivot ₹1,072.95 on volume +351.2% vs normal; last close ₹1,533.50, +42.9% from the pivot (the same base also meets the base on top of base and flat base rules) | no | short advance, market new lows |
| Cup with handle | 2026-06-24 | Breakout on 2026-07-20 over the pivot ₹1,036.65 on volume +16.0% vs normal; last close ₹1,533.50, +47.9% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume, consolidation |
| Double bottom | 2025-11-13 | Breakout on 2026-06-24 over the pivot ₹985.05 on volume +2445.7% vs normal; last close ₹1,533.50, +55.7% from the pivot | no | base length, three bottoms |
| Cup with handle | 2026-02-05 | Breakout on 2026-06-19 over the pivot ₹875.00 on volume +115.8% vs normal; last close ₹1,533.50, +75.3% from the pivot | no | shakeout, upper half, above 10wk, no wedge |
| Base on top of base | 2026-04-16 | Breakout on 2026-06-19 over the pivot ₹875.00 on volume +115.8% vs normal; last close ₹1,533.50, +75.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-03-18 | Breakout on 2026-04-16 over the pivot ₹788.00 on volume +11.2% vs normal; last close ₹1,533.50, +94.6% from the pivot | no | clear uptrend, rounded, base length, above 10wk, no wedge, breakout volume, consolidation, rs recovery |
| Flat base | 2026-03-18 | Breakout on 2026-04-16 over the pivot ₹788.95 on volume +11.2% vs normal; last close ₹1,533.50, +94.4% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
