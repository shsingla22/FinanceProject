# ASAHIINDIA — Asahi India Glass Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-05 over the pivot ₹1,014.95 on volume +437.4% vs normal; last close ₹1,239.70, +22.1% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11 — the time to sell:** +22.1% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/ASAHIINDIA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +16.3%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-03-18 (28.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.74x the average day of the 10 weeks before them — lighter — week by week 0.76x → 0.52x → 1.24x (mixed), while the price went +6.5%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (183,833 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 138,832 | 0.76x | -0.5% |
| 2026-12-04 | 5 | 95,659 | 0.52x | +0.6% |
| 2026-12-08 (in progress) | 2 | 228,666 | 1.24x | +6.4% |
| **The 3 weeks** | 11 | 135,541 | **0.74x** | **+6.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,239.70 | ₹1,249.80 | ₹775.10 | 0.8% | ₹1,054.05 | ₹960.92 | 177,106 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-18 | ₹962.80 |
| top +2% | 2026-08-18 | ₹970.85 |
| 2nd base low | 2026-10-23 | ₹871.65 |
| Pivot | 2026-11-03 | ₹1,014.95 |
| Breakout | 2026-11-05 | ₹1,020.80 |
| Last close | 2026-12-08 | ₹1,239.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-11-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-11-24): up 86.2% from ₹576.80 (2025-03-17) to ₹1,074.00 (2025-11-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 6.0%, 5.2%, 5.6%, 6.5%, 5.6%, 14.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 29.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-21, 2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-18 over ₹955.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.7% over that pivot, to ₹970.85 on 2026-08-18 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹871.65 is 8.7% under the first base's pivot ₹955.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 54 sessions (10.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-05 the stock did not close at a 52-week high; the Nifty 500 stood 3.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +437.4% against the 50-day average on 2026-11-05 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,020.80, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.2% down from the top, 2.2 months from the start (2026-08-18) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.8 weeks, 2026-08-18 to 2026-11-04 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 101 (first third = 100); +5.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.8% under its 52-week high (2026-02-01), back from a 17.8% fall — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-04: the stock +16.9%, the Nifty 500 -0.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-19 | Breakout on 2026-12-08 over the pivot ₹1,208.90 on volume +89.8% vs normal; last close ₹1,239.70, +2.5% from the pivot | no | clear uptrend, prior uptrend, short advance, second length, market new lows, consolidation |
| Double bottom | 2026-09-15 | Breakout on 2026-11-05 over the pivot ₹994.90 on volume +437.4% vs normal; last close ₹1,239.70, +24.6% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom |
| Double bottom | 2025-11-24 | Breakout on 2026-08-18 over the pivot ₹955.00 on volume +411.2% vs normal; last close ₹1,239.70, +29.8% from the pivot | no | base length, heavy selling, rs outperform |
| Flat base | 2026-03-18 | Breakout on 2026-08-18 over the pivot ₹955.00 on volume +411.2% vs normal; last close ₹1,239.70, +29.8% from the pivot | no | clear uptrend, flat depth, rs outperform |
| Base on top of base | 2026-05-27 | Breakout on 2026-08-18 over the pivot ₹955.00 on volume +411.2% vs normal; last close ₹1,239.70, +29.8% from the pivot | no | clear uptrend, market new lows, three bottoms, rs outperform |
| Cup with handle | 2026-03-18 | Breakout on 2026-05-26 over the pivot ₹887.20 on volume -23.6% vs normal; last close ₹1,239.70, +39.7% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-03-18 | Breakout on 2026-05-26 over the pivot ₹887.20 on volume -23.6% vs normal; last close ₹1,239.70, +39.7% from the pivot (another base of the same kind, from 2026-04-29, broke out the same day) | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
