# SCILAL — SHIPPING CORP OF ILA LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 41 sessions; pivot ₹39.00 is 8.3% above the last close ₹36.01.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/SCILAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,234). It ranks 1,234 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -23.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹36.01 | ₹55.00 | ₹34.16 | 34.5% | ₹36.05 | ₹39.79 | 227,901 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹39.00 | 2026-10-08 | ₹39.00 |
| low −12% | 2026-10-27 | ₹34.16 |
| Pivot | 2026-10-08 | ₹39.00 |
| Last close | 2026-12-07 | ₹36.01 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.1% under the year's high ₹55.00 (2026-05-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.7% from ₹34.30 (2026-03-30) to ₹39.00 (2026-10-08) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 6.9%, 5.9%, 4.1%, 2.5%, 8.9%, 2.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 57.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 41 sessions (8.2 weeks) from 2026-10-08 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 12.4% from the base's high ₹39.00 to its low ₹34.16 (2026-10-27) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-02 | Breakout on 2026-02-09 over the pivot ₹47.18 on volume +925.9% vs normal; last close ₹36.01, -23.7% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
