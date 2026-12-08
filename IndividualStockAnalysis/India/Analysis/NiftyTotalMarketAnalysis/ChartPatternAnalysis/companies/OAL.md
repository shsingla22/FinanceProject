# OAL — ORIENTAL AROMATICS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-10-15 over the pivot ₹570.00 on volume +3720.4% vs normal; last close ₹484.60, -15.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails flat length.

![weekly chart with the general market](../charts/OAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,216). It ranks 1,216 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +60.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹484.60 | ₹645.00 | ₹228.00 | 24.9% | ₹524.93 | ₹438.11 | 335,895 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹570.00 | 2026-09-22 | ₹570.00 |
| low −13% | 2026-10-05 | ₹495.40 |
| Pivot | 2026-09-22 | ₹570.00 |
| Breakout | 2026-10-15 | ₹579.15 |
| Last close | 2026-12-07 | ₹484.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 150.0% from ₹228.00 (2026-03-30) to ₹570.00 (2026-09-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 10.5%, 8.9%, 8.6%, 21.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 11.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-09-22 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.1% from the base's high ₹570.00 to its low ₹495.40 (2026-10-05) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +74.2% from the double bottom pivot ₹327.19 (breakout 2026-05-25) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +3720.4% against the 50-day average on 2026-10-15 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹579.15, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-29 | Breakout on 2026-08-26 over the pivot ₹400.00 on volume +2033.6% vs normal; last close ₹484.60, +21.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Flat base | 2026-04-16 | Breakout on 2026-07-27 over the pivot ₹377.40 on volume +299.1% vs normal; last close ₹484.60, +28.4% from the pivot | no | clear uptrend, flat depth, sideways |
| Base on top of base | 2026-05-25 | Breakout on 2026-06-10 over the pivot ₹338.05 on volume +79.9% vs normal; last close ₹484.60, +43.4% from the pivot | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-04-16 | Breakout on 2026-05-25 over the pivot ₹327.19 on volume +36.5% vs normal; last close ₹484.60, +48.1% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Flat base | 2025-12-22 | Breakout on 2026-02-10 over the pivot ₹310.00 on volume +332.4% vs normal; last close ₹484.60, +56.3% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
