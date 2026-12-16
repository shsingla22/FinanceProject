# AUROPHARMA — Aurobindo Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-03 over the pivot ₹1,859.90 on volume +73.0% vs normal; last close ₹1,917.10, +3.1% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails second length, market new lows, consolidation.

**§11:** +3.1% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/AUROPHARMA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +64.8%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-07-19 (26.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.22x the average day of the 10 weeks before them — about the same — week by week 1.51x → 1.11x → 0.80x (falling), while the price went +7.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,143,479 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,725,802 | 1.51x | +6.1% |
| 2026-12-11 | 5 | 1,264,935 | 1.11x | -0.0% |
| 2026-12-15 (in progress) | 2 | 911,530 | 0.80x | +0.8% |
| **The 3 weeks** | 12 | 1,398,062 | **1.22x** | **+7.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,917.10 | ₹1,956.40 | ₹1,106.00 | 2.0% | ₹1,785.79 | ₹1,659.95 | 1,240,383 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹1,785.00 |
| top +7% | 2026-11-09 | ₹1,856.10 |
| 2nd base low | 2026-11-19 | ₹1,778.00 |
| Pivot | 2026-11-11 | ₹1,859.90 |
| Breakout | 2026-12-03 | ₹1,878.40 |
| Last close | 2026-12-15 | ₹1,917.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-24): up 63.1% from ₹1,066.80 (2025-10-08) to ₹1,740.00 (2026-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 4.1%, 4.0%, 3.9%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 73.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-05 over ₹1,740.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.7% over that pivot, to ₹1,856.10 on 2026-11-09 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,778.00 is 2.2% above the first base's pivot ₹1,740.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-03 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +73.0% against the 50-day average on 2026-12-03 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,878.40, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 4.2% down from the top, 0.3 months from the start (2026-11-09) to the low (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-09 to 2026-12-02 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 100 (first third = 100); -1.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.7% under its 52-week high (2026-10-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-02: the stock +28.0%, the Nifty 500 +6.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2024-10-09 | Breakout on 2026-11-05 over the pivot ₹1,740.00 on volume +333.2% vs normal; last close ₹1,917.10, +10.2% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, market pullbacks |
| Base on top of base | 2026-08-07 | Breakout on 2026-08-31 over the pivot ₹1,682.40 on volume +110.6% vs normal; last close ₹1,917.10, +14.0% from the pivot | no | second length, market new lows, consolidation |
| Base on top of base | 2026-07-03 | Breakout on 2026-08-07 over the pivot ₹1,636.80 on volume +62.9% vs normal; last close ₹1,917.10, +17.1% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Flat base | 2026-05-21 | Breakout on 2026-06-25 over the pivot ₹1,550.90 on volume +48.7% vs normal; last close ₹1,917.10, +23.6% from the pivot | no | flat length |
| Double bottom | 2026-05-21 | Breakout on 2026-06-19 over the pivot ₹1,496.50 on volume +85.2% vs normal; last close ₹1,917.10, +28.1% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2026-03-11 | Breakout on 2026-04-01 over the pivot ₹1,330.00 on volume +38.8% vs normal; last close ₹1,917.10, +44.1% from the pivot | no | prior uptrend, second length, breakout volume, consolidation |
| Base on top of base | 2025-11-17 | Breakout on 2026-03-10 over the pivot ₹1,270.80 on volume +38.1% vs normal; last close ₹1,917.10, +50.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume |
| Double bottom | 2026-01-07 | Breakout on 2026-02-26 over the pivot ₹1,218.70 on volume +66.9% vs normal; last close ₹1,917.10, +57.3% from the pivot | no | prior uptrend, base length, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
