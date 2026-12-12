# MBAPL — MADHYA BHARAT AGRO P. LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-10-30 over the pivot ₹174.99 on volume +113.8% vs normal; last close ₹193.38, +10.5% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +10.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MBAPL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 688). Its size segment is the Nifty Microcap 250. Over the last year: the stock +137.6%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-08-22 (7.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.71x the average day of the 10 weeks before them — lighter — week by week 0.78x → 0.90x → 0.46x (mixed), while the price went -0.9%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,000,385 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 785,176 | 0.78x | +1.6% |
| 2026-12-04 | 5 | 902,332 | 0.90x | -1.7% |
| 2026-12-11 | 5 | 455,317 | 0.46x | -0.8% |
| **The 3 weeks** | 14 | 709,211 | **0.71x** | **-0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹193.38 | ₹209.00 | ₹76.56 | 7.5% | ₹184.62 | ₹156.31 | 920,017 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-30 | ₹170.63 |
| top +3% | 2026-09-30 | ₹173.50 |
| 2nd base low | 2026-10-23 | ₹155.50 |
| Pivot | 2026-10-29 | ₹174.99 |
| Breakout | 2026-10-30 | ₹177.11 |
| Last close | 2026-12-11 | ₹193.38 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-24): up 134.4% from ₹74.63 (2025-09-30) to ₹174.94 (2026-08-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 6.2%, 5.6%, 8.6%, 11.6%, 12.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 102.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-09-30 over ₹168.48 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.0% over that pivot, to ₹173.50 on 2026-09-30 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹155.50 is 7.7% under the first base's pivot ₹168.48 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 20 sessions (4.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 4 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-10-30 the stock closed at a 52-week high; the Nifty 500 stood 9.1% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +113.8% against the 50-day average on 2026-10-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹177.11, +1.2% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.4% down from the top, 0.8 months from the start (2026-09-30) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-09-30 to 2026-10-29 — a square box (4–7 weeks, 10.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 105 (first third = 100); +4.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-10-29) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-29: the stock +65.2%, the Nifty 500 -3.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +13.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-16 | Handle forming for 7 sessions; pivot ₹202.00 is 4.5% above the last close ₹193.38 | no | depth, vs market, rounded, base length, upper half, consolidation, rs in base |
| Double bottom | 2026-11-16 | Right side of the W forming for 19 sessions; pivot ₹202.00 is 4.5% above the last close ₹193.38 | no | depth, vs market, base length, second bottom, consolidation, rs in base |
| Base on top of base | 2026-11-08 | Second base forming for 24 sessions; pivot ₹209.00 is 8.1% above the last close ₹193.38 (the same base also meets the flat base rules) | no | market new lows, rs in base |
| Double bottom | 2026-08-24 | Breakout on 2026-09-30 over the pivot ₹168.48 on volume +21.5% vs normal; last close ₹193.38, +14.8% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Flat base | 2026-05-08 | Breakout on 2026-07-01 over the pivot ₹117.00 on volume +132.2% vs normal; last close ₹193.38, +65.3% from the pivot | yes | — |
| Base on top of base | 2026-06-12 | Breakout on 2026-07-01 over the pivot ₹117.00 on volume +132.2% vs normal; last close ₹193.38, +65.3% from the pivot | no | second length, market new lows, consolidation |
| Double bottom | 2026-05-08 | Breakout on 2026-06-12 over the pivot ₹112.20 on volume -11.5% vs normal; last close ₹193.38, +72.4% from the pivot | no | depth, vs market, base length, breakout volume |
| Base on top of base | 2026-04-02 | Breakout on 2026-05-05 over the pivot ₹111.80 on volume +34.4% vs normal; last close ₹193.38, +73.0% from the pivot | no | market new lows, breakout volume |
| Double bottom | 2026-02-17 | Breakout on 2026-04-01 over the pivot ₹96.38 on volume +165.7% vs normal; last close ₹193.38, +100.6% from the pivot | no | depth, base length |
| Base on top of base | 2026-02-16 | Breakout on 2026-04-01 over the pivot ₹97.89 on volume +165.7% vs normal; last close ₹193.38, +97.5% from the pivot (the same base also meets the flat base rules) | yes | — |
| Base on top of base | 2025-10-20 | Breakout on 2026-02-16 over the pivot ₹95.59 on volume +157.0% vs normal; last close ₹193.38, +102.3% from the pivot | no | on top |
| Cup with handle | 2025-10-21 | Breakout on 2026-02-09 over the pivot ₹90.20 on volume +535.7% vs normal; last close ₹193.38, +114.4% from the pivot | no | vs market, upper half, above 10wk, no wedge, handle drop, rs outperform |
| Double bottom | 2025-10-21 | Breakout on 2026-02-09 over the pivot ₹90.20 on volume +535.7% vs normal; last close ₹193.38, +114.4% from the pivot | no | vs market, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
