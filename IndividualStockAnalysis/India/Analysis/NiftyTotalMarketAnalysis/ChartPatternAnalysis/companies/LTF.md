# LTF — L&T Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-30 over the pivot ₹307.80 on volume +97.9% vs normal; last close ₹262.85, -14.6% from the pivot.** Does not qualify — fails flat depth.

![weekly chart with the general market](../charts/LTF.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -15.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹262.85 | ₹338.60 | ₹229.20 | 22.4% | ₹262.13 | ₹287.00 | 6,202,058 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-06-11 | ₹256.10 |
| base high ₹307.80 | 2026-06-25 | ₹307.80 |
| Pivot | 2026-06-25 | ₹307.80 |
| Breakout | 2026-06-30 | ₹310.75 |
| Last close | 2026-12-07 | ₹262.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.4% under the year's high ₹329.45 (2026-01-06); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 91.2% from ₹159.66 (2025-05-09) to ₹305.20 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 5.9%, 8.1%, 7.6%, 5.2%, 7.4%, 9.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 93.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 36 sessions (7.2 weeks) from 2026-05-07 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.8% from the base's high ₹307.80 to its low ₹256.10 (2026-06-11) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +97.9% against the 50-day average on 2026-06-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹310.75, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹289.40 on volume +152.2% vs normal; last close ₹262.85, -9.2% from the pivot | no | vs market, base length |
| Flat base | 2025-11-28 | Breakout on 2025-12-31 over the pivot ₹315.35 on volume +25.5% vs normal; last close ₹262.85, -16.6% from the pivot — since fallen below the base's last low | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
