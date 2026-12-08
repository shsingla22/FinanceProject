# CGCL — Capri Global Capital Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹252.50 is 17.2% above the last close ₹215.41.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/CGCL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +13.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹215.41 | ₹287.45 | ₹151.10 | 25.1% | ₹233.83 | ₹234.94 | 6,479,892 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹252.50 | 2026-11-11 | ₹252.50 |
| low −16% | 2026-12-04 | ₹211.52 |
| Pivot | 2026-11-11 | ₹252.50 |
| Last close | 2026-12-07 | ₹215.41 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.2% under the year's high ₹287.45 (2026-09-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.1% from ₹151.10 (2026-03-04) to ₹252.50 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 5.3%, 6.0%, 6.1%, 8.6%, 2.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 21.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.2% from the base's high ₹252.50 to its low ₹211.52 (2026-12-04) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -14.7% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +21.2% from the cup with handle pivot ₹208.40 (breakout 2026-06-12) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-04 | Second base forming for 63 sessions; pivot ₹287.45 is 33.4% above the last close ₹215.41 | no | on top |
| Flat base | 2026-07-10 | Breakout on 2026-09-03 over the pivot ₹264.53 on volume +101.7% vs normal; last close ₹215.41, -18.6% from the pivot — since fallen below the base's last low | no | flat depth |
| Double bottom | 2026-07-10 | Breakout on 2026-08-26 over the pivot ₹243.87 on volume +458.5% vs normal; last close ₹215.41, -11.7% from the pivot | no | vs market, base length |
| Base on top of base | 2026-06-15 | Breakout on 2026-06-30 over the pivot ₹225.99 on volume +679.3% vs normal; last close ₹215.41, -4.7% from the pivot | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-05-06 | Breakout on 2026-06-12 over the pivot ₹208.40 on volume +54.4% vs normal; last close ₹215.41, +3.4% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, shakeout |
| Double bottom | 2025-03-27 | Breakout on 2026-06-12 over the pivot ₹208.40 on volume +54.4% vs normal; last close ₹215.41, +3.4% from the pivot | no | vs market, base length, shakeout |
| Flat base | 2026-05-06 | Breakout on 2026-06-12 over the pivot ₹208.40 on volume +54.4% vs normal; last close ₹215.41, +3.4% from the pivot | no | clear uptrend |
| Base on top of base | 2026-04-10 | Breakout on 2026-05-04 over the pivot ₹191.56 on volume +263.7% vs normal; last close ₹215.41, +12.5% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-02-09 | Breakout on 2026-04-10 over the pivot ₹180.90 on volume -33.9% vs normal; last close ₹215.41, +19.1% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
