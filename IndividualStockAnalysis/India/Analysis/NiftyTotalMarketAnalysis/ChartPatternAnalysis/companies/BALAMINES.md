# BALAMINES — Balaji Amines Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-04 over the pivot ₹2,506.00 on volume +105.7% vs normal; last close ₹1,881.90, -24.9% from the pivot — since fallen below the base's last low.** Does not qualify — fails flat depth.

![weekly chart with the general market](../charts/BALAMINES.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +64.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,881.90 | ₹2,629.80 | ₹968.10 | 28.4% | ₹1,879.36 | ₹2,058.28 | 250,766 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −21% | 2026-08-05 | ₹1,977.30 |
| base high ₹2,506.00 | 2026-09-02 | ₹2,506.00 |
| Pivot | 2026-09-02 | ₹2,506.00 |
| Breakout | 2026-09-04 | ₹2,525.20 |
| Last close | 2026-12-07 | ₹1,881.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 152.4% from ₹968.10 (2026-03-30) to ₹2,443.60 (2026-07-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 15.1%, 9.2%, 8.5%, 5.3%, 15.7%, 10.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 38.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 39 sessions (7.8 weeks) from 2026-07-13 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 21.1% from the base's high ₹2,506.00 to its low ₹1,977.30 (2026-08-05) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 21.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +83.3% from the double bottom pivot ₹1,333.10 (breakout 2026-04-30) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +105.7% against the 50-day average on 2026-09-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,525.20, +0.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-06-18 | Breakout on 2026-07-09 over the pivot ₹2,320.00 on volume +99.1% vs normal; last close ₹1,881.90, -18.9% from the pivot — since fallen below the base's last low | no | pole weeks |
| Double bottom | 2025-09-18 | Breakout on 2026-04-30 over the pivot ₹1,333.10 on volume +28.2% vs normal; last close ₹1,881.90, +41.2% from the pivot | no | clear uptrend, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
