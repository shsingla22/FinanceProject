# VENUSPIPES — VENUS PIPES & TUBES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹1,939.50 is 11.8% above the last close ₹1,734.10.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/VENUSPIPES.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 881). It ranks 881 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +35.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,734.10 | ₹2,347.90 | ₹890.00 | 26.1% | ₹1,806.87 | ₹1,743.79 | 161,345 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,939.50 | 2026-11-12 | ₹1,939.50 |
| low −13% | 2026-11-23 | ₹1,690.00 |
| Pivot | 2026-11-12 | ₹1,939.50 |
| Last close | 2026-12-07 | ₹1,734.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.4% under the year's high ₹2,347.90 (2026-09-21) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 117.9% from ₹890.00 (2026-03-30) to ₹1,939.50 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 5 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 10.0%, 9.7%, 4.3%, 5.1%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 13.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.9% from the base's high ₹1,939.50 to its low ₹1,690.00 (2026-11-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +27.7% from the saucer with handle pivot ₹1,519.00 (breakout 2026-06-19) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-18 | Second base forming for 54 sessions; pivot ₹2,347.90 is 35.4% above the last close ₹1,734.10 | no | short advance, on top |
| Base on top of base | 2026-07-01 | Breakout on 2026-09-08 over the pivot ₹1,875.00 on volume +738.1% vs normal; last close ₹1,734.10, -7.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-07-07 | Breakout on 2026-09-07 over the pivot ₹1,672.00 on volume +435.7% vs normal; last close ₹1,734.10, +3.7% from the pivot | no | vs market, base length, upper half, above 10wk |
| Saucer with handle | 2025-09-23 | Breakout on 2026-06-19 over the pivot ₹1,519.00 on volume +637.9% vs normal; last close ₹1,734.10, +14.2% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, above 10wk, no wedge |
| Flat base | 2026-04-28 | Breakout on 2026-06-19 over the pivot ₹1,519.00 on volume +637.9% vs normal; last close ₹1,734.10, +14.2% from the pivot | no | clear uptrend, flat depth |
| Flat base | 2026-01-05 | Breakout on 2026-02-10 over the pivot ₹1,216.80 on volume +46.1% vs normal; last close ₹1,734.10, +42.5% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
