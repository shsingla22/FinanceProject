# JTEKTINDIA — JTEKT INDIA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹127.00 is 8.9% above the last close ₹116.64.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/JTEKTINDIA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 983). It ranks 983 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -24.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹116.64 | ₹164.80 | ₹106.81 | 29.2% | ₹116.37 | ₹125.39 | 94,906 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −9% | 2026-11-06 | ₹116.05 |
| base high ₹127.00 | 2026-11-23 | ₹127.00 |
| Pivot | 2026-11-23 | ₹127.00 |
| Last close | 2026-12-07 | ₹116.64 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.6% under the year's high ₹171.31 (2025-11-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.7% from ₹106.81 (2026-10-26) to ₹125.68 (2026-11-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 13.8%, 6.1%, 6.4%, 8.5%, 3.6%, 1.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 69.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-04 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.6% from the base's high ₹127.00 to its low ₹116.05 (2026-11-06) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.6% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -7.5% from the double bottom pivot ₹135.90 (breakout 2026-06-18) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-27 | Breakout on 2026-07-01 over the pivot ₹148.97 on volume +10757.4% vs normal; last close ₹116.64, -21.7% from the pivot — since fallen below the base's last low (another base of the same kind, from 2026-05-11, broke out the same day) | no | clear uptrend, vs market, handle length, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2026-02-27 | Breakout on 2026-07-01 over the pivot ₹148.97 on volume +10757.4% vs normal; last close ₹116.64, -21.7% from the pivot | no | clear uptrend, vs market, second bottom |
| Double bottom | 2026-05-11 | Breakout on 2026-06-18 over the pivot ₹135.90 on volume -15.5% vs normal; last close ₹116.64, -14.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume |
| Double bottom | 2025-11-03 | Breakout on 2026-01-05 over the pivot ₹159.50 on volume +1220.1% vs normal; last close ₹116.64, -26.9% from the pivot | no | vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
