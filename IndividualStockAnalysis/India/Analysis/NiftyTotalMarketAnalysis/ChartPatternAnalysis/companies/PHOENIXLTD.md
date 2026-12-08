# PHOENIXLTD — Phoenix Mills Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-16 over the pivot ₹1,861.70 on volume +140.4% vs normal; last close ₹2,200.00, +18.2% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/PHOENIXLTD.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +27.2%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,200.00 | ₹2,564.70 | ₹1,465.60 | 14.2% | ₹2,089.30 | ₹1,972.20 | 615,845 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −10% | 2026-06-03 | ₹1,675.00 |
| base high ₹1,861.70 | 2026-06-15 | ₹1,861.70 |
| Pivot | 2026-06-15 | ₹1,861.70 |
| Breakout | 2026-06-16 | ₹1,868.20 |
| Last close | 2026-12-07 | ₹2,200.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.9% under the year's high ₹1,993.00 (2026-01-12); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.3% from ₹1,402.50 (2025-08-11) to ₹1,855.90 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 6.9%, 6.5%, 4.5%, 6.3%, 5.8%, 7.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-15) traded 72.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 27 sessions (5.4 weeks) from 2026-05-07 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 10.0% from the base's high ₹1,861.70 to its low ₹1,675.00 (2026-06-03) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +140.4% against the 50-day average on 2026-06-16 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,868.20, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Breakout on 2026-11-30 over the pivot ₹2,327.90 on volume +207.7% vs normal; last close ₹2,200.00, -5.5% from the pivot | no | second length, market new lows |
| Base on top of base | 2026-07-13 | Breakout on 2026-11-11 over the pivot ₹2,169.80 on volume +36.7% vs normal; last close ₹2,200.00, +1.4% from the pivot (the same base also meets the flat base rules) | no | breakout volume |
| Cup with handle | 2026-09-24 | Breakout on 2026-10-29 over the pivot ₹1,935.00 on volume -22.8% vs normal; last close ₹2,200.00, +13.7% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-07-14 | Breakout on 2026-10-29 over the pivot ₹1,935.00 on volume -22.8% vs normal; last close ₹2,200.00, +13.7% from the pivot | no | upper half, above 10wk, breakout volume |
| Flat base | 2025-11-07 | Breakout on 2025-12-15 over the pivot ₹1,785.60 on volume +48.5% vs normal; last close ₹2,200.00, +23.2% from the pivot | no | prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
