# HYUNDAI — Hyundai Motor India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 88 sessions; pivot ₹2,281.00 is 18.2% above the last close ₹1,930.00 (the same base also meets the ascending base and flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, on top.

![weekly chart with the general market](../charts/HYUNDAI.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -19.4%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,930.00 | ₹2,420.00 | ₹1,658.00 | 20.2% | ₹1,998.04 | ₹2,043.88 | 891,172 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-31 | ₹2,180.70 |
| top +7% | 2026-07-31 | ₹2,208.00 |
| 2nd base low | 2026-10-26 | ₹1,827.00 |
| Pivot | 2026-08-27 | ₹2,281.00 |
| Last close | 2026-12-07 | ₹1,930.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-15): the left peak is 28.8% under the year's high ₹2,890.00 (2025-09-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-15): up 24.2% from ₹1,658.00 (2026-04-06) to ₹2,059.00 (2026-06-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 11.7%, 4.9%, 8.3%, 11.4%, 6.4%, 2.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 15.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 1 such down week(s) (2026-11-27) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-31 over ₹2,064.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.9% over that pivot, to ₹2,208.00 on 2026-07-31 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,827.00 is 11.5% under the first base's pivot ₹2,064.80 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 88 sessions (17.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-19 | Second base forming for 12 sessions; pivot ₹2,247.70 is 16.5% above the last close ₹1,930.00 | no | clear uptrend, on top, second length, market new lows |
| Cup with handle | 2026-08-27 | Breakout on 2026-11-19 over the pivot ₹2,187.00 on volume +162.3% vs normal; last close ₹1,930.00, -11.8% from the pivot — since fallen below the base's last low | no | clear uptrend, rounded |
| Base on top of base | 2026-06-15 | Breakout on 2026-07-31 over the pivot ₹2,064.80 on volume +363.1% vs normal; last close ₹1,930.00, -6.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Flat base | 2026-04-17 | Breakout on 2026-06-15 over the pivot ₹2,004.60 on volume -63.6% vs normal; last close ₹1,930.00, -3.7% from the pivot | no | clear uptrend, prior uptrend, breakout volume |
| Cup with handle | 2026-01-07 | Breakout on 2026-02-20 over the pivot ₹2,250.00 on volume +59.3% vs normal; last close ₹1,930.00, -14.2% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-01-07 | Breakout on 2026-02-20 over the pivot ₹2,250.00 on volume +59.3% vs normal; last close ₹1,930.00, -14.2% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, base length, second bottom, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
