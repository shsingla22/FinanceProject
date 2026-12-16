# KTKBANK — Karnataka Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-11 over the pivot ₹345.90 on volume +277.1% vs normal; last close ₹312.40, -9.7% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** -9.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/KTKBANK.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +51.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-05-10 (26.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.51x the average day of the 10 weeks before them — lighter — week by week 0.59x → 0.45x → 0.48x (mixed), while the price went -6.8%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,202,782 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,299,002 | 0.59x | -4.1% |
| 2026-12-11 | 5 | 984,515 | 0.45x | -2.6% |
| 2026-12-15 (in progress) | 2 | 1,063,440 | 0.48x | -0.3% |
| **The 3 weeks** | 12 | 1,128,705 | **0.51x** | **-6.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹312.40 | ₹370.80 | ₹175.32 | 15.8% | ₹323.63 | ₹306.80 | 1,975,102 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-27 | ₹285.55 |
| top +19% | 2026-08-20 | ₹337.90 |
| 2nd base low | 2026-10-26 | ₹288.00 |
| Pivot | 2026-09-04 | ₹345.90 |
| Breakout | 2026-11-11 | ₹349.50 |
| Last close | 2026-12-15 | ₹312.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-04): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-04): up 62.8% from ₹169.12 (2025-08-28) to ₹275.30 (2026-05-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 4.1%, 5.6%, 12.7%, 9.0%, 9.3%, 13.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 71.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-08-07, 2026-08-21, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-27 over ₹284.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.6% over that pivot, to ₹337.90 on 2026-08-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹288.00 is 1.1% above the first base's pivot ₹284.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 56 sessions (11.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-11 the stock closed at a 52-week high; the Nifty 500 stood 1.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +277.1% against the 50-day average on 2026-11-11 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹349.50, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.8% down from the top, 2.2 months from the start (2026-08-20) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.2 weeks, 2026-08-20 to 2026-11-09 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 105 then 98 (first third = 100); +0.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 6.2% under its 52-week high (2026-10-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-09: the stock +31.9%, the Nifty 500 +3.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-17 | Second base forming for 20 sessions; pivot ₹370.80 is 18.7% above the last close ₹312.40 (the same base also meets the flat base rules) | no | on top, market new lows, consolidation, rs in base, rs recovery |
| Double bottom | 2026-09-04 | Breakout on 2026-11-11 over the pivot ₹343.05 on volume +277.1% vs normal; last close ₹312.40, -8.9% from the pivot | no | depth, vs market, base length, second bottom, upper half, above 10wk, handle drop |
| Flat base | 2026-05-04 | Breakout on 2026-07-27 over the pivot ₹284.90 on volume +43.5% vs normal; last close ₹312.40, +9.7% from the pivot | no | flat depth |
| Base on top of base | 2026-03-11 | Breakout on 2026-04-08 over the pivot ₹238.95 on volume +98.8% vs normal; last close ₹312.40, +30.7% from the pivot | no | second length, consolidation |
| Base on top of base | 2025-11-25 | Breakout on 2026-03-11 over the pivot ₹224.03 on volume +245.1% vs normal; last close ₹312.40, +39.4% from the pivot | no | clear uptrend, prior uptrend |
| Cup with handle | 2026-01-02 | Breakout on 2026-03-05 over the pivot ₹209.70 on volume +237.8% vs normal; last close ₹312.40, +49.0% from the pivot | no | vs market, base length |
| Base on top of base | 2026-02-09 | Breakout on 2026-03-05 over the pivot ₹209.70 on volume +237.8% vs normal; last close ₹312.40, +49.0% from the pivot | no | second length, market new lows, consolidation |
| Double bottom | 2026-01-02 | Breakout on 2026-02-04 over the pivot ₹194.50 on volume -41.8% vs normal; last close ₹312.40, +60.6% from the pivot | no | vs market, base length, second bottom, breakout volume, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
