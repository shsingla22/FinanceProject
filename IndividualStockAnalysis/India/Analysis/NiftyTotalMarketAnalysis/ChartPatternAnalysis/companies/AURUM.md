# AURUM — AURUM PROPTECH LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 70 sessions; pivot ₹268.38 is 21.7% above the last close ₹220.51.** Does not qualify — fails flat depth.

![weekly chart with the general market](../charts/AURUM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,242). It ranks 1,242 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +33.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹220.51 | ₹268.38 | ₹151.90 | 17.8% | ₹219.25 | ₹216.72 | 466,098 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹268.38 | 2026-10-16 | ₹268.38 |
| low −27% | 2026-10-30 | ₹196.81 |
| Pivot | 2026-10-16 | ₹268.38 |
| Last close | 2026-12-07 | ₹220.51 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.5% under the year's high ₹264.64 (2026-07-15); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.6% from ₹151.90 (2026-03-30) to ₹239.39 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 8.7%, 7.4%, 6.0%, 9.9%, 6.1%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 26.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 70 sessions (14.0 weeks) from 2026-08-26 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 26.7% from the base's high ₹268.38 to its low ₹196.81 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 26.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +32.3% from the double bottom pivot ₹180.99 (breakout 2026-04-21) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-30 | Breakout on 2026-07-14 over the pivot ₹237.00 on volume +289.4% vs normal; last close ₹220.51, -7.0% from the pivot | no | clear uptrend, short advance, second length, market new lows |
| Double bottom | 2025-07-23 | Breakout on 2026-06-24 over the pivot ₹209.80 on volume +31.7% vs normal; last close ₹220.51, +5.1% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-04-23 | Breakout on 2026-06-22 over the pivot ₹206.50 on volume +61.3% vs normal; last close ₹220.51, +6.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Ascending base | 2025-04-08 | Breakout on 2026-06-19 over the pivot ₹201.76 on volume +6.0% vs normal; last close ₹220.51, +9.3% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume |
| Double bottom | 2026-01-19 | Breakout on 2026-06-17 over the pivot ₹189.99 on volume +57.5% vs normal; last close ₹220.51, +16.1% from the pivot | no | clear uptrend, vs market, second bottom |
| Double bottom | 2026-02-24 | Breakout on 2026-04-21 over the pivot ₹180.99 on volume +37.5% vs normal; last close ₹220.51, +21.8% from the pivot | no | clear uptrend, base length, second bottom, breakout volume |
| Base on top of base | 2025-12-24 | Breakout on 2026-01-19 over the pivot ₹196.00 on volume +1021.7% vs normal; last close ₹220.51, +12.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Double bottom | 2025-09-29 | Breakout on 2025-12-23 over the pivot ₹184.00 on volume +1102.8% vs normal; last close ₹220.51, +19.8% from the pivot (another base of the same kind, from 2025-09-02, broke out the same day) | no | clear uptrend, prior uptrend, vs market, shakeout, upper half, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
