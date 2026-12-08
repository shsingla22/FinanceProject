# AEROPLANE — AMIR CHAND JAG KUM (E) L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-04 over the pivot ₹252.00 on volume +493.0% vs normal; last close ₹260.32, +3.3% from the pivot.** Does not qualify — fails flat length.

![weekly chart with the general market](../charts/AEROPLANE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,154). It ranks 1,154 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +44.6%, Nifty 500 +15.8%, Nifty Microcap 250 +26.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹260.32 | ₹263.65 | ₹117.02 | 1.3% | ₹236.17 | ₹192.85 | 911,692 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹252.00 | 2026-11-12 | ₹252.00 |
| low −10% | 2026-11-18 | ₹226.80 |
| Pivot | 2026-11-12 | ₹252.00 |
| Breakout | 2026-12-04 | ₹258.05 |
| Last close | 2026-12-07 | ₹260.32 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 115.3% from ₹117.02 (2026-04-15) to ₹252.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 6.1%; the stock's usual weekly range 10.1%); ranges 8.7%, 7.7%, 5.3%, 10.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 26.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.0% from the base's high ₹252.00 to its low ₹226.80 (2026-11-18) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.0% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +29.2% from the double bottom pivot ₹195.00 (breakout 2026-09-07) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +493.0% against the 50-day average on 2026-12-04 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹258.05, +2.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-16 | Breakout on 2026-11-05 over the pivot ₹241.80 on volume +146.9% vs normal; last close ₹260.32, +7.7% from the pivot | no | on top, second length, market new lows |
| Base on top of base | 2026-09-10 | Breakout on 2026-10-07 over the pivot ₹216.90 on volume +129.8% vs normal; last close ₹260.32, +20.0% from the pivot (the same base also meets the flat base rules) | no | second length |
| Double bottom | 2026-08-03 | Breakout on 2026-09-07 over the pivot ₹195.00 on volume +38.3% vs normal; last close ₹260.32, +33.5% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
