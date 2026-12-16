# UNIONBANK — Union Bank of India

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-17 over the pivot ₹184.00 on volume +87.9% vs normal; last close ₹205.60, +11.7% from the pivot.** Qualifies — every core rule passes.

**§11:** +11.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/UNIONBANK.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +36.7%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-09-24 (24.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.29x the average day of the 10 weeks before them — heavier — week by week 1.39x → 1.09x → 1.58x (mixed), while the price went -2.6%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (14,626,605 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 20,286,237 | 1.39x | -1.0% |
| 2026-12-11 | 5 | 15,872,744 | 1.09x | +2.1% |
| 2026-12-15 (in progress) | 2 | 23,040,092 | 1.58x | -3.6% |
| **The 3 weeks** | 12 | 18,906,258 | **1.29x** | **-2.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹205.60 | ₹219.72 | ₹145.87 | 6.4% | ₹198.40 | ₹182.68 | 16,654,973 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-01-05 | ₹162.36 |
| top +13% | 2026-01-14 | ₹180.69 |
| 2nd base low | 2026-02-02 | ₹165.11 |
| Pivot | 2026-02-16 | ₹184.00 |
| Breakout | 2026-02-17 | ₹188.89 |
| Last close | 2026-12-15 | ₹205.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-07-02): the left peak is 1.7% under the year's high ₹158.65 (2025-06-03); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-07-02): up 54.6% from ₹100.81 (2025-01-13) to ₹155.90 (2025-07-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 12.8%, 5.8%, 9.4%, 10.1%, 3.5%, 10.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-06) traded 61.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-01-09, 2026-01-16); 1 such down week(s) (2026-02-01) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-01-05 over ₹160.15 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.8% over that pivot, to ₹180.69 on 2026-01-14 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹165.11 is 3.1% above the first base's pivot ₹160.15 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 23 sessions (4.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-17 the stock closed at a 52-week high; the Nifty 500 stood 2.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +87.9% against the 50-day average on 2026-02-17 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹188.89, +2.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.6% down from the top, 0.6 months from the start (2026-01-14) to the low (2026-02-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-01-14 to 2026-02-16 — a square box (4–7 weeks, 8.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 102 (first third = 100); +4.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-02-16) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-02-16: the stock +34.9%, the Nifty 500 +3.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +12.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-20 | Second base forming for 17 sessions; pivot ₹219.72 is 6.9% above the last close ₹205.60 (the same base also meets the ascending base and flat base rules) | no | short advance, second length, market new lows, consolidation, rs in base |
| Base on top of base | 2026-08-12 | Breakout on 2026-11-09 over the pivot ₹192.33 on volume +90.0% vs normal; last close ₹205.60, +6.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Cup with handle | 2026-08-26 | Breakout on 2026-10-29 over the pivot ₹186.00 on volume +85.4% vs normal; last close ₹205.60, +10.5% from the pivot | no | rounded, base length, shakeout, upper half, above 10wk |
| Double bottom | 2026-08-26 | Breakout on 2026-10-21 over the pivot ₹180.72 on volume +99.7% vs normal; last close ₹205.60, +13.8% from the pivot | no | base length, second bottom, rs recovery, rs outperform |
| Cup with handle | 2026-06-18 | Breakout on 2026-08-06 over the pivot ₹179.40 on volume +23.7% vs normal; last close ₹205.60, +14.6% from the pivot | no | clear uptrend, vs market, rounded, base length, above 10wk, no wedge, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-04-22 | Breakout on 2026-08-06 over the pivot ₹179.40 on volume +23.7% vs normal; last close ₹205.60, +14.6% from the pivot | no | vs market, upper half, above 10wk, no wedge, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-06-18 | Breakout on 2026-08-06 over the pivot ₹179.40 on volume +23.7% vs normal; last close ₹205.60, +14.6% from the pivot | no | clear uptrend, breakout volume, rs recovery, rs outperform |
| Ascending base | 2025-08-21 | Breakout on 2026-04-08 over the pivot ₹180.69 on volume +12.6% vs normal; last close ₹205.60, +13.8% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, breakout volume |
| Cup with handle | 2025-07-02 | Breakout on 2026-01-05 over the pivot ₹160.15 on volume +145.6% vs normal; last close ₹205.60, +28.4% from the pivot | no | vs market, above 10wk, no wedge, rs outperform |
| Base on top of base | 2025-11-12 | Breakout on 2026-01-05 over the pivot ₹160.15 on volume +145.6% vs normal; last close ₹205.60, +28.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
