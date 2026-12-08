# SBILIFE — SBI Life Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 87 sessions; pivot ₹1,915.50 is 4.6% above the last close ₹1,832.00.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/SBILIFE.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -7.1%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,832.00 | ₹2,132.00 | ₹1,607.70 | 14.1% | ₹1,753.39 | ₹1,778.30 | 1,405,166 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −16% | 2026-10-23 | ₹1,607.70 |
| base high ₹1,915.50 | 2026-12-01 | ₹1,915.50 |
| Pivot | 2026-12-01 | ₹1,915.50 |
| Last close | 2026-12-07 | ₹1,832.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.2% under the year's high ₹2,132.00 (2026-02-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 12.6% from ₹1,700.40 (2026-06-12) to ₹1,915.00 (2026-08-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 8.0%, 5.0%, 3.4%, 3.6%, 5.1%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 70.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 87 sessions (17.4 weeks) from 2026-08-03 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.1% from the base's high ₹1,915.50 to its low ₹1,607.70 (2026-10-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +5.2% from the cup with handle pivot ₹1,820.00 (breakout 2026-07-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-03 | Breakout on 2026-11-12 over the pivot ₹1,791.40 on volume +64.6% vs normal; last close ₹1,832.00, +2.3% from the pivot | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-05-25 | Breakout on 2026-08-03 over the pivot ₹1,910.00 on volume -16.3% vs normal; last close ₹1,832.00, -4.1% from the pivot | no | on top, market new lows, breakout volume |
| Base on top of base | 2026-07-15 | Breakout on 2026-07-29 over the pivot ₹1,893.50 on volume +33.6% vs normal; last close ₹1,832.00, -3.2% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |
| Cup with handle | 2026-05-26 | Breakout on 2026-07-07 over the pivot ₹1,820.00 on volume +51.7% vs normal; last close ₹1,832.00, +0.7% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-04-16 | Breakout on 2026-07-07 over the pivot ₹1,820.00 on volume +51.7% vs normal; last close ₹1,832.00, +0.7% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-05-26 | Breakout on 2026-07-07 over the pivot ₹1,820.00 on volume +51.7% vs normal; last close ₹1,832.00, +0.7% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom |
| Cup with handle | 2026-04-16 | Breakout on 2026-05-25 over the pivot ₹1,895.00 on volume -68.1% vs normal; last close ₹1,832.00, -3.3% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-02-23 | Breakout on 2026-05-25 over the pivot ₹1,895.00 on volume -68.1% vs normal; last close ₹1,832.00, -3.3% from the pivot | no | second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Base on top of base | 2025-11-20 | Breakout on 2026-01-06 over the pivot ₹2,094.90 on volume -19.2% vs normal; last close ₹1,832.00, -12.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
