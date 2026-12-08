# VOGL — VEDANTA OIL AND GAS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 26 sessions; pivot ₹32.90 is 11.0% above the last close ₹29.64.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/VOGL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 499). Its size segment is the Nifty Smallcap 250. Over the last year: the stock -17.9%, Nifty 500 +5.9%, Nifty Smallcap 250 +4.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹29.64 | ₹47.60 | ₹26.41 | 37.7% | ₹29.83 | — | 21,147,783 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹32.90 | 2026-10-30 | ₹32.90 |
| low −13% | 2026-11-25 | ₹28.51 |
| Pivot | 2026-10-30 | ₹32.90 |
| Last close | 2026-12-07 | ₹29.64 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.9% under the year's high ₹47.60 (2026-07-03) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.6% from ₹26.41 (2026-10-23) to ₹32.90 (2026-10-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 5 tight week(s) of the last 6 (range ≤ 7.1%; the stock's usual weekly range 11.8%); ranges 8.0%, 3.7%, 6.1%, 4.6%, 5.9%, 3.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 10.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 26 sessions (5.2 weeks) from 2026-10-30 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 13.3% from the base's high ₹32.90 to its low ₹28.51 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
