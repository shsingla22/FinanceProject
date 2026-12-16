# RPEL — RAGHAV PRODUCTIVITY ENH L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-04 over the pivot ₹2,050.90 on volume +95.2% vs normal; last close ₹2,096.60, +2.2% from the pivot.** Does not qualify — fails second length, market new lows, consolidation.

**§11:** +2.2% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/RPEL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 663). Its size segment is the Nifty Microcap 250. Over the last year: the stock +122.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-08-08 (2.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹561.30 on 2026-03-30, with the Nifty 500 in a correction, and is +273.5% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.84x the average day of the 10 weeks before them — about the same — week by week 1.11x → 0.71x → 0.47x (falling), while the price went +10.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (107,541 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 119,285 | 1.11x | +8.1% |
| 2026-12-11 | 5 | 76,795 | 0.71x | +3.8% |
| 2026-12-15 (in progress) | 2 | 50,883 | 0.47x | -1.9% |
| **The 3 weeks** | 12 | 90,180 | **0.84x** | **+10.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,096.60 | ₹2,176.70 | ₹561.30 | 3.7% | ₹1,891.73 | ₹1,587.54 | 107,274 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-04 | ₹1,808.80 |
| top +11% | 2026-11-13 | ₹1,987.90 |
| 2nd base low | 2026-11-19 | ₹1,824.40 |
| Pivot | 2026-11-17 | ₹2,050.90 |
| Breakout | 2026-12-04 | ₹2,058.80 |
| Last close | 2026-12-15 | ₹2,096.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-14): the left peak is 0.4% under the year's high ₹1,943.70 (2026-09-04); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-14): up 244.7% from ₹561.30 (2026-03-30) to ₹1,935.00 (2026-10-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 6.3%; the stock's usual weekly range 10.5%); ranges 9.9%, 12.2%, 5.6%, 8.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 46.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-04 over ₹1,795.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.7% over that pivot, to ₹1,987.90 on 2026-11-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,824.40 is 1.6% above the first base's pivot ₹1,795.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-04 the stock closed at a 52-week high; the Nifty 500 stood 1.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +95.2% against the 50-day average on 2026-12-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,058.80, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.2% down from the top, 0.2 months from the start (2026-11-13) to the low (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.8 weeks, 2026-11-13 to 2026-12-03 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 104 (first third = 100); +1.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.3% under its 52-week high (2026-10-01) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-03: the stock +101.1%, the Nifty 500 +7.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-04 | Breakout on 2026-11-13 over the pivot ₹1,935.00 on volume +205.9% vs normal; last close ₹2,096.60, +8.4% from the pivot | no | vs market, base length, second bottom |
| Cup with handle | 2026-10-14 | Breakout on 2026-11-04 over the pivot ₹1,795.00 on volume -51.9% vs normal; last close ₹2,096.60, +16.8% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, breakout volume, consolidation |
| Flat base | 2026-07-16 | Breakout on 2026-08-13 over the pivot ₹1,371.80 on volume +160.2% vs normal; last close ₹2,096.60, +52.8% from the pivot | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
