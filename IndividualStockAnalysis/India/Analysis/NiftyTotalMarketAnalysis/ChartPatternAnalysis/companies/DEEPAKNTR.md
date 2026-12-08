# DEEPAKNTR — Deepak Nitrite Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 36 sessions; pivot ₹1,667.80 is 3.4% above the last close ₹1,613.60.** Does not qualify — fails clear uptrend.

![weekly chart with the general market](../charts/DEEPAKNTR.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +4.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,613.60 | ₹1,897.90 | ₹1,280.00 | 15.0% | ₹1,561.29 | ₹1,628.98 | 305,561 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,667.80 | 2026-10-15 | ₹1,667.80 |
| low −15% | 2026-10-23 | ₹1,421.20 |
| Pivot | 2026-10-15 | ₹1,667.80 |
| Last close | 2026-12-07 | ₹1,613.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.1% under the year's high ₹1,897.90 (2026-05-12) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.3% from ₹1,280.00 (2026-03-30) to ₹1,667.80 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 6.1%, 6.0%, 5.5%, 5.2%, 6.0%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 38.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 36 sessions (7.2 weeks) from 2026-10-15 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.8% from the base's high ₹1,667.80 to its low ₹1,421.20 (2026-10-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -6.3% from the cup with handle pivot ₹1,780.00 (breakout 2026-05-06) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Second base forming for 17 sessions; pivot ₹1,629.90 is 1.0% above the last close ₹1,613.60 | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-10-15 | Breakout on 2026-11-12 over the pivot ₹1,615.00 on volume -31.6% vs normal; last close ₹1,613.60, -0.1% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-08-05 | Breakout on 2026-11-12 over the pivot ₹1,615.00 on volume -31.6% vs normal; last close ₹1,613.60, -0.1% from the pivot | no | clear uptrend, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-06 over the pivot ₹1,780.00 on volume +65.2% vs normal; last close ₹1,613.60, -9.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, shakeout, no wedge |
| Cup with handle | 2025-12-29 | Breakout on 2026-02-10 over the pivot ₹1,699.90 on volume +19.8% vs normal; last close ₹1,613.60, -5.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
