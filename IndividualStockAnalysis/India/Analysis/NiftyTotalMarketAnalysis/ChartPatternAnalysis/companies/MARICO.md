# MARICO — Marico Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-05-06 over the pivot ₹813.50 on volume +181.1% vs normal; last close ₹955.00, +17.4% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +17.4% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MARICO.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +30.7%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-05-01 (30.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.05x the average day of the 10 weeks before them — about the same — week by week 1.30x → 0.93x → 0.76x (falling), while the price went +3.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,209,475 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,861,917 | 1.30x | +0.8% |
| 2026-12-11 | 5 | 2,059,669 | 0.93x | +2.5% |
| 2026-12-15 (in progress) | 2 | 1,675,434 | 0.76x | +0.2% |
| **The 3 weeks** | 12 | 2,329,900 | **1.05x** | **+3.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹955.00 | ₹960.90 | ₹708.30 | 0.6% | ₹882.16 | ₹846.36 | 2,392,785 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-18 | ₹795.95 |
| top +4% | 2026-02-24 | ₹813.50 |
| 2nd base low | 2026-03-23 | ₹723.55 |
| Pivot | 2026-02-24 | ₹813.50 |
| Breakout | 2026-05-06 | ₹814.80 |
| Last close | 2026-12-15 | ₹955.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-06): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-06): up 35.0% from ₹577.85 (2025-03-04) to ₹780.00 (2026-01-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.4%; the stock's usual weekly range 3.9%); ranges 5.1%, 4.3%, 3.2%, 4.2%, 3.7%, 9.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-20) traded 87.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-02-18 over ₹780.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.3% over that pivot, to ₹813.50 on 2026-02-24 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹723.55 is 7.2% under the first base's pivot ₹780.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 45 sessions (9.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-05-06 the stock closed at a 52-week high; the Nifty 500 stood 4.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +181.1% against the 50-day average on 2026-05-06 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹814.80, +0.2% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.1% down from the top, 0.9 months from the start (2026-02-24) to the low (2026-03-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.0 weeks, 2026-02-24 to 2026-05-05 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 100 (first third = 100); +4.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.7% under its 52-week high (2026-04-02) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-05-05: the stock +12.1%, the Nifty 500 -4.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-28 | Breakout on 2026-11-04 over the pivot ₹889.10 on volume +216.6% vs normal; last close ₹955.00, +7.4% from the pivot (the same base also meets the ascending base and flat base rules) | no | prior uptrend, on top |
| Double bottom | 2026-07-30 | Breakout on 2026-11-03 over the pivot ₹814.00 on volume +754.7% vs normal; last close ₹955.00, +17.3% from the pivot | no | prior uptrend, upper half, above 10wk |
| Base on top of base | 2026-07-02 | Breakout on 2026-07-28 over the pivot ₹873.00 on volume +39.2% vs normal; last close ₹955.00, +9.4% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-05-06 | Breakout on 2026-07-01 over the pivot ₹848.80 on volume +14.2% vs normal; last close ₹955.00, +12.5% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Cup with handle | 2026-02-24 | Breakout on 2026-04-22 over the pivot ₹772.00 on volume -13.0% vs normal; last close ₹955.00, +23.7% from the pivot | no | depth, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-02-24 | Breakout on 2026-04-22 over the pivot ₹772.00 on volume -13.0% vs normal; last close ₹955.00, +23.7% from the pivot | no | depth, base length, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Base on top of base | 2026-01-06 | Breakout on 2026-02-18 over the pivot ₹780.00 on volume +51.1% vs normal; last close ₹955.00, +22.4% from the pivot (the same base also meets the flat base rules) | yes | — |
| Base on top of base | 2025-11-17 | Breakout on 2026-01-05 over the pivot ₹765.30 on volume +74.7% vs normal; last close ₹955.00, +24.8% from the pivot (the same base also meets the flat base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
