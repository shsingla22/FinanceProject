# TATACAP — Tata Capital Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2025-12-23 over the pivot ₹336.65; last close ₹334.80, -0.5% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/TATACAP.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +3.7%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹334.80 | ₹390.20 | ₹296.00 | 14.2% | ₹333.28 | ₹343.47 | 2,179,921 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹336.65 | 2025-10-17 | ₹336.65 |
| low −6% | 2025-11-21 | ₹315.10 |
| Pivot | 2025-10-17 | ₹336.65 |
| Breakout | 2025-12-23 | ₹344.00 |
| Last close | 2026-12-07 | ₹334.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 4 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 4 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-05) traded 21.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 45 sessions (9.0 weeks) from 2025-10-17 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 6.4% from the base's high ₹336.65 to its low ₹315.10 (2025-11-21) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 6.4% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | — | — n/a |
| Pivot and breakout | The stock charges upward from the base. | closed ₹344.00, +2.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-06 | Handle forming for 17 sessions; pivot ₹362.00 is 8.1% above the last close ₹334.80 | no | rounded, upper half, above 10wk |
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹362.00 is 8.1% above the last close ₹334.80 | no | prior uptrend, flat length |
| Double bottom | 2026-06-19 | Breakout on 2026-08-06 over the pivot ₹377.90 on volume +131.4% vs normal; last close ₹334.80, -11.4% from the pivot — since fallen below the base's last low | no | prior uptrend, depth, vs market, base length, shakeout, upper half, no wedge |
| Base on top of base | 2026-06-19 | Breakout on 2026-08-06 over the pivot ₹379.95 on volume +131.4% vs normal; last close ₹334.80, -11.9% from the pivot — since fallen below the base's last low (the same base also meets the ascending base rules) | no | prior uptrend, market new lows |
| Double bottom | 2026-01-20 | Breakout on 2026-06-19 over the pivot ₹346.00 on volume +1859.4% vs normal; last close ₹334.80, -3.2% from the pivot | no | prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
