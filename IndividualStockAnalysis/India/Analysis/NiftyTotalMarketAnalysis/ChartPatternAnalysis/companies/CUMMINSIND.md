# CUMMINSIND — Cummins India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-04-10 over the pivot ₹4,987.00 on volume +64.2% vs normal; last close ₹4,273.50, -14.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** -14.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/CUMMINSIND.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -5.3%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-03-29 (31.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.95x the average day of the 10 weeks before them — about the same — week by week 0.72x → 1.28x → 0.56x (mixed), while the price went +4.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (781,738 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 563,056 | 0.72x | +2.6% |
| 2026-12-04 | 5 | 1,002,389 | 1.28x | +2.7% |
| 2026-12-08 (in progress) | 2 | 441,518 | 0.56x | -1.1% |
| **The 3 weeks** | 11 | 740,655 | **0.95x** | **+4.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,273.50 | ₹6,100.00 | ₹3,883.10 | 29.9% | ₹4,361.88 | ₹5,052.28 | 841,473 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-18 | ₹4,725.80 |
| top +8% | 2026-02-26 | ₹4,975.00 |
| 2nd base low | 2026-03-23 | ₹4,394.00 |
| Pivot | 2026-02-27 | ₹4,987.00 |
| Breakout | 2026-04-10 | ₹5,138.70 |
| Last close | 2026-12-08 | ₹4,273.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-12-12): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-12-12): up 78.9% from ₹2,580.00 (2025-04-07) to ₹4,615.00 (2025-12-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.9%; the stock's usual weekly range 4.9%); ranges 7.5%, 8.4%, 6.2%, 8.2%, 4.6%, 11.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 61.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-27, 2026-03-27); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-02-18 over ₹4,615.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.8% over that pivot, to ₹4,975.00 on 2026-02-26 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹4,394.00 is 4.8% under the first base's pivot ₹4,615.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 27 sessions (5.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-04-10 the stock closed at a 52-week high; the Nifty 500 stood 7.3% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +64.2% against the 50-day average on 2026-04-10 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹5,138.70, +3.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.7% down from the top, 0.8 months from the start (2026-02-26) to the low (2026-03-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.4 weeks, 2026-02-26 to 2026-04-09 — a square box (4–7 weeks, 11.7% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 104 (first third = 100); +5.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-04-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-04-09: the stock +24.8%, the Nifty 500 -4.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-04 | Flat base forming for 24 sessions; pivot ₹4,755.00 is 11.3% above the last close ₹4,273.50 | no | clear uptrend, prior uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-07 over the pivot ₹5,355.50 on volume -38.1% vs normal; last close ₹4,273.50, -20.2% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-02-27 | Breakout on 2026-04-08 over the pivot ₹4,775.00 on volume +40.8% vs normal; last close ₹4,273.50, -10.5% from the pivot — since fallen below the base's last low | no | depth, base length, shakeout, upper half, above 10wk, no wedge |
| Base on top of base | 2025-12-12 | Breakout on 2026-02-18 over the pivot ₹4,615.00 on volume +102.6% vs normal; last close ₹4,273.50, -7.4% from the pivot (the same base also meets the ascending base and flat base rules) | no | on top |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
