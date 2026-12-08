# POLYCAB — Polycab India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 39 sessions; pivot ₹8,469.00 is 15.9% above the last close ₹7,309.00.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/POLYCAB.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -1.2%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹7,309.00 | ₹10,126.00 | ₹6,663.00 | 27.8% | ₹7,710.10 | ₹8,606.52 | 473,340 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹8,469.00 | 2026-10-12 | ₹8,469.00 |
| low −15% | 2026-11-19 | ₹7,238.00 |
| Pivot | 2026-10-12 | ₹8,469.00 |
| Last close | 2026-12-07 | ₹7,309.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.4% under the year's high ₹10,126.00 (2026-06-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.1% from ₹6,663.00 (2026-01-27) to ₹8,469.00 (2026-10-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 5.7%, 6.3%, 9.9%, 4.8%, 4.9%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 22.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 39 sessions (7.8 weeks) from 2026-10-12 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.5% from the base's high ₹8,469.00 to its low ₹7,238.00 (2026-11-19) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Second base forming for 17 sessions; pivot ₹8,277.00 is 13.2% above the last close ₹7,309.00 | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-10-12 | Breakout on 2026-11-12 over the pivot ₹7,975.00 on volume +30.9% vs normal; last close ₹7,309.00, -8.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-10-12 | Breakout on 2026-11-12 over the pivot ₹7,975.00 on volume +30.9% vs normal; last close ₹7,309.00, -8.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume |
| Flat base | 2025-10-31 | Breakout on 2026-02-23 over the pivot ₹7,948.00 on volume -23.5% vs normal; last close ₹7,309.00, -8.0% from the pivot | no | flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
