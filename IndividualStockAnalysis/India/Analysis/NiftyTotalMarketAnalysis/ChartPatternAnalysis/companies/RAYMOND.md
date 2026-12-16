# RAYMOND — Raymond Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-12-07 over the pivot ₹1,349.70 on volume +15.4% vs normal; last close ₹1,144.50, -15.2% from the pivot.** Does not qualify — fails pole weeks, breakout volume.

**§11:** -15.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/RAYMOND.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +153.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-10-18 (31.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.45x the average day of the 10 weeks before them — lighter — week by week 0.49x → 0.57x → 0.07x (mixed), while the price went -10.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,524,651 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 748,700 | 0.49x | +1.6% |
| 2026-12-11 | 5 | 868,058 | 0.57x | -2.3% |
| 2026-12-15 (in progress) | 2 | 106,316 | 0.07x | -9.7% |
| **The 3 weeks** | 12 | 691,368 | **0.45x** | **-10.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,144.50 | ₹1,423.80 | ₹320.00 | 19.6% | ₹1,172.38 | ₹878.97 | 834,589 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹577.60 | 2026-07-31 | ₹577.60 |
| flag top +132% | 2026-10-06 | ₹1,339.00 |
| flag low −24% | 2026-10-29 | ₹1,015.00 |
| Pivot | 2026-12-02 | ₹1,349.70 |
| Breakout | 2026-12-07 | ₹1,383.40 |
| Last close | 2026-12-15 | ₹1,144.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 318.4% from ₹320.00 (2026-03-30) to ₹1,339.00 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 13.2%, 12.1%, 10.6%, 9.3%, 10.3%, 6.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 51.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04, 2026-09-11, 2026-09-25); 1 such down week(s) (2026-09-18) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 131.8% from ₹577.60 (2026-07-31) to ₹1,339.00 (2026-10-06) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 45 sessions (9.0 weeks) | ❌ **fail** |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 24.2% from the top ₹1,339.00 to the flag's low ₹1,015.00 (2026-10-29) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 8.4 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 22.1% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 9 weekly closes lie within 22.1% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in correction when the pole topped (2026-10-06) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +15.4% against the 50-day average on 2026-12-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,383.40, +2.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.2% down from the top, 0.8 months from the start (2026-10-06) to the low (2026-10-29) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 101 (first third = 100); -0.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.5% under its 52-week high (2026-10-01), back from a 15.4% fall — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-04: the stock +148.9%, the Nifty 500 +7.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-06 | Breakout on 2026-11-17 over the pivot ₹1,199.40 on volume -73.5% vs normal; last close ₹1,144.50, -4.6% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge, handle drop, breakout volume, consolidation, rs recovery |
| Double bottom | 2026-10-06 | Breakout on 2026-11-17 over the pivot ₹1,199.40 on volume -73.5% vs normal; last close ₹1,144.50, -4.6% from the pivot | no | vs market, base length, second bottom, breakout volume, consolidation, rs recovery |
| Base on top of base | 2026-08-17 | Breakout on 2026-09-02 over the pivot ₹658.95 on volume +300.5% vs normal; last close ₹1,144.50, +73.7% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Base on top of base | 2026-07-06 | Breakout on 2026-08-17 over the pivot ₹646.00 on volume +91.0% vs normal; last close ₹1,144.50, +77.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-07-14 | Breakout on 2026-08-13 over the pivot ₹641.00 on volume +61.0% vs normal; last close ₹1,144.50, +78.5% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, shakeout, upper half |
| Saucer with handle | 2025-10-23 | Breakout on 2026-07-06 over the pivot ₹617.90 on volume +55.4% vs normal; last close ₹1,144.50, +85.2% from the pivot | no | clear uptrend, saucer shallow, vs market, shakeout, no wedge, rs recovery |
| Ascending base | 2026-03-19 | Breakout on 2026-05-22 over the pivot ₹544.00 on volume -4.9% vs normal; last close ₹1,144.50, +110.4% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
