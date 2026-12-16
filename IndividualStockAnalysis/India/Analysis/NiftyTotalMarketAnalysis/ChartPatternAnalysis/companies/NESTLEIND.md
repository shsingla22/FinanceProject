# NESTLEIND — Nestle India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-30 over the pivot ₹1,515.80 on volume +74.3% vs normal; last close ₹1,288.80, -15.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails prior uptrend, market new lows.

**§11:** -15.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/NESTLEIND.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +6.0%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-08-01 (3.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.63x the average day of the 10 weeks before them — lighter — week by week 0.85x → 0.49x → 0.44x (falling), while the price went -2.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,760,690 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,497,069 | 0.85x | -1.7% |
| 2026-12-11 | 5 | 870,147 | 0.49x | -0.5% |
| 2026-12-15 (in progress) | 2 | 777,594 | 0.44x | +0.1% |
| **The 3 weeks** | 12 | 1,115,939 | **0.63x** | **-2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,288.80 | ₹1,553.00 | ₹1,147.40 | 17.0% | ₹1,265.69 | ₹1,369.78 | 1,742,438 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-04-21 | ₹1,379.90 |
| top +11% | 2026-05-06 | ₹1,490.00 |
| 2nd base low | 2026-06-02 | ₹1,368.10 |
| Pivot | 2026-07-29 | ₹1,515.80 |
| Breakout | 2026-07-30 | ₹1,520.70 |
| Last close | 2026-12-15 | ₹1,288.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-07): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-07): up 26.3% from ₹1,055.00 (2025-03-05) to ₹1,332.70 (2026-01-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.2%; the stock's usual weekly range 3.6%); ranges 3.6%, 5.6%, 2.8%, 3.3%, 6.2%, 6.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 62.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-24, 2026-07-24, 2026-07-31); 1 such down week(s) (2026-05-29) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-04-21 over ₹1,340.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.2% over that pivot, to ₹1,490.00 on 2026-05-06 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,368.10 is 2.1% above the first base's pivot ₹1,340.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 59 sessions (11.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-30 the stock closed at a 52-week high; the Nifty 500 stood 3.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +74.3% against the 50-day average on 2026-07-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,520.70, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.2% down from the top, 0.9 months from the start (2026-05-06) to the low (2026-06-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.8 weeks, 2026-05-06 to 2026-07-29 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-22), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 100 (first third = 100); +0.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-07-29) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-29: the stock +15.1%, the Nifty 500 +1.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-01-05 | Breakout on 2026-04-21 over the pivot ₹1,340.40 on volume +769.4% vs normal; last close ₹1,288.80, -3.8% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, on top |
| Base on top of base | 2025-10-17 | Breakout on 2026-01-05 over the pivot ₹1,311.60 on volume +162.3% vs normal; last close ₹1,288.80, -1.7% from the pivot (the same base also meets the flat base rules) | no | market new lows, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
