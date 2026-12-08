# CORDELIA — WATERWAYS LEISURE TOUR L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹98.00 is 3.4% above the last close ₹94.78.** Does not qualify — fails clear uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/CORDELIA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 672). Its size segment is the Nifty Microcap 250. Over the last year: the stock +41.9%, Nifty 500 +4.9%, Nifty Microcap 250 -0.2%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹94.78 | ₹118.53 | ₹62.31 | 20.0% | ₹91.40 | — | 1,540,728 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −18% | 2026-12-02 | ₹80.12 |
| base high ₹98.00 | 2026-12-03 | ₹98.00 |
| Pivot | 2026-12-03 | ₹98.00 |
| Last close | 2026-12-07 | ₹94.78 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.7% under the year's high ₹118.53 (2026-09-21) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 52.8% from ₹62.31 (2026-07-01) to ₹95.20 (2026-11-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 6.7%; the stock's usual weekly range 11.1%); ranges 6.4%, 9.1%, 7.3%, 18.9%, 3.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 39.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-09 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.2% from the base's high ₹98.00 to its low ₹80.12 (2026-12-02) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +8.5% from the cup with handle pivot ₹87.75 (breakout 2026-08-20) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-26 | Breakout on 2026-09-11 over the pivot ₹110.49 on volume -41.0% vs normal; last close ₹94.78, -14.2% from the pivot — since fallen below the base's last low | no | short advance, second length, market new lows, breakout volume |
| Flat base | 2026-07-21 | Breakout on 2026-08-21 over the pivot ₹92.56; last close ₹94.78, +2.4% from the pivot | no | flat length, flat depth |
| Cup with handle | 2026-07-21 | Breakout on 2026-08-20 over the pivot ₹87.75; last close ₹94.78, +8.0% from the pivot | no | vs market, rounded, base length, shakeout, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
