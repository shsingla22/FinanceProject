# MEDPLUS — Medplus Health Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 69 sessions; pivot ₹695.00 is 15.4% above the last close ₹602.35.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, sideways.

![weekly chart with the general market](../charts/MEDPLUS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -25.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹602.35 | ₹1,022.20 | ₹565.60 | 41.1% | ₹606.74 | ₹706.55 | 199,600 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹695.00 | 2026-08-27 | ₹695.00 |
| low −19% | 2026-10-30 | ₹565.60 |
| Pivot | 2026-08-27 | ₹695.00 |
| Last close | 2026-12-07 | ₹602.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.0% under the year's high ₹1,022.20 (2026-05-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 7.3% from ₹648.00 (2026-08-19) to ₹695.00 (2026-08-27) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 4.6%, 6.5%, 7.8%, 3.9%, 4.3%, 1.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 6.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 2 such down week(s) (2026-10-30, 2026-11-20) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 69 sessions (13.8 weeks) from 2026-08-27 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 18.6% from the base's high ₹695.00 to its low ₹565.60 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -13.0% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -19.1% from the double bottom pivot ₹858.90 (breakout 2026-04-08) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-23 | Breakout on 2026-05-15 over the pivot ₹916.00 on volume +250.9% vs normal; last close ₹602.35, -34.2% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-23 over the pivot ₹905.00 on volume -47.6% vs normal; last close ₹602.35, -33.4% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | clear uptrend, breakout volume |
| Base on top of base | 2026-04-08 | Breakout on 2026-04-23 over the pivot ₹902.05 on volume -47.6% vs normal; last close ₹602.35, -33.2% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, breakout volume |
| Double bottom | 2026-02-10 | Breakout on 2026-04-08 over the pivot ₹858.90 on volume +89.5% vs normal; last close ₹602.35, -29.9% from the pivot | no | clear uptrend, base length |
| Base on top of base | 2025-11-03 | Breakout on 2026-02-04 over the pivot ₹870.00 on volume +64.4% vs normal; last close ₹602.35, -30.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend |
| Double bottom | 2025-11-03 | Breakout on 2026-02-03 over the pivot ₹854.90 on volume +75.0% vs normal; last close ₹602.35, -29.5% from the pivot | no | clear uptrend, vs market, second bottom |
| Base on top of base | 2026-01-05 | Breakout on 2026-02-03 over the pivot ₹854.90 on volume +75.0% vs normal; last close ₹602.35, -29.5% from the pivot — since fallen below the base's last low | no | clear uptrend |
| Cup with handle | 2025-11-03 | Breakout on 2026-01-05 over the pivot ₹829.90 on volume -76.6% vs normal; last close ₹602.35, -27.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2025-07-17 | Breakout on 2026-01-05 over the pivot ₹829.90 on volume -76.6% vs normal; last close ₹602.35, -27.4% from the pivot — since fallen below the base's last low | no | vs market, second bottom, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
