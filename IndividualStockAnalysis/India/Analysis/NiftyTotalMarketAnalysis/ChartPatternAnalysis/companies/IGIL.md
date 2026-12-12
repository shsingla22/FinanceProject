# IGIL — International Gemological Institute Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹453.65 on volume +233.0% vs normal; last close ₹476.25, +5.0% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, short advance, second length, market new lows, consolidation.

**§11:** +5.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/IGIL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +46.4%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-12-20 (2.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.38x the average day of the 10 weeks before them — heavier — week by week 0.71x → 2.03x → 1.06x (mixed), while the price went +12.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,749,859 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,245,589 | 0.71x | +1.8% |
| 2026-12-04 | 5 | 3,553,632 | 2.03x | +16.4% |
| 2026-12-08 (in progress) | 2 | 1,862,509 | 1.06x | -4.8% |
| **The 3 weeks** | 11 | 2,406,867 | **1.38x** | **+12.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹476.25 | ₹507.35 | ₹287.00 | 6.1% | ₹411.11 | ₹368.11 | 2,048,850 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-22 | ₹353.20 |
| top +27% | 2026-11-08 | ₹430.30 |
| 2nd base low | 2026-11-26 | ₹413.25 |
| Pivot | 2026-11-11 | ₹453.65 |
| Breakout | 2026-11-30 | ₹470.90 |
| Last close | 2026-12-08 | ₹476.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-03): the left peak is 16.0% under the year's high ₹442.00 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-03): up 29.4% from ₹287.00 (2026-01-27) to ₹371.40 (2026-08-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 9.3%, 7.5%, 8.3%, 8.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 83.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-23, 2026-10-30); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-22 over ₹337.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +27.3% over that pivot, to ₹430.30 on 2026-11-08 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹413.25 is 22.3% above the first base's pivot ₹337.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +233.0% against the 50-day average on 2026-11-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹470.90, +3.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 4.0% down from the top, 0.6 months from the start (2026-11-08) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.8 weeks, 2026-11-08 to 2026-11-27 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 98 (first third = 100); -1.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.0% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-27: the stock +16.2%, the Nifty 500 +4.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +22.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-03 | Breakout on 2026-10-22 over the pivot ₹337.90 on volume +1203.5% vs normal; last close ₹476.25, +40.9% from the pivot | no | clear uptrend, prior uptrend, base length, rs recovery, rs outperform |
| Flat base | 2026-09-18 | Breakout on 2026-10-22 over the pivot ₹337.90 on volume +1203.5% vs normal; last close ₹476.25, +40.9% from the pivot | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |
| Cup with handle | 2026-02-23 | Breakout on 2026-04-15 over the pivot ₹345.75 on volume -45.8% vs normal; last close ₹476.25, +37.7% from the pivot (another base of the same kind, from 2025-12-29, broke out the same day) | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk, no wedge, breakout volume, rs recovery |
| Double bottom | 2025-11-06 | Breakout on 2026-04-15 over the pivot ₹345.75 on volume -45.8% vs normal; last close ₹476.25, +37.7% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, no wedge, breakout volume, rs recovery |
| Flat base | 2025-12-29 | Breakout on 2026-04-15 over the pivot ₹345.75 on volume -45.8% vs normal; last close ₹476.25, +37.7% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
