# KERNEX — KERNEX MICROSYS(I) LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 37 sessions; pivot ₹1,848.50 is 20.4% above the last close ₹1,535.00.** Does not qualify — fails clear uptrend, flat depth.

![weekly chart with the general market](../charts/KERNEX.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,035). It ranks 1,035 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +39.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,535.00 | ₹2,580.00 | ₹850.00 | 40.5% | ₹1,648.74 | ₹1,843.16 | 124,638 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,848.50 | 2026-11-16 | ₹1,848.50 |
| low −18% | 2026-12-04 | ₹1,519.00 |
| Pivot | 2026-11-16 | ₹1,848.50 |
| Last close | 2026-12-07 | ₹1,535.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.5% under the year's high ₹2,580.00 (2026-08-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 114.0% from ₹850.00 (2026-03-30) to ₹1,818.70 (2026-10-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 7.3%; the stock's usual weekly range 12.1%); ranges 16.1%, 5.4%, 12.8%, 5.7%, 6.6%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 12.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 37 sessions (7.4 weeks) from 2026-10-14 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.8% from the base's high ₹1,848.50 to its low ₹1,519.00 (2026-12-04) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -23.0% from the cup with handle pivot ₹2,362.00 (breakout 2026-08-04) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-06 | Breakout on 2026-08-05 over the pivot ₹2,445.00 on volume -7.3% vs normal; last close ₹1,535.00, -37.2% from the pivot — since fallen below the base's last low | no | flat length, flat depth, breakout volume |
| Cup with handle | 2026-07-06 | Breakout on 2026-08-04 over the pivot ₹2,362.00 on volume -22.4% vs normal; last close ₹1,535.00, -35.0% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume |
| High tight flag | 2026-05-08 | Breakout on 2026-05-29 over the pivot ₹1,626.00 on volume +857.6% vs normal; last close ₹1,535.00, -5.6% from the pivot | no | pole gain, flag volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
