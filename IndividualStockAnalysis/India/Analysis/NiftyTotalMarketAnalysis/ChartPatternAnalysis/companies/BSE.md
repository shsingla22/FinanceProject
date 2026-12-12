# BSE — BSE Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-01 over the pivot ₹4,079.90 on volume +2.6% vs normal; last close ₹4,048.00, -0.8% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows, breakout volume, consolidation, rs outperform.

**§11:** -0.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BSE.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +42.4%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-02-03 (9.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.75x the average day of the 10 weeks before them — about the same — week by week 0.88x → 0.76x → 0.47x (falling), while the price went +7.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,567,072 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,039,161 | 0.88x | +4.3% |
| 2026-12-04 | 5 | 3,485,528 | 0.76x | +4.5% |
| 2026-12-08 (in progress) | 2 | 2,138,758 | 0.47x | -1.8% |
| **The 3 weeks** | 11 | 3,441,982 | **0.75x** | **+7.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,048.00 | ₹4,446.80 | ₹2,377.40 | 9.0% | ₹3,702.45 | ₹3,647.72 | 4,450,241 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-28 | ₹3,485.00 |
| top +13% | 2026-11-11 | ₹3,929.30 |
| 2nd base low | 2026-11-20 | ₹3,694.00 |
| Pivot | 2026-11-27 | ₹4,079.90 |
| Breakout | 2026-12-01 | ₹4,080.00 |
| Last close | 2026-12-08 | ₹4,048.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-07): the left peak is 21.9% under the year's high ₹4,446.80 (2026-05-27) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-07): up 71.9% from ₹2,021.50 (2025-09-26) to ₹3,474.50 (2026-09-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 5.1%, 8.2%, 9.0%, 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 99.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-28 over ₹3,474.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.1% over that pivot, to ₹3,929.30 on 2026-11-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,694.00 is 6.3% above the first base's pivot ₹3,474.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 13 sessions (2.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-01 the stock did not close at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +2.6% against the 50-day average on 2026-12-01 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,080.00, +0.0% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.0% down from the top, 0.3 months from the start (2026-11-11) to the low (2026-11-20) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.6 weeks, 2026-11-11 to 2026-11-30 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 103 (first third = 100); +0.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.6% over 13 weeks (2026-05-22 → 2026-08-21) and has improved for 15 weeks since; still 10.3% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-30: the stock -2.3%, the Nifty 500 +7.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-07 | Breakout on 2026-10-28 over the pivot ₹3,474.50 on volume -38.0% vs normal; last close ₹4,048.00, +16.5% from the pivot | no | clear uptrend, breakout volume, rs recovery |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-09 over the pivot ₹3,227.00 on volume +42.4% vs normal; last close ₹4,048.00, +25.4% from the pivot | no | on top |
| Cup with handle | 2026-02-11 | Breakout on 2026-04-08 over the pivot ₹3,009.00 on volume +106.9% vs normal; last close ₹4,048.00, +34.5% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge |
| Flat base | 2025-11-20 | Breakout on 2026-02-09 over the pivot ₹2,960.00 on volume +28.4% vs normal; last close ₹4,048.00, +36.8% from the pivot | no | flat depth, breakout volume |
| Double bottom | 2025-11-20 | Breakout on 2026-01-13 over the pivot ₹2,800.00 on volume +40.2% vs normal; last close ₹4,048.00, +44.6% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
