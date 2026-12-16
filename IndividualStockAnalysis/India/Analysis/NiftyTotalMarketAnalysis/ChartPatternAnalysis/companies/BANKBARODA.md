# BANKBARODA — Bank of Baroda

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹290.40 on volume -29.4% vs normal; last close ₹296.45, +2.1% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform.

**§11:** +2.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BANKBARODA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +2.3%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-02-19 (29.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.27x the average day of the 10 weeks before them — heavier — week by week 1.45x → 1.01x → 1.47x (mixed), while the price went +7.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (10,739,793 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 15,620,757 | 1.45x | +5.1% |
| 2026-12-11 | 5 | 10,898,614 | 1.01x | +4.1% |
| 2026-12-15 (in progress) | 2 | 15,767,662 | 1.47x | -1.4% |
| **The 3 weeks** | 12 | 13,677,682 | **1.27x** | **+7.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹296.45 | ₹325.50 | ₹223.82 | 8.9% | ₹267.07 | ₹255.96 | 12,158,322 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-29 | ₹241.31 |
| top +20% | 2026-11-20 | ₹288.80 |
| 2nd base low | 2026-11-25 | ₹272.23 |
| Pivot | 2026-12-04 | ₹290.40 |
| Breakout | 2026-12-07 | ₹292.35 |
| Last close | 2026-12-15 | ₹296.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-12): the left peak is 22.8% under the year's high ₹325.50 (2026-02-26) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-12): up 8.9% from ₹230.81 (2025-08-29) to ₹251.40 (2026-08-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 6.9%, 6.3%, 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 65.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-11-20, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-29 over ₹240.99 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.8% over that pivot, to ₹288.80 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹272.23 is 13.0% above the first base's pivot ₹240.99 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock did not close at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -29.4% against the 50-day average on 2026-12-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹292.35, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.7% down from the top, 0.2 months from the start (2026-11-20) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-11-20 to 2026-12-04 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 101 (first third = 100); +0.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.0% over 27 weeks (2026-02-27 → 2026-09-04) and has improved for 13 weeks since; still 13.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-04: the stock +6.5%, the Nifty 500 +7.0% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +11.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-06-23 | Breakout on 2026-11-19 over the pivot ₹276.85 on volume +163.9% vs normal; last close ₹296.45, +7.1% from the pivot | no | clear uptrend, prior uptrend, vs market, shakeout, rs recovery |
| Cup with handle | 2026-08-12 | Breakout on 2026-10-29 over the pivot ₹240.99 on volume +6.7% vs normal; last close ₹296.45, +23.0% from the pivot | no | clear uptrend, prior uptrend, depth, rounded, base length, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-08-12 | Breakout on 2026-10-29 over the pivot ₹240.99 on volume +6.7% vs normal; last close ₹296.45, +23.0% from the pivot | no | clear uptrend, prior uptrend, depth, base length, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2026-05-25 | Breakout on 2026-06-18 over the pivot ₹282.50 on volume -5.0% vs normal; last close ₹296.45, +4.9% from the pivot | no | clear uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-20 | Breakout on 2026-05-25 over the pivot ₹271.90 on volume +56.4% vs normal; last close ₹296.45, +9.0% from the pivot | no | clear uptrend, depth, vs market, base length, rs recovery, rs outperform |
| Base on top of base | 2026-01-05 | Breakout on 2026-02-25 over the pivot ₹315.25 on volume -2.6% vs normal; last close ₹296.45, -6.0% from the pivot (the same base also meets the flat base rules) | no | on top, breakout volume |
| Cup with handle | 2026-01-16 | Breakout on 2026-02-17 over the pivot ₹295.00 on volume +101.6% vs normal; last close ₹296.45, +0.5% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Flat base | 2025-12-02 | Breakout on 2026-01-02 over the pivot ₹303.95 on volume +13.4% vs normal; last close ₹296.45, -2.5% from the pivot | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
