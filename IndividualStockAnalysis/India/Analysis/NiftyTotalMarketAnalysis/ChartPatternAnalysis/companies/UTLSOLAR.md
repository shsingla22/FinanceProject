# UTLSOLAR — Fujiyama Power Systems Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-17 over the pivot ₹432.05 on volume +200.9% vs normal; last close ₹305.85, -29.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails short advance, market new lows.

**§11:** -29.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/UTLSOLAR.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +50.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-11-20 (1.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.51x the average day of the 10 weeks before them — heavier — week by week 2.56x → 0.87x → 0.51x (falling), while the price went +8.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (336,454 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 860,837 | 2.56x | +15.4% |
| 2026-12-11 | 5 | 292,866 | 0.87x | -7.1% |
| 2026-12-15 (in progress) | 2 | 173,053 | 0.51x | +0.9% |
| **The 3 weeks** | 12 | 509,552 | **1.51x** | **+8.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹305.85 | ₹494.25 | ₹172.00 | 38.1% | ₹334.50 | ₹368.29 | 391,378 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-01 | ₹339.25 |
| top +22% | 2026-07-13 | ₹401.80 |
| 2nd base low | 2026-07-17 | ₹353.50 |
| Pivot | 2026-08-14 | ₹432.05 |
| Breakout | 2026-08-17 | ₹464.40 |
| Last close | 2026-12-15 | ₹305.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-05): the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-05): up 112.2% from ₹172.00 (2026-03-05) to ₹365.00 (2026-06-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 13.4%, 7.2%, 7.6%, 7.7%, 11.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 48.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-07-17) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-01 over ₹330.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +21.8% over that pivot, to ₹401.80 on 2026-07-13 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹353.50 is 7.1% above the first base's pivot ₹330.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 25 sessions (5.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-17 the stock closed at a 52-week high; the Nifty 500 stood 2.2% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +200.9% against the 50-day average on 2026-08-17 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹464.40, +7.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.0% down from the top, 0.1 months from the start (2026-07-13) to the low (2026-07-17) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.0 weeks, 2026-07-13 to 2026-08-14 — a square box (4–7 weeks, 12.0% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-17), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 111 (first third = 100); +14.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-08-14) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-14: the stock +100.1%, the Nifty 500 -0.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +22.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-04 | Breakout on 2026-07-10 over the pivot ₹365.00 on volume +209.9% vs normal; last close ₹305.85, -16.2% from the pivot | no | short advance, market new lows, consolidation |
| Cup with handle | 2026-06-05 | Breakout on 2026-07-01 over the pivot ₹330.00 on volume -53.7% vs normal; last close ₹305.85, -7.3% from the pivot | no | vs market, rounded, base length, shakeout, upper half, breakout volume, consolidation |
| Flat base | 2026-04-29 | Breakout on 2026-05-29 over the pivot ₹313.00 on volume +77.8% vs normal; last close ₹305.85, -2.3% from the pivot | no | flat length, flat depth, consolidation |
| Cup with handle | 2026-04-29 | Breakout on 2026-05-26 over the pivot ₹286.75 on volume -17.8% vs normal; last close ₹305.85, +6.7% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume, consolidation |
| Cup with handle | 2026-02-18 | Breakout on 2026-04-06 over the pivot ₹205.80 on volume +293.7% vs normal; last close ₹305.85, +48.6% from the pivot | no | vs market, base length, shakeout, upper half, above 10wk, no wedge, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
