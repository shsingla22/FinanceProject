# PRABHA — PRABHA ENERGY LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹207.85 is 13.4% above the last close ₹183.27.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/PRABHA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,000). It ranks 1,000 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -5.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹183.27 | ₹262.80 | ₹137.91 | 30.3% | ₹192.51 | ₹183.47 | 97,821 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹207.85 | 2026-11-05 | ₹207.85 |
| low −17% | 2026-11-30 | ₹173.00 |
| Pivot | 2026-11-05 | ₹207.85 |
| Last close | 2026-12-07 | ₹183.27 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.9% under the year's high ₹262.80 (2026-09-09) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.7% from ₹137.91 (2026-07-23) to ₹207.85 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 15.1%, 5.5%, 5.8%, 7.5%, 10.9%, 3.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 50.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.8% from the base's high ₹207.85 to its low ₹173.00 (2026-11-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -13.8% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +21.2% from the double bottom pivot ₹171.50 (breakout 2026-08-18) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-21 | Second base forming for 73 sessions; pivot ₹262.80 is 43.4% above the last close ₹183.27 | no | clear uptrend |
| Double bottom | 2026-02-23 | Breakout on 2026-08-18 over the pivot ₹185.00 on volume +12831.4% vs normal; last close ₹183.27, -0.9% from the pivot (another base of the same kind, from 2026-05-14, broke out the same day) | no | clear uptrend |
| Double bottom | 2026-04-07 | Breakout on 2026-05-14 over the pivot ₹174.89 on volume +212.8% vs normal; last close ₹183.27, +4.8% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
