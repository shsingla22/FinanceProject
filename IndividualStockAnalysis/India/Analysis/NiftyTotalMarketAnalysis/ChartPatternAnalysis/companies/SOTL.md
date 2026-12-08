# SOTL — SAVITA OIL TECHNOLO. LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-23 over the pivot ₹639.15 on volume +849.2% vs normal; last close ₹594.40, -7.0% from the pivot.** Does not qualify — fails clear uptrend, short advance, market new lows.

![weekly chart with the general market](../charts/SOTL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 847). It ranks 847 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +58.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹594.40 | ₹860.40 | ₹285.80 | 30.9% | ₹652.03 | ₹634.92 | 239,748 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-03 | ₹514.60 |
| top +28% | 2026-06-04 | ₹599.00 |
| 2nd base low | 2026-06-29 | ₹496.35 |
| Pivot | 2026-07-06 | ₹639.15 |
| Breakout | 2026-07-23 | ₹645.10 |
| Last close | 2026-12-07 | ₹594.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-08-07): the left peak is 24.6% under the year's high ₹633.90 (2024-08-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-08-07): up 39.2% from ₹343.25 (2025-04-07) to ₹477.65 (2025-08-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 8.5%, 16.4%, 8.2%, 16.9%, 8.8%, 16.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 14.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05, 2026-07-24); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-06-03 over ₹467.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +28.0% over that pivot, to ₹599.00 on 2026-06-04 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹496.35 is 6.1% above the first base's pivot ₹467.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 34 sessions (6.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-23 the stock closed at a 52-week high; the Nifty 500 stood 4.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +849.2% against the 50-day average on 2026-07-23 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹645.10, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-08-07 | Breakout on 2026-06-03 over the pivot ₹467.90 on volume +3918.4% vs normal; last close ₹594.40, +27.0% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, handle drop |
| Double bottom | 2026-05-06 | Breakout on 2026-06-03 over the pivot ₹450.35 on volume +3918.4% vs normal; last close ₹594.40, +32.0% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-05-06 | Breakout on 2026-06-03 over the pivot ₹467.90 on volume +3918.4% vs normal; last close ₹594.40, +27.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, short advance, second length, market new lows |
| Cup with handle | 2026-02-26 | Breakout on 2026-05-04 over the pivot ₹378.35 on volume +70.4% vs normal; last close ₹594.40, +57.1% from the pivot | no | clear uptrend, prior uptrend, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
