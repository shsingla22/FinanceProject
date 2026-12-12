# PVRINOX — PVR INOX Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-10-12 over the pivot ₹1,374.80 on volume +71.7% vs normal; last close ₹1,669.90, +21.5% from the pivot.** Does not qualify — fails second length, consolidation.

**§11 — the time to sell:** +21.5% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/PVRINOX.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +51.1%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-01-04 (20.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.89x the average day of the 10 weeks before them — about the same — week by week 0.79x → 1.04x → 0.68x (mixed), while the price went +1.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (889,347 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 705,425 | 0.79x | +1.6% |
| 2026-12-04 | 5 | 928,529 | 1.04x | +0.1% |
| 2026-12-08 (in progress) | 2 | 604,538 | 0.68x | -0.7% |
| **The 3 weeks** | 11 | 788,493 | **0.89x** | **+1.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,669.90 | ₹1,747.00 | ₹907.40 | 4.4% | ₹1,553.90 | ₹1,251.90 | 918,918 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-18 | ₹1,324.70 |
| top +6% | 2026-09-21 | ₹1,357.80 |
| 2nd base low | 2026-09-29 | ₹1,181.20 |
| Pivot | 2026-10-07 | ₹1,374.80 |
| Breakout | 2026-10-12 | ₹1,401.30 |
| Last close | 2026-12-08 | ₹1,669.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-25): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-25): up 41.6% from ₹907.40 (2026-03-30) to ₹1,284.50 (2026-08-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 9.0%, 6.7%, 12.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 58.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-09-18 over ₹1,284.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.7% over that pivot, to ₹1,357.80 on 2026-09-21 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,181.20 is 8.0% under the first base's pivot ₹1,284.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-10-08) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-10-12 the stock closed at a 52-week high; the Nifty 500 stood 9.4% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +71.7% against the 50-day average on 2026-10-12 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,401.30, +1.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.0% down from the top, 0.3 months from the start (2026-09-21) to the low (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.8 weeks, 2026-09-21 to 2026-10-09 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 109 (first third = 100); +9.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-10-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-09: the stock +39.0%, the Nifty 500 -1.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +17.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-04 | Breakout on 2026-09-18 over the pivot ₹1,284.50 on volume +78.6% vs normal; last close ₹1,669.90, +30.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Flat base | 2026-02-11 | Breakout on 2026-07-27 over the pivot ₹1,113.75 on volume +527.4% vs normal; last close ₹1,669.90, +49.9% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Base on top of base | 2026-04-29 | Breakout on 2026-07-27 over the pivot ₹1,110.00 on volume +527.4% vs normal; last close ₹1,669.90, +50.4% from the pivot | no | clear uptrend, prior uptrend, market new lows, rs recovery |
| Double bottom | 2026-05-11 | Breakout on 2026-07-24 over the pivot ₹1,032.40 on volume +742.9% vs normal; last close ₹1,669.90, +61.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs recovery |
| Double bottom | 2026-02-11 | Breakout on 2026-04-28 over the pivot ₹1,040.00 on volume +132.9% vs normal; last close ₹1,669.90, +60.6% from the pivot | no | clear uptrend, base length, second bottom, rs recovery, rs outperform |
| Cup with handle | 2026-03-11 | Breakout on 2026-04-22 over the pivot ₹985.00 on volume -28.9% vs normal; last close ₹1,669.90, +69.5% from the pivot | no | clear uptrend, prior uptrend, base length, shakeout, upper half, above 10wk, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
