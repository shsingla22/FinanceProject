# PCJEWELLER — PC Jeweller Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 34 sessions; pivot ₹20.10 is 28.4% above the last close ₹15.66.** Does not qualify — fails short advance, on top, market new lows.

![weekly chart with the general market](../charts/PCJEWELLER.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +60.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹15.66 | ₹20.10 | ₹7.47 | 22.1% | ₹15.50 | ₹12.10 | 552,702,430 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-16 | ₹16.28 |
| top +20% | 2026-10-19 | ₹18.65 |
| 2nd base low | 2026-12-02 | ₹13.82 |
| Pivot | 2026-10-22 | ₹20.10 |
| Last close | 2026-12-07 | ₹15.66 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-23): the left peak is 3.4% under the year's high ₹15.38 (2025-09-17); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-23): up 98.9% from ₹7.47 (2026-03-30) to ₹14.86 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 10.8%, 8.6%, 12.3%, 4.4%, 10.4%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 40.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-10-23); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-16 over ₹15.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +20.3% over that pivot, to ₹18.65 on 2026-10-19 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹13.82 is 10.8% under the first base's pivot ₹15.50 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 34 sessions (6.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-23 | Breakout on 2026-10-16 over the pivot ₹15.50 on volume +328.3% vs normal; last close ₹15.66, +1.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, second length |
| Saucer with handle | 2025-09-17 | Breakout on 2026-09-23 over the pivot ₹14.44 on volume +122.2% vs normal; last close ₹15.66, +8.4% from the pivot | no | clear uptrend, saucer shallow, vs market, handle drop |
| Base on top of base | 2026-09-07 | Breakout on 2026-09-23 over the pivot ₹14.44 on volume +122.2% vs normal; last close ₹15.66, +8.4% from the pivot | no | clear uptrend, short advance, second length |
| Cup with handle | 2026-07-03 | Breakout on 2026-08-24 over the pivot ₹10.95 on volume +175.2% vs normal; last close ₹15.66, +43.0% from the pivot | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-07-03 | Breakout on 2026-08-24 over the pivot ₹10.57 on volume +175.2% vs normal; last close ₹15.66, +48.2% from the pivot | no | clear uptrend, vs market, base length, upper half |
| Flat base | 2026-05-29 | Breakout on 2026-08-24 over the pivot ₹11.00 on volume +175.2% vs normal; last close ₹15.66, +42.4% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
