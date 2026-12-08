# MOTILALOFS — Motilal Oswal Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 14 sessions; pivot ₹1,277.80 is 4.4% above the last close ₹1,223.90.** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/MOTILALOFS.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +27.9%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,223.90 | ₹1,277.80 | ₹614.90 | 4.2% | ₹1,120.78 | ₹1,003.77 | 1,370,000 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹1,095.00 |
| top +17% | 2026-11-17 | ₹1,277.80 |
| 2nd base low | 2026-11-20 | ₹1,186.80 |
| Pivot | 2026-11-17 | ₹1,277.80 |
| Last close | 2026-12-07 | ₹1,223.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-07): the left peak is 0.6% under the year's high ₹1,097.10 (2025-10-28); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-07): up 77.3% from ₹614.90 (2026-03-23) to ₹1,090.25 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 7.5%, 5.2%, 4.6%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 20.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-05 over ₹1,090.25 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +17.2% over that pivot, to ₹1,277.80 on 2026-11-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,186.80 is 8.9% above the first base's pivot ₹1,090.25 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-07 | Breakout on 2026-11-05 over the pivot ₹1,090.25 on volume +206.0% vs normal; last close ₹1,223.90, +12.3% from the pivot | no | flat length, flat depth |
| Base on top of base | 2026-09-07 | Breakout on 2026-10-06 over the pivot ₹1,060.20 on volume +67.8% vs normal; last close ₹1,223.90, +15.4% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, second length |
| Base on top of base | 2026-06-15 | Breakout on 2026-08-21 over the pivot ₹989.75 on volume +45.8% vs normal; last close ₹1,223.90, +23.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-05-06 | Breakout on 2026-06-15 over the pivot ₹909.00 on volume +111.6% vs normal; last close ₹1,223.90, +34.6% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-04 over the pivot ₹835.50 on volume +178.6% vs normal; last close ₹1,223.90, +46.5% from the pivot | no | clear uptrend, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
