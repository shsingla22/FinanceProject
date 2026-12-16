# DYNAMATECH — Dynamatic Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-04-22 over the pivot ₹10,962.50 on volume +292.0% vs normal; last close ₹14,715.00, +34.2% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +34.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/DYNAMATECH.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +52.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-09-14 (20.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.59x the average day of the 10 weeks before them — lighter — week by week 0.70x → 0.55x → 0.46x (falling), while the price went +6.0%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (23,590 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 16,410 | 0.70x | +6.0% |
| 2026-12-11 | 5 | 12,892 | 0.55x | -2.9% |
| 2026-12-15 (in progress) | 2 | 10,772 | 0.46x | +3.0% |
| **The 3 weeks** | 12 | 14,004 | **0.59x** | **+6.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹14,715.00 | ₹14,964.00 | ₹7,673.00 | 1.7% | ₹13,508.60 | ₹12,060.50 | 18,320 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-09 | ₹9,374.00 |
| top +13% | 2026-02-17 | ₹10,254.50 |
| 2nd base low | 2026-03-30 | ₹8,773.00 |
| Pivot | 2026-04-21 | ₹10,962.50 |
| Breakout | 2026-04-22 | ₹11,541.00 |
| Last close | 2026-12-15 | ₹14,715.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-12-26): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-12-26): up 84.4% from ₹5,444.15 (2025-04-07) to ₹10,039.50 (2025-12-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 12.3%, 10.7%, 8.3%, 10.9%, 6.2%, 18.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 40.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-20, 2026-04-24); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-02-09 over ₹9,058.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.2% over that pivot, to ₹10,254.50 on 2026-02-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹8,773.00 is 3.1% under the first base's pivot ₹9,058.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 41 sessions (8.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-04-22 the stock closed at a 52-week high; the Nifty 500 stood 4.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +292.0% against the 50-day average on 2026-04-22 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹11,541.00, +5.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.4% down from the top, 1.3 months from the start (2026-02-17) to the low (2026-03-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.2 weeks, 2026-02-17 to 2026-04-21 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13, 2026-04-02), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 105 (first third = 100); +9.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.5% under its 52-week high (2026-03-06) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-04-21: the stock +38.3%, the Nifty 500 -0.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-30 | Second base forming for 12 sessions; pivot ₹14,964.00 is 1.7% above the last close ₹14,715.00 | no | second length, market new lows, consolidation |
| Base on top of base | 2026-10-14 | Breakout on 2026-11-30 over the pivot ₹14,498.00 on volume +97.0% vs normal; last close ₹14,715.00, +1.5% from the pivot | no | market new lows, consolidation |
| Cup with handle | 2026-10-14 | Breakout on 2026-11-27 over the pivot ₹13,785.00 on volume -20.4% vs normal; last close ₹14,715.00, +6.7% from the pivot | no | vs market, rounded, base length, above 10wk, breakout volume, consolidation, rs in base |
| Base on top of base | 2026-04-27 | Breakout on 2026-09-25 over the pivot ₹12,966.00 on volume +130.1% vs normal; last close ₹14,715.00, +13.5% from the pivot | no | short advance |
| Base on top of base | 2026-08-06 | Breakout on 2026-09-22 over the pivot ₹12,454.00 on volume +214.4% vs normal; last close ₹14,715.00, +18.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Cup with handle | 2026-06-23 | Breakout on 2026-08-06 over the pivot ₹11,149.00 on volume +49.7% vs normal; last close ₹14,715.00, +32.0% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, rs recovery |
| Double bottom | 2026-06-23 | Breakout on 2026-08-06 over the pivot ₹11,149.00 on volume +49.7% vs normal; last close ₹14,715.00, +32.0% from the pivot (another base of the same kind, from 2026-05-08, broke out the same day) | no | clear uptrend, vs market, base length, second bottom, rs recovery |
| Flat base | 2026-06-23 | Breakout on 2026-08-06 over the pivot ₹11,150.00 on volume +49.7% vs normal; last close ₹14,715.00, +32.0% from the pivot | no | clear uptrend, rs recovery |
| Double bottom | 2026-03-05 | Breakout on 2026-04-10 over the pivot ₹10,145.00 on volume -37.6% vs normal; last close ₹14,715.00, +45.0% from the pivot | no | base length, breakout volume, consolidation |
| Cup with handle | 2025-12-26 | Breakout on 2026-02-09 over the pivot ₹9,058.00 on volume +259.5% vs normal; last close ₹14,715.00, +62.5% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation |
| Double bottom | 2025-11-19 | Breakout on 2025-12-22 over the pivot ₹9,773.50 on volume -3.5% vs normal; last close ₹14,715.00, +50.6% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
