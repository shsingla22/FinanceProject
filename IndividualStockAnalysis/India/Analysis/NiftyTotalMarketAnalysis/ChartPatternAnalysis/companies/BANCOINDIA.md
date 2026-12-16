# BANCOINDIA — Banco Products (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-11 over the pivot ₹731.55 on volume +6820.6% vs normal; last close ₹770.20, +5.3% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, second length, market new lows, consolidation, rs outperform.

**§11:** +5.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BANCOINDIA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +5.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-12-22 (20.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 6.77x the average day of the 10 weeks before them — heavier — week by week 0.74x → 14.50x → 2.54x (mixed), while the price went +12.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (335,515 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 248,750 | 0.74x | +2.2% |
| 2026-12-11 | 5 | 4,865,195 | 14.50x | +13.6% |
| 2026-12-15 (in progress) | 2 | 853,414 | 2.54x | -3.5% |
| **The 3 weeks** | 12 | 2,273,046 | **6.77x** | **+12.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹770.20 | ₹834.00 | ₹502.00 | 7.6% | ₹676.65 | ₹651.40 | 847,562 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹618.80 |
| top +17% | 2026-11-17 | ₹723.80 |
| 2nd base low | 2026-11-26 | ₹676.30 |
| Pivot | 2026-11-19 | ₹731.55 |
| Breakout | 2026-12-11 | ₹798.10 |
| Last close | 2026-12-15 | ₹770.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-06): the left peak is 21.2% under the year's high ₹879.80 (2025-10-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-06): up 38.2% from ₹502.00 (2026-03-30) to ₹693.60 (2026-08-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 9.3%, 6.2%, 5.4%, 18.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 9.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-20, 2026-12-11); 1 such down week(s) (2026-11-13) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-05 over ₹618.20 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +17.1% over that pivot, to ₹723.80 on 2026-11-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹676.30 is 9.4% above the first base's pivot ₹618.20 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 17 sessions (3.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-11 the stock closed at a 52-week high; the Nifty 500 stood 0.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +6820.6% against the 50-day average on 2026-12-11 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹798.10, +9.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.6% down from the top, 0.3 months from the start (2026-11-17) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-17 to 2026-12-10 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 99 (first third = 100); -1.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 5.5% under its 52-week high (2026-06-12) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-10: the stock +5.9%, the Nifty 500 +8.4% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-06 | Breakout on 2026-11-17 over the pivot ₹697.90 on volume +521.1% vs normal; last close ₹770.20, +10.4% from the pivot | no | clear uptrend, rounded, shakeout |
| Double bottom | 2026-07-03 | Breakout on 2026-11-17 over the pivot ₹697.90 on volume +521.1% vs normal; last close ₹770.20, +10.4% from the pivot | no | clear uptrend, vs market, second bottom, shakeout, upper half |
| Double bottom | 2026-09-09 | Breakout on 2026-11-05 over the pivot ₹618.20 on volume +48.3% vs normal; last close ₹770.20, +24.6% from the pivot (another base of the same kind, from 2026-08-06, broke out the same day) | no | clear uptrend, prior uptrend, depth, vs market, base length, rs outperform |
| Base on top of base | 2026-05-29 | Breakout on 2026-06-12 over the pivot ₹688.00 on volume +195.1% vs normal; last close ₹770.20, +11.9% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs outperform |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-29 over the pivot ₹652.60 on volume +1060.8% vs normal; last close ₹770.20, +18.0% from the pivot | no | clear uptrend, upper half, above 10wk, no wedge, handle drop, rs outperform |
| Ascending base | 2025-04-22 | Breakout on 2026-05-29 over the pivot ₹652.60 on volume +1060.8% vs normal; last close ₹770.20, +18.0% from the pivot | no | clear uptrend, market pullbacks, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
