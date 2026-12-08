# NILKAMAL — NILKAMAL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹2,280.00 is 16.2% above the last close ₹1,962.70.** Does not qualify — fails flat length, flat depth, sideways.

![weekly chart with the general market](../charts/NILKAMAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,040). It ranks 1,040 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +39.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,962.70 | ₹2,280.00 | ₹1,050.50 | 13.9% | ₹1,942.78 | ₹1,737.23 | 43,376 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,280.00 | 2026-11-16 | ₹2,280.00 |
| low −16% | 2026-11-30 | ₹1,904.10 |
| Pivot | 2026-11-16 | ₹2,280.00 |
| Last close | 2026-12-07 | ₹1,962.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 117.0% from ₹1,050.50 (2026-03-30) to ₹2,280.00 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 9.6%, 9.9%, 8.3%, 3.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 26.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.5% from the base's high ₹2,280.00 to its low ₹1,904.10 (2026-11-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -12.6% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +72.7% from the double bottom pivot ₹1,320.00 (breakout 2026-07-14) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-28 | Breakout on 2026-08-19 over the pivot ₹1,983.50 on volume +1093.1% vs normal; last close ₹1,962.70, -1.0% from the pivot | no | clear uptrend, flat length, flat depth |
| Flat base | 2026-04-28 | Breakout on 2026-07-17 over the pivot ₹1,409.00 on volume +4563.8% vs normal; last close ₹1,962.70, +39.3% from the pivot | no | clear uptrend |
| Double bottom | 2026-05-14 | Breakout on 2026-07-14 over the pivot ₹1,320.00 on volume +235.1% vs normal; last close ₹1,962.70, +48.7% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom |
| Flat base | 2025-12-24 | Breakout on 2026-02-05 over the pivot ₹1,474.00 on volume +1034.2% vs normal; last close ₹1,962.70, +33.2% from the pivot | no | clear uptrend, prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
