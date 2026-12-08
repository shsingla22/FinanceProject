# NACLIND — NACL INDUSTRIES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹136.70 is 7.7% above the last close ₹126.91.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/NACLIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 984). It ranks 984 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -33.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹126.91 | ₹245.00 | ₹110.00 | 48.2% | ₹120.26 | ₹157.40 | 771,839 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹136.70 | 2026-11-05 | ₹136.70 |
| low −18% | 2026-12-07 | ₹111.91 |
| Pivot | 2026-11-05 | ₹136.70 |
| Last close | 2026-12-07 | ₹126.91 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 44.2% under the year's high ₹245.00 (2026-07-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.3% from ₹110.00 (2026-10-30) to ₹136.70 (2026-11-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 6.9%; the stock's usual weekly range 11.6%); ranges 21.3%, 7.2%, 6.1%, 5.4%, 5.9%, 17.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 12.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-07); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.1% from the base's high ₹136.70 to its low ₹111.91 (2026-12-07) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -22.6% from the cup with handle pivot ₹176.55 (breakout 2026-06-19) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-22 | Breakout on 2026-07-13 over the pivot ₹238.70 on volume +54.4% vs normal; last close ₹126.91, -46.8% from the pivot — since fallen below the base's last low | no | clear uptrend, short advance, second length, market new lows |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-19 over the pivot ₹176.55 on volume +1429.7% vs normal; last close ₹126.91, -28.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge |
| Flat base | 2026-04-16 | Breakout on 2026-06-19 over the pivot ₹189.86 on volume +1429.7% vs normal; last close ₹126.91, -33.2% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
