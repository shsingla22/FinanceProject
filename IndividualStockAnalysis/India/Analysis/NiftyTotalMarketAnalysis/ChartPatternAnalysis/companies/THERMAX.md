# THERMAX — Thermax Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-29 over the pivot ₹5,075.00 on volume +193.9% vs normal; last close ₹2,745.70, -45.9% from the pivot — since fallen below the base's last low.** Does not qualify — fails flat length.

![weekly chart with the general market](../charts/THERMAX.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -5.9%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,745.70 | ₹5,277.80 | ₹2,648.00 | 48.0% | ₹2,934.03 | ₹3,815.39 | 387,217 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹5,075.00 | 2026-05-29 | ₹5,075.00 |
| low −11% | 2026-06-11 | ₹4,533.30 |
| Pivot | 2026-05-29 | ₹5,075.00 |
| Breakout | 2026-06-29 | ₹5,125.10 |
| Last close | 2026-12-07 | ₹2,745.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 85.0% from ₹2,742.70 (2025-12-08) to ₹5,075.00 (2026-05-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 13.9%, 6.1%, 7.4%, 5.3%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-19) traded 66.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-05-29 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.7% from the base's high ₹5,075.00 to its low ₹4,533.30 (2026-06-11) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -3.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +64.2% from the double bottom pivot ₹3,090.00 (breakout 2026-02-18) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +193.9% against the 50-day average on 2026-06-29 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹5,125.10, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-20 | Breakout on 2026-03-16 over the pivot ₹3,246.60 on volume +425.4% vs normal; last close ₹2,745.70, -15.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length |
| Cup with handle | 2025-10-28 | Breakout on 2026-02-20 over the pivot ₹3,120.00 on volume +185.3% vs normal; last close ₹2,745.70, -12.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk |
| Flat base | 2026-01-08 | Breakout on 2026-02-20 over the pivot ₹3,120.00 on volume +185.3% vs normal; last close ₹2,745.70, -12.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend |
| Double bottom | 2025-10-28 | Breakout on 2026-02-18 over the pivot ₹3,090.00 on volume -9.8% vs normal; last close ₹2,745.70, -11.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, breakout volume |
| Double bottom | 2026-01-08 | Breakout on 2026-02-18 over the pivot ₹3,090.00 on volume -9.8% vs normal; last close ₹2,745.70, -11.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
