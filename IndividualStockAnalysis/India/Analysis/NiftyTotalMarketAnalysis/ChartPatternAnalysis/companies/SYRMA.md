# SYRMA — Syrma SGS Technology Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 54 sessions; pivot ₹1,822.60 is 9.8% above the last close ₹1,660.00.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/SYRMA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +104.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,660.00 | ₹1,822.60 | ₹634.50 | 8.9% | ₹1,567.79 | ₹1,464.83 | 1,497,205 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-07 | ₹1,634.80 |
| top +14% | 2026-09-18 | ₹1,764.00 |
| 2nd base low | 2026-10-23 | ₹1,399.90 |
| Pivot | 2026-10-01 | ₹1,822.60 |
| Last close | 2026-12-07 | ₹1,660.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-25): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-25): up 203.5% from ₹500.00 (2025-06-23) to ₹1,517.70 (2026-06-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 7.9%); ranges 15.3%, 5.9%, 7.2%, 7.0%, 7.9%, 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 49.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-11, 2026-09-18); 1 such down week(s) (2026-11-08) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-09-07 over ₹1,543.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.3% over that pivot, to ₹1,764.00 on 2026-09-18 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,399.90 is 9.3% under the first base's pivot ₹1,543.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 54 sessions (10.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-01 | Right side of the W forming for 45 sessions; pivot ₹1,686.00 is 1.6% above the last close ₹1,660.00 | no | vs market, base length |
| Base on top of base | 2026-06-25 | Breakout on 2026-09-07 over the pivot ₹1,543.00 on volume +935.5% vs normal; last close ₹1,660.00, +7.6% from the pivot (the same base also meets the base on top of base and flat base rules) | no | short advance, market new lows |
| Double bottom | 2026-06-25 | Breakout on 2026-08-10 over the pivot ₹1,468.00 on volume +159.9% vs normal; last close ₹1,660.00, +13.1% from the pivot | no | vs market, base length, second bottom, shakeout, upper half, no wedge |
| Flat base | 2026-05-12 | Breakout on 2026-06-03 over the pivot ₹1,188.00 on volume +18.4% vs normal; last close ₹1,660.00, +39.7% from the pivot | no | flat length, flat depth, breakout volume |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-05 over the pivot ₹1,032.00 on volume +101.1% vs normal; last close ₹1,660.00, +60.9% from the pivot | no | second length, market new lows |
| Base on top of base | 2026-02-06 | Breakout on 2026-04-15 over the pivot ₹895.00 on volume +6.9% vs normal; last close ₹1,660.00, +85.5% from the pivot | no | clear uptrend, breakout volume |
| Cup with handle | 2026-02-09 | Breakout on 2026-04-08 over the pivot ₹841.45 on volume -32.6% vs normal; last close ₹1,660.00, +97.3% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Flat base | 2026-01-05 | Breakout on 2026-01-30 over the pivot ₹760.00 on volume +1119.5% vs normal; last close ₹1,660.00, +118.4% from the pivot | no | clear uptrend, flat length, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
