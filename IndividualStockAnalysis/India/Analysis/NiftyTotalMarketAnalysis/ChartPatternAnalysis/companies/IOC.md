# IOC — Indian Oil Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 11 sessions; pivot ₹151.84 is 4.7% above the last close ₹145.00.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/IOC.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -11.0%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹145.00 | ₹188.96 | ₹124.92 | 23.3% | ₹138.91 | ₹138.96 | 11,697,231 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-20 | ₹150.50 |
| top +0% | 2026-11-20 | ₹150.50 |
| 2nd base low | 2026-12-02 | ₹140.51 |
| Pivot | 2026-11-23 | ₹151.84 |
| Last close | 2026-12-07 | ₹145.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-15): the left peak is 21.4% under the year's high ₹188.96 (2026-02-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-15): up 14.0% from ₹130.22 (2026-04-02) to ₹148.47 (2026-06-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 5.5%, 6.0%, 3.9%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 130.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-20 over ₹150.05 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +0.3% over that pivot, to ₹150.50 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹140.51 is 6.4% under the first base's pivot ₹150.05 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-06-15 | Breakout on 2026-11-20 over the pivot ₹150.05 on volume +46.7% vs normal; last close ₹145.00, -3.4% from the pivot | no | clear uptrend, prior uptrend, rounded |
| Base on top of base | 2026-11-05 | Breakout on 2026-11-20 over the pivot ₹150.05 on volume +46.7% vs normal; last close ₹145.00, -3.4% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-08-03 | Breakout on 2026-11-03 over the pivot ₹135.99 on volume +93.3% vs normal; last close ₹145.00, +6.6% from the pivot | no | clear uptrend, prior uptrend, second bottom |
| Base on top of base | 2026-02-11 | Breakout on 2026-02-25 over the pivot ₹182.25 on volume +72.8% vs normal; last close ₹145.00, -20.4% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Base on top of base | 2025-11-11 | Breakout on 2026-02-05 over the pivot ₹174.50 on volume +197.8% vs normal; last close ₹145.00, -16.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend |
| Double bottom | 2025-11-12 | Breakout on 2026-01-28 over the pivot ₹162.25 on volume +44.0% vs normal; last close ₹145.00, -10.6% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
