# SWIGGY — Swiggy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹201.30 is 13.7% above the last close ₹177.00.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/SWIGGY.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -54.5%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹177.00 | ₹421.60 | ₹174.10 | 58.0% | ₹191.27 | ₹240.02 | 21,747,996 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹201.30 | 2026-11-11 | ₹201.30 |
| low −14% | 2026-12-04 | ₹174.10 |
| Pivot | 2026-11-11 | ₹201.30 |
| Last close | 2026-12-07 | ₹177.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 52.3% under the year's high ₹421.60 (2025-12-12) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.6% from ₹174.20 (2026-10-26) to ₹201.30 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 8.6%, 8.9%, 5.0%, 12.3%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 17.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.5% from the base's high ₹201.30 to its low ₹174.10 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -26.1% from the double bottom pivot ₹272.30 (breakout 2026-07-09) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-09 | Breakout on 2026-07-29 over the pivot ₹284.68 on volume +366.4% vs normal; last close ₹177.00, -37.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, on top, second length, market new lows |
| Double bottom | 2026-04-24 | Breakout on 2026-07-09 over the pivot ₹272.30 on volume +340.7% vs normal; last close ₹177.00, -35.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom |
| Flat base | 2026-06-17 | Breakout on 2026-07-09 over the pivot ₹270.33 on volume +340.7% vs normal; last close ₹177.00, -34.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
