# CPPLUS — Aditya Infotech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-03-25 over the pivot ₹1,759.00 on volume +128.4% vs normal; last close ₹4,524.60, +157.2% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +157.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/CPPLUS.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +192.6%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-08-05 (1.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.54x the average day of the 10 weeks before them — lighter — week by week 0.49x → 0.48x → 0.79x (mixed), while the price went +12.4%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (354,925 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 172,200 | 0.49x | +7.0% |
| 2026-12-04 | 5 | 170,280 | 0.48x | -2.6% |
| 2026-12-08 (in progress) | 2 | 278,646 | 0.79x | +7.9% |
| **The 3 weeks** | 11 | 190,681 | **0.54x** | **+12.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,524.60 | ₹4,620.00 | ₹1,348.30 | 2.1% | ₹4,127.09 | ₹3,703.87 | 306,505 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-11-07 | ₹1,534.90 |
| top +18% | 2025-11-19 | ₹1,745.10 |
| 2nd base low | 2026-01-19 | ₹1,348.30 |
| Pivot | 2026-03-02 | ₹1,759.00 |
| Breakout | 2026-03-25 | ₹1,809.40 |
| Last close | 2026-12-08 | ₹4,524.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-17): only 29 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-17): only 29 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.8%; the stock's usual weekly range 9.7%); ranges 12.5%, 16.7%, 11.0%, 8.2%, 9.7%, 14.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-01) traded 16.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2025-11-07, 2025-11-14, 2026-02-13, 2026-02-27); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2025-11-07 over ₹1,475.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.3% over that pivot, to ₹1,745.10 on 2025-11-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,348.30 is 8.6% under the first base's pivot ₹1,475.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 87 sessions (17.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 12 new three-month low(s) during the second base (the last on 2026-03-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-03-25 the stock closed at a 52-week high; the Nifty 500 stood 10.9% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +128.4% against the 50-day average on 2026-03-25 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,809.40, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.7% down from the top, 2.0 months from the start (2025-11-19) to the low (2026-01-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.4 weeks, 2025-11-19 to 2026-03-24 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-01-09, 2026-02-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 115 (first third = 100); +13.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.5% under its 52-week high (2026-03-20) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-03-24: the stock +19.2%, the Nifty 500 -10.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +17.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-14 | Breakout on 2026-12-08 over the pivot ₹4,430.00 on volume +47.7% vs normal; last close ₹4,524.60, +2.1% from the pivot | no | vs market, rounded, base length |
| Flat base | 2026-11-06 | Breakout on 2026-12-08 over the pivot ₹4,430.00 on volume +47.7% vs normal; last close ₹4,524.60, +2.1% from the pivot | no | flat length |
| Base on top of base | 2026-10-13 | Second base forming for 39 sessions; pivot ₹4,620.00 is 2.1% above the last close ₹4,524.60 | no | market new lows |
| Base on top of base | 2026-07-16 | Breakout on 2026-10-13 over the pivot ₹4,279.20 on volume +57.6% vs normal; last close ₹4,524.60, +5.7% from the pivot (the same base also meets the flat base rules) | no | on top, three bottoms |
| Double bottom | 2026-08-13 | Breakout on 2026-10-05 over the pivot ₹3,900.00 on volume -3.9% vs normal; last close ₹4,524.60, +16.0% from the pivot | no | vs market, base length, second bottom, breakout volume |
| High tight flag | 2026-06-05 | Breakout on 2026-07-16 over the pivot ₹3,787.00 on volume -36.7% vs normal; last close ₹4,524.60, +19.5% from the pivot (the same base also meets the flat base rules) | no | pole weeks, breakout volume |
| Base on top of base | 2026-03-25 | Breakout on 2026-04-15 over the pivot ₹1,999.00 on volume +35.1% vs normal; last close ₹4,524.60, +126.3% from the pivot | no | second length, market new lows, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
