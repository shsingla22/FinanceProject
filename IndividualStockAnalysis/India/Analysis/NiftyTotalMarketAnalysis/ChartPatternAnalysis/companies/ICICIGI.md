# ICICIGI — ICICI Lombard General Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 85 sessions; pivot ₹1,786.00 is 5.4% above the last close ₹1,695.00.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/ICICIGI.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -14.9%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,695.00 | ₹2,021.50 | ₹1,423.10 | 16.2% | ₹1,672.34 | ₹1,665.62 | 888,259 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −20% | 2026-09-15 | ₹1,423.10 |
| base high ₹1,786.00 | 2026-10-15 | ₹1,786.00 |
| Pivot | 2026-10-15 | ₹1,786.00 |
| Last close | 2026-12-07 | ₹1,695.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.2% under the year's high ₹2,064.90 (2025-11-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.7% from ₹1,544.60 (2026-07-16) to ₹1,771.00 (2026-08-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.8%; the stock's usual weekly range 4.6%); ranges 7.5%, 5.7%, 5.5%, 3.7%, 5.9%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 58.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 2 such down week(s) (2026-10-16, 2026-12-04) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 85 sessions (17.0 weeks) from 2026-08-05 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 20.3% from the base's high ₹1,786.00 to its low ₹1,423.10 (2026-09-15) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 20.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +8.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-23 | Second base forming for 10 sessions; pivot ₹1,774.80 is 4.7% above the last close ₹1,695.00 | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-10-15 | Breakout on 2026-11-20 over the pivot ₹1,731.00 on volume -6.9% vs normal; last close ₹1,695.00, -2.1% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
