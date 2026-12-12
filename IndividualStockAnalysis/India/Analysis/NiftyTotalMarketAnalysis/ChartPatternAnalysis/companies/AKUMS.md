# AKUMS — Akums Drugs and Pharmaceuticals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-21 over the pivot ₹796.55 on volume +130.0% vs normal; last close ₹896.70, +12.6% from the pivot.** Qualifies — every core rule passes.

**§11:** +12.6% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/AKUMS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +110.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-08-06 (2.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.78x the average day of the 10 weeks before them — heavier — week by week 1.52x → 1.61x → 2.75x (rising), while the price went +28.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (274,586 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 416,797 | 1.52x | +8.7% |
| 2026-12-04 | 5 | 442,920 | 1.61x | +12.4% |
| 2026-12-08 (in progress) | 2 | 754,042 | 2.75x | +5.4% |
| **The 3 weeks** | 11 | 489,988 | **1.78x** | **+28.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹896.70 | ₹899.00 | ₹409.30 | 0.3% | ₹756.94 | ₹708.31 | 306,216 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-10 | ₹730.10 |
| top +8% | 2026-08-11 | ₹769.45 |
| 2nd base low | 2026-08-17 | ₹715.10 |
| Pivot | 2026-09-01 | ₹796.55 |
| Breakout | 2026-09-21 | ₹821.45 |
| Last close | 2026-12-08 | ₹896.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-13): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-13): up 74.6% from ₹409.30 (2026-01-21) to ₹714.70 (2026-07-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 9.9%, 7.9%, 6.0%, 6.3%, 6.6%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 71.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-10 over ₹714.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.7% over that pivot, to ₹769.45 on 2026-08-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹715.10 is 0.1% above the first base's pivot ₹714.70 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 28 sessions (5.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-21 the stock closed at a 52-week high; the Nifty 500 stood 5.1% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +130.0% against the 50-day average on 2026-09-21 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹821.45, +3.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.1% down from the top, 0.2 months from the start (2026-08-11) to the low (2026-08-17) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-08-11 to 2026-09-18 — a square box (4–7 weeks, 7.1% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-14), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 105 then 109 (first third = 100); +11.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-18) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-18: the stock +69.0%, the Nifty 500 +6.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +16.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-03 | Breakout on 2026-12-03 over the pivot ₹809.00 on volume +1.9% vs normal; last close ₹896.70, +10.8% from the pivot | no | flat length, breakout volume, rs recovery |
| Double bottom | 2026-11-03 | Breakout on 2026-12-02 over the pivot ₹784.90 on volume +57.7% vs normal; last close ₹896.70, +14.2% from the pivot | no | vs market, base length, second bottom, rs recovery |
| Flat base | 2026-07-13 | Breakout on 2026-08-10 over the pivot ₹714.70 on volume +503.4% vs normal; last close ₹896.70, +25.5% from the pivot | no | flat length |
| Base on top of base | 2026-06-12 | Breakout on 2026-07-07 over the pivot ₹645.00 on volume +388.9% vs normal; last close ₹896.70, +39.0% from the pivot | no | second length, market new lows, consolidation |
| Base on top of base | 2026-05-04 | Breakout on 2026-06-10 over the pivot ₹572.70 on volume +694.2% vs normal; last close ₹896.70, +56.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Cup with handle | 2026-05-11 | Breakout on 2026-06-04 over the pivot ₹551.60 on volume +47.3% vs normal; last close ₹896.70, +62.6% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, consolidation |
| Saucer with handle | 2025-06-27 | Breakout on 2026-05-04 over the pivot ₹557.00 on volume +34.2% vs normal; last close ₹896.70, +61.0% from the pivot | no | clear uptrend, saucer shallow, vs market, no wedge, breakout volume |
| Base on top of base | 2026-04-15 | Breakout on 2026-05-04 over the pivot ₹557.00 on volume +34.2% vs normal; last close ₹896.70, +61.0% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-03-11 | Breakout on 2026-04-13 over the pivot ₹519.60 on volume +56.4% vs normal; last close ₹896.70, +72.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs recovery |
| Base on top of base | 2026-02-16 | Breakout on 2026-03-11 over the pivot ₹506.00 on volume +67.9% vs normal; last close ₹896.70, +77.2% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, second length, consolidation, rs recovery |
| Double bottom | 2025-11-04 | Breakout on 2026-02-17 over the pivot ₹458.10 on volume +558.0% vs normal; last close ₹896.70, +95.7% from the pivot (another base of the same kind, from 2025-09-22, broke out the same day) | no | clear uptrend, prior uptrend, vs market, rs recovery, rs outperform |
| Cup with handle | 2025-12-23 | Breakout on 2026-02-09 over the pivot ₹456.00 on volume +29.3% vs normal; last close ₹896.70, +96.6% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
