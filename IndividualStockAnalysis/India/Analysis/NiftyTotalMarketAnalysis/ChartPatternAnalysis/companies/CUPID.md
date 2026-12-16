# CUPID — Cupid Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹393.00 on volume +69.6% vs normal; last close ₹442.25, +12.5% from the pivot.** Does not qualify — fails second length, market new lows, consolidation.

**§11:** +12.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/CUPID.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +464.7%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-09-16 (10.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.96x the average day of the 10 weeks before them — about the same — week by week 0.89x → 0.81x → 1.47x (mixed), while the price went +13.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (21,910,459 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 19,602,295 | 0.89x | +12.9% |
| 2026-12-11 | 5 | 17,818,856 | 0.81x | +5.8% |
| 2026-12-15 (in progress) | 2 | 32,122,534 | 1.47x | -4.9% |
| **The 3 weeks** | 12 | 20,945,902 | **0.96x** | **+13.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹442.25 | ₹475.00 | ₹67.42 | 6.9% | ₹380.77 | ₹285.43 | 18,244,864 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-11 | ₹354.00 |
| top +10% | 2026-11-12 | ₹389.00 |
| 2nd base low | 2026-11-17 | ₹351.85 |
| Pivot | 2026-11-13 | ₹393.00 |
| Breakout | 2026-11-30 | ₹419.95 |
| Last close | 2026-12-15 | ₹442.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-12): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-12): up 782.3% from ₹41.82 (2025-10-08) to ₹368.95 (2026-10-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 6.8%; the stock's usual weekly range 11.4%); ranges 15.2%, 8.1%, 8.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 68.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-11 over ₹352.85 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.2% over that pivot, to ₹389.00 on 2026-11-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹351.85 is 0.3% under the first base's pivot ₹352.85 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +69.6% against the 50-day average on 2026-11-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹419.95, +6.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.6% down from the top, 0.2 months from the start (2026-11-12) to the low (2026-11-17) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.2 weeks, 2026-11-12 to 2026-11-27 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 102 (first third = 100); +2.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.9% under its 52-week high (2026-10-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-27: the stock +202.2%, the Nifty 500 +4.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-12 | Breakout on 2026-11-12 over the pivot ₹368.95 on volume +176.1% vs normal; last close ₹442.25, +19.9% from the pivot | no | flat length, flat depth, consolidation |
| Cup with handle | 2026-10-12 | Breakout on 2026-11-11 over the pivot ₹352.85 on volume -52.0% vs normal; last close ₹442.25, +25.3% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume, consolidation, rs in base |
| High tight flag | 2026-08-14 | Breakout on 2026-09-30 over the pivot ₹299.00 on volume +154.2% vs normal; last close ₹442.25, +47.9% from the pivot | no | pole weeks |
| High tight flag | 2026-07-08 | Breakout on 2026-07-28 over the pivot ₹226.00 on volume +39.0% vs normal; last close ₹442.25, +95.7% from the pivot | no | flag volume, breakout volume |
| Flat base | 2026-05-08 | Breakout on 2026-06-05 over the pivot ₹135.00 on volume -3.9% vs normal; last close ₹442.25, +227.6% from the pivot | no | flat length, flat depth, breakout volume, consolidation |
| Cup with handle | 2026-01-02 | Breakout on 2026-04-17 over the pivot ₹96.60 on volume +68.8% vs normal; last close ₹442.25, +357.8% from the pivot | no | vs market, rounded, handle length, upper half, above 10wk, no wedge, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
