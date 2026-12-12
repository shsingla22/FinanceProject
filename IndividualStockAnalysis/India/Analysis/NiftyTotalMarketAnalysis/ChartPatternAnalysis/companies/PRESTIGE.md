# PRESTIGE — Prestige Estates Projects Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-01 over the pivot ₹1,580.60 on volume +118.7% vs normal; last close ₹1,789.00, +13.2% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows, consolidation, rs recovery.

**§11:** +13.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PRESTIGE.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +8.3%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-10-27 (16.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.74x the average day of the 10 weeks before them — heavier — week by week 4.58x → 1.67x → 1.74x (mixed), while the price went +6.5%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (578,436 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,648,456 | 4.58x | +6.9% |
| 2026-12-04 | 5 | 965,458 | 1.67x | +0.7% |
| 2026-12-08 (in progress) | 2 | 1,007,972 | 1.74x | -1.2% |
| **The 3 weeks** | 11 | 1,585,187 | **2.74x** | **+6.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,789.00 | ₹1,891.90 | ₹1,090.00 | 5.4% | ₹1,607.52 | ₹1,561.28 | 818,787 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-15 | ₹1,472.50 |
| top +7% | 2026-06-16 | ₹1,527.90 |
| 2nd base low | 2026-06-19 | ₹1,473.00 |
| Pivot | 2026-06-23 | ₹1,580.60 |
| Breakout | 2026-07-01 | ₹1,625.30 |
| Last close | 2026-12-08 | ₹1,789.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-08): the left peak is 16.5% under the year's high ₹1,814.00 (2025-07-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-08): up 39.0% from ₹1,090.00 (2026-04-02) to ₹1,514.70 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 9.5%, 5.6%, 10.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-19) traded 108.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-06-15 over ₹1,434.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.5% over that pivot, to ₹1,527.90 on 2026-06-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,473.00 is 2.7% above the first base's pivot ₹1,434.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-01 the stock did not close at a 52-week high; the Nifty 500 stood 4.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +118.7% against the 50-day average on 2026-07-01 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,625.30, +2.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 3.6% down from the top, 0.1 months from the start (2026-06-16) to the low (2026-06-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-06-16 to 2026-06-30 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-06-19), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 104 then 105 (first third = 100); +5.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.1% over 37 weeks (2025-07-18 → 2026-04-02) and has improved for 13 weeks since; still 11.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-30: the stock -2.4%, the Nifty 500 -3.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +11.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-08 | Breakout on 2026-06-16 over the pivot ₹1,514.70 on volume +36.1% vs normal; last close ₹1,789.00, +18.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹1,434.00 on volume +16.6% vs normal; last close ₹1,789.00, +24.8% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹1,434.00 on volume +16.6% vs normal; last close ₹1,789.00, +24.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-02-09 | Breakout on 2026-04-29 over the pivot ₹1,423.60 on volume -63.3% vs normal; last close ₹1,789.00, +25.7% from the pivot | no | clear uptrend, rounded, base length, shakeout, upper half, no wedge, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
