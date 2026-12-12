# RBLBANK — RBL Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-19 over the pivot ₹328.45 on volume +268.1% vs normal; last close ₹411.00, +25.1% from the pivot (another base of the same kind, from 2025-10-20, broke out the same day).** Qualifies — every core rule passes.

**§11:** +25.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/RBLBANK.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +36.0%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-08-31 (10.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.03x the average day of the 10 weeks before them — about the same — week by week 0.91x → 1.11x → 1.06x (mixed), while the price went +3.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,706,102 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,286,202 | 0.91x | -2.1% |
| 2026-12-04 | 5 | 5,246,114 | 1.11x | +4.8% |
| 2026-12-08 (in progress) | 2 | 4,966,028 | 1.06x | +0.5% |
| **The 3 weeks** | 11 | 4,846,130 | **1.03x** | **+3.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹411.00 | ₹429.60 | ₹287.20 | 4.3% | ₹386.31 | ₹382.21 | 4,859,968 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-12-31 | ₹315.80 |
| top +4% | 2026-01-16 | ₹328.45 |
| 2nd base low | 2026-01-23 | ₹287.20 |
| Pivot | 2026-01-16 | ₹328.45 |
| Breakout | 2026-02-19 | ₹332.55 |
| Last close | 2026-12-08 | ₹411.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-11-03): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-11-03): up 127.2% from ₹146.10 (2025-01-20) to ₹332.00 (2025-11-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 9.5%, 7.6%, 4.8%, 7.3%, 5.1%, 9.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-06) traded 58.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-20); 2 such down week(s) (2026-01-09, 2026-01-23) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2025-12-31 over ₹314.45 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.5% over that pivot, to ₹328.45 on 2026-01-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹287.20 is 8.7% under the first base's pivot ₹314.45 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 24 sessions (4.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-19 the stock closed at a 52-week high; the Nifty 500 stood 3.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +268.1% against the 50-day average on 2026-02-19 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹332.55, +1.2% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.6% down from the top, 0.2 months from the start (2026-01-16) to the low (2026-01-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-01-16 to 2026-02-18 — a square box (4–7 weeks, 12.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-01-23); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 103 (first third = 100); -0.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.3% under its 52-week high (2025-11-07) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-02-18: the stock +25.7%, the Nifty 500 +3.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-23 | Second base forming for 52 sessions; pivot ₹429.60 is 4.5% above the last close ₹411.00 | no | on top |
| Cup with handle | 2026-09-23 | Breakout on 2026-11-20 over the pivot ₹394.55 on volume +0.5% vs normal; last close ₹411.00, +4.2% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume, rs in base, rs recovery |
| Base on top of base | 2026-08-05 | Breakout on 2026-09-03 over the pivot ₹394.50 on volume +323.0% vs normal; last close ₹411.00, +4.2% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Base on top of base | 2026-06-19 | Breakout on 2026-08-05 over the pivot ₹384.50 on volume +17.6% vs normal; last close ₹411.00, +6.9% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-04 over the pivot ₹353.00 on volume +9.7% vs normal; last close ₹411.00, +16.4% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, breakout volume, consolidation |
| Ascending base | 2026-01-16 | Breakout on 2026-06-04 over the pivot ₹349.90 on volume +9.7% vs normal; last close ₹411.00, +17.5% from the pivot | no | three pullbacks, breakout volume |
| Cup with handle | 2026-02-19 | Breakout on 2026-05-07 over the pivot ₹345.65 on volume -3.7% vs normal; last close ₹411.00, +18.9% from the pivot | no | base length, shakeout, breakout volume |
| Base on top of base | 2026-02-19 | Breakout on 2026-04-29 over the pivot ₹340.40 on volume +287.0% vs normal; last close ₹411.00, +20.7% from the pivot (the same base also meets the flat base rules) | no | on top |
| Cup with handle | 2025-11-03 | Breakout on 2025-12-31 over the pivot ₹314.45 on volume +2.7% vs normal; last close ₹411.00, +30.7% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume, rs in base |
| Double bottom | 2025-11-03 | Breakout on 2025-12-31 over the pivot ₹314.45 on volume +2.7% vs normal; last close ₹411.00, +30.7% from the pivot | no | depth, vs market, base length, second bottom, upper half, above 10wk, no wedge, breakout volume, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
