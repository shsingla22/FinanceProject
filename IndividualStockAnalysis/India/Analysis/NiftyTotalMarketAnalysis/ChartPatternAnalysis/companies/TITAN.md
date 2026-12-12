# TITAN — Titan Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-04-08 over the pivot ₹4,378.40 on volume +299.6% vs normal; last close ₹4,828.70, +10.3% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +10.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TITAN.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +24.3%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-09-24 (22.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.33x the average day of the 10 weeks before them — heavier — week by week 1.19x → 1.35x → 1.58x (rising), while the price went +4.5%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (948,680 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,126,698 | 1.19x | +1.2% |
| 2026-12-04 | 5 | 1,279,824 | 1.35x | -2.1% |
| 2026-12-08 (in progress) | 2 | 1,499,692 | 1.58x | +5.5% |
| **The 3 weeks** | 11 | 1,264,118 | **1.33x** | **+4.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,828.70 | ₹5,186.70 | ₹3,751.00 | 6.9% | ₹4,612.54 | ₹4,638.38 | 1,050,360 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-12-26 | ₹3,992.00 |
| top +9% | 2026-01-07 | ₹4,312.10 |
| 2nd base low | 2026-03-23 | ₹3,825.00 |
| Pivot | 2026-02-11 | ₹4,378.40 |
| Breakout | 2026-04-08 | ₹4,492.50 |
| Last close | 2026-12-08 | ₹4,828.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-11-20): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-11-20): up 35.2% from ₹2,925.00 (2025-04-07) to ₹3,956.00 (2025-11-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.2%; the stock's usual weekly range 3.7%); ranges 5.8%, 5.1%, 4.2%, 6.8%, 4.8%, 9.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 79.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-01-09, 2026-02-13, 2026-04-10); 1 such down week(s) (2026-02-01) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2025-12-26 over ₹3,961.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.8% over that pivot, to ₹4,312.10 on 2026-01-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,825.00 is 3.5% under the first base's pivot ₹3,961.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 60 sessions (12.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 13 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-04-08 the stock closed at a 52-week high; the Nifty 500 stood 8.1% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +299.6% against the 50-day average on 2026-04-08 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,492.50, +2.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.3% down from the top, 2.5 months from the start (2026-01-07) to the low (2026-03-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.0 weeks, 2026-01-07 to 2026-04-07 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-02-01, 2026-03-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 104 then 109 (first third = 100); +10.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-04-07) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-04-07: the stock +25.6%, the Nifty 500 -6.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-27 | Handle forming for 19 sessions; pivot ₹5,056.60 is 4.7% above the last close ₹4,828.70 | no | upper half, above 10wk, rs in base |
| Cup with handle | 2026-11-11 | Breakout on 2026-12-08 over the pivot ₹4,806.10 on volume +112.2% vs normal; last close ₹4,828.70, +0.5% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base |
| Base on top of base | 2026-08-11 | Second base forming for 82 sessions; pivot ₹5,186.70 is 7.4% above the last close ₹4,828.70 (the same base also meets the flat base rules) | no | on top, rs in base |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-21 over the pivot ₹4,679.80 on volume -41.8% vs normal; last close ₹4,828.70, +3.2% from the pivot | no | vs market, base length, shakeout, no wedge, breakout volume |
| Base on top of base | 2026-04-08 | Breakout on 2026-07-21 over the pivot ₹4,679.80 on volume -41.8% vs normal; last close ₹4,828.70, +3.2% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Ascending base | 2026-01-07 | Breakout on 2026-07-16 over the pivot ₹4,605.00 on volume -1.6% vs normal; last close ₹4,828.70, +4.9% from the pivot | no | higher lows, breakout volume |
| Base on top of base | 2026-06-19 | Breakout on 2026-07-07 over the pivot ₹4,507.70 on volume +207.0% vs normal; last close ₹4,828.70, +7.1% from the pivot | no | second length, market new lows, consolidation |
| Double bottom | 2026-05-08 | Breakout on 2026-06-16 over the pivot ₹4,289.00 on volume -40.8% vs normal; last close ₹4,828.70, +12.6% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2025-11-19 | Breakout on 2025-12-26 over the pivot ₹3,961.90 on volume +36.6% vs normal; last close ₹4,828.70, +21.9% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
