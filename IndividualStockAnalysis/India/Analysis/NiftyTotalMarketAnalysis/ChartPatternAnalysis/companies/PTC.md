# PTC — PTC India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 43 sessions; pivot ₹158.70 is 16.6% above the last close ₹136.11.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, sideways.

![weekly chart with the general market](../charts/PTC.png)

**The market around it.** It ranks 875 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -12.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹136.11 | ₹229.51 | ₹131.50 | 40.7% | ₹139.55 | ₹160.93 | 1,345,055 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹158.70 | 2026-10-06 | ₹158.70 |
| low −17% | 2026-10-26 | ₹131.50 |
| Pivot | 2026-10-06 | ₹158.70 |
| Last close | 2026-12-07 | ₹136.11 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.9% under the year's high ₹229.51 (2026-05-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 6.1% from ₹149.59 (2026-01-21) to ₹158.70 (2026-10-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 5.4%, 3.4%, 3.2%, 2.9%, 4.0%, 1.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 43 sessions (8.6 weeks) from 2026-10-06 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.1% from the base's high ₹158.70 to its low ₹131.50 (2026-10-26) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.8% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -19.7% from the cup with handle pivot ₹197.75 (breakout 2026-04-28) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-16 | Breakout on 2026-08-05 over the pivot ₹197.30 on volume +1641.8% vs normal; last close ₹136.11, -31.0% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, sideways |
| Cup with handle | 2026-02-11 | Breakout on 2026-04-28 over the pivot ₹197.75 on volume +295.7% vs normal; last close ₹136.11, -31.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-28 over the pivot ₹197.75 on volume +295.7% vs normal; last close ₹136.11, -31.2% from the pivot — since fallen below the base's last low | no | clear uptrend, on top |
| Flat base | 2025-10-29 | Breakout on 2026-01-28 over the pivot ₹173.74 on volume +198.4% vs normal; last close ₹136.11, -21.7% from the pivot — since fallen below the base's last low | no | clear uptrend |
| Base on top of base | 2026-01-02 | Breakout on 2026-01-28 over the pivot ₹173.00 on volume +198.4% vs normal; last close ₹136.11, -21.3% from the pivot — since fallen below the base's last low | no | clear uptrend, second length |
| Cup with handle | 2025-10-29 | Breakout on 2026-01-02 over the pivot ₹164.20 on volume +67.3% vs normal; last close ₹136.11, -17.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2025-10-29 | Breakout on 2026-01-02 over the pivot ₹164.20 on volume +67.3% vs normal; last close ₹136.11, -17.1% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
