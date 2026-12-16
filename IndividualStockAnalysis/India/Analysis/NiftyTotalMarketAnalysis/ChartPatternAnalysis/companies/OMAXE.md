# OMAXE — OMAXE LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-26 over the pivot ₹108.61 on volume +380.4% vs normal; last close ₹90.09, -17.1% from the pivot.** Does not qualify — fails clear uptrend, on top, market new lows, consolidation.

**§11:** -17.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/OMAXE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,156). It ranks 1,156 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +39.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-08-09 (19.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.63x the average day of the 10 weeks before them — lighter — week by week 0.71x → 0.60x → 0.51x (falling), while the price went -4.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (417,781 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 296,987 | 0.71x | -0.7% |
| 2026-12-11 | 5 | 249,171 | 0.60x | -0.7% |
| 2026-12-15 (in progress) | 2 | 213,124 | 0.51x | -3.1% |
| **The 3 weeks** | 12 | 263,086 | **0.63x** | **-4.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹90.09 | ₹138.89 | ₹62.50 | 35.1% | ₹97.52 | ₹97.31 | 326,755 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-14 | ₹97.52 |
| top +4% | 2026-07-14 | ₹98.37 |
| 2nd base low | 2026-08-12 | ₹80.80 |
| Pivot | 2026-08-14 | ₹108.61 |
| Breakout | 2026-08-26 | ₹109.37 |
| Last close | 2026-12-15 | ₹90.09 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-08): the left peak is 17.4% under the year's high ₹113.40 (2025-06-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-08): up 49.9% from ₹62.50 (2025-12-09) to ₹93.70 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 10.7%, 8.1%, 8.6%, 28.1%, 11.0%, 27.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 12.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-28); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-14 over ₹94.77 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.8% over that pivot, to ₹98.37 on 2026-07-14 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹80.80 is 14.7% under the first base's pivot ₹94.77 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 31 sessions (6.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-26 the stock closed at a 52-week high; the Nifty 500 stood 2.2% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +380.4% against the 50-day average on 2026-08-26 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹109.37, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.9% down from the top, 1.0 months from the start (2026-07-14) to the low (2026-08-12) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.2 weeks, 2026-07-14 to 2026-08-25 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-31), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 112 (first third = 100); +5.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.2% under its 52-week high (2026-08-21) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-25: the stock +26.8%, the Nifty 500 -0.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-15 | Breakout on 2026-08-13 over the pivot ₹91.77 on volume +908.8% vs normal; last close ₹90.09, -1.8% from the pivot | no | vs market, base length, second bottom, consolidation, rs in base |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-14 over the pivot ₹94.77 on volume +274.4% vs normal; last close ₹90.09, -4.9% from the pivot | no | clear uptrend, vs market, base length, shakeout, no wedge |
| Double bottom | 2025-12-29 | Breakout on 2026-05-08 over the pivot ₹89.00 on volume +254.2% vs normal; last close ₹90.09, +1.2% from the pivot (another base of the same kind, from 2025-08-29, broke out the same day) | no | clear uptrend, vs market, upper half, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
