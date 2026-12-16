# WIPRO — Wipro Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-08 over the pivot ₹202.00 on volume -34.3% vs normal; last close ₹194.19, -3.9% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows, breakout volume, rs recovery, rs outperform.

**§11:** -3.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/WIPRO.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -24.6%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-11-08 (31.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.60x the average day of the 10 weeks before them — lighter — week by week 0.59x → 0.69x → 0.37x (mixed), while the price went +1.1%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (20,363,031 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 12,054,841 | 0.59x | +1.8% |
| 2026-12-11 | 5 | 14,055,433 | 0.69x | +1.2% |
| 2026-12-15 (in progress) | 2 | 7,510,047 | 0.37x | -1.8% |
| **The 3 weeks** | 12 | 12,130,955 | **0.60x** | **+1.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹194.19 | ₹273.10 | ₹156.79 | 28.9% | ₹192.99 | ₹182.89 | 16,689,456 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-30 | ₹198.31 |
| top +1% | 2026-10-30 | ₹198.31 |
| 2nd base low | 2026-11-19 | ₹180.25 |
| Pivot | 2026-11-11 | ₹202.00 |
| Breakout | 2026-12-08 | ₹202.36 |
| Last close | 2026-12-15 | ₹194.19 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-30): the left peak is 29.9% under the year's high ₹273.10 (2025-12-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-30): up 13.2% from ₹169.00 (2026-07-02) to ₹191.34 (2026-07-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.8%; the stock's usual weekly range 4.7%); ranges 4.7%, 4.1%, 9.5%, 5.7%, 3.4%, 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 89.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-30 over ₹197.25 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +0.5% over that pivot, to ₹198.31 on 2026-10-30 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹180.25 is 8.6% under the first base's pivot ₹197.25 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 26 sessions (5.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-08 the stock did not close at a 52-week high; the Nifty 500 stood 0.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -34.3% against the 50-day average on 2026-12-08 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹202.36, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.1% down from the top, 0.7 months from the start (2026-10-30) to the low (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.2 weeks, 2026-10-30 to 2026-12-07 — a square box (4–7 weeks, 9.1% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 96 (first third = 100); -8.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 36.3% over 36 weeks (2026-01-16 → 2026-09-25) and has improved for 11 weeks since; still 27.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-07: the stock +1.3%, the Nifty 500 +7.9% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-11 | Breakout on 2026-12-07 over the pivot ₹197.40 on volume +13.5% vs normal; last close ₹194.19, -1.6% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, upper half, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-07-30 | Breakout on 2026-10-30 over the pivot ₹197.25 on volume +59.2% vs normal; last close ₹194.19, -1.6% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Double bottom | 2026-04-16 | Breakout on 2026-05-25 over the pivot ₹205.68 on volume +220.8% vs normal; last close ₹194.19, -5.6% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs recovery, rs outperform |
| Flat base | 2026-03-11 | Breakout on 2026-04-15 over the pivot ₹209.00 on volume +51.2% vs normal; last close ₹194.19, -7.1% from the pivot | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |
| Base on top of base | 2025-06-25 | Breakout on 2025-12-22 over the pivot ₹271.90 on volume +64.1% vs normal; last close ₹194.19, -28.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
