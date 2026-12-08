# SOLARA — SOLARA ACTIVE PHA SCI LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹718.90 is 14.8% above the last close ₹626.45.** Does not qualify — fails flat length, flat depth.

![weekly chart with the general market](../charts/SOLARA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 962). It ranks 962 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +20.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹626.45 | ₹774.00 | ₹422.00 | 19.1% | ₹642.98 | ₹611.54 | 367,780 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹718.90 | 2026-11-13 | ₹718.90 |
| low −16% | 2026-11-25 | ₹602.15 |
| Pivot | 2026-11-13 | ₹718.90 |
| Last close | 2026-12-07 | ₹626.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.1% under the year's high ₹774.00 (2026-09-15); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 70.4% from ₹422.00 (2026-03-30) to ₹718.90 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 11.4%, 10.4%, 5.9%, 7.7%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 18.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.2% from the base's high ₹718.90 to its low ₹602.15 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +15.9% from the saucer with handle pivot ₹620.35 (breakout 2026-08-20) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-20 | Breakout on 2026-09-07 over the pivot ₹674.00 on volume +421.1% vs normal; last close ₹626.45, -7.1% from the pivot | no | clear uptrend, second length, market new lows |
| Saucer with handle | 2025-12-10 | Breakout on 2026-08-20 over the pivot ₹620.35 on volume +2481.8% vs normal; last close ₹626.45, +1.0% from the pivot | no | clear uptrend, saucer shallow, handle length, upper half, above 10wk, handle drop |
| Cup with handle | 2025-11-03 | Breakout on 2025-12-09 over the pivot ₹595.85 on volume +1875.5% vs normal; last close ₹626.45, +5.1% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| Double bottom | 2025-11-03 | Breakout on 2025-12-09 over the pivot ₹595.85 on volume +1875.5% vs normal; last close ₹626.45, +5.1% from the pivot | no | clear uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
