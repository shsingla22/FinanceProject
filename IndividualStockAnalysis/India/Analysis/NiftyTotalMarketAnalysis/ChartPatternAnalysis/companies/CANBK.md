# CANBK — Canara Bank

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 11 sessions; pivot ₹140.30 is 4.7% above the last close ₹134.00.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/CANBK.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -11.0%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹134.00 | ₹162.89 | ₹114.63 | 17.7% | ₹126.11 | ₹127.34 | 25,910,270 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-09 | ₹128.10 |
| top +11% | 2026-11-20 | ₹140.00 |
| 2nd base low | 2026-12-04 | ₹126.30 |
| Pivot | 2026-11-23 | ₹140.30 |
| Last close | 2026-12-07 | ₹134.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-14): the left peak is 22.4% under the year's high ₹162.89 (2026-02-26) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-14): up 8.5% from ₹116.51 (2026-10-01) to ₹126.47 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 6.4%, 7.2%, 6.4%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 133.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-09 over ₹126.47 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.7% over that pivot, to ₹140.00 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹126.30 is 0.1% under the first base's pivot ₹126.47 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-07 | Breakout on 2026-11-17 over the pivot ₹133.89 on volume +176.4% vs normal; last close ₹134.00, +0.1% from the pivot | no | clear uptrend, on top |
| Base on top of base | 2026-10-14 | Breakout on 2026-11-09 over the pivot ₹126.47 on volume +114.5% vs normal; last close ₹134.00, +6.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-08-12 | Breakout on 2026-10-14 over the pivot ₹120.96 on volume +283.3% vs normal; last close ₹134.00, +10.8% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, shakeout, upper half, above 10wk, no wedge |
| Cup with handle | 2026-06-10 | Breakout on 2026-08-06 over the pivot ₹131.48 on volume -23.0% vs normal; last close ₹134.00, +1.9% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-06-10 | Breakout on 2026-08-06 over the pivot ₹131.48 on volume -23.0% vs normal; last close ₹134.00, +1.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-04-22 | Breakout on 2026-06-05 over the pivot ₹135.50 on volume +94.2% vs normal; last close ₹134.00, -1.1% from the pivot | no | vs market, base length, upper half, above 10wk |
| Double bottom | 2026-04-22 | Breakout on 2026-06-05 over the pivot ₹135.50 on volume +94.2% vs normal; last close ₹134.00, -1.1% from the pivot | no | vs market, base length, second bottom |
| Double bottom | 2026-01-29 | Breakout on 2026-02-25 over the pivot ₹157.50 on volume +69.6% vs normal; last close ₹134.00, -14.9% from the pivot | no | vs market, base length, second bottom |
| Flat base | 2025-12-02 | Breakout on 2025-12-31 over the pivot ₹154.50 on volume +16.6% vs normal; last close ₹134.00, -13.3% from the pivot — since fallen below the base's last low | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
