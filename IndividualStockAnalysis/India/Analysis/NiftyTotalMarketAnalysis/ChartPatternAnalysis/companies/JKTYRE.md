# JKTYRE — JK Tyre & Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-03 over the pivot ₹528.95 on volume +50.4% vs normal; last close ₹378.70, -28.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** -28.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/JKTYRE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -15.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-03-19 (19.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.88x the average day of the 10 weeks before them — about the same — week by week 0.95x → 0.84x → 0.82x (falling), while the price went +3.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (618,429 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 586,109 | 0.95x | +3.7% |
| 2026-12-11 | 5 | 522,278 | 0.84x | +2.1% |
| 2026-12-15 (in progress) | 2 | 505,574 | 0.82x | -2.0% |
| **The 3 weeks** | 12 | 546,090 | **0.88x** | **+3.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹378.70 | ₹611.90 | ₹296.75 | 38.1% | ₹355.05 | ₹371.92 | 599,942 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-12-19 | ₹485.75 |
| top +9% | 2025-12-23 | ₹522.05 |
| 2nd base low | 2026-01-12 | ₹482.60 |
| Pivot | 2026-01-22 | ₹528.95 |
| Breakout | 2026-02-03 | ₹534.25 |
| Last close | 2026-12-15 | ₹378.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-11-13): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-11-13): up 95.9% from ₹243.00 (2025-03-03) to ₹476.00 (2025-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 6.1%, 5.2%, 6.1%, 7.9%, 5.8%, 9.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-16) traded 45.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2025-12-19 over ₹476.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.5% over that pivot, to ₹522.05 on 2025-12-23 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹482.60 is 1.2% above the first base's pivot ₹476.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 28 sessions (5.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-03 the stock closed at a 52-week high; the Nifty 500 stood 2.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +50.4% against the 50-day average on 2026-02-03 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹534.25, +1.0% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.6% down from the top, 0.7 months from the start (2025-12-23) to the low (2026-01-12) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2025-12-23 to 2026-02-02 — a square box (4–7 weeks, 7.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2025-12-26, 2026-01-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 106 (first third = 100); +9.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-02-02) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-02-02: the stock +53.5%, the Nifty 500 -0.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2025-11-04 | Breakout on 2025-12-19 over the pivot ₹476.90 on volume +353.4% vs normal; last close ₹378.70, -20.6% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
