# AXISBANK — Axis Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-01-30 over the pivot ₹1,369.40 on volume +146.9% vs normal; last close ₹1,462.30, +6.8% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +6.8% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/AXISBANK.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +14.6%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-11-16 (28.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.90x the average day of the 10 weeks before them — about the same — week by week 1.13x → 0.78x → 0.62x (falling), while the price went +6.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (7,605,363 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 8,611,453 | 1.13x | +4.6% |
| 2026-12-11 | 5 | 5,903,308 | 0.78x | +1.7% |
| 2026-12-15 (in progress) | 2 | 4,700,816 | 0.62x | -0.4% |
| **The 3 weeks** | 12 | 6,831,287 | **0.90x** | **+6.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,462.30 | ₹1,481.00 | ₹1,150.30 | 1.3% | ₹1,356.91 | ₹1,303.71 | 7,687,889 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-11-20 | ₹1,285.20 |
| top +1% | 2025-11-20 | ₹1,287.30 |
| 2nd base low | 2025-12-16 | ₹1,216.90 |
| Pivot | 2026-01-28 | ₹1,369.40 |
| Breakout | 2026-01-30 | ₹1,370.40 |
| Last close | 2026-12-15 | ₹1,462.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-10-23): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-10-23): up 36.7% from ₹933.50 (2025-01-27) to ₹1,276.10 (2025-10-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.3%; the stock's usual weekly range 3.9%); ranges 1.4%, 5.0%, 2.7%, 4.3%, 6.3%, 7.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-26) traded 35.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-01); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2025-11-20 over ₹1,276.10 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +0.9% over that pivot, to ₹1,287.30 on 2025-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,216.90 is 4.6% under the first base's pivot ₹1,276.10 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 48 sessions (9.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 4 new three-month low(s) during the second base (the last on 2026-01-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-01-30 the stock closed at a 52-week high; the Nifty 500 stood 4.2% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +146.9% against the 50-day average on 2026-01-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,370.40, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.5% down from the top, 0.9 months from the start (2025-11-20) to the low (2025-12-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.6 weeks, 2025-11-20 to 2026-01-29 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2025-12-19), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 105 (first third = 100); +9.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-01-29) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-01-29: the stock +25.6%, the Nifty 500 +0.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +13.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-20 | Breakout on 2026-12-11 over the pivot ₹1,462.70 on volume +20.3% vs normal; last close ₹1,462.30, -0.0% from the pivot | no | second length, market new lows, breakout volume, consolidation, rs outperform |
| Double bottom | 2026-02-03 | Breakout on 2026-11-20 over the pivot ₹1,400.10 on volume +223.8% vs normal; last close ₹1,462.30, +4.4% from the pivot | no | base length, second bottom |
| Base on top of base | 2026-06-24 | Breakout on 2026-11-20 over the pivot ₹1,400.10 on volume +223.8% vs normal; last close ₹1,462.30, +4.4% from the pivot | no | on top |
| Cup with handle | 2026-06-25 | Breakout on 2026-11-06 over the pivot ₹1,293.80 on volume +60.0% vs normal; last close ₹1,462.30, +13.0% from the pivot | no | vs market, upper half, above 10wk, rs outperform |
| Double bottom | 2026-06-25 | Breakout on 2026-11-06 over the pivot ₹1,293.80 on volume +60.0% vs normal; last close ₹1,462.30, +13.0% from the pivot | no | vs market, upper half, above 10wk, rs outperform |
| Flat base | 2026-08-31 | Breakout on 2026-11-06 over the pivot ₹1,300.00 on volume +60.0% vs normal; last close ₹1,462.30, +12.5% from the pivot | no | prior uptrend, rs outperform |
| Cup with handle | 2026-04-22 | Breakout on 2026-06-24 over the pivot ₹1,378.00 on volume +14.9% vs normal; last close ₹1,462.30, +6.1% from the pivot | no | vs market, base length, shakeout, no wedge, breakout volume |
| Base on top of base | 2026-05-25 | Breakout on 2026-06-12 over the pivot ₹1,339.50 on volume +5.5% vs normal; last close ₹1,462.30, +9.2% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-04-22 | Breakout on 2026-05-25 over the pivot ₹1,308.10 on volume -28.9% vs normal; last close ₹1,462.30, +11.8% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
