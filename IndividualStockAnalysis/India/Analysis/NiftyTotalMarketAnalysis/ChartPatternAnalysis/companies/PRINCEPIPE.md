# PRINCEPIPE — PRINCE PIPES FITTINGS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹325.90 is 16.9% above the last close ₹278.85.** Does not qualify — fails flat length, flat depth, sideways.

![weekly chart with the general market](../charts/PRINCEPIPE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,028). It ranks 1,028 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +2.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹278.85 | ₹325.90 | ₹205.00 | 14.4% | ₹279.68 | ₹274.78 | 470,794 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹325.90 | 2026-11-05 | ₹325.90 |
| low −17% | 2026-12-04 | ₹270.05 |
| Pivot | 2026-11-05 | ₹325.90 |
| Last close | 2026-12-07 | ₹278.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.5% under the year's high ₹327.50 (2025-11-03); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 59.0% from ₹205.00 (2026-03-30) to ₹325.90 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 23.5%, 5.4%, 12.3%, 8.1%, 9.2%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 8.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.1% from the base's high ₹325.90 to its low ₹270.05 (2026-12-04) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -15.9% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +18.6% from the double bottom pivot ₹274.90 (breakout 2026-10-15) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-16 | Breakout on 2026-11-04 over the pivot ₹295.30 on volume +935.6% vs normal; last close ₹278.85, -5.6% from the pivot | no | clear uptrend, on top, second length, market new lows |
| Double bottom | 2026-08-27 | Breakout on 2026-10-15 over the pivot ₹274.90 on volume +39.1% vs normal; last close ₹278.85, +1.4% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Cup with handle | 2026-06-24 | Breakout on 2026-08-26 over the pivot ₹291.45 on volume +159.7% vs normal; last close ₹278.85, -4.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
