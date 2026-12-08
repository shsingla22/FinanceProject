# HATHWAY — HATHWAY CABLE & DATACOM

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹9.66 is 5.0% above the last close ₹9.20.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/HATHWAY.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,230). It ranks 1,230 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -28.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹9.20 | ₹13.19 | ₹8.76 | 30.2% | ₹9.35 | ₹10.26 | 3,490,306 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹9.66 | 2026-11-11 | ₹9.66 |
| low −7% | 2026-11-26 | ₹9.02 |
| Pivot | 2026-11-11 | ₹9.66 |
| Last close | 2026-12-07 | ₹9.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.9% under the year's high ₹13.78 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.3% from ₹8.76 (2026-03-30) to ₹9.66 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 5 tight week(s) of the last 5 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 3.5%, 3.3%, 3.1%, 3.2%, 2.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 29.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 6.6% from the base's high ₹9.66 to its low ₹9.02 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 6.6% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -14.1% from the double bottom pivot ₹11.25 (breakout 2026-06-18) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-04-17 | Breakout on 2026-06-19 over the pivot ₹11.98 on volume +1030.0% vs normal; last close ₹9.20, -23.2% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |
| Double bottom | 2026-04-17 | Breakout on 2026-06-18 over the pivot ₹11.25 on volume +247.8% vs normal; last close ₹9.20, -18.2% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
