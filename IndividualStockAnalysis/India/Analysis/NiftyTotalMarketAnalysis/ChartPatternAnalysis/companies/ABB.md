# ABB — ABB India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-07-16 over the pivot ₹7,340.00 on volume +558.6% vs normal; last close ₹7,435.00, +1.3% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/ABB.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +43.3%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹7,435.00 | ₹7,924.50 | ₹4,637.50 | 6.2% | ₹6,892.05 | ₹7,102.78 | 304,929 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹7,340.00 | 2026-05-29 | ₹7,340.00 |
| low −9% | 2026-06-11 | ₹6,653.00 |
| Pivot | 2026-05-29 | ₹7,340.00 |
| Breakout | 2026-07-16 | ₹7,667.50 |
| Last close | 2026-12-07 | ₹7,435.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.2% under the year's high ₹7,822.50 (2026-04-22); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.3% from ₹4,637.50 (2026-01-21) to ₹7,340.00 (2026-05-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 7.0%, 6.7%, 5.1%, 7.4%, 5.6%, 16.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-10) traded 54.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 33 sessions (6.6 weeks) from 2026-05-29 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 9.4% from the base's high ₹7,340.00 to its low ₹6,653.00 (2026-06-11) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.4% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +39.4% from the cup with handle pivot ₹5,264.50 (breakout 2025-12-12) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +558.6% against the 50-day average on 2026-07-16 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹7,667.50, +4.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-04-22 | Breakout on 2026-07-16 over the pivot ₹7,340.00 on volume +558.6% vs normal; last close ₹7,435.00, +1.3% from the pivot | no | vs market, rounded, handle length, upper half, above 10wk |
| Flat base | 2026-03-13 | Breakout on 2026-04-08 over the pivot ₹6,554.00 on volume +36.9% vs normal; last close ₹7,435.00, +13.4% from the pivot | no | clear uptrend, flat length, breakout volume |
| Base on top of base | 2026-02-20 | Breakout on 2026-03-11 over the pivot ₹6,250.00 on volume +51.0% vs normal; last close ₹7,435.00, +19.0% from the pivot | no | clear uptrend, prior uptrend, second length |
| Flat base | 2025-09-18 | Breakout on 2026-01-29 over the pivot ₹5,471.30 on volume +1318.5% vs normal; last close ₹7,435.00, +35.9% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Base on top of base | 2025-12-12 | Breakout on 2026-01-29 over the pivot ₹5,368.00 on volume +1318.5% vs normal; last close ₹7,435.00, +38.5% from the pivot | no | clear uptrend, prior uptrend, on top |
| Cup with handle | 2025-09-18 | Breakout on 2025-12-12 over the pivot ₹5,264.50 on volume -9.2% vs normal; last close ₹7,435.00, +41.2% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, upper half, above 10wk, breakout volume |
| Double bottom | 2025-09-18 | Breakout on 2025-12-12 over the pivot ₹5,264.50 on volume -9.2% vs normal; last close ₹7,435.00, +41.2% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
