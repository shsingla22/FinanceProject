# CCL — CCL Products (I) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-03-20 over the pivot ₹1,074.40 on volume +180.7% vs normal; last close ₹972.60, -9.5% from the pivot (the same base also meets the flat base rules) (another base of the same kind, from 2026-02-24, broke out the same day).** Qualifies — every core rule passes.

**§11:** -9.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/CCL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -0.3%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-06-07 (22.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.03x the average day of the 10 weeks before them — about the same — week by week 1.60x → 0.68x → 0.48x (falling), while the price went +5.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (223,307 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 357,214 | 1.60x | +6.4% |
| 2026-12-11 | 5 | 151,885 | 0.68x | -0.3% |
| 2026-12-15 (in progress) | 2 | 106,102 | 0.48x | -0.6% |
| **The 3 weeks** | 12 | 229,808 | **1.03x** | **+5.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹972.60 | ₹1,242.20 | ₹885.70 | 21.7% | ₹961.61 | ₹1,065.67 | 230,479 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-11-06 | ₹973.10 |
| top +16% | 2025-11-10 | ₹1,074.40 |
| 2nd base low | 2026-01-09 | ₹904.00 |
| Pivot | 2025-11-10 | ₹1,074.40 |
| Breakout | 2026-03-20 | ₹1,087.60 |
| Last close | 2026-12-15 | ₹972.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-03): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-03): up 83.2% from ₹525.00 (2025-04-07) to ₹962.00 (2025-09-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 7.7%, 6.5%, 7.2%, 7.5%, 8.0%, 7.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-01) traded 43.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2025-11-07, 2025-11-14, 2026-02-06, 2026-02-27); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2025-11-06 over ₹924.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +16.3% over that pivot, to ₹1,074.40 on 2025-11-10 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹904.00 is 2.2% under the first base's pivot ₹924.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 91 sessions (18.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 11 new three-month low(s) during the second base (the last on 2026-03-19) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-03-20 the stock closed at a 52-week high; the Nifty 500 stood 11.5% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +180.7% against the 50-day average on 2026-03-20 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,087.60, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.9% down from the top, 2.0 months from the start (2025-11-10) to the low (2026-01-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.2 weeks, 2025-11-10 to 2026-03-19 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2025-12-05, 2025-12-26), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 108 (first third = 100); +10.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-03-19) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-03-19: the stock +12.8%, the Nifty 500 -9.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +15.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-15 | Handle forming for 6 sessions; pivot ₹1,018.00 is 4.7% above the last close ₹972.60 | no | clear uptrend, vs market, rounded, base length, upper half, rs recovery, rs outperform |
| Double bottom | 2026-10-15 | Right side of the W forming for 42 sessions; pivot ₹1,018.00 is 4.7% above the last close ₹972.60 | no | clear uptrend, vs market, base length, second bottom, upper half, rs recovery, rs outperform |
| Flat base | 2026-11-12 | Flat base forming for 23 sessions; pivot ₹1,018.00 is 4.7% above the last close ₹972.60 | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-08 over the pivot ₹1,144.00 on volume +1980.3% vs normal; last close ₹972.60, -15.0% from the pivot | no | vs market, base length |
| Base on top of base | 2026-04-07 | Breakout on 2026-05-07 over the pivot ₹1,198.00 on volume +61.9% vs normal; last close ₹972.60, -18.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-02-23 | Breakout on 2026-03-20 over the pivot ₹1,066.50 on volume +180.7% vs normal; last close ₹972.60, -8.8% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, shakeout, upper half, consolidation |
| Double bottom | 2025-11-10 | Breakout on 2026-02-24 over the pivot ₹1,035.00 on volume +117.8% vs normal; last close ₹972.60, -6.0% from the pivot | no | vs market, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
