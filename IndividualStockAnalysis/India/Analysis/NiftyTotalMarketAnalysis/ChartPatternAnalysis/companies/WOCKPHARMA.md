# WOCKPHARMA — Wockhardt Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-01 over the pivot ₹2,360.00 on volume +257.3% vs normal; last close ₹2,339.20, -0.9% from the pivot.** Does not qualify — fails on top.

**§11:** -0.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/WOCKPHARMA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +77.0%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-02-23 (26.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.66x the average day of the 10 weeks before them — heavier — week by week 1.34x → 2.28x → 0.91x (mixed), while the price went +4.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (898,792 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,203,693 | 1.34x | +7.1% |
| 2026-12-11 | 5 | 2,048,112 | 2.28x | -2.9% |
| 2026-12-15 (in progress) | 2 | 814,960 | 0.91x | +0.2% |
| **The 3 weeks** | 12 | 1,490,746 | **1.66x** | **+4.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,339.20 | ₹2,596.00 | ₹1,086.70 | 9.9% | ₹2,119.64 | ₹2,034.63 | 952,871 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-04 | ₹2,088.70 |
| top +14% | 2026-09-23 | ₹2,360.00 |
| 2nd base low | 2026-10-23 | ₹1,772.00 |
| Pivot | 2026-09-23 | ₹2,360.00 |
| Breakout | 2026-12-01 | ₹2,445.20 |
| Last close | 2026-12-15 | ₹2,339.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-01): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-01): up 122.9% from ₹1,086.70 (2026-03-23) to ₹2,422.30 (2026-06-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 9.5%, 11.4%, 5.5%, 10.6%, 10.1%, 9.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 53.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04, 2026-09-11, 2026-09-25); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-09-04 over ₹2,067.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.1% over that pivot, to ₹2,360.00 on 2026-09-23 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,772.00 is 14.3% under the first base's pivot ₹2,067.70 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 46 sessions (9.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-01 the stock closed at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +257.3% against the 50-day average on 2026-12-01 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,445.20, +3.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.9% down from the top, 1.0 months from the start (2026-09-23) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.2 weeks, 2026-09-23 to 2026-11-30 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 99 (first third = 100); -5.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.1% over 4 weeks (2026-09-25 → 2026-10-23) and has improved for 6 weeks since; still 5.7% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-30: the stock +13.4%, the Nifty 500 +7.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +12.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-06-01 | Breakout on 2026-09-23 over the pivot ₹2,272.90 on volume +321.6% vs normal; last close ₹2,339.20, +2.9% from the pivot | no | vs market, upper half, above 10wk, handle drop |
| Ascending base | 2026-06-18 | Breakout on 2026-09-07 over the pivot ₹2,120.00 on volume +457.5% vs normal; last close ₹2,339.20, +10.3% from the pivot | no | clear uptrend, market pullbacks, three bottoms |
| Double bottom | 2026-08-04 | Breakout on 2026-09-04 over the pivot ₹2,045.00 on volume +434.0% vs normal; last close ₹2,339.20, +14.4% from the pivot (another base of the same kind, from 2026-06-01, broke out the same day) | no | clear uptrend, depth, vs market, base length |
| Flat base | 2026-08-04 | Breakout on 2026-09-04 over the pivot ₹2,067.70 on volume +434.0% vs normal; last close ₹2,339.20, +13.1% from the pivot | no | clear uptrend, flat length |
| Flat base | 2026-05-06 | Breakout on 2026-05-29 over the pivot ₹1,789.00 on volume +653.6% vs normal; last close ₹2,339.20, +30.8% from the pivot | no | clear uptrend, flat length, flat depth, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
