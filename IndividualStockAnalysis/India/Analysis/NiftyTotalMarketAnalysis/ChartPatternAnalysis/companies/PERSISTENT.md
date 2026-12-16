# PERSISTENT — Persistent Systems Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-10-13 over the pivot ₹5,910.00 on volume +102.4% vs normal; last close ₹6,406.50, +8.4% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +8.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PERSISTENT.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +1.7%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-04-06 (16.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.67x the average day of the 10 weeks before them — lighter — week by week 0.63x → 0.78x → 0.48x (mixed), while the price went +1.4%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (684,624 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 430,973 | 0.63x | -2.5% |
| 2026-12-11 | 5 | 531,740 | 0.78x | +3.3% |
| 2026-12-15 (in progress) | 2 | 330,870 | 0.48x | +0.7% |
| **The 3 weeks** | 12 | 456,275 | **0.67x** | **+1.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹6,406.50 | ₹6,599.00 | ₹4,244.50 | 2.9% | ₹6,091.30 | ₹5,565.96 | 676,724 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-21 | ₹5,667.50 |
| top +5% | 2026-08-28 | ₹5,910.00 |
| 2nd base low | 2026-09-29 | ₹5,162.00 |
| Pivot | 2026-08-28 | ₹5,910.00 |
| Breakout | 2026-10-13 | ₹5,988.00 |
| Last close | 2026-12-15 | ₹6,406.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-12-23): the left peak is 2.8% under the year's high ₹6,788.90 (2024-12-20); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-12-23): up 59.1% from ₹4,148.95 (2025-04-07) to ₹6,599.00 (2025-12-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 6.9%); ranges 4.6%, 6.8%, 5.1%, 4.4%, 7.0%, 10.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 66.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-16) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-21 over ₹5,605.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.4% over that pivot, to ₹5,910.00 on 2026-08-28 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹5,162.00 is 7.9% under the first base's pivot ₹5,605.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 30 sessions (6.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 7 new three-month low(s) during the second base (the last on 2026-10-08) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-10-13 the stock did not close at a 52-week high; the Nifty 500 stood 8.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +102.4% against the 50-day average on 2026-10-13 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹5,988.00, +1.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.7% down from the top, 1.1 months from the start (2026-08-28) to the low (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.0 weeks, 2026-08-28 to 2026-10-12 — a square box (4–7 weeks, 12.7% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 108 (first third = 100); +6.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.1% under its 52-week high (2025-12-05), back from a 26.5% fall — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-12: the stock +5.8%, the Nifty 500 -1.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-30 | Second base forming for 12 sessions; pivot ₹6,505.00 is 1.5% above the last close ₹6,406.50 | no | second length, market new lows, consolidation |
| Base on top of base | 2026-10-13 | Breakout on 2026-11-23 over the pivot ₹6,240.00 on volume +110.5% vs normal; last close ₹6,406.50, +2.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Ascending base | 2026-06-24 | Breakout on 2026-11-03 over the pivot ₹6,078.00 on volume -38.0% vs normal; last close ₹6,406.50, +5.4% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume, heavy selling |
| Saucer with handle | 2025-12-23 | Breakout on 2026-10-13 over the pivot ₹5,910.00 on volume +102.4% vs normal; last close ₹6,406.50, +8.4% from the pivot | no | saucer shallow, rounded, upper half, above 10wk, heavy selling |
| Double bottom | 2026-08-28 | Breakout on 2026-10-09 over the pivot ₹5,759.00 on volume +50.9% vs normal; last close ₹6,406.50, +11.2% from the pivot | no | clear uptrend, base length, rs recovery |
| Flat base | 2026-07-30 | Breakout on 2026-08-28 over the pivot ₹5,725.00 on volume +21.3% vs normal; last close ₹6,406.50, +11.9% from the pivot | no | clear uptrend, flat length, breakout volume, rs recovery |
| Double bottom | 2025-12-23 | Breakout on 2026-08-21 over the pivot ₹5,605.40 on volume -55.5% vs normal; last close ₹6,406.50, +14.3% from the pivot | no | vs market, base length, second bottom, middle, breakout volume, heavy selling, rs in base, rs recovery |
| Double bottom | 2026-04-16 | Breakout on 2026-05-29 over the pivot ₹5,187.70 on volume +93.4% vs normal; last close ₹6,406.50, +23.5% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, consolidation, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
