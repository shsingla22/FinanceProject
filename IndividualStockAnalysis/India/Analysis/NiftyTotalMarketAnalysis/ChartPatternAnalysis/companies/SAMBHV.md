# SAMBHV — SAMBHV STEEL TUBES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-07 over the pivot ₹181.98 on volume -3.1% vs normal; last close ₹184.16, +1.2% from the pivot.** Does not qualify — fails flat depth, breakout volume.

![weekly chart with the general market](../charts/SAMBHV.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 867). It ranks 867 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +75.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹184.16 | ₹186.00 | ₹81.42 | 1.0% | ₹167.28 | ₹137.64 | 3,068,762 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-10-30 | ₹150.25 |
| base high ₹181.98 | 2026-11-30 | ₹181.98 |
| Pivot | 2026-11-30 | ₹181.98 |
| Breakout | 2026-12-07 | ₹184.16 |
| Last close | 2026-12-07 | ₹184.16 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 115.5% from ₹81.42 (2026-01-27) to ₹175.50 (2026-10-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 13.6%, 16.6%, 5.7%, 7.1%, 10.1%, 5.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 67.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 34 sessions (6.8 weeks) from 2026-10-16 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.4% from the base's high ₹181.98 to its low ₹150.25 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +8.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +39.4% from the cup with handle pivot ₹125.90 (breakout 2026-05-07) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -3.1% against the 50-day average on 2026-12-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹184.16, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-30 | Breakout on 2026-10-16 over the pivot ₹171.70 on volume +88.9% vs normal; last close ₹184.16, +7.3% from the pivot | no | short advance, second length |
| Base on top of base | 2026-08-20 | Breakout on 2026-09-18 over the pivot ₹135.90 on volume +1532.1% vs normal; last close ₹184.16, +35.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Cup with handle | 2026-05-11 | Breakout on 2026-08-20 over the pivot ₹129.50 on volume +268.6% vs normal; last close ₹184.16, +42.2% from the pivot | no | clear uptrend, vs market, upper half, no wedge |
| Flat base | 2026-07-15 | Breakout on 2026-08-20 over the pivot ₹129.50 on volume +268.6% vs normal; last close ₹184.16, +42.2% from the pivot | no | clear uptrend |
| Cup with handle | 2025-11-07 | Breakout on 2026-05-07 over the pivot ₹125.90 on volume +173.4% vs normal; last close ₹184.16, +46.3% from the pivot | no | clear uptrend, prior uptrend, vs market, shakeout |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-07 over the pivot ₹125.90 on volume +173.4% vs normal; last close ₹184.16, +46.3% from the pivot | no | clear uptrend, second length, market new lows |
| Flat base | 2026-02-23 | Breakout on 2026-04-06 over the pivot ₹106.99 on volume +103.9% vs normal; last close ₹184.16, +72.1% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
