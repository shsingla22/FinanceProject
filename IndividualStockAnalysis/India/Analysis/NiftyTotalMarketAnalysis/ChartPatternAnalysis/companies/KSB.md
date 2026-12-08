# KSB — KSB Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-30 over the pivot ₹855.00 on volume +2700.7% vs normal; last close ₹643.35, -24.8% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/KSB.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -13.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹643.35 | ₹1,028.30 | ₹626.00 | 37.4% | ₹679.79 | ₹787.76 | 288,854 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −11% | 2026-09-17 | ₹761.00 |
| base high ₹855.00 | 2026-09-29 | ₹855.00 |
| Pivot | 2026-09-29 | ₹855.00 |
| Breakout | 2026-09-30 | ₹856.10 |
| Last close | 2026-12-07 | ₹643.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.0% under the year's high ₹1,028.30 (2026-04-28) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.5% from ₹666.65 (2026-01-27) to ₹843.00 (2026-09-01) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 7.7%, 5.1%, 7.2%, 3.4%, 12.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 35.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-01) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-09-01 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 11.0% from the base's high ₹855.00 to its low ₹761.00 (2026-09-17) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +2700.7% against the 50-day average on 2026-09-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹856.10, +0.1% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2025-12-22 | Breakout on 2026-04-02 over the pivot ₹837.05 on volume -63.4% vs normal; last close ₹643.35, -23.1% from the pivot — since fallen below the base's last low | no | clear uptrend, three pullbacks, market pullbacks, breakout volume |
| Flat base | 2025-11-28 | Breakout on 2026-03-18 over the pivot ₹810.85 on volume +28.3% vs normal; last close ₹643.35, -20.7% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
