# TIINDIA — Tube Investments of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹2,349.00 is 4.4% above the last close ₹2,249.70.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/TIINDIA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -19.6%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,249.70 | ₹3,335.20 | ₹2,005.20 | 32.6% | ₹2,201.73 | ₹2,636.99 | 603,632 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,349.00 | 2026-11-12 | ₹2,349.00 |
| low −7% | 2026-11-19 | ₹2,181.10 |
| Pivot | 2026-11-12 | ₹2,349.00 |
| Last close | 2026-12-07 | ₹2,249.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.6% under the year's high ₹3,335.20 (2026-06-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.1% from ₹2,005.20 (2026-10-23) to ₹2,349.00 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 10.1%, 4.3%, 3.6%, 5.6%, 1.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 12.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 7.1% from the base's high ₹2,349.00 to its low ₹2,181.10 (2026-11-19) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 7.1% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -23.5% from the double bottom pivot ₹3,070.70 (breakout 2026-05-27) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-27 | Breakout on 2026-06-16 over the pivot ₹3,258.90 on volume -24.5% vs normal; last close ₹2,249.70, -31.0% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, breakout volume |
| Double bottom | 2026-04-23 | Breakout on 2026-05-27 over the pivot ₹3,070.70 on volume +62.5% vs normal; last close ₹2,249.70, -26.7% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-04-23 | Breakout on 2026-05-27 over the pivot ₹3,153.00 on volume +62.5% vs normal; last close ₹2,249.70, -28.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-03-02 | Breakout on 2026-04-20 over the pivot ₹2,850.00 on volume +15.8% vs normal; last close ₹2,249.70, -21.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, breakout volume |
| Cup with handle | 2026-03-02 | Breakout on 2026-04-08 over the pivot ₹2,698.60 on volume -43.4% vs normal; last close ₹2,249.70, -16.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Flat base | 2026-02-04 | Breakout on 2026-02-26 over the pivot ₹2,657.90 on volume +104.2% vs normal; last close ₹2,249.70, -15.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
