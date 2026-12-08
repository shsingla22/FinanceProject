# FCL — FINEOTEX CHEMICAL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-07 over the pivot ₹52.21 on volume +219.0% vs normal; last close ₹45.32, -13.2% from the pivot — since fallen below the base's last low.** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/FCL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 701). Its size segment is the Nifty Microcap 250. Over the last year: the stock +82.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹45.32 | ₹62.40 | ₹19.10 | 27.4% | ₹49.83 | ₹46.48 | 21,004,131 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-19 | ₹44.98 |
| top +14% | 2026-08-24 | ₹51.38 |
| 2nd base low | 2026-08-25 | ₹47.20 |
| Pivot | 2026-08-31 | ₹52.21 |
| Breakout | 2026-09-07 | ₹56.66 |
| Last close | 2026-12-07 | ₹45.32 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-23): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-23): up 147.0% from ₹19.10 (2026-03-30) to ₹47.18 (2026-06-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 8.4%, 8.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 86.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-19 over ₹44.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.3% over that pivot, to ₹51.38 on 2026-08-24 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹47.20 is 5.0% above the first base's pivot ₹44.95 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-07 the stock closed at a 52-week high; the Nifty 500 stood 3.9% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +219.0% against the 50-day average on 2026-09-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹56.66, +8.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-06-23 | Breakout on 2026-08-21 over the pivot ₹47.18 on volume +177.5% vs normal; last close ₹45.32, -3.9% from the pivot | no | flag depth |
| Cup with handle | 2026-06-23 | Breakout on 2026-08-19 over the pivot ₹44.95 on volume +92.2% vs normal; last close ₹45.32, +0.8% from the pivot | no | vs market, base length, shakeout, no wedge |
| Flat base | 2026-07-24 | Breakout on 2026-08-19 over the pivot ₹44.95 on volume +92.2% vs normal; last close ₹45.32, +0.8% from the pivot | no | flat length, flat depth, sideways |
| Double bottom | 2025-12-26 | Breakout on 2026-05-07 over the pivot ₹25.92 on volume +412.8% vs normal; last close ₹45.32, +74.8% from the pivot | no | clear uptrend, prior uptrend, vs market |
| Cup with handle | 2026-02-18 | Breakout on 2026-05-06 over the pivot ₹24.30 on volume +1115.9% vs normal; last close ₹45.32, +86.5% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, shakeout |
| Flat base | 2026-04-13 | Breakout on 2026-05-06 over the pivot ₹24.30 on volume +1115.9% vs normal; last close ₹45.32, +86.5% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
