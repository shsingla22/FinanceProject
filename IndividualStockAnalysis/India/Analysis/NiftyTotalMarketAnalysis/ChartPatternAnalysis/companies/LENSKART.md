# LENSKART — Lenskart Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Ascending base: Ascending base forming for 131 sessions; pivot ₹762.75 is 6.0% above the last close ₹719.60 (the same base also meets the flat base rules).** Does not qualify — fails three pullbacks, market pullbacks.

![weekly chart with the general market](../charts/LENSKART.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +67.2%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹719.60 | ₹762.75 | ₹402.00 | 5.7% | ₹699.04 | ₹623.50 | 7,736,053 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-06-01 | ₹532.50 |
| −9% | 2026-06-24 | ₹482.15 |
| high 2 | 2026-09-18 | ₹725.00 |
| −15% | 2026-10-23 | ₹615.20 |
| high 3 | 2026-11-05 | ₹762.75 |
| −9% | 2026-12-04 | ₹695.60 |
| Pivot | 2026-11-05 | ₹762.75 |
| Last close | 2026-12-07 | ₹719.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.5% under the year's high ₹557.65 (2026-04-15) | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.5% from ₹356.10 (2025-11-10) to ₹532.50 (2026-06-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 7.2%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 49.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-21, 2026-09-04, 2026-12-04); 1 such down week(s) (2026-08-28) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 9.5% (2026-06-01 → 2026-06-24); 15.1% (2026-09-18 → 2026-10-23); 8.8% (2026-11-05 → 2026-12-04) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹482.15 → ₹615.20 → ₹695.60 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: +3.1%; -6.2%; +3.6% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a base on top of base broke out on 2026-02-27, -0.1% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 26.0 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-27 | Breakout on 2026-08-10 over the pivot ₹575.70 on volume -21.6% vs normal; last close ₹719.60, +25.0% from the pivot | no | second length, market new lows, breakout volume |
| Flat base | 2026-04-15 | Breakout on 2026-07-27 over the pivot ₹563.00 on volume -47.8% vs normal; last close ₹719.60, +27.8% from the pivot | no | flat depth, breakout volume |
| Flat base | 2026-02-27 | Breakout on 2026-04-10 over the pivot ₹543.90 on volume +35.8% vs normal; last close ₹719.60, +32.3% from the pivot | no | breakout volume |
| Base on top of base | 2026-02-12 | Breakout on 2026-02-27 over the pivot ₹533.00 on volume +44.8% vs normal; last close ₹719.60, +35.0% from the pivot | no | second length, market new lows |
| Double bottom | 2025-12-22 | Breakout on 2026-02-12 over the pivot ₹476.30 on volume +1406.5% vs normal; last close ₹719.60, +51.1% from the pivot | no | vs market, base length, second bottom |
| Flat base | 2025-12-22 | Breakout on 2026-02-12 over the pivot ₹495.00 on volume +1406.5% vs normal; last close ₹719.60, +45.4% from the pivot | no | flat depth |
| Ascending base | 2025-11-13 | Breakout on 2025-12-19 over the pivot ₹448.80; last close ₹719.60, +60.3% from the pivot | no | three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
