# IFBIND — IFB Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 35 sessions; pivot ₹1,232.50 is 8.4% above the last close ₹1,137.50.** Does not qualify — fails clear uptrend, flat depth.

![weekly chart with the general market](../charts/IFBIND.png)

**The market around it.** It ranks 837 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -31.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,137.50 | ₹1,729.50 | ₹883.20 | 34.2% | ₹1,120.40 | ₹1,232.05 | 30,899 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,232.50 | 2026-10-16 | ₹1,232.50 |
| low −18% | 2026-10-30 | ₹1,011.70 |
| Pivot | 2026-10-16 | ₹1,232.50 |
| Last close | 2026-12-07 | ₹1,137.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 39.0% under the year's high ₹2,019.80 (2025-10-31) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 39.5% from ₹883.20 (2026-03-30) to ₹1,232.50 (2026-10-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 10.0%, 6.4%, 5.1%, 4.8%, 5.1%, 3.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 101.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 35 sessions (7.0 weeks) from 2026-10-16 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.9% from the base's high ₹1,232.50 to its low ₹1,011.70 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-29 | Breakout on 2026-07-10 over the pivot ₹1,347.00 on volume +296.4% vs normal; last close ₹1,137.50, -15.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Flat base | 2026-05-06 | Breakout on 2026-05-29 over the pivot ₹1,250.00 on volume +544.2% vs normal; last close ₹1,137.50, -9.0% from the pivot | no | clear uptrend, flat length, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
