# GENESYS — GENESYS INTL CORPN LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹199.55 is 21.2% above the last close ₹164.60.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/GENESYS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,196). It ranks 1,196 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -42.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹164.60 | ₹323.23 | ₹132.03 | 49.1% | ₹192.12 | ₹212.44 | 554,090 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹199.55 | 2026-11-12 | ₹199.55 |
| low −20% | 2026-11-27 | ₹159.95 |
| Pivot | 2026-11-12 | ₹199.55 |
| Last close | 2026-12-07 | ₹164.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 41.8% under the year's high ₹342.67 (2025-11-14) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 51.1% from ₹132.03 (2026-05-18) to ₹199.55 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 8.4%; the stock's usual weekly range 14.1%); ranges 7.0%, 11.9%, 8.9%, 8.7%, 3.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 19.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 19.8% from the base's high ₹199.55 to its low ₹159.95 (2026-11-27) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -16.1% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +2.1% from the double bottom pivot ₹195.39 (breakout 2026-06-10) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-17 | Breakout on 2026-09-08 over the pivot ₹257.10 on volume +703.2% vs normal; last close ₹164.60, -36.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, short advance, on top, market new lows |
| Double bottom | 2026-06-22 | Breakout on 2026-08-26 over the pivot ₹234.85 on volume +2460.2% vs normal; last close ₹164.60, -29.9% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Double bottom | 2026-02-10 | Breakout on 2026-06-10 over the pivot ₹195.39 on volume +1888.9% vs normal; last close ₹164.60, -15.8% from the pivot | no | clear uptrend, prior uptrend, vs market, middle |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
