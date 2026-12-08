# KARURVYSYA — Karur Vysya Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 34 sessions; pivot ₹397.85 is 14.3% above the last close ₹348.00 (the same base also meets the base on top of base and flat base rules).** Does not qualify — fails on top, market new lows.

![weekly chart with the general market](../charts/KARURVYSYA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +37.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹348.00 | ₹397.85 | ₹236.63 | 12.5% | ₹356.61 | ₹329.96 | 4,456,471 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-19 | ₹370.05 |
| top +3% | 2026-10-19 | ₹376.25 |
| 2nd base low | 2026-12-04 | ₹324.75 |
| Pivot | 2026-11-17 | ₹397.85 |
| Last close | 2026-12-07 | ₹348.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-26): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-26): up 77.7% from ₹201.82 (2025-09-04) to ₹358.65 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.6%); ranges 10.6%, 6.4%, 6.3%, 5.7%, 16.2%, 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 43.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 2 such down week(s) (2026-10-23, 2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-19 over ₹365.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.8% over that pivot, to ₹376.25 on 2026-10-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹324.75 is 11.2% under the first base's pivot ₹365.90 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 34 sessions (6.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-21 | Breakout on 2026-11-05 over the pivot ₹360.05 on volume +44.3% vs normal; last close ₹348.00, -3.3% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Base on top of base | 2026-08-26 | Breakout on 2026-10-19 over the pivot ₹365.90 on volume +508.5% vs normal; last close ₹348.00, -4.9% from the pivot (the same base also meets the flat base rules) | no | on top |
| Base on top of base | 2026-08-03 | Breakout on 2026-08-26 over the pivot ₹351.80 on volume -6.5% vs normal; last close ₹348.00, -1.1% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, breakout volume |
| Cup with handle | 2026-02-25 | Breakout on 2026-07-21 over the pivot ₹322.00 on volume +2755.5% vs normal; last close ₹348.00, +8.1% from the pivot | no | handle length, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2026-05-07 | Breakout on 2026-07-21 over the pivot ₹322.00 on volume +2755.5% vs normal; last close ₹348.00, +8.1% from the pivot | no | flat depth |
| Double bottom | 2026-05-07 | Breakout on 2026-07-06 over the pivot ₹301.00 on volume +48.3% vs normal; last close ₹348.00, +15.6% from the pivot | no | vs market, base length |
| Base on top of base | 2026-01-05 | Breakout on 2026-01-27 over the pivot ₹280.45 on volume +2370.7% vs normal; last close ₹348.00, +24.1% from the pivot | no | second length |
| Base on top of base | 2025-10-27 | Breakout on 2025-12-26 over the pivot ₹258.50 on volume +656.0% vs normal; last close ₹348.00, +34.6% from the pivot (the same base also meets the flat base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
