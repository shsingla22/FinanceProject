# SASKEN — SASKEN TECHNOLOGIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-07 over the pivot ₹2,002.00 on volume +302.0% vs normal; last close ₹2,096.00, +4.7% from the pivot.** Does not qualify — fails clear uptrend, flat depth, sideways.

![weekly chart with the general market](../charts/SASKEN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,082). It ranks 1,082 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +55.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,096.00 | ₹2,780.20 | ₹991.00 | 24.6% | ₹1,797.42 | ₹1,913.05 | 51,260 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −20% | 2026-11-06 | ₹1,608.00 |
| base high ₹2,002.00 | 2026-12-02 | ₹2,002.00 |
| Pivot | 2026-12-02 | ₹2,002.00 |
| Breakout | 2026-12-07 | ₹2,096.00 |
| Last close | 2026-12-07 | ₹2,096.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.3% under the year's high ₹2,780.20 (2026-06-19) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 101.1% from ₹991.00 (2026-03-16) to ₹1,992.90 (2026-10-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 16.2%, 10.7%, 6.4%, 10.0%, 7.1%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 44.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 26 sessions (5.2 weeks) from 2026-10-29 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 19.7% from the base's high ₹2,002.00 to its low ₹1,608.00 (2026-11-06) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +14.9% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +43.3% from the cup with handle pivot ₹1,391.00 (breakout 2026-05-11) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +302.0% against the 50-day average on 2026-12-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,096.00, +4.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-09 | Breakout on 2026-05-11 over the pivot ₹1,391.00 on volume +2155.6% vs normal; last close ₹2,096.00, +50.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, no wedge, handle drop |
| Ascending base | 2026-03-10 | Breakout on 2026-04-08 over the pivot ₹1,221.90 on volume -68.5% vs normal; last close ₹2,096.00, +71.5% from the pivot | no | clear uptrend, prior uptrend, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
