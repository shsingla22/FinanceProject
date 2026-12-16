# PCJEWELLER — PC Jeweller Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-10-16 over the pivot ₹15.50 on volume +328.3% vs normal; last close ₹13.32, -14.1% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, on top, second length, consolidation.

**§11:** -14.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PCJEWELLER.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +20.3%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2012-12-27 (14.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.71x the average day of the 10 weeks before them — lighter — week by week 0.50x → 0.85x → 0.86x (rising), while the price went -6.0%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (583,890,339 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 290,419,949 | 0.50x | +7.0% |
| 2026-12-11 | 5 | 499,192,022 | 0.85x | -8.6% |
| 2026-12-15 (in progress) | 2 | 500,060,200 | 0.86x | -3.9% |
| **The 3 weeks** | 12 | 412,348,355 | **0.71x** | **-6.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹13.32 | ₹20.10 | ₹7.47 | 33.7% | ₹15.17 | ₹12.20 | 569,644,169 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-23 | ₹14.47 |
| top +3% | 2026-09-23 | ₹14.86 |
| 2nd base low | 2026-10-01 | ₹12.56 |
| Pivot | 2026-10-12 | ₹15.50 |
| Breakout | 2026-10-16 | ₹16.28 |
| Last close | 2026-12-15 | ₹13.32 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-17): the left peak is 21.7% under the year's high ₹19.65 (2025-07-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-17): up 49.6% from ₹10.28 (2025-03-03) to ₹15.38 (2025-09-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 16.4%, 16.2%, 14.5%, 20.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 46.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-09-23 over ₹14.44 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.9% over that pivot, to ₹14.86 on 2026-09-23 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹12.56 is 13.0% under the first base's pivot ₹14.44 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-10-08) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-10-16 the stock closed at a 52-week high; the Nifty 500 stood 7.6% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +328.3% against the 50-day average on 2026-10-16 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹16.28, +5.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.5% down from the top, 0.3 months from the start (2026-09-23) to the low (2026-10-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-09-23 to 2026-10-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 112 then 108 (first third = 100); +4.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.8% under its 52-week high (2026-10-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-15: the stock +53.7%, the Nifty 500 -1.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +27.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-09-17 | Breakout on 2026-09-23 over the pivot ₹14.44 on volume +122.2% vs normal; last close ₹13.32, -7.8% from the pivot | no | clear uptrend, saucer shallow, vs market, handle drop, wide loose |
| Base on top of base | 2026-09-07 | Breakout on 2026-09-23 over the pivot ₹14.44 on volume +122.2% vs normal; last close ₹13.32, -7.8% from the pivot | no | clear uptrend, short advance, second length, consolidation |
| Cup with handle | 2026-07-03 | Breakout on 2026-08-24 over the pivot ₹10.95 on volume +175.2% vs normal; last close ₹13.32, +21.6% from the pivot | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop, heavy selling, rs recovery |
| Double bottom | 2026-07-03 | Breakout on 2026-08-24 over the pivot ₹10.57 on volume +175.2% vs normal; last close ₹13.32, +26.0% from the pivot | no | clear uptrend, vs market, base length, upper half, heavy selling, rs recovery |
| Flat base | 2026-05-29 | Breakout on 2026-08-24 over the pivot ₹11.00 on volume +175.2% vs normal; last close ₹13.32, +21.1% from the pivot | no | clear uptrend, flat depth, heavy selling, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
