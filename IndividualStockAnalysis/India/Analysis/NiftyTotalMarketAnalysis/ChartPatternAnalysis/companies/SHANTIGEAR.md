# SHANTIGEAR — SHANTHI GEARS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹537.95 is 18.9% above the last close ₹452.60.** Does not qualify — fails clear uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/SHANTIGEAR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 823). It ranks 823 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -3.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹452.60 | ₹743.00 | ₹384.00 | 39.1% | ₹500.34 | ₹495.34 | 38,416 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹537.95 | 2026-11-16 | ₹537.95 |
| low −16% | 2026-12-07 | ₹450.00 |
| Pivot | 2026-11-16 | ₹537.95 |
| Last close | 2026-12-07 | ₹452.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.6% under the year's high ₹743.00 (2026-09-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 40.1% from ₹384.00 (2026-08-18) to ₹537.95 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 10.4%, 5.9%, 8.3%, 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 58.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.3% from the base's high ₹537.95 to its low ₹450.00 (2026-12-07) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +8.7% from the double bottom pivot ₹495.00 (breakout 2026-08-24) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-08-21 | Breakout on 2026-08-24 over the pivot ₹495.00 on volume +19199.3% vs normal; last close ₹452.60, -8.6% from the pivot | no | clear uptrend, base length, middle |
| Flat base | 2026-07-06 | Breakout on 2026-08-21 over the pivot ₹462.45 on volume +8320.5% vs normal; last close ₹452.60, -2.1% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways |
| Double bottom | 2026-01-22 | Breakout on 2026-03-12 over the pivot ₹478.00 on volume +77.5% vs normal; last close ₹452.60, -5.3% from the pivot | no | clear uptrend, prior uptrend, base length |
| Base on top of base | 2026-02-11 | Breakout on 2026-03-12 over the pivot ₹478.00 on volume +77.5% vs normal; last close ₹452.60, -5.3% from the pivot | no | clear uptrend, prior uptrend |
| Cup with handle | 2026-01-22 | Breakout on 2026-02-11 over the pivot ₹465.90 on volume +28.4% vs normal; last close ₹452.60, -2.9% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
