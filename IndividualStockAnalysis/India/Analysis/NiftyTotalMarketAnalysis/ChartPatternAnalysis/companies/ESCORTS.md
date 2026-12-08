# ESCORTS — Escorts Kubota Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-07-31 over the pivot ₹3,039.90 on volume +127.3% vs normal; last close ₹2,554.30, -16.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/ESCORTS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -33.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,554.30 | ₹3,987.80 | ₹2,361.00 | 35.9% | ₹2,575.75 | ₹2,806.09 | 140,157 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −5% | 2026-06-29 | ₹2,880.00 |
| base high ₹3,039.90 | 2026-07-29 | ₹3,039.90 |
| Pivot | 2026-07-29 | ₹3,039.90 |
| Breakout | 2026-07-31 | ₹3,086.00 |
| Last close | 2026-12-07 | ₹2,554.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.7% under the year's high ₹4,180.00 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.9% from ₹2,700.00 (2026-06-02) to ₹3,022.00 (2026-06-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 6.7%, 4.8%, 4.2%, 3.0%, 5.4%, 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 51.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 25 sessions (5.0 weeks) from 2026-06-25 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 5.3% from the base's high ₹3,039.90 to its low ₹2,880.00 (2026-06-29) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 5.3% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -22.7% from the cup with handle pivot ₹3,907.10 (breakout 2026-01-05) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +127.3% against the 50-day average on 2026-07-31 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,086.00, +1.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-09-04 | Breakout on 2026-01-05 over the pivot ₹3,907.10 on volume +78.7% vs normal; last close ₹2,554.30, -34.6% from the pivot — since fallen below the base's last low | no | vs market, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
