# METROPOLIS — Metropolis Healthcare Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-02 over the pivot ₹607.85 on volume +307.3% vs normal; last close ₹625.45, +2.9% from the pivot.** Qualifies — every core rule passes.

**§11:** +2.9% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/METROPOLIS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +29.0%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-04-15 (7.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹412.25 on 2026-04-02, with the Nifty 500 in a correction, and is +51.7% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.64x the average day of the 10 weeks before them — heavier — week by week 2.54x → 2.83x → 2.39x (mixed), while the price went +10.5%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (243,650 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 619,474 | 2.54x | +2.6% |
| 2026-12-04 | 5 | 689,461 | 2.83x | +6.8% |
| 2026-12-08 (in progress) | 2 | 581,630 | 2.39x | +0.8% |
| **The 3 weeks** | 11 | 644,405 | **2.64x** | **+10.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹625.45 | ₹638.00 | ₹412.25 | 2.0% | ₹566.19 | ₹562.15 | 339,292 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹609.05 | 2026-07-30 | ₹609.05 |
| 1st bottom | 2026-08-20 | ₹536.60 |
| middle of the W | 2026-09-21 | ₹607.85 |
| 2nd bottom -3.8% | 2026-10-09 | ₹516.00 |
| Pivot | 2026-09-21 | ₹607.85 |
| Breakout | 2026-12-02 | ₹614.95 |
| Last close | 2026-12-08 | ₹625.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 47.7% from ₹412.25 (2026-04-02) to ₹609.05 (2026-07-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 8.8%, 7.7%, 4.3%, 3.6%, 8.7%, 8.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 42.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27, 2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.3% from the peak ₹609.05 (2026-07-30) to the low ₹516.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.3% against the Nifty 500's 9.2% over the same weeks: 1.7x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.1 months, 2026-07-30 to 2026-12-02 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹516.00 (2026-10-09) is -3.8% against the first ₹536.60 (2026-08-20) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹607.85 (2026-09-21) is 0.2% below the peak ₹609.05 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹607.85 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +307.3% against the 50-day average on 2026-12-02 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹614.95, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.3% down from the top, 2.3 months from the start (2026-07-30) to the second bottom (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.0 weeks, 2026-07-30 to 2026-12-01 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-08-21, 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 99 (first third = 100); +0.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.4% under its 52-week high (2026-09-18) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-01: the stock +12.1%, the Nifty 500 +8.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-06 | Breakout on 2026-12-03 over the pivot ₹625.00 on volume +72.2% vs normal; last close ₹625.45, +0.1% from the pivot (the same base also meets the base on top of base rules) | no | clear uptrend |
| Double bottom | 2026-09-21 | Breakout on 2026-11-03 over the pivot ₹565.35 on volume -2.4% vs normal; last close ₹625.45, +10.6% from the pivot | no | vs market, base length, breakout volume, consolidation |
| Cup with handle | 2026-07-30 | Breakout on 2026-09-09 over the pivot ₹602.00 on volume +54.9% vs normal; last close ₹625.45, +3.9% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half |
| Ascending base | 2026-03-16 | Breakout on 2026-07-16 over the pivot ₹574.90 on volume -71.2% vs normal; last close ₹625.45, +8.8% from the pivot | no | clear uptrend, three pullbacks, breakout volume, heavy selling |
| Cup with handle | 2026-05-14 | Breakout on 2026-07-06 over the pivot ₹565.00 on volume +94.3% vs normal; last close ₹625.45, +10.7% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, no wedge |
| Flat base | 2026-02-05 | Breakout on 2026-05-08 over the pivot ₹516.20 on volume +3560.4% vs normal; last close ₹625.45, +21.2% from the pivot | no | flat depth, rs recovery |
| Double bottom | 2026-02-05 | Breakout on 2026-04-21 over the pivot ₹478.50 on volume -39.4% vs normal; last close ₹625.45, +30.7% from the pivot | no | base length, second bottom, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-01-05 | Breakout on 2026-02-09 over the pivot ₹497.23 on volume -27.8% vs normal; last close ₹625.45, +25.8% from the pivot | no | vs market, base length, second bottom, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
