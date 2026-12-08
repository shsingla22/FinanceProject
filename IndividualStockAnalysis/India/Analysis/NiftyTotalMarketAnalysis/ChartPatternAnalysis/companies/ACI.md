# ACI — Archean Chemical Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 47 sessions; pivot ₹507.20 is 8.1% above the last close ₹469.30.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/ACI.png)

**The market around it.** It ranks 767 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -8.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹469.30 | ₹639.80 | ₹413.80 | 26.7% | ₹457.13 | ₹494.42 | 439,253 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹507.20 | 2026-10-16 | ₹507.20 |
| low −18% | 2026-11-06 | ₹413.80 |
| Pivot | 2026-10-16 | ₹507.20 |
| Last close | 2026-12-07 | ₹469.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.9% under the year's high ₹720.00 (2025-09-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.5% from ₹446.00 (2026-09-16) to ₹497.20 (2026-09-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 9.6%, 9.5%, 5.8%, 8.0%, 10.3%, 4.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 40.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 47 sessions (9.4 weeks) from 2026-09-29 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 18.4% from the base's high ₹507.20 to its low ₹413.80 (2026-11-06) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -16.9% from the cup with handle pivot ₹598.00 (breakout 2026-03-20) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-16 | Breakout on 2026-12-04 over the pivot ₹464.90 on volume +30.2% vs normal; last close ₹469.30, +0.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume |
| Cup with handle | 2025-10-31 | Breakout on 2026-03-23 over the pivot ₹604.75 on volume +185.3% vs normal; last close ₹469.30, -22.4% from the pivot — since fallen below the base's last low | no | vs market, upper half, above 10wk, handle drop |
| Base on top of base | 2026-02-05 | Breakout on 2026-03-23 over the pivot ₹604.75 on volume +185.3% vs normal; last close ₹469.30, -22.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Ascending base | 2026-01-05 | Breakout on 2026-03-23 over the pivot ₹603.85 on volume +185.3% vs normal; last close ₹469.30, -22.3% from the pivot — since fallen below the base's last low | no | clear uptrend, three pullbacks |
| Cup with handle | 2026-02-11 | Breakout on 2026-03-20 over the pivot ₹598.00 on volume +59.8% vs normal; last close ₹469.30, -21.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, above 10wk |
| Flat base | 2026-01-05 | Breakout on 2026-02-01 over the pivot ₹578.00 on volume +20.8% vs normal; last close ₹469.30, -18.8% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
