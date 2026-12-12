# V2RETAIL — V2 Retail Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-06-04 over the pivot ₹247.50 on volume +190.6% vs normal; last close ₹144.89, -41.5% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, second length, market new lows, consolidation.

**§11:** -41.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/V2RETAIL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -39.5%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-07-04 (19.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.72x the average day of the 10 weeks before them — lighter — week by week 1.40x → 0.33x → 0.35x (mixed), while the price went -10.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (15,693,449 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 22,006,796 | 1.40x | -10.1% |
| 2026-12-04 | 5 | 5,116,657 | 0.33x | +0.8% |
| 2026-12-08 (in progress) | 2 | 5,479,740 | 0.35x | -1.4% |
| **The 3 weeks** | 11 | 11,324,541 | **0.72x** | **-10.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹144.89 | ₹259.25 | ₹122.73 | 44.1% | ₹157.70 | ₹200.73 | 17,118,121 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-04-22 | ₹205.52 |
| top +19% | 2026-05-13 | ₹240.90 |
| 2nd base low | 2026-05-18 | ₹214.36 |
| Pivot | 2026-06-03 | ₹247.50 |
| Breakout | 2026-06-04 | ₹256.40 |
| Last close | 2026-12-08 | ₹144.89 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-03-25): the left peak is 15.0% under the year's high ₹256.41 (2025-11-03) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-03-25): up 38.3% from ₹157.63 (2025-04-30) to ₹218.00 (2026-03-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.1%; the stock's usual weekly range 8.6%); ranges 13.8%, 8.9%, 10.0%, 12.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 60.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-24, 2026-05-08, 2026-05-15, 2026-06-05); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-04-22 over ₹201.63 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.5% over that pivot, to ₹240.90 on 2026-05-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹214.36 is 6.3% above the first base's pivot ₹201.63 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-06-04 the stock closed at a 52-week high; the Nifty 500 stood 6.6% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +190.6% against the 50-day average on 2026-06-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹256.40, +3.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.0% down from the top, 0.2 months from the start (2026-05-13) to the low (2026-05-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-05-13 to 2026-06-03 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 107 (first third = 100); +8.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-06-03) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-03: the stock -1.4%, the Nifty 500 -6.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +21.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-11-27 | Breakout on 2026-05-13 over the pivot ₹226.98 on volume +208.5% vs normal; last close ₹144.89, -36.2% from the pivot | no | rs outperform |
| Flat base | 2026-03-25 | Breakout on 2026-05-08 over the pivot ₹218.00 on volume +9.0% vs normal; last close ₹144.89, -33.5% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, breakout volume, rs outperform |
| Double bottom | 2026-02-04 | Breakout on 2026-05-07 over the pivot ₹209.89 on volume +39.5% vs normal; last close ₹144.89, -31.0% from the pivot — since fallen below the base's last low | no | clear uptrend, upper half, above 10wk, breakout volume, rs outperform |
| Cup with handle | 2026-03-25 | Breakout on 2026-04-22 over the pivot ₹201.63 on volume +86.5% vs normal; last close ₹144.89, -28.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
