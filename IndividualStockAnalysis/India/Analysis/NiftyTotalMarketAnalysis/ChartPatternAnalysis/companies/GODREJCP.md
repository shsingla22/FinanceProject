# GODREJCP — Godrej Consumer Products Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-17 over the pivot ₹893.20 on volume -42.6% vs normal; last close ₹925.00, +3.6% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, breakout volume.

![weekly chart with the general market](../charts/GODREJCP.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -18.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹925.00 | ₹1,273.90 | ₹777.20 | 27.4% | ₹881.26 | ₹949.28 | 1,677,148 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −13% | 2026-10-30 | ₹777.20 |
| base high ₹893.20 | 2026-11-05 | ₹893.20 |
| Pivot | 2026-11-05 | ₹893.20 |
| Breakout | 2026-11-17 | ₹894.50 |
| Last close | 2026-12-07 | ₹925.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.1% under the year's high ₹1,273.90 (2026-01-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 4.2% from ₹855.15 (2026-09-08) to ₹891.00 (2026-09-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.6%; the stock's usual weekly range 4.3%); ranges 4.3%, 3.4%, 8.9%, 9.9%, 5.8%, 7.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 184.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 39 sessions (7.8 weeks) from 2026-09-21 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 13.0% from the base's high ₹893.20 to its low ₹777.20 (2026-10-30) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -42.6% against the 50-day average on 2026-11-17 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹894.50, +0.1% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-09-04 | Breakout on 2026-02-24 over the pivot ₹1,229.10 on volume +9.5% vs normal; last close ₹925.00, -24.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
