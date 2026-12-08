# KIRLOSIND — KIRLOSKAR INDUSTRIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 21 sessions; pivot ₹3,678.00 is 11.0% above the last close ₹3,314.40.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/KIRLOSIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 936). It ranks 936 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -4.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,314.40 | ₹4,574.80 | ₹2,463.00 | 27.6% | ₹3,316.29 | ₹3,548.32 | 5,369 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹3,678.00 | 2026-11-06 | ₹3,678.00 |
| low −14% | 2026-11-25 | ₹3,156.20 |
| Pivot | 2026-11-06 | ₹3,678.00 |
| Last close | 2026-12-07 | ₹3,314.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.6% under the year's high ₹4,574.80 (2026-06-23) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.3% from ₹2,463.00 (2026-03-30) to ₹3,678.00 (2026-11-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 16.0%, 7.3%, 5.0%, 4.7%, 6.8%, 2.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 52.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-06 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.2% from the base's high ₹3,678.00 to its low ₹3,156.20 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +8.2% from the cup with handle pivot ₹3,399.80 (breakout 2026-05-19) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-19 | Breakout on 2026-06-17 over the pivot ₹3,545.00 on volume +2330.6% vs normal; last close ₹3,314.40, -6.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-19 over the pivot ₹3,399.80 on volume +2561.0% vs normal; last close ₹3,314.40, -2.5% from the pivot | no | clear uptrend, prior uptrend, rounded, above 10wk, handle drop |
| Flat base | 2026-04-21 | Breakout on 2026-05-19 over the pivot ₹3,399.80 on volume +2561.0% vs normal; last close ₹3,314.40, -2.5% from the pivot | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
