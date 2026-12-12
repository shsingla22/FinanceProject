# SEDEMAC — SEDEMAC MECHATRONICS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-25 over the pivot ₹3,368.90 on volume +342.7% vs normal; last close ₹3,437.40, +2.0% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +2.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SEDEMAC.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 450). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +136.9%, Nifty 500 +10.2%, Nifty Smallcap 250 +18.5%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-03-11 (0.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.60x the average day of the 10 weeks before them — lighter — week by week 0.64x → 0.65x → 0.42x (mixed), while the price went +11.8%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (224,114 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 143,178 | 0.64x | +5.9% |
| 2026-12-04 | 5 | 145,925 | 0.65x | +2.7% |
| 2026-12-08 (in progress) | 2 | 93,040 | 0.42x | +2.8% |
| **The 3 weeks** | 11 | 135,310 | **0.60x** | **+11.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,437.40 | ₹3,650.00 | ₹1,413.10 | 5.8% | ₹3,197.95 | ₹2,942.82 | 185,366 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-11 | ₹3,096.20 |
| top +12% | 2026-08-17 | ₹3,273.50 |
| 2nd base low | 2026-09-07 | ₹2,794.80 |
| Pivot | 2026-08-21 | ₹3,368.90 |
| Breakout | 2026-09-25 | ₹3,444.90 |
| Last close | 2026-12-08 | ₹3,437.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-24): the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-24): up 110.7% from ₹1,413.10 (2026-03-12) to ₹2,977.70 (2026-06-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 6.0%; the stock's usual weekly range 10.0%); ranges 6.9%, 10.3%, 13.6%, 7.4%, 10.7%, 16.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 51.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-09-25); 1 such down week(s) (2026-09-04) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-11 over ₹2,934.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.6% over that pivot, to ₹3,273.50 on 2026-08-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,794.80 is 4.7% under the first base's pivot ₹2,934.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 28 sessions (5.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-25 the stock closed at a 52-week high; the Nifty 500 stood 6.2% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +342.7% against the 50-day average on 2026-09-25 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,444.90, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.6% down from the top, 0.7 months from the start (2026-08-17) to the low (2026-09-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-08-17 to 2026-09-24 — a square box (4–7 weeks, 14.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 107 (first third = 100); +6.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-24) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-24: the stock +120.7%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-05 | Handle forming for 5 sessions; pivot ₹3,513.10 is 2.2% above the last close ₹3,437.40 | no | vs market, base length, upper half, rs recovery |
| Base on top of base | 2026-09-28 | Second base forming for 49 sessions; pivot ₹3,650.00 is 6.2% above the last close ₹3,437.40 | no | on top, rs recovery |
| Double bottom | 2026-06-24 | Breakout on 2026-08-11 over the pivot ₹2,934.00 on volume +83.8% vs normal; last close ₹3,437.40, +17.2% from the pivot | no | vs market, base length, second bottom |
| Flat base | 2026-06-24 | Breakout on 2026-08-11 over the pivot ₹2,999.00 on volume +83.8% vs normal; last close ₹3,437.40, +14.6% from the pivot | yes | — |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
