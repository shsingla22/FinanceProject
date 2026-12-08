# GVT&D — GE Vernova T&D India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹4,518.00 is 9.0% above the last close ₹4,145.00.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/GVT_D.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +48.0%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,145.00 | ₹5,650.00 | ₹2,523.20 | 26.6% | ₹4,125.95 | ₹4,422.61 | 763,588 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −11% | 2026-11-25 | ₹4,025.00 |
| base high ₹4,518.00 | 2026-12-01 | ₹4,518.00 |
| Pivot | 2026-12-01 | ₹4,518.00 |
| Last close | 2026-12-07 | ₹4,145.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.0% under the year's high ₹5,650.00 (2026-06-23) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 76.9% from ₹2,523.20 (2026-01-21) to ₹4,464.80 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 9.8%, 7.0%, 6.1%, 7.1%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 89.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.9% from the base's high ₹4,518.00 to its low ₹4,025.00 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-12 | Breakout on 2026-09-08 over the pivot ₹4,549.00 on volume +349.9% vs normal; last close ₹4,145.00, -8.9% from the pivot | no | clear uptrend, flat length |
| Base on top of base | 2026-05-07 | Breakout on 2026-05-27 over the pivot ₹4,962.40 on volume +71.1% vs normal; last close ₹4,145.00, -16.5% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Cup with handle | 2026-03-06 | Breakout on 2026-04-23 over the pivot ₹4,344.00 on volume +257.6% vs normal; last close ₹4,145.00, -4.6% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2026-02-04 | Breakout on 2026-04-23 over the pivot ₹4,344.00 on volume +257.6% vs normal; last close ₹4,145.00, -4.6% from the pivot | no | flat depth, sideways |
| Base on top of base | 2025-10-03 | Breakout on 2026-02-03 over the pivot ₹3,323.80 on volume +34.0% vs normal; last close ₹4,145.00, +24.7% from the pivot | no | on top, breakout volume |
| Cup with handle | 2025-11-03 | Breakout on 2025-12-22 over the pivot ₹3,083.00 on volume +167.9% vs normal; last close ₹4,145.00, +34.4% from the pivot | no | vs market, base length, upper half, above 10wk |
| Double bottom | 2025-11-03 | Breakout on 2025-12-22 over the pivot ₹3,083.00 on volume +167.9% vs normal; last close ₹4,145.00, +34.4% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
