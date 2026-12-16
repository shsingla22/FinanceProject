# GLENMARK — Glenmark Pharmaceuticals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-06 over the pivot ₹2,542.20 on volume +744.1% vs normal; last close ₹3,083.10, +21.3% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11 — the time to sell:** +21.3% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/GLENMARK.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +59.0%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-02-07 (26.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.13x the average day of the 10 weeks before them — about the same — week by week 1.05x → 0.99x → 1.70x (mixed), while the price went +8.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (782,716 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 822,805 | 1.05x | +6.4% |
| 2026-12-11 | 5 | 776,320 | 0.99x | +0.1% |
| 2026-12-15 (in progress) | 2 | 1,330,348 | 1.70x | +2.1% |
| **The 3 weeks** | 12 | 888,027 | **1.13x** | **+8.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,083.10 | ₹3,103.00 | ₹1,842.00 | 0.6% | ₹2,652.81 | ₹2,413.48 | 801,838 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-17 | ₹2,329.00 |
| top +9% | 2026-08-28 | ₹2,537.60 |
| 2nd base low | 2026-10-23 | ₹2,101.60 |
| Pivot | 2026-11-05 | ₹2,542.20 |
| Breakout | 2026-11-06 | ₹2,590.00 |
| Last close | 2026-12-15 | ₹3,083.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-29): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-29): up 82.6% from ₹1,355.00 (2025-04-25) to ₹2,474.00 (2026-04-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 7.0%, 6.9%, 3.2%, 7.8%, 9.0%, 14.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 70.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-10-01) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-17 over ₹2,326.10 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.1% over that pivot, to ₹2,537.60 on 2026-08-28 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,101.60 is 9.7% under the first base's pivot ₹2,326.10 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 47 sessions (9.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-06 the stock closed at a 52-week high; the Nifty 500 stood 2.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +744.1% against the 50-day average on 2026-11-06 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,590.00, +1.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.2% down from the top, 1.8 months from the start (2026-08-28) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.4 weeks, 2026-08-28 to 2026-11-05 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 98 (first third = 100); -0.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.3% under its 52-week high (2026-09-18) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-05: the stock +4.4%, the Nifty 500 +0.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-06 | Breakout on 2026-11-25 over the pivot ₹2,714.00 on volume +20.0% vs normal; last close ₹3,083.10, +13.6% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-08-28 | Breakout on 2026-11-04 over the pivot ₹2,482.60 on volume +19.8% vs normal; last close ₹3,083.10, +24.2% from the pivot | no | base length, second bottom, breakout volume |
| Base on top of base | 2026-04-28 | Breakout on 2026-08-28 over the pivot ₹2,484.00 on volume +45.4% vs normal; last close ₹3,083.10, +24.1% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-04-29 | Breakout on 2026-08-17 over the pivot ₹2,326.10 on volume -44.4% vs normal; last close ₹3,083.10, +32.5% from the pivot | no | vs market, second bottom, breakout volume |
| Base on top of base | 2026-03-11 | Breakout on 2026-04-23 over the pivot ₹2,297.90 on volume +207.6% vs normal; last close ₹3,083.10, +34.2% from the pivot (the same base also meets the ascending base and flat base rules) | no | rs in base |
| Cup with handle | 2025-09-12 | Breakout on 2026-03-10 over the pivot ₹2,159.80 on volume +216.4% vs normal; last close ₹3,083.10, +42.7% from the pivot | no | vs market, shakeout |
| Double bottom | 2025-09-12 | Breakout on 2026-03-10 over the pivot ₹2,159.80 on volume +216.4% vs normal; last close ₹3,083.10, +42.7% from the pivot | no | vs market, second bottom, shakeout |
| Flat base | 2026-01-07 | Breakout on 2026-03-10 over the pivot ₹2,159.80 on volume +216.4% vs normal; last close ₹3,083.10, +42.7% from the pivot | yes | — |
| Cup with handle | 2026-01-07 | Breakout on 2026-02-11 over the pivot ₹2,006.60 on volume -3.1% vs normal; last close ₹3,083.10, +53.6% from the pivot | no | rounded, base length, upper half, above 10wk, no wedge, breakout volume, rs outperform |
| Double bottom | 2026-01-07 | Breakout on 2026-02-11 over the pivot ₹2,006.60 on volume -3.1% vs normal; last close ₹3,083.10, +53.6% from the pivot | no | base length, second bottom, upper half, above 10wk, no wedge, breakout volume, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
