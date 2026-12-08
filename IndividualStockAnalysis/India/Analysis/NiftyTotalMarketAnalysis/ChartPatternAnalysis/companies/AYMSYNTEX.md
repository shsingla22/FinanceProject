# AYMSYNTEX — AYM SYNTEX LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹292.60 is 17.2% above the last close ₹249.70.** Does not qualify — fails clear uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/AYMSYNTEX.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,238). It ranks 1,238 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +50.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹249.70 | ₹330.00 | ₹141.53 | 24.3% | ₹258.66 | ₹253.02 | 116,695 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹292.60 | 2026-12-02 | ₹292.60 |
| low −15% | 2026-12-07 | ₹248.00 |
| Pivot | 2026-12-02 | ₹292.60 |
| Last close | 2026-12-07 | ₹249.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.6% under the year's high ₹330.00 (2026-09-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 101.4% from ₹141.53 (2026-01-20) to ₹285.00 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 7.4%; the stock's usual weekly range 12.4%); ranges 16.6%, 6.9%, 9.0%, 12.1%, 15.9%, 4.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 19.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 15.2% from the base's high ₹292.60 to its low ₹248.00 (2026-12-07) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +10.5% from the double bottom pivot ₹257.99 (breakout 2026-08-17) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-02 | Breakout on 2026-09-02 over the pivot ₹306.90 on volume +476.9% vs normal; last close ₹249.70, -18.6% from the pivot | no | clear uptrend, on top, market new lows |
| Cup with handle | 2026-07-02 | Breakout on 2026-08-31 over the pivot ₹277.45 on volume +2991.6% vs normal; last close ₹249.70, -10.0% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Base on top of base | 2026-08-17 | Breakout on 2026-08-31 over the pivot ₹277.45 on volume +2991.6% vs normal; last close ₹249.70, -10.0% from the pivot | no | second length, market new lows |
| Double bottom | 2026-07-02 | Breakout on 2026-08-17 over the pivot ₹257.99 on volume +4.5% vs normal; last close ₹249.70, -3.2% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2026-04-23 | Breakout on 2026-07-02 over the pivot ₹260.00 on volume +542.0% vs normal; last close ₹249.70, -4.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-21 over the pivot ₹215.19 on volume +859.3% vs normal; last close ₹249.70, +16.0% from the pivot | no | clear uptrend, prior uptrend, on top |
| Double bottom | 2026-02-19 | Breakout on 2026-04-20 over the pivot ₹199.90 on volume -6.8% vs normal; last close ₹249.70, +24.9% from the pivot | no | clear uptrend, base length, shakeout, upper half, no wedge, breakout volume |
| Double bottom | 2025-09-26 | Breakout on 2026-02-10 over the pivot ₹190.80 on volume +33.4% vs normal; last close ₹249.70, +30.9% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
