# STAR — Strides Pharma Science Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 29 sessions; pivot ₹1,116.40 is 12.8% above the last close ₹990.05.** Does not qualify — fails clear uptrend, flat depth, sideways.

![weekly chart with the general market](../charts/STAR.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +8.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹990.05 | ₹1,260.90 | ₹768.65 | 21.5% | ₹1,018.03 | ₹1,059.27 | 328,754 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,116.40 | 2026-10-27 | ₹1,116.40 |
| low −16% | 2026-11-23 | ₹938.00 |
| Pivot | 2026-10-27 | ₹1,116.40 |
| Last close | 2026-12-07 | ₹990.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.5% under the year's high ₹1,260.90 (2026-09-21) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.2% from ₹768.65 (2026-01-29) to ₹1,116.40 (2026-10-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 7.3%, 5.4%, 7.5%, 4.6%, 5.0%, 3.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 15.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 29 sessions (5.8 weeks) from 2026-10-27 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.0% from the base's high ₹1,116.40 to its low ₹938.00 (2026-11-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.3% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +1.5% from the double bottom pivot ₹1,100.00 (breakout 2026-09-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-12 | Breakout on 2026-09-07 over the pivot ₹1,149.80 on volume +678.4% vs normal; last close ₹990.05, -13.9% from the pivot | no | vs market |
| Double bottom | 2026-06-23 | Breakout on 2026-09-07 over the pivot ₹1,100.00 on volume +678.4% vs normal; last close ₹990.05, -10.0% from the pivot | no | vs market, base length |
| Flat base | 2026-06-23 | Breakout on 2026-09-07 over the pivot ₹1,149.80 on volume +678.4% vs normal; last close ₹990.05, -13.9% from the pivot | no | flat depth, sideways |
| Base on top of base | 2026-04-07 | Breakout on 2026-04-23 over the pivot ₹1,019.80 on volume +317.8% vs normal; last close ₹990.05, -2.9% from the pivot | no | clear uptrend, second length, market new lows |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-01 over the pivot ₹952.85 on volume -20.8% vs normal; last close ₹990.05, +3.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, breakout volume |
| Double bottom | 2026-02-10 | Breakout on 2026-03-12 over the pivot ₹909.00 on volume -49.8% vs normal; last close ₹990.05, +8.9% from the pivot | no | clear uptrend, depth, base length, breakout volume |
| Double bottom | 2025-11-03 | Breakout on 2026-01-06 over the pivot ₹973.90 on volume +78.3% vs normal; last close ₹990.05, +1.7% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
