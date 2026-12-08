# ATHERENERG — Ather Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹2,021.50 is 4.4% above the last close ₹1,936.70.** Does not qualify — fails flat length.

![weekly chart with the general market](../charts/ATHERENERG.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +173.2%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,936.70 | ₹2,021.50 | ₹589.00 | 4.2% | ₹1,751.58 | ₹1,445.26 | 3,172,786 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,021.50 | 2026-11-16 | ₹2,021.50 |
| low −8% | 2026-11-25 | ₹1,861.00 |
| Pivot | 2026-11-16 | ₹2,021.50 |
| Last close | 2026-12-07 | ₹1,936.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 243.2% from ₹589.00 (2026-01-21) to ₹2,021.50 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 8.3%, 7.0%, 5.5%, 1.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 102.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 7.9% from the base's high ₹2,021.50 to its low ₹1,861.00 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 7.9% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-03 | Breakout on 2026-06-29 over the pivot ₹1,069.00 on volume +144.3% vs normal; last close ₹1,936.70, +81.2% from the pivot | no | second length, market new lows |
| Base on top of base | 2026-04-13 | Breakout on 2026-06-03 over the pivot ₹1,003.90 on volume +160.3% vs normal; last close ₹1,936.70, +92.9% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows |
| Cup with handle | 2026-01-01 | Breakout on 2026-03-18 over the pivot ₹749.50 on volume +189.1% vs normal; last close ₹1,936.70, +158.4% from the pivot | no | vs market, base length, upper half, above 10wk, handle drop |
| Double bottom | 2025-10-21 | Breakout on 2026-03-18 over the pivot ₹749.50 on volume +189.1% vs normal; last close ₹1,936.70, +158.4% from the pivot | no | vs market, second bottom, upper half, above 10wk, handle drop |
| Flat base | 2026-02-19 | Breakout on 2026-03-18 over the pivot ₹749.50 on volume +189.1% vs normal; last close ₹1,936.70, +158.4% from the pivot | no | flat length |
| Flat base | 2025-12-01 | Breakout on 2025-12-31 over the pivot ₹747.95 on volume -47.1% vs normal; last close ₹1,936.70, +158.9% from the pivot | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
