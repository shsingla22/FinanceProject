# HPL — HPL ELECTRIC & POWER LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 21 sessions; pivot ₹278.60 is 17.3% above the last close ₹237.45.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/HPL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,223). It ranks 1,223 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -41.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹237.45 | ₹419.65 | ₹223.60 | 43.4% | ₹246.50 | ₹302.72 | 116,044 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹278.60 | 2026-11-06 | ₹278.60 |
| low −16% | 2026-12-04 | ₹235.13 |
| Pivot | 2026-11-06 | ₹278.60 |
| Last close | 2026-12-07 | ₹237.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 41.9% under the year's high ₹479.90 (2025-11-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.6% from ₹223.60 (2026-10-26) to ₹278.60 (2026-11-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 20.4%, 4.5%, 9.2%, 5.7%, 5.4%, 2.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-06 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 15.6% from the base's high ₹278.60 to its low ₹235.13 (2026-12-04) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -12.2% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -27.5% from the double bottom pivot ₹384.40 (breakout 2026-06-22) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-08 | Breakout on 2026-06-22 over the pivot ₹384.40 on volume +144.2% vs normal; last close ₹237.45, -38.2% from the pivot | no | clear uptrend, vs market, base length |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-22 over the pivot ₹393.55 on volume +144.2% vs normal; last close ₹237.45, -39.7% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows |
| Cup with handle | 2026-02-18 | Breakout on 2026-04-27 over the pivot ₹372.95 on volume +78.0% vs normal; last close ₹237.45, -36.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, base length, shakeout |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
