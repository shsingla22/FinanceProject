# GOCLCORP — GOCL CORPORATION LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹349.00 is 11.2% above the last close ₹313.90.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/GOCLCORP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,198). It ranks 1,198 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +2.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹313.90 | ₹461.40 | ₹223.35 | 32.0% | ₹331.91 | ₹378.74 | 60,699 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹349.00 | 2026-11-11 | ₹349.00 |
| low −13% | 2026-12-04 | ₹305.00 |
| Pivot | 2026-11-11 | ₹349.00 |
| Last close | 2026-12-07 | ₹313.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.4% under the year's high ₹461.40 (2026-09-18) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 56.3% from ₹223.35 (2026-03-23) to ₹349.00 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 6.0%, 4.7%, 5.9%, 9.7%, 3.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 24.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.6% from the base's high ₹349.00 to its low ₹305.00 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -22.4% from the cup with handle pivot ₹449.65 (breakout 2026-09-17) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-03 | Second base forming for 129 sessions; pivot ₹461.40 is 47.0% above the last close ₹313.90 | no | clear uptrend, short advance, on top |
| Cup with handle | 2026-06-22 | Breakout on 2026-09-17 over the pivot ₹449.65 on volume +370.7% vs normal; last close ₹313.90, -30.2% from the pivot — since fallen below the base's last low | no | vs market, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2026-06-22 | Breakout on 2026-09-17 over the pivot ₹449.65 on volume +370.7% vs normal; last close ₹313.90, -30.2% from the pivot | no | vs market, second bottom |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-26 over the pivot ₹348.00 on volume +116.4% vs normal; last close ₹313.90, -9.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Cup with handle | 2026-02-12 | Breakout on 2026-04-15 over the pivot ₹294.45 on volume -46.7% vs normal; last close ₹313.90, +6.6% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, shakeout, upper half, above 10wk, no wedge, handle drop, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
