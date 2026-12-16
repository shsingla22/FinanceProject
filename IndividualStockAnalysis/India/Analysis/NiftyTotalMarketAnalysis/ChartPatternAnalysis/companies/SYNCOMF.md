# SYNCOMF — SYNCOM FORMU (I) LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Ascending base: Breakout on 2026-09-22 over the pivot ₹20.38 on volume +14.0% vs normal; last close ₹29.52, +44.8% from the pivot.** Does not qualify — fails clear uptrend, market pullbacks, breakout volume.

**§11 — the time to sell:** +44.9% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/SYNCOMF.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,199). It ranks 1,199 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +94.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-11-18 (4.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹10.21 on 2026-03-30, with the Nifty 500 in a correction, and is +189.1% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.62x the average day of the 10 weeks before them — heavier — week by week 3.97x → 1.62x → 1.73x (mixed), while the price went +23.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (24,733,576 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 98,177,407 | 3.97x | +24.8% |
| 2026-12-11 | 5 | 40,100,494 | 1.62x | -8.2% |
| 2026-12-15 (in progress) | 2 | 42,865,042 | 1.73x | +7.3% |
| **The 3 weeks** | 12 | 64,759,965 | **2.62x** | **+23.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹29.52 | ₹30.98 | ₹10.21 | 4.7% | ₹23.66 | ₹18.92 | 28,188,327 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-06-15 | ₹14.95 |
| −14% | 2026-07-24 | ₹12.79 |
| high 2 | 2026-08-12 | ₹17.20 |
| −14% | 2026-08-14 | ₹14.80 |
| high 3 | 2026-08-28 | ₹20.38 |
| −18% | 2026-09-16 | ₹16.61 |
| Pivot | 2026-08-28 | ₹20.38 |
| Breakout | 2026-09-22 | ₹20.40 |
| Last close | 2026-12-15 | ₹29.52 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.0% under the year's high ₹22.64 (2025-06-12) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.4% from ₹10.21 (2026-03-30) to ₹14.95 (2026-06-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 18.2%, 6.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 16.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-28, 2026-09-04); 0 such down week(s) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 14.4% (2026-06-15 → 2026-07-24); 14.0% (2026-08-12 → 2026-08-14); 18.5% (2026-08-28 → 2026-09-16) | ✅ pass |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹12.79 → ₹14.80 → ₹16.61 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: +0.1%; -0.3%; -4.2% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a cup with handle broke out on 2026-05-25, -1.3% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 13.8 weeks | ✅ pass |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | +14.0% against the 50-day average on 2026-09-22 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹20.40, +0.1% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.4% down from the top, 1.3 months from the start (2026-06-15) to the low (2026-07-24) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.8 weeks, 2026-06-15 to 2026-09-21 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-17), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 144 (first third = 100); +43.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.9% under its 52-week high (2026-09-04) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-21: the stock +71.7%, the Nifty 500 +5.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +37.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-10 | Breakout on 2026-05-25 over the pivot ₹15.14 on volume +1128.7% vs normal; last close ₹29.52, +95.0% from the pivot | no | clear uptrend, prior uptrend, rounded, shakeout, no wedge, handle drop, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
