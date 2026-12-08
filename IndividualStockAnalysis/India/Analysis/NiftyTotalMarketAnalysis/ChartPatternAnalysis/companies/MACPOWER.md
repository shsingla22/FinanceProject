# MACPOWER — MACPOWER CNC MACHINES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-18 over the pivot ₹2,050.00 on volume +379.2% vs normal; last close ₹2,626.20, +28.1% from the pivot.** Does not qualify — fails flat length, flat depth.

![weekly chart with the general market](../charts/MACPOWER.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,166). It ranks 1,166 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +163.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,626.20 | ₹2,645.00 | ₹790.00 | 0.7% | ₹2,147.01 | ₹1,739.92 | 60,185 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,050.00 | 2026-08-25 | ₹2,050.00 |
| low −16% | 2026-09-16 | ₹1,732.20 |
| Pivot | 2026-08-25 | ₹2,050.00 |
| Breakout | 2026-09-18 | ₹2,104.50 |
| Last close | 2026-12-07 | ₹2,626.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 169.4% from ₹761.00 (2025-11-10) to ₹2,050.00 (2026-08-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 6.5%; the stock's usual weekly range 10.8%); ranges 11.8%, 11.0%, 8.6%, 19.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 48.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-08-25 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 15.5% from the base's high ₹2,050.00 to its low ₹1,732.20 (2026-09-16) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +115.6% from the double bottom pivot ₹951.00 (breakout 2026-02-27) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +379.2% against the 50-day average on 2026-09-18 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,104.50, +2.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-06 | Breakout on 2026-07-30 over the pivot ₹1,470.00 on volume +311.8% vs normal; last close ₹2,626.20, +78.7% from the pivot | no | flat length |
| Double bottom | 2025-12-30 | Breakout on 2026-02-27 over the pivot ₹951.00 on volume -6.2% vs normal; last close ₹2,626.20, +176.2% from the pivot | no | clear uptrend, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
