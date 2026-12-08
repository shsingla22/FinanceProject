# SHARDACROP — Sharda Cropchem Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹750.00 is 9.1% above the last close ₹687.20.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/SHARDACROP.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -21.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹687.20 | ₹1,297.00 | ₹622.50 | 47.0% | ₹688.62 | ₹785.86 | 130,179 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹750.00 | 2026-11-12 | ₹750.00 |
| low −15% | 2026-11-23 | ₹638.00 |
| Pivot | 2026-11-12 | ₹750.00 |
| Last close | 2026-12-07 | ₹687.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 42.2% under the year's high ₹1,297.00 (2026-02-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.5% from ₹622.50 (2026-10-26) to ₹750.00 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 9.9%, 11.8%, 7.4%, 2.8%, 4.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 108.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.9% from the base's high ₹750.00 to its low ₹638.00 (2026-11-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-10-30 | Breakout on 2026-01-29 over the pivot ₹949.70 on volume +1794.2% vs normal; last close ₹687.20, -27.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, above 10wk, handle drop |
| Double bottom | 2025-09-02 | Breakout on 2026-01-29 over the pivot ₹949.70 on volume +1794.2% vs normal; last close ₹687.20, -27.6% from the pivot — since fallen below the base's last low | no | vs market, second bottom, upper half, above 10wk, handle drop |
| Double bottom | 2025-10-30 | Breakout on 2026-01-29 over the pivot ₹949.70 on volume +1794.2% vs normal; last close ₹687.20, -27.6% from the pivot | no | clear uptrend, vs market, second bottom |
| Double bottom | 2025-12-16 | Breakout on 2026-01-29 over the pivot ₹887.95 on volume +1794.2% vs normal; last close ₹687.20, -22.6% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Flat base | 2025-12-16 | Breakout on 2026-01-29 over the pivot ₹949.70 on volume +1794.2% vs normal; last close ₹687.20, -27.6% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
