# ARMANFIN — ARMAN FIN SERV LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹1,680.90 is 8.9% above the last close ₹1,543.00.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/ARMANFIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,183). It ranks 1,183 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -4.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,543.00 | ₹2,158.60 | ₹1,301.00 | 28.5% | ₹1,540.72 | ₹1,749.07 | 44,684 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −10% | 2026-11-23 | ₹1,505.00 |
| base high ₹1,680.90 | 2026-11-26 | ₹1,680.90 |
| Pivot | 2026-11-26 | ₹1,680.90 |
| Last close | 2026-12-07 | ₹1,543.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.6% under the year's high ₹2,158.60 (2026-08-13) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 28.5% from ₹1,301.00 (2026-03-09) to ₹1,671.40 (2026-11-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 17.2%, 7.7%, 5.6%, 11.3%, 6.0%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 44.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.5% from the base's high ₹1,680.90 to its low ₹1,505.00 (2026-11-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +1.2% from the cup with handle pivot ₹1,652.20 (breakout 2026-05-05) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-13 | Breakout on 2026-09-04 over the pivot ₹2,045.00 on volume -14.9% vs normal; last close ₹1,543.00, -24.5% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-05-11 | Breakout on 2026-07-13 over the pivot ₹1,906.60 on volume +231.4% vs normal; last close ₹1,543.00, -19.1% from the pivot | no | clear uptrend, market new lows |
| Cup with handle | 2026-02-16 | Breakout on 2026-05-05 over the pivot ₹1,652.20 on volume +307.8% vs normal; last close ₹1,543.00, -6.6% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Base on top of base | 2026-04-10 | Breakout on 2026-05-05 over the pivot ₹1,652.20 on volume +307.8% vs normal; last close ₹1,543.00, -6.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-02-16 | Breakout on 2026-04-07 over the pivot ₹1,538.00 on volume -18.4% vs normal; last close ₹1,543.00, +0.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-01-07 | Breakout on 2026-02-16 over the pivot ₹1,690.00 on volume +341.7% vs normal; last close ₹1,543.00, -8.7% from the pivot (the same base also meets the flat base rules) | no | on top |
| Ascending base | 2026-01-07 | Breakout on 2026-02-16 over the pivot ₹1,675.50 on volume +341.7% vs normal; last close ₹1,543.00, -7.9% from the pivot | no | clear uptrend, three pullbacks, market pullbacks |
| Double bottom | 2025-11-17 | Breakout on 2026-01-07 over the pivot ₹1,599.00 on volume +152.5% vs normal; last close ₹1,543.00, -3.5% from the pivot | no | vs market, base length, second bottom, shakeout, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
