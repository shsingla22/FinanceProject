# KEI — KEI Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹4,214.00 is 13.4% above the last close ₹3,716.60.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/KEI.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -9.5%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,716.60 | ₹5,899.00 | ₹3,626.00 | 37.0% | ₹3,959.59 | ₹4,752.42 | 510,918 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹4,214.00 | 2026-11-12 | ₹4,214.00 |
| low −14% | 2026-12-07 | ₹3,626.00 |
| Pivot | 2026-11-12 | ₹4,214.00 |
| Last close | 2026-12-07 | ₹3,716.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.6% under the year's high ₹5,899.00 (2026-08-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.9% from ₹3,666.10 (2026-10-23) to ₹4,214.00 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 5.7%, 11.4%, 5.9%, 5.7%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 30.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.0% from the base's high ₹4,214.00 to its low ₹3,626.00 (2026-12-07) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -19.5% from the double bottom pivot ₹5,233.00 (breakout 2026-08-04) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-23 | Breakout on 2026-08-12 over the pivot ₹5,708.00 on volume +8.5% vs normal; last close ₹3,716.60, -34.9% from the pivot — since fallen below the base's last low | no | flat depth, breakout volume |
| Double bottom | 2026-06-23 | Breakout on 2026-08-04 over the pivot ₹5,233.00 on volume +1069.1% vs normal; last close ₹3,716.60, -29.0% from the pivot | no | vs market, base length |
| Base on top of base | 2026-03-02 | Breakout on 2026-05-27 over the pivot ₹5,345.00 on volume -28.8% vs normal; last close ₹3,716.60, -30.5% from the pivot — since fallen below the base's last low | no | on top, breakout volume |
| Base on top of base | 2026-01-02 | Breakout on 2026-02-09 over the pivot ₹4,587.30 on volume -22.0% vs normal; last close ₹3,716.60, -19.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | on top, breakout volume |
| Flat base | 2025-10-15 | Breakout on 2026-01-01 over the pivot ₹4,480.70 on volume -12.3% vs normal; last close ₹3,716.60, -17.1% from the pivot — since fallen below the base's last low | no | breakout volume |
| Cup with handle | 2025-10-15 | Breakout on 2025-12-19 over the pivot ₹4,206.00 on volume +63.4% vs normal; last close ₹3,716.60, -11.6% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2025-10-15 | Breakout on 2025-12-19 over the pivot ₹4,206.00 on volume +63.4% vs normal; last close ₹3,716.60, -11.6% from the pivot | no | vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
