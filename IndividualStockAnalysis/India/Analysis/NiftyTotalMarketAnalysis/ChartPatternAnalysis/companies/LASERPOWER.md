# LASERPOWER — LASER POWER & INFRA LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-17 over the pivot ₹317.00; last close ₹192.87, -39.2% from the pivot — since fallen below the base's last low.** Does not qualify — fails flat length.

![weekly chart with the general market](../charts/LASERPOWER.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 932). It ranks 932 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -26.5%, Nifty 500 +4.3%, Nifty Microcap 250 -0.7%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹192.87 | ₹343.50 | ₹175.15 | 43.9% | ₹210.01 | — | 624,125 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹317.00 | 2026-07-27 | ₹317.00 |
| low −15% | 2026-08-13 | ₹270.05 |
| Pivot | 2026-07-27 | ₹317.00 |
| Breakout | 2026-08-17 | ₹324.35 |
| Last close | 2026-12-07 | ₹192.87 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 7 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 7 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 101.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-07-27 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.8% from the base's high ₹317.00 to its low ₹270.05 (2026-08-13) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | — | — n/a |
| Pivot and breakout | The stock charges upward from the base. | closed ₹324.35, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
