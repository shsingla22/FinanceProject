# SOUTHBANK — South Indian Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-10-15 over the pivot ₹50.68 on volume +604.5% vs normal; last close ₹56.74, +12.0% from the pivot (the same base also meets the base on top of base and flat base rules).** Qualifies — every core rule passes.

**§11:** +12.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SOUTHBANK.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +42.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-12-08 (28.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.85x the average day of the 10 weeks before them — about the same — week by week 0.69x → 0.90x → 1.01x (rising), while the price went -3.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (19,909,581 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 13,831,616 | 0.69x | -0.9% |
| 2026-12-04 | 5 | 18,000,440 | 0.90x | -5.4% |
| 2026-12-08 (in progress) | 2 | 20,056,150 | 1.01x | +3.2% |
| **The 3 weeks** | 11 | 16,858,270 | **0.85x** | **-3.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹56.74 | ₹62.57 | ₹33.38 | 9.3% | ₹55.58 | ₹49.08 | 19,638,098 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-03 | ₹43.60 |
| top +9% | 2026-06-12 | ₹47.50 |
| 2nd base low | 2026-07-08 | ₹43.01 |
| Pivot | 2026-09-25 | ₹50.68 |
| Breakout | 2026-10-15 | ₹51.48 |
| Last close | 2026-12-08 | ₹56.74 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-07): the left peak is 7.4% under the year's high ₹46.84 (2026-01-22); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-07): up 82.3% from ₹23.80 (2025-05-09) to ₹43.38 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 5.4%, 7.3%, 11.7%, 7.1%, 5.4%, 9.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 115.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-12, 2026-09-25, 2026-10-16); 1 such down week(s) (2026-07-10) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-06-03 over ₹43.38 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.5% over that pivot, to ₹47.50 on 2026-06-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹43.01 is 0.9% under the first base's pivot ₹43.38 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 86 sessions (17.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 7 new three-month low(s) during the second base (the last on 2026-10-08) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-10-15 the stock closed at a 52-week high; the Nifty 500 stood 8.0% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +604.5% against the 50-day average on 2026-10-15 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹51.48, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.5% down from the top, 0.9 months from the start (2026-06-12) to the low (2026-07-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.2 weeks, 2026-06-12 to 2026-10-14 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-06-12, 2026-07-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 107 (first third = 100); +9.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-10-14) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-14: the stock +29.5%, the Nifty 500 -0.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-11 | Second base forming for 19 sessions; pivot ₹62.57 is 10.3% above the last close ₹56.74 (the same base also meets the flat base rules) | no | short advance, second length, market new lows, consolidation, rs in base |
| Cup with handle | 2026-07-07 | Breakout on 2026-09-24 over the pivot ₹48.44 on volume +450.3% vs normal; last close ₹56.74, +17.1% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-07-07 | Breakout on 2026-09-24 over the pivot ₹48.44 on volume +450.3% vs normal; last close ₹56.74, +17.1% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk |
| Flat base | 2026-05-07 | Breakout on 2026-06-03 over the pivot ₹43.38 on volume +97.7% vs normal; last close ₹56.74, +30.8% from the pivot | no | flat length, consolidation |
| Double bottom | 2025-11-20 | Breakout on 2026-01-06 over the pivot ₹41.06 on volume +205.3% vs normal; last close ₹56.74, +38.2% from the pivot | no | depth, vs market, base length, three bottoms |
| Base on top of base | 2025-11-19 | Breakout on 2026-01-06 over the pivot ₹41.65 on volume +205.3% vs normal; last close ₹56.74, +36.2% from the pivot (the same base also meets the flat base rules) | no | market new lows, three bottoms |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
