# PANACEABIO — PANACEA BIOTEC LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹383.00 is 3.1% above the last close ₹371.40.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/PANACEABIO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,126). It ranks 1,126 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +2.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹371.40 | ₹647.00 | ₹292.40 | 42.6% | ₹344.90 | ₹415.14 | 93,053 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹383.00 | 2026-11-16 | ₹383.00 |
| low −15% | 2026-11-26 | ₹326.50 |
| Pivot | 2026-11-16 | ₹383.00 |
| Last close | 2026-12-07 | ₹371.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.8% under the year's high ₹647.00 (2026-06-09) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.0% from ₹292.40 (2026-03-30) to ₹383.00 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 15.4%, 10.3%, 5.7%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 38.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.8% from the base's high ₹383.00 to its low ₹326.50 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -7.6% from the cup with handle pivot ₹414.50 (breakout 2026-05-19) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-16 | Breakout on 2026-12-07 over the pivot ₹361.85 on volume +511.3% vs normal; last close ₹371.40, +2.6% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-11-16 | Breakout on 2026-12-07 over the pivot ₹363.00 on volume +511.3% vs normal; last close ₹371.40, +2.3% from the pivot | no | clear uptrend, depth, vs market, base length |
| Double bottom | 2025-09-17 | Breakout on 2026-06-04 over the pivot ₹448.00 on volume +2013.1% vs normal; last close ₹371.40, -17.1% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-05-19 | Breakout on 2026-06-04 over the pivot ₹443.90 on volume +2013.1% vs normal; last close ₹371.40, -16.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-01-08 | Breakout on 2026-05-19 over the pivot ₹414.50 on volume +86.9% vs normal; last close ₹371.40, -10.4% from the pivot | no | clear uptrend, vs market, upper half |
| Flat base | 2026-03-11 | Breakout on 2026-04-28 over the pivot ₹375.20 on volume +34.9% vs normal; last close ₹371.40, -1.0% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
