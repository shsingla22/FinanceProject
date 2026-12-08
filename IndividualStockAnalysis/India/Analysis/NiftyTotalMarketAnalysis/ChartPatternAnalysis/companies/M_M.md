# M&M — Mahindra & Mahindra Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 11 sessions; pivot ₹3,570.00 is 5.9% above the last close ₹3,370.00.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/M_M.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -9.9%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,370.00 | ₹3,839.90 | ₹2,744.30 | 12.2% | ₹3,176.94 | ₹3,171.42 | 2,907,376 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-19 | ₹3,509.00 |
| top +3% | 2026-11-20 | ₹3,570.00 |
| 2nd base low | 2026-12-07 | ₹3,337.30 |
| Pivot | 2026-11-20 | ₹3,570.00 |
| Last close | 2026-12-07 | ₹3,370.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-10): the left peak is 8.0% under the year's high ₹3,839.90 (2026-01-05); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-10): up 22.1% from ₹2,896.00 (2026-03-16) to ₹3,534.60 (2026-08-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 2.8%; the stock's usual weekly range 4.7%); ranges 7.2%, 3.8%, 4.9%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 13.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-19 over ₹3,465.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.0% over that pivot, to ₹3,570.00 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,337.30 is 3.7% under the first base's pivot ₹3,465.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-10 | Breakout on 2026-11-19 over the pivot ₹3,465.00 on volume +85.8% vs normal; last close ₹3,370.00, -2.7% from the pivot | no | clear uptrend, prior uptrend, rounded |
| Base on top of base | 2026-05-07 | Breakout on 2026-08-07 over the pivot ₹3,485.80 on volume +9.3% vs normal; last close ₹3,370.00, -3.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows, breakout volume |
| Double bottom | 2026-01-05 | Breakout on 2026-08-03 over the pivot ₹3,399.00 on volume -29.0% vs normal; last close ₹3,370.00, -0.9% from the pivot | no | base length, breakout volume |
| Base on top of base | 2026-06-25 | Breakout on 2026-07-23 over the pivot ₹3,219.90 on volume -7.7% vs normal; last close ₹3,370.00, +4.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-25 over the pivot ₹3,167.00 on volume +83.8% vs normal; last close ₹3,370.00, +6.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |
| Double bottom | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹3,067.10 on volume +63.8% vs normal; last close ₹3,370.00, +9.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk |
| Flat base | 2026-04-15 | Breakout on 2026-05-07 over the pivot ₹3,315.70 on volume +45.2% vs normal; last close ₹3,370.00, +1.6% from the pivot | no | clear uptrend, flat length |
| Cup with handle | 2026-01-05 | Breakout on 2026-02-10 over the pivot ₹3,643.80 on volume -9.1% vs normal; last close ₹3,370.00, -7.5% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |
| Base on top of base | 2025-11-11 | Breakout on 2026-01-02 over the pivot ₹3,795.00 on volume -28.6% vs normal; last close ₹3,370.00, -11.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
