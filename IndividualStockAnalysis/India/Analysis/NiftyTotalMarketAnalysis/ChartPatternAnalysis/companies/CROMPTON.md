# CROMPTON — Crompton Greaves Consumer Electricals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 34 sessions; pivot ₹226.31 is 15.6% above the last close ₹195.81.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/CROMPTON.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -25.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹195.81 | ₹310.50 | ₹189.30 | 36.9% | ₹205.77 | ₹236.71 | 5,358,840 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹226.31 | 2026-11-23 | ₹226.31 |
| low −16% | 2026-12-04 | ₹189.30 |
| Pivot | 2026-11-23 | ₹226.31 |
| Last close | 2026-12-07 | ₹195.81 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.6% under the year's high ₹310.50 (2026-05-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.3% from ₹201.10 (2026-10-01) to ₹221.73 (2026-10-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 12.8%, 5.9%, 8.4%, 7.6%, 14.3%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 19.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 34 sessions (6.8 weeks) from 2026-10-19 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.4% from the base's high ₹226.31 to its low ₹189.30 (2026-12-04) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -16.9% from the cup with handle pivot ₹266.94 (breakout 2026-04-28) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-09-02 | Breakout on 2026-05-15 over the pivot ₹299.15 on volume +334.3% vs normal; last close ₹195.81, -34.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, saucer shallow, vs market, shakeout |
| Flat base | 2026-02-17 | Breakout on 2026-04-29 over the pivot ₹274.77 on volume +451.0% vs normal; last close ₹195.81, -28.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth |
| Cup with handle | 2026-02-17 | Breakout on 2026-04-28 over the pivot ₹266.94 on volume +268.6% vs normal; last close ₹195.81, -26.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, base length, upper half |
| Flat base | 2025-12-18 | Breakout on 2026-02-16 over the pivot ₹269.85 on volume +64.4% vs normal; last close ₹195.81, -27.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
