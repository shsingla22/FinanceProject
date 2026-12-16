# JLHL — Jupiter Life Line Hospitals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-14 over the pivot ₹295.78 on volume -66.9% vs normal; last close ₹309.60, +4.7% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows, breakout volume.

**§11:** +4.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/JLHL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +9.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-09-18 (3.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹233.40 on 2026-10-23, with the Nifty 500 in a correction, and is +32.6% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.54x the average day of the 10 weeks before them — lighter — week by week 1.07x → 0.17x → 0.11x (falling), while the price went -10.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,129,300 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,212,610 | 1.07x | -6.1% |
| 2026-12-11 | 5 | 186,660 | 0.17x | -6.0% |
| 2026-12-15 (in progress) | 2 | 126,902 | 0.11x | +1.5% |
| **The 3 weeks** | 12 | 604,180 | **0.54x** | **-10.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹309.60 | ₹357.60 | ₹233.40 | 13.4% | ₹292.79 | ₹289.44 | 1,150,357 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-05-14 | ₹264.80 |
| top +1% | 2026-05-14 | ₹266.68 |
| 2nd base low | 2026-05-22 | ₹256.00 |
| Pivot | 2026-07-09 | ₹295.78 |
| Breakout | 2026-07-14 | ₹296.70 |
| Last close | 2026-12-15 | ₹309.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-03-05): the left peak is 24.6% under the year's high ₹354.00 (2025-03-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-03-05): up 11.4% from ₹239.76 (2026-02-05) to ₹267.00 (2026-03-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.1%); ranges 4.9%, 3.7%, 4.4%, 6.4%, 3.6%, 9.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 23.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-15, 2026-05-22, 2026-07-17); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-05-14 over ₹262.74 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.5% over that pivot, to ₹266.68 on 2026-05-14 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹256.00 is 2.6% under the first base's pivot ₹262.74 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 41 sessions (8.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-14 the stock did not close at a 52-week high; the Nifty 500 stood 3.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -66.9% against the 50-day average on 2026-07-14 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹296.70, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 4.0% down from the top, 0.3 months from the start (2026-05-14) to the low (2026-05-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.2 weeks, 2026-05-14 to 2026-07-13 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-15, 2026-06-05), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 106 (first third = 100); +6.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.7% over 16 weeks (2025-10-31 → 2026-02-20) and has improved for 21 weeks since; still 6.4% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-13: the stock +4.8%, the Nifty 500 -3.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-03-05 | Breakout on 2026-05-14 over the pivot ₹262.74 on volume +1422.9% vs normal; last close ₹309.60, +17.8% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom, three bottoms, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
