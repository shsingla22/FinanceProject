# PINELABS — Pine Labs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 58 sessions; pivot ₹206.38 is 18.9% above the last close ₹173.52.** Does not qualify — fails clear uptrend, prior uptrend, on top.

![weekly chart with the general market](../charts/PINELABS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -29.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹173.52 | ₹254.75 | ₹134.73 | 31.9% | ₹164.75 | ₹160.92 | 15,640,966 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-09 | ₹175.08 |
| top +19% | 2026-09-11 | ₹206.38 |
| 2nd base low | 2026-10-26 | ₹149.76 |
| Pivot | 2026-09-11 | ₹206.38 |
| Last close | 2026-12-07 | ₹173.52 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-11): the left peak is 39.5% under the year's high ₹284.00 (2025-11-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-11): up 27.5% from ₹134.73 (2026-05-27) to ₹171.80 (2026-08-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 6.0%; the stock's usual weekly range 10.1%); ranges 7.8%, 10.0%, 11.0%, 4.3%, 5.5%, 3.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 17.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-11); 2 such down week(s) (2026-09-18, 2026-09-25) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-09-09 over ₹173.94 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.7% over that pivot, to ₹206.38 on 2026-09-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹149.76 is 13.9% under the first base's pivot ₹173.94 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 58 sessions (11.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-10-15 | Ascending base forming for 36 sessions; pivot ₹178.58 is 2.9% above the last close ₹173.52 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market pullbacks |
| Base on top of base | 2026-08-11 | Breakout on 2026-09-09 over the pivot ₹173.94 on volume +103.7% vs normal; last close ₹173.52, -0.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-06-25 | Breakout on 2026-08-11 over the pivot ₹163.99 on volume +95.9% vs normal; last close ₹173.52, +5.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Flat base | 2026-06-25 | Breakout on 2026-08-11 over the pivot ₹164.40 on volume +95.9% vs normal; last close ₹173.52, +5.5% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
