# SSWL — STEEL STRIPS WHEELS LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-29 over the pivot ₹394.30 on volume +64.0% vs normal; last close ₹432.00, +9.6% from the pivot.** Does not qualify — fails second length.

![weekly chart with the general market](../charts/SSWL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 768). It ranks 768 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +122.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹432.00 | ₹588.80 | ₹169.00 | 26.6% | ₹479.31 | ₹352.38 | 2,402,252 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-01 | ₹357.25 |
| top +18% | 2026-09-07 | ₹383.80 |
| 2nd base low | 2026-09-16 | ₹326.00 |
| Pivot | 2026-09-25 | ₹394.30 |
| Breakout | 2026-09-29 | ₹400.65 |
| Last close | 2026-12-07 | ₹432.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-03): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-03): up 94.3% from ₹169.00 (2026-03-30) to ₹328.40 (2026-08-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 6.3%, 14.2%, 9.6%, 11.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 91.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-09-01 over ₹324.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.5% over that pivot, to ₹383.80 on 2026-09-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹326.00 is 0.6% above the first base's pivot ₹324.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 3 new three-month low(s) during the second base (the last on 2026-09-28) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-29 the stock closed at a 52-week high; the Nifty 500 stood 8.3% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +64.0% against the 50-day average on 2026-09-29 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹400.65, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-03 | Breakout on 2026-09-01 over the pivot ₹324.00 on volume +2155.0% vs normal; last close ₹432.00, +33.3% from the pivot | no | vs market, base length, second bottom |
| Flat base | 2026-08-03 | Breakout on 2026-09-01 over the pivot ₹328.40 on volume +2155.0% vs normal; last close ₹432.00, +31.5% from the pivot | no | flat length |
| Base on top of base | 2026-06-09 | Breakout on 2026-07-01 over the pivot ₹242.49 on volume +416.3% vs normal; last close ₹432.00, +78.2% from the pivot | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-04-17 | Breakout on 2026-06-04 over the pivot ₹220.08 on volume +458.9% vs normal; last close ₹432.00, +96.3% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Flat base | 2026-04-17 | Breakout on 2026-06-04 over the pivot ₹223.70 on volume +458.9% vs normal; last close ₹432.00, +93.1% from the pivot | no | clear uptrend |
| Double bottom | 2025-09-17 | Breakout on 2026-02-09 over the pivot ₹219.20 on volume -30.4% vs normal; last close ₹432.00, +97.1% from the pivot | no | vs market, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
