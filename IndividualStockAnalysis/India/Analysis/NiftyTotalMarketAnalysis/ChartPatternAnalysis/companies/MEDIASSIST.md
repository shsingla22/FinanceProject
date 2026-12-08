# MEDIASSIST — MEDI ASSIST HEALTH SER L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 25 sessions; pivot ₹319.00 is 18.0% above the last close ₹270.35.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/MEDIASSIST.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,110). It ranks 1,110 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -43.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹270.35 | ₹491.50 | ₹262.00 | 45.0% | ₹284.30 | ₹327.88 | 441,593 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹319.00 | 2026-11-02 | ₹319.00 |
| low −18% | 2026-11-20 | ₹262.00 |
| Pivot | 2026-11-02 | ₹319.00 |
| Last close | 2026-12-07 | ₹270.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 44.6% under the year's high ₹575.55 (2025-11-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.8% from ₹275.50 (2026-10-23) to ₹319.00 (2026-11-02) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 13.1%, 6.0%, 10.0%, 5.8%, 3.5%, 1.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 3.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 25 sessions (5.0 weeks) from 2026-11-02 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.9% from the base's high ₹319.00 to its low ₹262.00 (2026-11-20) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -15.2% from the double bottom pivot ₹376.00 (breakout 2026-06-15) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-14 | Breakout on 2026-06-15 over the pivot ₹376.00 on volume +119.1% vs normal; last close ₹270.35, -28.1% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Ascending base | 2026-03-11 | Breakout on 2026-05-11 over the pivot ₹382.10 on volume +106.0% vs normal; last close ₹270.35, -29.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
