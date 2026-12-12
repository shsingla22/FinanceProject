# EICHERMOT — Eicher Motors Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-11 over the pivot ₹7,613.50 on volume +447.2% vs normal; last close ₹8,246.00, +8.3% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +8.3% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/EICHERMOT.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +15.9%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-09-07 (22.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.39x the average day of the 10 weeks before them — heavier — week by week 1.35x → 1.63x → 0.89x (mixed), while the price went +1.6%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (480,586 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 648,787 | 1.35x | -1.3% |
| 2026-12-04 | 5 | 783,375 | 1.63x | +1.2% |
| 2026-12-08 (in progress) | 2 | 426,584 | 0.89x | +1.8% |
| **The 3 weeks** | 11 | 669,563 | **1.39x** | **+1.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹8,246.00 | ₹8,360.00 | ₹6,442.00 | 1.4% | ₹7,638.40 | ₹7,565.85 | 549,388 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-01-05 | ₹7,482.50 |
| top +3% | 2026-01-07 | ₹7,597.00 |
| 2nd base low | 2026-02-02 | ₹6,738.00 |
| Pivot | 2026-01-09 | ₹7,613.50 |
| Breakout | 2026-02-11 | ₹7,771.00 |
| Last close | 2026-12-08 | ₹8,246.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-11-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-11-24): up 56.8% from ₹4,646.00 (2025-02-17) to ₹7,284.50 (2025-11-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.6%; the stock's usual weekly range 4.3%); ranges 3.8%, 3.8%, 6.1%, 5.9%, 8.2%, 13.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 67.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-01-05 over ₹7,382.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.9% over that pivot, to ₹7,597.00 on 2026-01-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹6,738.00 is 8.7% under the first base's pivot ₹7,382.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 24 sessions (4.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-11 the stock closed at a 52-week high; the Nifty 500 stood 1.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +447.2% against the 50-day average on 2026-02-11 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹7,771.00, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.3% down from the top, 0.9 months from the start (2026-01-07) to the low (2026-02-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-01-07 to 2026-02-10 — a square box (4–7 weeks, 11.3% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 97 (first third = 100); -4.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.0% under its 52-week high (2026-01-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-02-10: the stock +28.4%, the Nifty 500 +4.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-17 | Handle forming for 10 sessions; pivot ₹8,360.00 is 1.4% above the last close ₹8,246.00 | no | rounded |
| Base on top of base | 2026-11-25 | Second base forming for 10 sessions; pivot ₹8,360.00 is 1.4% above the last close ₹8,246.00 | no | second length, market new lows, consolidation |
| Base on top of base | 2026-08-03 | Breakout on 2026-11-23 over the pivot ₹8,165.00 on volume +64.7% vs normal; last close ₹8,246.00, +1.0% from the pivot (the same base also meets the ascending base and flat base rules) | no | on top |
| Base on top of base | 2026-06-15 | Breakout on 2026-08-03 over the pivot ₹7,930.00 on volume +56.5% vs normal; last close ₹8,246.00, +4.0% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-06-25 | Breakout on 2026-07-21 over the pivot ₹7,603.00 on volume -24.3% vs normal; last close ₹8,246.00, +8.5% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume, consolidation |
| Double bottom | 2026-06-25 | Breakout on 2026-07-21 over the pivot ₹7,603.00 on volume -24.3% vs normal; last close ₹8,246.00, +8.5% from the pivot | no | depth, vs market, base length, second bottom, breakout volume, consolidation |
| Cup with handle | 2026-02-27 | Breakout on 2026-06-15 over the pivot ₹7,471.50 on volume +31.3% vs normal; last close ₹8,246.00, +10.4% from the pivot | no | upper half, above 10wk, no wedge, breakout volume, rs in base |
| Flat base | 2026-04-10 | Breakout on 2026-06-15 over the pivot ₹7,471.50 on volume +31.3% vs normal; last close ₹8,246.00, +10.4% from the pivot | no | breakout volume |
| Cup with handle | 2026-01-09 | Breakout on 2026-02-11 over the pivot ₹7,328.00 on volume +447.2% vs normal; last close ₹8,246.00, +12.5% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Base on top of base | 2025-11-24 | Breakout on 2026-01-05 over the pivot ₹7,382.50 on volume -12.4% vs normal; last close ₹8,246.00, +11.7% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
