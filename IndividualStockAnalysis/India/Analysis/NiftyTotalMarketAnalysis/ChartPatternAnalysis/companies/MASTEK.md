# MASTEK — Mastek Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹1,541.30 is 1.6% above the last close ₹1,517.00.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/MASTEK.png)

**The market around it.** It ranks 844 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -30.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,517.00 | ₹2,318.00 | ₹1,334.20 | 34.6% | ₹1,558.89 | ₹1,643.52 | 103,272 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −8% | 2026-11-19 | ₹1,418.00 |
| base high ₹1,541.30 | 2026-12-07 | ₹1,541.30 |
| Pivot | 2026-12-07 | ₹1,541.30 |
| Last close | 2026-12-07 | ₹1,517.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 35.9% under the year's high ₹2,369.00 (2025-11-17) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.9% from ₹1,334.20 (2026-03-30) to ₹1,519.10 (2026-11-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 7.0%, 4.7%, 3.1%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 83.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.0% from the base's high ₹1,541.30 to its low ₹1,418.00 (2026-11-19) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.0% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -9.8% from the double bottom pivot ₹1,685.00 (breakout 2026-07-13) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-30 | Breakout on 2026-10-15 over the pivot ₹1,743.00 on volume -50.4% vs normal; last close ₹1,517.00, -13.0% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-04-22 | Breakout on 2026-07-28 over the pivot ₹1,799.00 on volume +734.0% vs normal; last close ₹1,517.00, -15.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, upper half, above 10wk |
| Double bottom | 2026-04-22 | Breakout on 2026-07-28 over the pivot ₹1,799.00 on volume +734.0% vs normal; last close ₹1,517.00, -15.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, second bottom, upper half, above 10wk |
| Base on top of base | 2026-07-13 | Breakout on 2026-07-28 over the pivot ₹1,799.00 on volume +734.0% vs normal; last close ₹1,517.00, -15.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-06-02 | Breakout on 2026-07-13 over the pivot ₹1,685.00 on volume +240.5% vs normal; last close ₹1,517.00, -10.0% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
