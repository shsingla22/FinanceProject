# SBIN — State Bank of India

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-18 over the pivot ₹1,124.50 on volume +217.6% vs normal; last close ₹1,123.00, -0.1% from the pivot.** Does not qualify — fails on top.

**§11:** -0.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SBIN.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +16.1%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-03-01 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.84x the average day of the 10 weeks before them — about the same — week by week 0.86x → 0.86x → 0.75x (mixed), while the price went -3.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (13,381,645 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 11,490,851 | 0.86x | -3.5% |
| 2026-12-04 | 5 | 11,521,700 | 0.86x | +0.3% |
| 2026-12-08 (in progress) | 2 | 9,983,682 | 0.75x | -0.3% |
| **The 3 weeks** | 11 | 11,230,843 | **0.84x** | **-3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,123.00 | ₹1,234.70 | ₹933.90 | 9.0% | ₹1,047.70 | ₹1,027.83 | 13,755,849 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-06 | ₹1,085.00 |
| top +5% | 2026-08-07 | ₹1,124.50 |
| 2nd base low | 2026-10-08 | ₹937.50 |
| Pivot | 2026-08-07 | ₹1,124.50 |
| Breakout | 2026-11-18 | ₹1,135.00 |
| Last close | 2026-12-08 | ₹1,123.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-24): up 81.6% from ₹680.00 (2025-03-03) to ₹1,234.70 (2026-02-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.1%; the stock's usual weekly range 3.5%); ranges 2.9%, 3.5%, 3.0%, 6.3%, 6.3%, 8.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 58.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-06 over ₹1,067.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.4% over that pivot, to ₹1,124.50 on 2026-08-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹937.50 is 12.1% under the first base's pivot ₹1,067.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 70 sessions (14.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-18 the stock did not close at a 52-week high; the Nifty 500 stood 1.9% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +217.6% against the 50-day average on 2026-11-18 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,135.00, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.6% down from the top, 2.0 months from the start (2026-08-07) to the low (2026-10-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.0 weeks, 2026-08-07 to 2026-11-17 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 100 (first third = 100); +0.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.4% over 13 weeks (2026-02-20 → 2026-05-22) and has improved for 26 weeks since; still 10.5% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-17: the stock +18.0%, the Nifty 500 +6.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-24 | Breakout on 2026-08-06 over the pivot ₹1,067.00 on volume +19.2% vs normal; last close ₹1,123.00, +5.2% from the pivot | no | second bottom, upper half, above 10wk, no wedge, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2026-07-20 | Breakout on 2026-08-06 over the pivot ₹1,067.00 on volume +19.2% vs normal; last close ₹1,123.00, +5.2% from the pivot | no | second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-04-20 | Breakout on 2026-07-20 over the pivot ₹1,059.80 on volume +6.9% vs normal; last close ₹1,123.00, +6.0% from the pivot | no | vs market, upper half, breakout volume, rs recovery |
| Ascending base | 2025-01-20 | Breakout on 2026-04-20 over the pivot ₹1,083.60 on volume +72.5% vs normal; last close ₹1,123.00, +3.6% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Flat base | 2025-11-26 | Breakout on 2026-01-06 over the pivot ₹1,015.50 on volume +0.8% vs normal; last close ₹1,123.00, +10.6% from the pivot | no | breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
