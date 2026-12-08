# STYL — Seshaasai Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹339.90 is 19.0% above the last close ₹285.70.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/STYL.png)

**The market around it.** It ranks 755 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -8.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹285.70 | ₹433.85 | ₹209.11 | 34.2% | ₹310.18 | ₹336.13 | 93,316 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹339.90 | 2026-11-11 | ₹339.90 |
| low −19% | 2026-11-26 | ₹277.00 |
| Pivot | 2026-11-11 | ₹339.90 |
| Last close | 2026-12-07 | ₹285.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.7% under the year's high ₹433.85 (2026-08-13) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.5% from ₹209.11 (2026-03-30) to ₹339.90 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 5 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 6.2%, 17.2%, 5.3%, 5.3%, 2.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 24.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.5% from the base's high ₹339.90 to its low ₹277.00 (2026-11-26) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -18.0% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +23.6% from the double bottom pivot ₹274.90 (breakout 2026-06-16) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-15 | Breakout on 2026-08-07 over the pivot ₹407.15 on volume +97.1% vs normal; last close ₹285.70, -29.8% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, flat depth, sideways |
| Flat base | 2026-05-08 | Breakout on 2026-06-22 over the pivot ₹298.90 on volume +299.1% vs normal; last close ₹285.70, -4.4% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-01-07 | Breakout on 2026-06-16 over the pivot ₹274.90 on volume +47.8% vs normal; last close ₹285.70, +3.9% from the pivot | no | clear uptrend, prior uptrend, vs market |
| Base on top of base | 2026-04-21 | Breakout on 2026-05-07 over the pivot ₹263.38 on volume +164.9% vs normal; last close ₹285.70, +8.5% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-03-10 | Breakout on 2026-04-21 over the pivot ₹249.90 on volume +37.7% vs normal; last close ₹285.70, +14.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Cup with handle | 2026-02-11 | Breakout on 2026-03-09 over the pivot ₹253.86 on volume +362.6% vs normal; last close ₹285.70, +12.5% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
