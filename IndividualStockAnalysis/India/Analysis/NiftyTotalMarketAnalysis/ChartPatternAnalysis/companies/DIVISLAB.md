# DIVISLAB — Divi's Laboratories Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹11,824.00 on volume +38.9% vs normal; last close ₹12,920.00, +9.3% from the pivot.** Does not qualify — fails short advance, second length, market new lows, breakout volume, consolidation.

**§11:** +9.3% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/DIVISLAB.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +105.3%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-03-12 (23.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.86x the average day of the 10 weeks before them — about the same — week by week 1.07x → 0.74x → 0.62x (falling), while the price went +11.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (722,731 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 772,565 | 1.07x | +11.1% |
| 2026-12-11 | 5 | 537,498 | 0.74x | -0.9% |
| 2026-12-15 (in progress) | 2 | 450,500 | 0.62x | +1.6% |
| **The 3 weeks** | 12 | 620,943 | **0.86x** | **+11.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹12,920.00 | ₹12,990.00 | ₹5,647.50 | 0.5% | ₹11,163.60 | ₹9,058.63 | 736,367 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-30 | ₹9,780.00 |
| top +21% | 2026-11-09 | ₹11,824.00 |
| 2nd base low | 2026-11-16 | ₹10,954.00 |
| Pivot | 2026-11-09 | ₹11,824.00 |
| Breakout | 2026-11-30 | ₹12,158.50 |
| Last close | 2026-12-15 | ₹12,920.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-24): up 72.8% from ₹5,636.50 (2025-09-29) to ₹9,740.00 (2026-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.9%; the stock's usual weekly range 4.9%); ranges 6.6%, 5.3%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 80.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-30 over ₹9,740.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +21.4% over that pivot, to ₹11,824.00 on 2026-11-09 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹10,954.00 is 12.5% above the first base's pivot ₹9,740.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 13 sessions (2.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +38.9% against the 50-day average on 2026-11-30 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹12,158.50, +2.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.4% down from the top, 0.2 months from the start (2026-11-09) to the low (2026-11-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.6 weeks, 2026-11-09 to 2026-11-27 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 100 (first third = 100); +0.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-11-27) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-27: the stock +70.1%, the Nifty 500 +4.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +17.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-24 | Breakout on 2026-10-30 over the pivot ₹9,740.00 on volume +90.6% vs normal; last close ₹12,920.00, +32.6% from the pivot | no | flat length |
| Base on top of base | 2026-07-15 | Breakout on 2026-07-29 over the pivot ₹7,479.00 on volume +172.6% vs normal; last close ₹12,920.00, +72.8% from the pivot | no | prior uptrend, second length, market new lows, consolidation |
| Base on top of base | 2026-05-14 | Breakout on 2026-07-14 over the pivot ₹6,968.00 on volume +197.0% vs normal; last close ₹12,920.00, +85.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2025-07-08 | Breakout on 2026-05-14 over the pivot ₹6,904.50 on volume +40.2% vs normal; last close ₹12,920.00, +87.1% from the pivot | no | vs market, base length |
| Double bottom | 2025-11-06 | Breakout on 2026-05-13 over the pivot ₹6,793.00 on volume +68.2% vs normal; last close ₹12,920.00, +90.2% from the pivot | no | vs market, second bottom, handle length, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2026-01-07 | Breakout on 2026-05-13 over the pivot ₹6,793.00 on volume +68.2% vs normal; last close ₹12,920.00, +90.2% from the pivot | no | flat depth |
| Double bottom | 2026-02-11 | Breakout on 2026-05-04 over the pivot ₹6,564.50 on volume +24.2% vs normal; last close ₹12,920.00, +96.8% from the pivot | no | clear uptrend, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
