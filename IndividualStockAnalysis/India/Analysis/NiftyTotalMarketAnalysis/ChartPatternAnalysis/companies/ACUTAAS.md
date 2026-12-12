# ACUTAAS — Acutaas Chemicals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-03 over the pivot ₹4,165.50 on volume -10.0% vs normal; last close ₹4,295.20, +3.1% from the pivot.** Does not qualify — fails market new lows, breakout volume.

**§11:** +3.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ACUTAAS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +146.4%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-09-14 (5.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.80x the average day of the 10 weeks before them — about the same — week by week 0.77x → 0.77x → 0.94x (mixed), while the price went +12.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (633,853 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 488,635 | 0.77x | +6.3% |
| 2026-12-04 | 5 | 486,836 | 0.77x | +2.6% |
| 2026-12-08 (in progress) | 2 | 592,787 | 0.94x | +2.8% |
| **The 3 weeks** | 11 | 506,754 | **0.80x** | **+12.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,295.20 | ₹4,377.00 | ₹1,570.00 | 1.9% | ₹3,785.75 | ₹3,449.53 | 647,786 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-27 | ₹3,793.30 |
| top +15% | 2026-10-29 | ₹4,032.20 |
| 2nd base low | 2026-11-06 | ₹3,704.90 |
| Pivot | 2026-11-30 | ₹4,165.50 |
| Breakout | 2026-12-03 | ₹4,190.00 |
| Last close | 2026-12-08 | ₹4,295.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-06): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-06): up 253.2% from ₹1,059.00 (2025-06-26) to ₹3,740.00 (2026-07-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 22.4%, 8.7%, 8.6%, 8.6%, 10.2%, 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 48.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-27 over ₹3,509.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.9% over that pivot, to ₹4,032.20 on 2026-10-29 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,704.90 is 5.6% above the first base's pivot ₹3,509.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 24 sessions (4.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-03 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -10.0% against the 50-day average on 2026-12-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,190.00, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.1% down from the top, 0.3 months from the start (2026-10-29) to the low (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-10-29 to 2026-12-02 — a square box (4–7 weeks, 8.1% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 98 (first third = 100); -6.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 6.0% under its 52-week high (2026-10-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-02: the stock +36.1%, the Nifty 500 +6.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +17.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-06 | Breakout on 2026-10-27 over the pivot ₹3,509.90 on volume +1254.2% vs normal; last close ₹4,295.20, +22.4% from the pivot (another base of the same kind, from 2026-09-21, broke out the same day) | no | vs market |
| Flat base | 2026-07-06 | Breakout on 2026-10-27 over the pivot ₹3,740.00 on volume +1254.2% vs normal; last close ₹4,295.20, +14.8% from the pivot | no | flat depth |
| Base on top of base | 2026-02-03 | Breakout on 2026-02-18 over the pivot ₹2,120.00 on volume +54.1% vs normal; last close ₹4,295.20, +102.6% from the pivot | no | second length, market new lows, consolidation |
| Flat base | 2025-11-24 | Breakout on 2026-01-29 over the pivot ₹1,902.00 on volume +302.5% vs normal; last close ₹4,295.20, +125.8% from the pivot | no | flat depth |
| Double bottom | 2025-11-24 | Breakout on 2026-01-28 over the pivot ₹1,807.80 on volume +332.9% vs normal; last close ₹4,295.20, +137.6% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
