# RENUKA — Shree Renuka Sugars Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-03 over the pivot ₹19.25 on volume +87.9% vs normal; last close ₹20.25, +5.2% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/RENUKA.png)

**The market around it.** It ranks 838 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -24.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹20.25 | ₹30.30 | ₹16.62 | 33.2% | ₹19.46 | ₹21.79 | 15,449,456 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹19.25 | 2026-11-11 | ₹19.25 |
| low −14% | 2026-11-25 | ₹16.62 |
| Pivot | 2026-11-11 | ₹19.25 |
| Breakout | 2026-12-03 | ₹19.49 |
| Last close | 2026-12-07 | ₹20.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.5% under the year's high ₹30.30 (2026-05-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 12.3% from ₹17.14 (2026-11-02) to ₹19.25 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 5.3%, 7.0%, 13.1%, 12.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 237.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27, 2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.7% from the base's high ₹19.25 to its low ₹16.62 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -18.6% from the double bottom pivot ₹23.64 (breakout 2026-08-19) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +87.9% against the 50-day average on 2026-12-03 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹19.49, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-15 | Breakout on 2026-08-20 over the pivot ₹25.98 on volume +1280.5% vs normal; last close ₹20.25, -22.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth |
| Double bottom | 2026-06-15 | Breakout on 2026-08-19 over the pivot ₹23.64 on volume +1093.2% vs normal; last close ₹20.25, -14.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Cup with handle | 2026-02-10 | Breakout on 2026-03-27 over the pivot ₹25.99 on volume +534.1% vs normal; last close ₹20.25, -22.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, upper half, above 10wk |
| Double bottom | 2026-02-10 | Breakout on 2026-03-27 over the pivot ₹25.99 on volume +534.1% vs normal; last close ₹20.25, -22.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
