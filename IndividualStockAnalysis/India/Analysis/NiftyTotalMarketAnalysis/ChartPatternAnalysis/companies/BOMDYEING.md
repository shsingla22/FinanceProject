# BOMDYEING — BOMBAY DYEING & MFG. CO L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹107.95 is 8.2% above the last close ₹99.81.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/BOMDYEING.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,129). It ranks 1,129 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -29.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹99.81 | ₹145.48 | ₹85.12 | 31.4% | ₹98.24 | ₹113.06 | 911,989 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹107.95 | 2026-11-12 | ₹107.95 |
| low −10% | 2026-11-25 | ₹97.66 |
| Pivot | 2026-11-12 | ₹107.95 |
| Last close | 2026-12-07 | ₹99.81 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.8% under the year's high ₹163.00 (2025-11-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.8% from ₹85.12 (2026-10-26) to ₹107.95 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 7.1%, 7.1%, 5.0%, 6.2%, 1.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 12.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.5% from the base's high ₹107.95 to its low ₹97.66 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.5% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -19.1% from the double bottom pivot ₹133.41 (breakout 2026-06-17) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-08 | Breakout on 2026-06-17 over the pivot ₹133.41 on volume -30.4% vs normal; last close ₹99.81, -25.2% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-02-04 | Breakout on 2026-05-04 over the pivot ₹117.58 on volume +3099.0% vs normal; last close ₹99.81, -15.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, shakeout |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
