# AARTIPHARM — Aarti Pharmalabs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-03 over the pivot ₹1,068.40 on volume +21.2% vs normal; last close ₹1,186.30, +11.0% from the pivot.** Does not qualify — fails second length, market new lows, breakout volume, consolidation.

**§11:** +11.0% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/AARTIPHARM.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +63.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-01-30 (3.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹585.00 on 2026-03-30, with the Nifty 500 in a correction, and is +102.8% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.97x the average day of the 10 weeks before them — about the same — week by week 0.99x → 0.99x → 0.90x (mixed), while the price went +16.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (788,694 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 779,138 | 0.99x | +10.3% |
| 2026-12-11 | 5 | 779,707 | 0.99x | +5.8% |
| 2026-12-15 (in progress) | 2 | 707,621 | 0.90x | +0.1% |
| **The 3 weeks** | 12 | 767,455 | **0.97x** | **+16.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,186.30 | ₹1,233.50 | ₹585.00 | 3.8% | ₹999.13 | ₹840.18 | 689,494 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-12 | ₹1,010.50 |
| top +5% | 2026-11-12 | ₹1,019.00 |
| 2nd base low | 2026-11-16 | ₹979.65 |
| Pivot | 2026-12-01 | ₹1,068.40 |
| Breakout | 2026-12-03 | ₹1,070.70 |
| Last close | 2026-12-15 | ₹1,186.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-30): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-30): up 71.4% from ₹585.00 (2026-03-30) to ₹1,002.40 (2026-09-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 10.4%, 6.8%, 6.0%, 11.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 65.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-12 over ₹970.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.1% over that pivot, to ₹1,019.00 on 2026-11-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹979.65 is 1.0% above the first base's pivot ₹970.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-03 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +21.2% against the 50-day average on 2026-12-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,070.70, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 3.9% down from the top, 0.1 months from the start (2026-11-12) to the low (2026-11-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.8 weeks, 2026-11-12 to 2026-12-02 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 104 (first third = 100); +2.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.5% under its 52-week high (2026-10-01) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-02: the stock +63.6%, the Nifty 500 +6.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +12.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-30 | Breakout on 2026-11-12 over the pivot ₹970.00 on volume +149.8% vs normal; last close ₹1,186.30, +22.3% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation |
| Base on top of base | 2026-09-29 | Breakout on 2026-11-12 over the pivot ₹1,002.40 on volume +149.8% vs normal; last close ₹1,186.30, +18.3% from the pivot | no | clear uptrend, on top, consolidation |
| Double bottom | 2026-08-11 | Breakout on 2026-09-23 over the pivot ₹894.70 on volume +252.8% vs normal; last close ₹1,186.30, +32.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation |
| Base on top of base | 2026-08-11 | Breakout on 2026-09-23 over the pivot ₹932.60 on volume +252.8% vs normal; last close ₹1,186.30, +27.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, consolidation |
| Cup with handle | 2026-05-05 | Breakout on 2026-08-10 over the pivot ₹743.60 on volume +1339.9% vs normal; last close ₹1,186.30, +59.5% from the pivot | no | clear uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-06-23 | Breakout on 2026-08-10 over the pivot ₹735.00 on volume +1339.9% vs normal; last close ₹1,186.30, +61.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-06-23 | Breakout on 2026-08-10 over the pivot ₹743.60 on volume +1339.9% vs normal; last close ₹1,186.30, +59.5% from the pivot | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |
| Cup with handle | 2025-10-21 | Breakout on 2026-01-14 over the pivot ₹784.25 on volume +108.5% vs normal; last close ₹1,186.30, +51.3% from the pivot | no | vs market, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Flat base | 2025-12-23 | Breakout on 2026-01-14 over the pivot ₹784.25 on volume +108.5% vs normal; last close ₹1,186.30, +51.3% from the pivot | no | clear uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
