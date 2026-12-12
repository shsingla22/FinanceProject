# NAVINFLUOR — Navin Fluorine International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-05-25 over the pivot ₹7,229.00 on volume +58.1% vs normal; last close ₹11,410.00, +57.8% from the pivot (the same base also meets the base on top of base and flat base rules).** Qualifies — every core rule passes.

**§11 — the time to sell:** +57.8% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/NAVINFLUOR.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +97.2%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-06-01 (19.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.11x the average day of the 10 weeks before them — about the same — week by week 1.26x → 1.03x → 1.03x (falling), while the price went +13.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (187,842 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 236,342 | 1.26x | +3.8% |
| 2026-12-04 | 5 | 193,913 | 1.03x | +2.3% |
| 2026-12-08 (in progress) | 2 | 192,814 | 1.03x | +6.6% |
| **The 3 weeks** | 11 | 209,142 | **1.11x** | **+13.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹11,410.00 | ₹11,414.00 | ₹5,440.00 | 0.0% | ₹9,457.75 | ₹8,394.75 | 198,946 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-03 | ₹6,280.50 |
| top +6% | 2026-02-09 | ₹6,634.50 |
| 2nd base low | 2026-04-02 | ₹5,666.50 |
| Pivot | 2026-05-21 | ₹7,229.00 |
| Breakout | 2026-05-25 | ₹7,445.50 |
| Last close | 2026-12-08 | ₹11,410.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-11-17): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-11-17): up 94.0% from ₹3,180.00 (2024-12-31) to ₹6,168.50 (2025-11-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 6.8%, 5.9%, 11.2%, 5.2%, 4.3%, 5.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 40.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-06, 2026-04-30, 2026-05-08); 1 such down week(s) (2026-02-13) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-02-03 over ₹6,273.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.8% over that pivot, to ₹6,634.50 on 2026-02-09 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹5,666.50 is 9.7% under the first base's pivot ₹6,273.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 69 sessions (13.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-05-25 the stock closed at a 52-week high; the Nifty 500 stood 4.9% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +58.1% against the 50-day average on 2026-05-25 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹7,445.50, +3.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.6% down from the top, 1.7 months from the start (2026-02-09) to the low (2026-04-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.8 weeks, 2026-02-09 to 2026-05-22 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-06, 2026-03-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 108 (first third = 100); +16.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-05-22) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-05-22: the stock +18.7%, the Nifty 500 -5.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +13.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-06 | Breakout on 2026-11-06 over the pivot ₹8,949.50 on volume +47.9% vs normal; last close ₹11,410.00, +27.5% from the pivot | no | flat depth |
| Double bottom | 2026-09-09 | Breakout on 2026-11-04 over the pivot ₹8,682.50 on volume +36.1% vs normal; last close ₹11,410.00, +31.4% from the pivot | no | depth, base length, breakout volume, three bottoms |
| Ascending base | 2026-03-25 | Breakout on 2026-11-04 over the pivot ₹8,775.50 on volume +36.1% vs normal; last close ₹11,410.00, +30.0% from the pivot | no | three pullbacks, breakout volume |
| Base on top of base | 2026-06-24 | Breakout on 2026-07-20 over the pivot ₹7,810.00 on volume +62.5% vs normal; last close ₹11,410.00, +46.1% from the pivot | no | second length, market new lows, consolidation |
| Base on top of base | 2026-05-25 | Breakout on 2026-06-24 over the pivot ₹7,639.00 on volume -45.1% vs normal; last close ₹11,410.00, +49.4% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Double bottom | 2026-02-10 | Breakout on 2026-04-29 over the pivot ₹6,666.00 on volume +56.5% vs normal; last close ₹11,410.00, +71.2% from the pivot | no | vs market, base length, second bottom |
| Cup with handle | 2025-11-17 | Breakout on 2026-02-03 over the pivot ₹6,273.50 on volume +191.1% vs normal; last close ₹11,410.00, +81.9% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Base on top of base | 2025-11-03 | Breakout on 2026-02-03 over the pivot ₹6,273.50 on volume +191.1% vs normal; last close ₹11,410.00, +81.9% from the pivot (the same base also meets the base on top of base and flat base rules) | no | short advance |
| Double bottom | 2025-11-17 | Breakout on 2025-12-10 over the pivot ₹5,895.00 on volume +89.3% vs normal; last close ₹11,410.00, +93.6% from the pivot | no | depth, vs market, base length, second bottom, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
