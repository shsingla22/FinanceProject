# TRUALT — TRUALT BIOENERGY LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-09 over the pivot ₹526.70 on volume +111.4% vs normal; last close ₹300.30, -43.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails flat depth.

![weekly chart with the general market](../charts/TRUALT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 935). It ranks 935 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -28.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹300.30 | ₹542.00 | ₹296.20 | 44.6% | ₹361.00 | ₹424.24 | 237,358 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −20% | 2026-05-25 | ₹419.15 |
| base high ₹526.70 | 2026-06-08 | ₹526.70 |
| Pivot | 2026-06-08 | ₹526.70 |
| Breakout | 2026-06-09 | ₹531.95 |
| Last close | 2026-12-07 | ₹300.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.5% under the year's high ₹549.00 (2025-10-03) | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 63.8% from ₹310.20 (2026-01-27) to ₹508.00 (2026-04-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 6.6%, 9.0%, 12.2%, 19.8%, 6.1%, 9.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 48.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05); 2 such down week(s) (2026-05-29, 2026-06-12) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 27 sessions (5.4 weeks) from 2026-04-29 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 20.4% from the base's high ₹526.70 to its low ₹419.15 (2026-05-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 20.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +5.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +111.4% against the 50-day average on 2026-06-09 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹531.95, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-03-12 | Breakout on 2026-04-06 over the pivot ₹418.00 on volume -53.8% vs normal; last close ₹300.30, -28.2% from the pivot — since fallen below the base's last low | no | clear uptrend, three pullbacks, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
