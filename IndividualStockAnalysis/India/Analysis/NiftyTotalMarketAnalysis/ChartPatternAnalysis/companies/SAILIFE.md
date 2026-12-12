# SAILIFE — Sai Life Sciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹1,954.80 on volume +57.7% vs normal; last close ₹2,007.70, +2.7% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails second length, market new lows, consolidation.

**§11:** +2.7% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SAILIFE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +128.8%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-12-18 (2.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.58x the average day of the 10 weeks before them — lighter — week by week 0.29x → 0.61x → 1.11x (rising), while the price went +11.5%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,234,461 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 356,439 | 0.29x | +0.3% |
| 2026-12-04 | 5 | 749,475 | 0.61x | +3.3% |
| 2026-12-08 (in progress) | 2 | 1,376,228 | 1.11x | +7.7% |
| **The 3 weeks** | 11 | 720,508 | **0.58x** | **+11.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,007.70 | ₹2,018.50 | ₹783.85 | 0.5% | ₹1,698.22 | ₹1,470.04 | 1,227,618 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-06 | ₹1,785.10 |
| top +14% | 2026-11-11 | ₹1,941.80 |
| 2nd base low | 2026-11-17 | ₹1,738.00 |
| Pivot | 2026-11-13 | ₹1,954.80 |
| Breakout | 2026-12-07 | ₹1,982.30 |
| Last close | 2026-12-08 | ₹2,007.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-09): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-09): up 116.5% from ₹783.85 (2026-02-05) to ₹1,697.00 (2026-09-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 13.3%, 11.7%, 3.6%, 4.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 19.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-06 over ₹1,697.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.4% over that pivot, to ₹1,941.80 on 2026-11-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,738.00 is 2.4% above the first base's pivot ₹1,697.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 17 sessions (3.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock closed at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +57.7% against the 50-day average on 2026-12-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,982.30, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.5% down from the top, 0.2 months from the start (2026-11-11) to the low (2026-11-17) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-11 to 2026-12-04 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 99 (first third = 100); -4.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.7% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-04: the stock +60.9%, the Nifty 500 +7.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +19.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-09 | Breakout on 2026-11-06 over the pivot ₹1,697.00 on volume +1965.6% vs normal; last close ₹2,007.70, +18.3% from the pivot | no | flat depth |
| Base on top of base | 2026-05-11 | Breakout on 2026-05-25 over the pivot ₹1,153.30 on volume +17.3% vs normal; last close ₹2,007.70, +74.1% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-03-05 | Breakout on 2026-05-08 over the pivot ₹1,100.00 on volume -15.2% vs normal; last close ₹2,007.70, +82.5% from the pivot (the same base also meets the flat base rules) | no | short advance, breakout volume |
| Double bottom | 2026-03-05 | Breakout on 2026-04-23 over the pivot ₹1,029.80 on volume +27.8% vs normal; last close ₹2,007.70, +95.0% from the pivot | no | base length, breakout volume, rs in base |
| Double bottom | 2026-01-07 | Breakout on 2026-02-09 over the pivot ₹886.00 on volume +229.2% vs normal; last close ₹2,007.70, +126.6% from the pivot | no | vs market, base length, consolidation |
| Cup with handle | 2025-08-25 | Breakout on 2026-01-05 over the pivot ₹939.95 on volume +340.4% vs normal; last close ₹2,007.70, +113.6% from the pivot | no | vs market, rounded, handle length, upper half, above 10wk, no wedge |
| Base on top of base | 2025-08-21 | Breakout on 2026-01-05 over the pivot ₹943.00 on volume +340.4% vs normal; last close ₹2,007.70, +112.9% from the pivot (the same base also meets the flat base rules) (another base of the same kind, from 2025-12-19, broke out the same day) | no | market new lows |
| Cup with handle | 2025-10-30 | Breakout on 2025-12-19 over the pivot ₹915.40 on volume +84.7% vs normal; last close ₹2,007.70, +119.3% from the pivot | no | depth, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
