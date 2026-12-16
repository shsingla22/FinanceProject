# SPARC — Sun Pharma Advanced Research Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-06 over the pivot ₹253.17 on volume +36.9% vs normal; last close ₹180.10, -28.9% from the pivot — since fallen below the base's last low (the same base also meets the high tight flag and high tight flag rules).** Does not qualify — fails second length, market new lows, breakout volume, consolidation.

**§11:** -28.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SPARC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +26.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-07-18 (19.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.57x the average day of the 10 weeks before them — lighter — week by week 0.36x → 0.38x → 1.58x (rising), while the price went -3.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,674,927 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 600,320 | 0.36x | -3.7% |
| 2026-12-11 | 5 | 629,533 | 0.38x | -2.6% |
| 2026-12-15 (in progress) | 2 | 2,648,264 | 1.58x | +2.7% |
| **The 3 weeks** | 12 | 953,816 | **0.57x** | **-3.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹180.10 | ₹289.00 | ₹108.00 | 37.7% | ₹185.24 | ₹203.98 | 1,548,396 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-12 | ₹223.76 |
| top +8% | 2026-06-16 | ₹240.80 |
| 2nd base low | 2026-06-29 | ₹220.05 |
| Pivot | 2026-06-18 | ₹253.17 |
| Breakout | 2026-07-06 | ₹261.71 |
| Last close | 2026-12-15 | ₹180.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-26): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-26): up 130.3% from ₹108.00 (2026-03-23) to ₹248.75 (2026-05-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.8%; the stock's usual weekly range 8.1%); ranges 13.8%, 11.1%, 9.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 56.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-06-12 over ₹222.59 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.2% over that pivot, to ₹240.80 on 2026-06-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹220.05 is 1.1% under the first base's pivot ₹222.59 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 13 sessions (2.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-06 the stock closed at a 52-week high; the Nifty 500 stood 2.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +36.9% against the 50-day average on 2026-07-06 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹261.71, +3.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.6% down from the top, 0.4 months from the start (2026-06-16) to the low (2026-06-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.6 weeks, 2026-06-16 to 2026-07-03 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-06-19), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 100 (first third = 100); -0.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.1% under its 52-week high (2026-06-19) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-03: the stock +78.6%, the Nifty 500 -2.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-26 | Breakout on 2026-06-12 over the pivot ₹222.59 on volume +17.5% vs normal; last close ₹180.10, -19.1% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume, consolidation |
| Base on top of base | 2026-05-08 | Breakout on 2026-05-22 over the pivot ₹189.45 on volume +739.7% vs normal; last close ₹180.10, -4.9% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Base on top of base | 2026-04-09 | Breakout on 2026-05-07 over the pivot ₹163.20 on volume +228.5% vs normal; last close ₹180.10, +10.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, second length, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-02-03 | Breakout on 2026-04-08 over the pivot ₹133.70 on volume +82.0% vs normal; last close ₹180.10, +34.7% from the pivot | no | clear uptrend, rounded, base length, shakeout, upper half, above 10wk, no wedge, handle drop, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
