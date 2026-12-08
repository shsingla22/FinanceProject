# DDEVPLSTIK — DDEV PLASTIKS IND LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 37 sessions; pivot ₹266.09 is 17.7% above the last close ₹226.02.** Does not qualify — fails clear uptrend, flat depth, sideways.

![weekly chart with the general market](../charts/DDEVPLSTIK.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,072). It ranks 1,072 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -20.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹226.02 | ₹317.30 | ₹185.15 | 28.8% | ₹241.23 | ₹258.68 | 77,247 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹266.09 | 2026-10-14 | ₹266.09 |
| low −16% | 2026-12-07 | ₹223.70 |
| Pivot | 2026-10-14 | ₹266.09 |
| Last close | 2026-12-07 | ₹226.02 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.6% under the year's high ₹353.00 (2025-10-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.7% from ₹185.15 (2026-03-30) to ₹266.09 (2026-10-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 8.7%, 6.5%, 5.0%, 6.6%, 5.1%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 37 sessions (7.4 weeks) from 2026-10-14 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 15.9% from the base's high ₹266.09 to its low ₹223.70 (2026-12-07) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.6% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +4.8% from the double bottom pivot ₹253.90 (breakout 2026-06-17) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-13 | Breakout on 2026-08-06 over the pivot ₹302.40 on volume +330.3% vs normal; last close ₹226.02, -25.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-02-10 | Breakout on 2026-07-13 over the pivot ₹292.00 on volume +131.1% vs normal; last close ₹226.02, -22.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded |
| Base on top of base | 2026-06-19 | Breakout on 2026-07-13 over the pivot ₹292.00 on volume +131.1% vs normal; last close ₹226.02, -22.6% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |
| Flat base | 2026-04-29 | Breakout on 2026-06-19 over the pivot ₹265.10 on volume +722.4% vs normal; last close ₹226.02, -14.7% from the pivot — since fallen below the base's last low | no | clear uptrend |
| Double bottom | 2026-04-29 | Breakout on 2026-06-17 over the pivot ₹253.90 on volume -49.0% vs normal; last close ₹226.02, -11.0% from the pivot | no | clear uptrend, depth, vs market, base length, breakout volume |
| Cup with handle | 2026-01-06 | Breakout on 2026-02-04 over the pivot ₹299.40 on volume +5.1% vs normal; last close ₹226.02, -24.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |
| Double bottom | 2026-01-06 | Breakout on 2026-02-04 over the pivot ₹299.40 on volume +5.1% vs normal; last close ₹226.02, -24.5% from the pivot | no | clear uptrend, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
