# EIEL — Enviro Infra Engineers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹185.99 is 11.0% above the last close ₹167.62.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/EIEL.png)

**The market around it.** It ranks 964 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -23.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹167.62 | ₹247.40 | ₹134.71 | 32.2% | ₹170.43 | ₹193.64 | 784,632 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹185.99 | 2026-11-05 | ₹185.99 |
| low −15% | 2026-11-25 | ₹158.85 |
| Pivot | 2026-11-05 | ₹185.99 |
| Last close | 2026-12-07 | ₹167.62 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.8% under the year's high ₹257.66 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.1% from ₹134.71 (2026-03-09) to ₹185.99 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 15.3%, 4.9%, 5.0%, 7.8%, 11.1%, 2.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 58.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.6% from the base's high ₹185.99 to its low ₹158.85 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -12.9% from the double bottom pivot ₹213.49 (breakout 2026-06-22) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-10-30 | Breakout on 2026-07-03 over the pivot ₹233.90 on volume +405.7% vs normal; last close ₹167.62, -28.3% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, vs market, shakeout, no wedge |
| Base on top of base | 2026-04-15 | Breakout on 2026-07-03 over the pivot ₹233.90 on volume +405.7% vs normal; last close ₹167.62, -28.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, short advance, market new lows |
| Double bottom | 2026-04-29 | Breakout on 2026-06-22 over the pivot ₹213.49 on volume +311.6% vs normal; last close ₹167.62, -21.5% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Flat base | 2026-03-12 | Breakout on 2026-04-13 over the pivot ₹177.50 on volume +3434.0% vs normal; last close ₹167.62, -5.6% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, sideways |
| Double bottom | 2026-02-09 | Breakout on 2026-04-08 over the pivot ₹170.00 on volume -31.4% vs normal; last close ₹167.62, -1.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
