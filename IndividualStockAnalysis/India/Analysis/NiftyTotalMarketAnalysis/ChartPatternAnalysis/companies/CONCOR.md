# CONCOR — Container Corporation of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹462.20 is 12.5% above the last close ₹411.00.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/CONCOR.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -18.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹411.00 | ₹543.70 | ₹403.55 | 24.4% | ₹428.16 | ₹467.14 | 1,175,134 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹462.20 | 2026-11-11 | ₹462.20 |
| low −13% | 2026-12-04 | ₹403.55 |
| Pivot | 2026-11-11 | ₹462.20 |
| Last close | 2026-12-07 | ₹411.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.1% under the year's high ₹551.00 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.3% from ₹404.25 (2026-10-26) to ₹462.20 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.0%; the stock's usual weekly range 5.1%); ranges 5.6%, 3.1%, 5.8%, 6.3%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 21.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.7% from the base's high ₹462.20 to its low ₹403.55 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -5.9% from the cup with handle pivot ₹491.05 (breakout 2026-07-14) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-28 | Breakout on 2026-08-13 over the pivot ₹531.70 on volume +136.7% vs normal; last close ₹411.00, -22.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-14 over the pivot ₹491.05 on volume +697.2% vs normal; last close ₹411.00, -16.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |
| Double bottom | 2026-05-08 | Breakout on 2026-07-14 over the pivot ₹491.05 on volume +697.2% vs normal; last close ₹411.00, -16.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
