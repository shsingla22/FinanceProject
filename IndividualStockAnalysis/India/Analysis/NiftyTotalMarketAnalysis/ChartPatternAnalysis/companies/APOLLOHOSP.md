# APOLLOHOSP — Apollo Hospitals Enterprise Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-05-08 over the pivot ₹7,878.50 on volume +123.1% vs normal; last close ₹9,576.50, +21.6% from the pivot (the same base also meets the base on top of base rules).** Qualifies — every core rule passes.

**§11 — the time to sell:** +21.6% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/APOLLOHOSP.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +35.1%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-01-10 (30.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.58x the average day of the 10 weeks before them — lighter — week by week 0.75x → 0.37x → 0.67x (mixed), while the price went +4.9%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (641,468 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 479,888 | 0.75x | +1.7% |
| 2026-12-11 | 5 | 238,956 | 0.37x | +0.9% |
| 2026-12-15 (in progress) | 2 | 430,571 | 0.67x | +2.3% |
| **The 3 weeks** | 12 | 371,280 | **0.58x** | **+4.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹9,576.50 | ₹9,640.00 | ₹6,696.50 | 0.7% | ₹8,756.95 | ₹8,694.35 | 565,390 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-11 | ₹7,507.00 |
| top +4% | 2026-02-25 | ₹7,800.00 |
| 2nd base low | 2026-03-23 | ₹7,080.00 |
| Pivot | 2026-04-28 | ₹7,878.50 |
| Breakout | 2026-05-08 | ₹8,097.00 |
| Last close | 2026-12-15 | ₹9,576.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-10-23): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-10-23): up 35.0% from ₹6,001.00 (2025-03-03) to ₹8,099.50 (2025-10-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 6.0%, 4.6%, 4.0%, 3.2%, 4.2%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 91.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-02-11 over ₹7,488.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.2% over that pivot, to ₹7,800.00 on 2026-02-25 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹7,080.00 is 5.4% under the first base's pivot ₹7,488.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 46 sessions (9.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-05-08 the stock closed at a 52-week high; the Nifty 500 stood 4.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +123.1% against the 50-day average on 2026-05-08 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹8,097.00, +2.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.2% down from the top, 0.9 months from the start (2026-02-25) to the low (2026-03-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.2 weeks, 2026-02-25 to 2026-05-07 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-20, 2026-04-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 98 (first third = 100); -0.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 6.0% under its 52-week high (2026-03-27) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-05-07: the stock +0.6%, the Nifty 500 -2.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-20 | Breakout on 2026-12-14 over the pivot ₹9,432.00 on volume -45.4% vs normal; last close ₹9,576.50, +1.5% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Ascending base | 2026-01-07 | Breakout on 2026-11-20 over the pivot ₹9,070.50 on volume +155.4% vs normal; last close ₹9,576.50, +5.6% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, heavy selling |
| Cup with handle | 2026-09-23 | Breakout on 2026-11-16 over the pivot ₹8,696.00 on volume +11.9% vs normal; last close ₹9,576.50, +10.1% from the pivot | no | vs market, rounded, base length, shakeout, above 10wk, no wedge, breakout volume, heavy selling, rs in base |
| Flat base | 2026-08-04 | Breakout on 2026-09-23 over the pivot ₹9,050.00 on volume +27.2% vs normal; last close ₹9,576.50, +5.8% from the pivot | no | breakout volume |
| Base on top of base | 2026-07-03 | Breakout on 2026-08-04 over the pivot ₹9,049.00 on volume -23.6% vs normal; last close ₹9,576.50, +5.8% from the pivot | no | prior uptrend, market new lows, breakout volume |
| Flat base | 2026-06-10 | Breakout on 2026-07-03 over the pivot ₹8,770.00 on volume -6.5% vs normal; last close ₹9,576.50, +9.2% from the pivot | no | prior uptrend, flat length, breakout volume, consolidation |
| Cup with handle | 2026-02-27 | Breakout on 2026-04-15 over the pivot ₹7,621.00 on volume +1.0% vs normal; last close ₹9,576.50, +25.7% from the pivot | no | depth, rounded, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-02-27 | Breakout on 2026-04-15 over the pivot ₹7,621.00 on volume +1.0% vs normal; last close ₹9,576.50, +25.7% from the pivot | no | depth, base length, second bottom, upper half, above 10wk, no wedge, breakout volume |
| Cup with handle | 2025-10-23 | Breakout on 2026-02-18 over the pivot ₹7,640.00 on volume -9.5% vs normal; last close ₹9,576.50, +25.3% from the pivot | no | vs market, shakeout, no wedge, breakout volume, rs outperform |
| Double bottom | 2025-10-23 | Breakout on 2026-02-11 over the pivot ₹7,488.00 on volume +305.6% vs normal; last close ₹9,576.50, +27.9% from the pivot | no | vs market, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
