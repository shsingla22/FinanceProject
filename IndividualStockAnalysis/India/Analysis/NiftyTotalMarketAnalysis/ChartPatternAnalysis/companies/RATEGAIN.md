# RATEGAIN — Rategain Travel Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Ascending base: Ascending base forming for 173 sessions; pivot ₹735.90 is 18.8% above the last close ₹619.30.** Does not qualify — fails clear uptrend, prior uptrend, higher lows, market pullbacks.

![weekly chart with the general market](../charts/RATEGAIN.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -10.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹619.30 | ₹1,050.00 | ₹437.00 | 41.0% | ₹724.74 | ₹822.86 | 394,426 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-03-25 | ₹499.90 |
| −13% | 2026-03-30 | ₹437.00 |
| high 2 | 2026-05-11 | ₹683.45 |
| −11% | 2026-05-14 | ₹611.10 |
| high 3 | 2026-05-22 | ₹735.90 |
| −17% | 2026-12-04 | ₹607.35 |
| Pivot | 2026-05-22 | ₹735.90 |
| Last close | 2026-12-07 | ₹619.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.6% under the year's high ₹741.60 (2025-10-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.1% from ₹412.85 (2025-04-07) to ₹499.90 (2026-03-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 10.7%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 46.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-30, 2026-05-22, 2026-08-07); 2 such down week(s) (2026-11-08, 2026-11-13) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 12.6% (2026-03-25 → 2026-03-30); 10.6% (2026-05-11 → 2026-05-14); 17.5% (2026-05-22 → 2026-12-04) | ✅ pass |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹437.00 → ₹611.10 → ₹607.35 | ❌ **fail** |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: -4.4%; -0.8%; +6.2% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a double bottom broke out on 2025-11-17, -29.5% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 34.4 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-01 | Breakout on 2026-04-27 over the pivot ₹590.00 on volume -47.1% vs normal; last close ₹619.30, +5.0% from the pivot | no | vs market, second bottom, middle, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
