# TECHNOCRAF — TECHNOCRAFT VENTURES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹574.80 is 1.2% above the last close ₹567.80.** Does not qualify — fails flat length, flat depth.

![weekly chart with the general market](../charts/TECHNOCRAF.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,189). It ranks 1,189 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +82.5%, Nifty 500 +2.7%, Nifty Microcap 250 -3.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹567.80 | ₹574.80 | ₹284.00 | 1.2% | ₹505.40 | — | 1,461,288 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −18% | 2026-11-19 | ₹468.50 |
| base high ₹574.80 | 2026-12-03 | ₹574.80 |
| Pivot | 2026-12-03 | ₹574.80 |
| Last close | 2026-12-07 | ₹567.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 55 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 55 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.2%; the stock's usual weekly range 10.3%); ranges 26.2%, 9.3%, 7.6%, 7.4%, 13.2%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 39.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-04 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.5% from the base's high ₹574.80 to its low ₹468.50 (2026-11-19) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +7.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-04 | Breakout on 2026-12-02 over the pivot ₹533.40 on volume +115.0% vs normal; last close ₹567.80, +6.4% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
