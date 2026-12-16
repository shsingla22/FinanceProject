# WELSPUNLIV — Welspun Living Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-20 over the pivot ₹267.50 on volume +194.8% vs normal; last close ₹291.10, +8.8% from the pivot.** Does not qualify — fails second length, market new lows, consolidation.

**§11:** +8.8% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/WELSPUNLIV.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +120.8%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-12-04 (23.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.56x the average day of the 10 weeks before them — lighter — week by week 0.53x → 0.25x → 1.41x (mixed), while the price went +2.0%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (8,464,443 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 4,445,430 | 0.53x | -0.6% |
| 2026-12-11 | 5 | 2,105,215 | 0.25x | -0.1% |
| 2026-12-15 (in progress) | 2 | 11,927,374 | 1.41x | +2.7% |
| **The 3 weeks** | 12 | 4,717,331 | **0.56x** | **+2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹291.10 | ₹302.85 | ₹107.10 | 3.9% | ₹256.37 | ₹205.29 | 7,811,624 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-03 | ₹253.09 |
| top +9% | 2026-11-04 | ₹267.42 |
| 2nd base low | 2026-11-06 | ₹239.88 |
| Pivot | 2026-11-17 | ₹267.50 |
| Breakout | 2026-11-20 | ₹268.78 |
| Last close | 2026-12-15 | ₹291.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-07): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-07): up 129.2% from ₹107.10 (2026-03-30) to ₹245.50 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 17.7%, 5.9%, 11.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 23.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-03 over ₹245.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.9% over that pivot, to ₹267.42 on 2026-11-04 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹239.88 is 2.3% under the first base's pivot ₹245.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-20 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +194.8% against the 50-day average on 2026-11-20 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹268.78, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.3% down from the top, 0.1 months from the start (2026-11-04) to the low (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-11-04 to 2026-11-19 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 99 (first third = 100); -1.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.2% under its 52-week high (2026-10-01) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-19: the stock +78.7%, the Nifty 500 +5.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-07 | Breakout on 2026-11-03 over the pivot ₹245.50 on volume +588.5% vs normal; last close ₹291.10, +18.6% from the pivot | no | flat length, flat depth, consolidation |
| Base on top of base | 2026-09-07 | Breakout on 2026-09-22 over the pivot ₹218.20 on volume -9.8% vs normal; last close ₹291.10, +33.4% from the pivot | no | short advance, second length, breakout volume, consolidation |
| Flat base | 2026-07-13 | Breakout on 2026-08-20 over the pivot ₹182.90 on volume +283.2% vs normal; last close ₹291.10, +59.2% from the pivot | no | flat depth |
| Double bottom | 2026-07-13 | Breakout on 2026-08-18 over the pivot ₹168.63 on volume +1110.6% vs normal; last close ₹291.10, +72.6% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2026-05-21 | Breakout on 2026-06-18 over the pivot ₹147.49 on volume +1324.1% vs normal; last close ₹291.10, +97.4% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation |
| Flat base | 2026-04-22 | Breakout on 2026-05-15 over the pivot ₹139.00 on volume +520.0% vs normal; last close ₹291.10, +109.4% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
