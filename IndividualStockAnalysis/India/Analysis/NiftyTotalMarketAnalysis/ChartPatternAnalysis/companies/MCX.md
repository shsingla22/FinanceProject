# MCX — Multi Commodity Exchange of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Ascending base: Breakout on 2026-11-26 over the pivot ₹3,774.00 on volume +133.0% vs normal; last close ₹4,072.00, +7.9% from the pivot.** Does not qualify — fails three pullbacks, market pullbacks.

![weekly chart with the general market](../charts/MCX.png)

**The market around it.** Its size segment is the Nifty 500. Over the last year: the stock +99.4%, Nifty 500 +1.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,072.00 | ₹4,128.00 | ₹1,950.00 | 1.4% | ₹3,558.56 | ₹3,175.16 | 2,377,118 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-10-12 | ₹3,415.00 |
| −13% | 2026-10-26 | ₹2,985.00 |
| high 2 | 2026-11-03 | ₹3,538.00 |
| −8% | 2026-11-04 | ₹3,252.00 |
| high 3 | 2026-11-18 | ₹3,774.00 |
| −8% | 2026-11-23 | ₹3,455.00 |
| Pivot | 2026-11-18 | ₹3,774.00 |
| Breakout | 2026-11-26 | ₹3,835.00 |
| Last close | 2026-12-07 | ₹4,072.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.9% under the year's high ₹3,481.40 (2026-09-25); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 114.0% from ₹1,596.00 (2025-10-03) to ₹3,415.00 (2026-10-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 12.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 42.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 12.6% (2026-10-12 → 2026-10-26); 8.1% (2026-11-03 → 2026-11-04); 8.5% (2026-11-18 → 2026-11-23) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹2,985.00 → ₹3,252.00 → ₹3,455.00 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: -1.0%; +1.1%; +0.5% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a base on top of base broke out on 2026-09-24, +0.4% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 6.2 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | +133.0% against the 50-day average on 2026-11-26 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,835.00, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-25 | Breakout on 2026-11-03 over the pivot ₹3,415.00 on volume +152.4% vs normal; last close ₹4,072.00, +19.2% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2026-09-24 | Breakout on 2026-11-03 over the pivot ₹3,481.40 on volume +152.4% vs normal; last close ₹4,072.00, +17.0% from the pivot (the same base also meets the flat base rules) | no | on top |
| Cup with handle | 2026-05-21 | Breakout on 2026-09-24 over the pivot ₹3,400.00 on volume +84.0% vs normal; last close ₹4,072.00, +19.8% from the pivot | no | vs market |
| Base on top of base | 2026-08-31 | Breakout on 2026-09-24 over the pivot ₹3,400.00 on volume +84.0% vs normal; last close ₹4,072.00, +19.8% from the pivot (the same base also meets the flat base rules) | no | second length |
| Flat base | 2026-07-02 | Breakout on 2026-08-18 over the pivot ₹3,038.00 on volume +17.9% vs normal; last close ₹4,072.00, +34.0% from the pivot | no | clear uptrend, flat depth, breakout volume |
| Double bottom | 2026-05-21 | Breakout on 2026-08-12 over the pivot ₹2,942.10 on volume +110.4% vs normal; last close ₹4,072.00, +38.4% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, handle drop |
| Double bottom | 2026-07-02 | Breakout on 2026-08-12 over the pivot ₹2,942.10 on volume +110.4% vs normal; last close ₹4,072.00, +38.4% from the pivot | no | clear uptrend, vs market, base length |
| Base on top of base | 2026-04-15 | Breakout on 2026-04-29 over the pivot ₹2,915.00 on volume -25.0% vs normal; last close ₹4,072.00, +39.7% from the pivot | no | second length, market new lows, breakout volume |
| Base on top of base | 2026-03-17 | Breakout on 2026-04-13 over the pivot ₹2,708.80 on volume +4.6% vs normal; last close ₹4,072.00, +50.3% from the pivot (the same base also meets the flat base rules) | no | on top, second length, breakout volume |
| Cup with handle | 2026-01-29 | Breakout on 2026-03-17 over the pivot ₹2,623.90 on volume -5.6% vs normal; last close ₹4,072.00, +55.2% from the pivot | no | vs market, rounded, base length, breakout volume |
| Ascending base | 2025-08-18 | Breakout on 2026-01-28 over the pivot ₹2,499.00 on volume +182.6% vs normal; last close ₹4,072.00, +62.9% from the pivot | no | three pullbacks, market pullbacks |
| Base on top of base | 2025-11-27 | Breakout on 2025-12-22 over the pivot ₹2,103.20 on volume +23.1% vs normal; last close ₹4,072.00, +93.6% from the pivot | no | second length, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
