# INDUSINDBK — IndusInd Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-07-03 over the pivot ₹957.90 on volume +60.0% vs normal; last close ₹932.00, -2.7% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/INDUSINDBK.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +10.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹932.00 | ₹1,077.85 | ₹750.50 | 13.5% | ₹904.18 | ₹945.84 | 3,560,640 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹957.90 | 2026-05-08 | ₹957.90 |
| low −9% | 2026-05-18 | ₹870.20 |
| Pivot | 2026-05-08 | ₹957.90 |
| Breakout | 2026-07-03 | ₹974.35 |
| Last close | 2026-12-07 | ₹932.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.1% under the year's high ₹968.85 (2026-02-26); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 34.8% from ₹710.60 (2025-09-26) to ₹957.90 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 3.3%, 4.6%, 5.1%, 3.5%, 5.1%, 7.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-15) traded 73.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 38 sessions (7.6 weeks) from 2026-05-08 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 9.2% from the base's high ₹957.90 to its low ₹870.20 (2026-05-18) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.2% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -0.2% from the cup with handle pivot ₹959.60 (breakout 2026-02-26) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +60.0% against the 50-day average on 2026-07-03 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹974.35, +1.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-22 | Handle forming for 10 sessions; pivot ₹1,004.60 is 7.8% above the last close ₹932.00 | no | rounded, upper half, above 10wk |
| Base on top of base | 2026-07-07 | Breakout on 2026-07-21 over the pivot ₹1,038.00 on volume +146.3% vs normal; last close ₹932.00, -10.2% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Cup with handle | 2026-02-26 | Breakout on 2026-07-03 over the pivot ₹957.90 on volume +60.0% vs normal; last close ₹932.00, -2.7% from the pivot | no | handle length, no wedge |
| Cup with handle | 2026-01-19 | Breakout on 2026-02-26 over the pivot ₹959.60 on volume +127.9% vs normal; last close ₹932.00, -2.9% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half, no wedge |
| Saucer with handle | 2025-02-07 | Breakout on 2026-02-26 over the pivot ₹961.90 on volume +127.9% vs normal; last close ₹932.00, -3.1% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, rounded, vs market, above 10wk, no wedge |
| Base on top of base | 2026-01-16 | Breakout on 2026-02-26 over the pivot ₹961.90 on volume +127.9% vs normal; last close ₹932.00, -3.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Flat base | 2025-11-13 | Breakout on 2026-01-02 over the pivot ₹892.35 on volume +67.9% vs normal; last close ₹932.00, +4.4% from the pivot | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
