# APLLTD — Alembic Pharmaceuticals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-14 over the pivot ₹1,075.00 on volume +624.2% vs normal; last close ₹1,097.60, +2.1% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, market new lows, rs in base.

**§11:** +2.1% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/APLLTD.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +23.8%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-09-20 (15.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.38x the average day of the 10 weeks before them — heavier — week by week 0.80x → 0.82x → 4.22x (rising), while the price went +8.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (438,737 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 349,001 | 0.80x | +2.0% |
| 2026-12-11 | 5 | 359,606 | 0.82x | -0.7% |
| 2026-12-15 (in progress) | 2 | 1,849,700 | 4.22x | +7.0% |
| **The 3 weeks** | 12 | 603,536 | **1.38x** | **+8.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,097.60 | ₹1,123.90 | ₹635.80 | 2.3% | ₹959.89 | ₹855.78 | 500,724 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-04 | ₹906.70 |
| top +19% | 2026-11-08 | ₹1,039.00 |
| 2nd base low | 2026-12-10 | ₹1,005.30 |
| Pivot | 2026-11-16 | ₹1,075.00 |
| Breakout | 2026-12-14 | ₹1,107.90 |
| Last close | 2026-12-15 | ₹1,097.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-16): the left peak is 18.1% under the year's high ₹1,044.80 (2025-07-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-16): up 34.5% from ₹635.80 (2026-03-23) to ₹855.40 (2026-07-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 25.0%, 6.5%, 4.0%, 4.1%, 4.6%, 6.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 40.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-04 over ₹876.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.6% over that pivot, to ₹1,039.00 on 2026-11-08 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,005.30 is 14.7% above the first base's pivot ₹876.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 24 sessions (4.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-14 the stock closed at a 52-week high; the Nifty 500 stood 0.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +624.2% against the 50-day average on 2026-12-14 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,107.90, +3.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 3.2% down from the top, 1.1 months from the start (2026-11-08) to the low (2026-12-10) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-08 to 2026-12-11 — a square box (4–7 weeks, 3.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 99 (first third = 100); -1.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.4% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +39.7%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +16.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-16 | Breakout on 2026-11-04 over the pivot ₹876.40 on volume +2457.3% vs normal; last close ₹1,097.60, +25.2% from the pivot | no | clear uptrend |
| Base on top of base | 2026-06-30 | Breakout on 2026-07-15 over the pivot ₹846.00 on volume +8.7% vs normal; last close ₹1,097.60, +29.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery |
| Base on top of base | 2026-04-17 | Breakout on 2026-06-30 over the pivot ₹809.00 on volume +471.2% vs normal; last close ₹1,097.60, +35.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-02-05 | Breakout on 2026-04-16 over the pivot ₹748.00 on volume +5.9% vs normal; last close ₹1,097.60, +46.7% from the pivot | no | clear uptrend, prior uptrend, base length, shakeout, upper half, above 10wk, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
