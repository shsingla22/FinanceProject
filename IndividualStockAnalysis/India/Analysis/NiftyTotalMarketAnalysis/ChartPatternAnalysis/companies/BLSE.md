# BLSE — BLS E-SERVICES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 85 sessions; pivot ₹169.90 is 14.8% above the last close ₹147.95 (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/BLSE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,024). It ranks 1,024 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +31.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹147.95 | ₹169.90 | ₹62.15 | 12.9% | ₹147.62 | ₹142.44 | 531,963 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-27 | ₹144.16 |
| top +11% | 2026-08-05 | ₹160.00 |
| 2nd base low | 2026-10-23 | ₹136.80 |
| Pivot | 2026-09-22 | ₹169.90 |
| Last close | 2026-12-07 | ₹147.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-06): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-06): up 130.0% from ₹62.15 (2026-03-09) to ₹142.95 (2026-07-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 6.3%, 7.8%, 6.6%, 7.3%, 7.1%, 1.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 51.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-27 over ₹143.85 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.2% over that pivot, to ₹160.00 on 2026-08-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹136.80 is 4.9% under the first base's pivot ₹143.85 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 85 sessions (17.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-22 | Handle forming for 6 sessions; pivot ₹156.00 is 5.4% above the last close ₹147.95 | no | vs market, base length, shakeout, upper half, above 10wk |
| Double bottom | 2026-09-22 | Breakout on 2026-11-27 over the pivot ₹149.89 on volume -13.8% vs normal; last close ₹147.95, -1.3% from the pivot | no | vs market, base length, second bottom, shakeout, upper half, above 10wk, breakout volume |
| Flat base | 2026-07-06 | Breakout on 2026-07-27 over the pivot ₹143.85 on volume +112.0% vs normal; last close ₹147.95, +2.9% from the pivot | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
