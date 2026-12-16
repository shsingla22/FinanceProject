# COSMOFIRST — COSMO FIRST LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Ascending base: Ascending base forming for 130 sessions; pivot ₹855.00 is 4.8% above the last close ₹816.10 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, three pullbacks, higher lows, market pullbacks, rs recovery.

![weekly chart with the general market](../charts/COSMOFIRST.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,139). It ranks 1,139 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +9.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-25 (31.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.93x the average day of the 10 weeks before them — about the same — week by week 0.60x → 1.42x → 0.54x (mixed), while the price went +2.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (55,606 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 33,302 | 0.60x | -1.2% |
| 2026-12-11 | 5 | 79,043 | 1.42x | +3.8% |
| 2026-12-15 (in progress) | 2 | 29,799 | 0.54x | -0.4% |
| **The 3 weeks** | 12 | 51,777 | **0.93x** | **+2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹816.10 | ₹996.00 | ₹560.80 | 18.1% | ₹795.54 | ₹829.22 | 57,712 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-06-10 | ₹774.85 |
| −9% | 2026-06-11 | ₹708.55 |
| high 2 | 2026-06-23 | ₹836.35 |
| −16% | 2026-10-23 | ₹700.10 |
| high 3 | 2026-11-16 | ₹855.00 |
| −10% | 2026-11-27 | ₹773.05 |
| Pivot | 2026-11-16 | ₹855.00 |
| Last close | 2026-12-15 | ₹816.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.7% under the year's high ₹1,307.20 (2025-06-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.2% from ₹560.80 (2026-02-02) to ₹774.85 (2026-06-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 5.1%; the stock's usual weekly range 8.5%); ranges 6.5%, 5.3%, 4.6%, 3.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 24.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-25, 2026-08-07, 2026-11-08, 2026-12-11); 0 such down week(s) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 8.6% (2026-06-10 → 2026-06-11); 16.3% (2026-06-23 → 2026-10-23); 9.6% (2026-11-16 → 2026-11-27) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹708.55 → ₹700.10 → ₹773.05 | ❌ **fail** |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: -0.5%; -6.9%; +0.8% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | no breakout from another base in the six months before | ❌ **fail** |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 25.8 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.6% down from the top, 0.0 months from the start (2026-06-10) to the low (2026-06-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 26.0 weeks, 2026-06-10 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-06-12, 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 93 (first third = 100); +4.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.3% over 9 weeks (2026-08-28 → 2026-10-30) and has improved for 7 weeks since; still 15.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +11.6%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-27 | Breakout on 2026-08-17 over the pivot ₹954.95 on volume +51.4% vs normal; last close ₹816.10, -14.5% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation |
| Saucer with handle | 2025-11-07 | Breakout on 2026-07-23 over the pivot ₹874.80 on volume +194.2% vs normal; last close ₹816.10, -6.7% from the pivot | no | clear uptrend, saucer shallow, vs market, shakeout |
| Base on top of base | 2026-07-03 | Breakout on 2026-07-23 over the pivot ₹874.80 on volume +194.2% vs normal; last close ₹816.10, -6.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-05-21 | Breakout on 2026-07-03 over the pivot ₹836.35 on volume +190.9% vs normal; last close ₹816.10, -2.4% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
