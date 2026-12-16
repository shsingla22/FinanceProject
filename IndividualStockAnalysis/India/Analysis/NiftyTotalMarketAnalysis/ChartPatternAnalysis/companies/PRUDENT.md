# PRUDENT — Prudent Corporate Advisory Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-27 over the pivot ₹3,455.00 on volume +23.2% vs normal; last close ₹2,922.00, -15.4% from the pivot — since fallen below the base's last low.** Does not qualify — fails second length, market new lows, breakout volume, consolidation.

**§11:** -15.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PRUDENT.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +9.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-05-20 (4.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.86x the average day of the 10 weeks before them — about the same — week by week 0.67x → 1.09x → 0.78x (mixed), while the price went +0.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (39,907 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 26,587 | 0.67x | -4.5% |
| 2026-12-11 | 5 | 43,683 | 1.09x | +3.1% |
| 2026-12-15 (in progress) | 2 | 31,114 | 0.78x | +2.5% |
| **The 3 weeks** | 12 | 34,465 | **0.86x** | **+0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,922.00 | ₹4,105.50 | ₹2,121.00 | 28.8% | ₹2,899.85 | ₹3,049.42 | 35,942 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-28 | ₹3,089.50 |
| top +10% | 2026-08-03 | ₹3,385.10 |
| 2nd base low | 2026-08-06 | ₹3,232.50 |
| Pivot | 2026-08-20 | ₹3,455.00 |
| Breakout | 2026-08-27 | ₹3,473.50 |
| Last close | 2026-12-15 | ₹2,922.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-23): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-23): up 49.0% from ₹2,121.00 (2026-03-09) to ₹3,160.10 (2026-06-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 5.3%, 5.7%, 5.3%, 6.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-07) traded 60.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31); 1 such down week(s) (2026-08-14) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-28 over ₹3,084.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.7% over that pivot, to ₹3,385.10 on 2026-08-03 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,232.50 is 4.8% above the first base's pivot ₹3,084.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 18 sessions (3.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-27 the stock closed at a 52-week high; the Nifty 500 stood 2.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +23.2% against the 50-day average on 2026-08-27 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,473.50, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 4.5% down from the top, 0.1 months from the start (2026-08-03) to the low (2026-08-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-08-03 to 2026-08-26 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-08-14); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-07), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 101 (first third = 100); -0.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.4% under its 52-week high (2026-08-21) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-26: the stock +30.2%, the Nifty 500 +1.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +14.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-15 | Breakout on 2026-07-31 over the pivot ₹3,239.90 on volume +41.9% vs normal; last close ₹2,922.00, -9.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-06-23 | Breakout on 2026-07-28 over the pivot ₹3,084.90 on volume +260.0% vs normal; last close ₹2,922.00, -5.3% from the pivot | no | vs market, base length, second bottom, rs in base |
| Flat base | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹2,950.00 on volume +35.1% vs normal; last close ₹2,922.00, -0.9% from the pivot | no | clear uptrend, breakout volume |
| Double bottom | 2026-05-07 | Breakout on 2026-06-11 over the pivot ₹2,766.60 on volume +5.1% vs normal; last close ₹2,922.00, +5.6% from the pivot | no | clear uptrend, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
