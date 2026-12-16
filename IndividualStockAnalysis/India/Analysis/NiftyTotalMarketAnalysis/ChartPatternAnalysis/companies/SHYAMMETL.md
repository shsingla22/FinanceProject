# SHYAMMETL — Shyam Metalics and Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-05 over the pivot ₹1,257.00 on volume -1.4% vs normal; last close ₹1,288.00, +2.5% from the pivot.** Does not qualify — fails second length, market new lows, breakout volume, consolidation.

**§11:** +2.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SHYAMMETL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +57.8%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-06-24 (5.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹746.00 on 2026-03-16, with the Nifty 500 in a correction, and is +72.7% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.56x the average day of the 10 weeks before them — lighter — week by week 0.72x → 0.41x → 0.52x (mixed), while the price went -1.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (532,719 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 381,006 | 0.72x | +3.0% |
| 2026-12-11 | 5 | 218,572 | 0.41x | +0.4% |
| 2026-12-15 (in progress) | 2 | 275,714 | 0.52x | -4.6% |
| **The 3 weeks** | 12 | 295,777 | **0.56x** | **-1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,288.00 | ₹1,427.00 | ₹746.00 | 9.7% | ₹1,275.54 | ₹1,105.54 | 394,246 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-15 | ₹1,157.00 |
| top +8% | 2026-10-19 | ₹1,240.50 |
| 2nd base low | 2026-10-26 | ₹1,098.70 |
| Pivot | 2026-11-04 | ₹1,257.00 |
| Breakout | 2026-11-05 | ₹1,270.00 |
| Last close | 2026-12-15 | ₹1,288.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-28): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-28): up 48.9% from ₹746.00 (2026-03-16) to ₹1,111.00 (2026-08-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 9.8%, 8.4%, 12.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 31.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-15 over ₹1,148.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.1% over that pivot, to ₹1,240.50 on 2026-10-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,098.70 is 4.3% under the first base's pivot ₹1,148.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-05 the stock closed at a 52-week high; the Nifty 500 stood 3.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -1.4% against the 50-day average on 2026-11-05 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,270.00, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.4% down from the top, 0.2 months from the start (2026-10-19) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-10-19 to 2026-11-04 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 102 (first third = 100); +2.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-11-04) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-04: the stock +38.1%, the Nifty 500 -0.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +12.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-28 | Breakout on 2026-10-15 over the pivot ₹1,148.00 on volume -8.6% vs normal; last close ₹1,288.00, +12.2% from the pivot (the same base also meets the flat base rules) | no | breakout volume, three bottoms |
| Double bottom | 2026-07-20 | Breakout on 2026-08-28 over the pivot ₹1,044.90 on volume +510.5% vs normal; last close ₹1,288.00, +23.3% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2026-07-13 | Breakout on 2026-08-28 over the pivot ₹1,090.00 on volume +510.5% vs normal; last close ₹1,288.00, +18.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-06-04 | Breakout on 2026-07-13 over the pivot ₹1,014.00 on volume +207.1% vs normal; last close ₹1,288.00, +27.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs in base |
| Base on top of base | 2026-02-10 | Breakout on 2026-05-22 over the pivot ₹938.00 on volume +103.7% vs normal; last close ₹1,288.00, +37.3% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, on top |
| Cup with handle | 2026-02-11 | Breakout on 2026-04-27 over the pivot ₹880.00 on volume +941.9% vs normal; last close ₹1,288.00, +46.4% from the pivot | no | clear uptrend, base length, upper half, above 10wk, rs outperform |
| Double bottom | 2025-10-06 | Breakout on 2026-04-27 over the pivot ₹880.00 on volume +941.9% vs normal; last close ₹1,288.00, +46.4% from the pivot | no | base length, upper half, above 10wk, rs outperform |
| Cup with handle | 2025-10-06 | Breakout on 2026-02-09 over the pivot ₹872.90 on volume +113.8% vs normal; last close ₹1,288.00, +47.6% from the pivot | no | vs market, shakeout, upper half, no wedge, rs recovery, rs outperform |
| Double bottom | 2026-01-05 | Breakout on 2026-01-29 over the pivot ₹845.00 on volume +111.3% vs normal; last close ₹1,288.00, +52.4% from the pivot | no | clear uptrend, base length, second bottom, consolidation, rs recovery, rs outperform |
| Flat base | 2026-01-05 | Breakout on 2026-01-29 over the pivot ₹858.00 on volume +111.3% vs normal; last close ₹1,288.00, +50.1% from the pivot | no | clear uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
