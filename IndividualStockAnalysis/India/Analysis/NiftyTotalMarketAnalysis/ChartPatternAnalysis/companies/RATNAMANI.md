# RATNAMANI — Ratnamani Metals & Tubes Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹2,560.00 is 13.6% above the last close ₹2,254.30.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/RATNAMANI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -5.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,254.30 | ₹3,345.00 | ₹1,936.50 | 32.6% | ₹2,373.50 | ₹2,510.60 | 28,719 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,560.00 | 2026-11-13 | ₹2,560.00 |
| low −13% | 2026-12-01 | ₹2,222.30 |
| Pivot | 2026-11-13 | ₹2,560.00 |
| Last close | 2026-12-07 | ₹2,254.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.5% under the year's high ₹3,345.00 (2026-05-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.2% from ₹1,936.50 (2026-02-11) to ₹2,560.00 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 7.2%, 6.6%, 7.3%, 3.6%, 1.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 13.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.2% from the base's high ₹2,560.00 to its low ₹2,222.30 (2026-12-01) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-10-27 | Breakout on 2026-04-24 over the pivot ₹2,582.00 on volume +28.0% vs normal; last close ₹2,254.30, -12.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop, breakout volume |
| Base on top of base | 2026-02-23 | Breakout on 2026-04-24 over the pivot ₹2,582.00 on volume +28.0% vs normal; last close ₹2,254.30, -12.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, breakout volume |
| Double bottom | 2026-02-23 | Breakout on 2026-04-17 over the pivot ₹2,460.00 on volume -62.1% vs normal; last close ₹2,254.30, -8.4% from the pivot | no | clear uptrend, base length, breakout volume |
| Double bottom | 2025-10-27 | Breakout on 2026-02-18 over the pivot ₹2,399.90 on volume +2267.1% vs normal; last close ₹2,254.30, -6.1% from the pivot | no | clear uptrend, prior uptrend, vs market |
| Ascending base | 2025-12-12 | Breakout on 2026-02-18 over the pivot ₹2,467.00 on volume +2267.1% vs normal; last close ₹2,254.30, -8.6% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
