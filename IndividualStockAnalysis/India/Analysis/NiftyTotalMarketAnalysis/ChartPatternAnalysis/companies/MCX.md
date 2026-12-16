# MCX — Multi Commodity Exchange of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Ascending base: Breakout on 2026-11-26 over the pivot ₹3,774.00 on volume +133.0% vs normal; last close ₹3,963.00, +5.0% from the pivot.** Does not qualify — fails three pullbacks, market pullbacks.

**§11:** +5.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MCX.png)

**The market around it.** Its size segment is the Nifty 500. Over the last year: the stock +91.3%, Nifty 500 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2012-03-09 (14.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.97x the average day of the 10 weeks before them — about the same — week by week 1.07x → 0.84x → 1.07x (mixed), while the price went +1.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,322,589 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,490,511 | 1.07x | +5.4% |
| 2026-12-11 | 5 | 1,951,826 | 0.84x | -0.1% |
| 2026-12-15 (in progress) | 2 | 2,477,498 | 1.07x | -3.5% |
| **The 3 weeks** | 12 | 2,263,890 | **0.97x** | **+1.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,963.00 | ₹4,178.90 | ₹1,950.00 | 5.2% | ₹3,626.49 | ₹3,199.41 | 2,336,457 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-10-12 | ₹3,415.00 |
| −13% | 2026-10-26 | ₹2,985.00 |
| high 2 | 2026-11-03 | ₹3,538.00 |
| −8% | 2026-11-04 | ₹3,252.00 |
| high 3 | 2026-11-18 | ₹3,774.00 |
| −8% | 2026-11-23 | ₹3,455.00 |
| Pivot | 2026-11-18 | ₹3,774.00 |
| Breakout | 2026-11-26 | ₹3,835.00 |
| Last close | 2026-12-15 | ₹3,963.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.9% under the year's high ₹3,481.40 (2026-09-25); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 114.0% from ₹1,596.00 (2025-10-03) to ₹3,415.00 (2026-10-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 12.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 42.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 12.6% (2026-10-12 → 2026-10-26); 8.1% (2026-11-03 → 2026-11-04); 8.5% (2026-11-18 → 2026-11-23) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹2,985.00 → ₹3,252.00 → ₹3,455.00 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: -1.0%; +1.1%; +0.5% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a base on top of base broke out on 2026-09-24, +0.4% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 6.2 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | +133.0% against the 50-day average on 2026-11-26 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,835.00, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.6% down from the top, 0.5 months from the start (2026-10-12) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.2 weeks, 2026-10-12 to 2026-11-25 — a square box (4–7 weeks, 12.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 108 then 103 (first third = 100); +4.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 5.3% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-25: the stock +7.6%, the Nifty 500 +4.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-25 | Breakout on 2026-11-03 over the pivot ₹3,415.00 on volume +152.4% vs normal; last close ₹3,963.00, +16.0% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2026-09-24 | Breakout on 2026-11-03 over the pivot ₹3,481.40 on volume +152.4% vs normal; last close ₹3,963.00, +13.8% from the pivot (the same base also meets the flat base rules) | no | on top |
| Cup with handle | 2026-05-21 | Breakout on 2026-09-24 over the pivot ₹3,400.00 on volume +84.0% vs normal; last close ₹3,963.00, +16.6% from the pivot | no | vs market |
| Base on top of base | 2026-08-31 | Breakout on 2026-09-24 over the pivot ₹3,400.00 on volume +84.0% vs normal; last close ₹3,963.00, +16.6% from the pivot (the same base also meets the flat base rules) | no | second length, consolidation |
| Flat base | 2026-07-02 | Breakout on 2026-08-18 over the pivot ₹3,038.00 on volume +17.9% vs normal; last close ₹3,963.00, +30.4% from the pivot | no | clear uptrend, flat depth, breakout volume, rs recovery |
| Double bottom | 2026-07-02 | Breakout on 2026-08-12 over the pivot ₹2,942.10 on volume +110.4% vs normal; last close ₹3,963.00, +34.7% from the pivot (another base of the same kind, from 2026-05-21, broke out the same day) | no | clear uptrend, vs market, base length, consolidation, rs recovery |
| Base on top of base | 2026-04-15 | Breakout on 2026-04-29 over the pivot ₹2,915.00 on volume -25.0% vs normal; last close ₹3,963.00, +36.0% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-03-17 | Breakout on 2026-04-13 over the pivot ₹2,708.80 on volume +4.6% vs normal; last close ₹3,963.00, +46.3% from the pivot (the same base also meets the flat base rules) | no | on top, second length, breakout volume, consolidation |
| Cup with handle | 2026-01-29 | Breakout on 2026-03-17 over the pivot ₹2,623.90 on volume -5.6% vs normal; last close ₹3,963.00, +51.0% from the pivot | no | vs market, rounded, base length, breakout volume, consolidation |
| Ascending base | 2025-08-18 | Breakout on 2026-01-28 over the pivot ₹2,499.00 on volume +182.6% vs normal; last close ₹3,963.00, +58.6% from the pivot | no | three pullbacks, market pullbacks |
| Base on top of base | 2025-11-27 | Breakout on 2025-12-22 over the pivot ₹2,103.20 on volume +23.1% vs normal; last close ₹3,963.00, +88.4% from the pivot | no | second length, market new lows, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
