# JMFINANCIL — JM Financial Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹116.41 is 7.7% above the last close ₹108.06.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/JMFINANCIL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -30.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹108.06 | ₹159.73 | ₹103.00 | 32.4% | ₹111.94 | ₹121.40 | 1,999,097 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹116.41 | 2026-11-11 | ₹116.41 |
| low −8% | 2026-12-04 | ₹107.00 |
| Pivot | 2026-11-11 | ₹116.41 |
| Last close | 2026-12-07 | ₹108.06 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.9% under the year's high ₹168.40 (2025-11-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.0% from ₹103.00 (2026-10-26) to ₹116.41 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 5.4%, 6.0%, 4.1%, 6.5%, 1.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 18.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.1% from the base's high ₹116.41 to its low ₹107.00 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.1% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -9.4% from the double bottom pivot ₹128.50 (breakout 2026-08-06) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-06 | Breakout on 2026-09-03 over the pivot ₹133.50 on volume +74.5% vs normal; last close ₹108.06, -19.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, above 10wk |
| Double bottom | 2026-05-08 | Breakout on 2026-09-03 over the pivot ₹133.50 on volume +74.5% vs normal; last close ₹108.06, -19.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, second bottom, upper half, above 10wk |
| Base on top of base | 2026-08-06 | Breakout on 2026-09-03 over the pivot ₹133.50 on volume +74.5% vs normal; last close ₹108.06, -19.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-07-06 | Breakout on 2026-08-06 over the pivot ₹128.50 on volume +52.4% vs normal; last close ₹108.06, -15.9% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom |
| Double bottom | 2025-12-31 | Breakout on 2026-05-08 over the pivot ₹144.90 on volume -1.3% vs normal; last close ₹108.06, -25.4% from the pivot | no | clear uptrend, vs market, breakout volume |
| Double bottom | 2026-02-18 | Breakout on 2026-04-09 over the pivot ₹128.99 on volume +56.3% vs normal; last close ₹108.06, -16.2% from the pivot | no | clear uptrend, base length |
| Ascending base | 2025-03-21 | Breakout on 2026-03-18 over the pivot ₹125.50 on volume +89.7% vs normal; last close ₹108.06, -13.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Cup with handle | 2025-12-31 | Breakout on 2026-02-18 over the pivot ₹142.00 on volume +129.8% vs normal; last close ₹108.06, -23.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
