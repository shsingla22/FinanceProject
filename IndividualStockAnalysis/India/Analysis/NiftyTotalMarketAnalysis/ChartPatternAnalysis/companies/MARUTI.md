# MARUTI — Maruti Suzuki India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 11 sessions; pivot ₹14,333.00 is 5.5% above the last close ₹13,591.00.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/MARUTI.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -15.6%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹13,591.00 | ₹17,370.00 | ₹10,985.00 | 21.8% | ₹12,609.30 | ₹13,030.73 | 593,826 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-19 | ₹13,589.00 |
| top +6% | 2026-11-20 | ₹14,047.00 |
| 2nd base low | 2026-12-02 | ₹13,340.00 |
| Pivot | 2026-11-23 | ₹14,333.00 |
| Last close | 2026-12-07 | ₹13,591.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-07): the left peak is 16.0% under the year's high ₹17,370.00 (2026-01-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-07): up 19.6% from ₹12,201.00 (2026-03-30) to ₹14,598.00 (2026-07-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 2.6%; the stock's usual weekly range 4.4%); ranges 10.8%, 4.6%, 5.1%, 1.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-19 over ₹13,215.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.3% over that pivot, to ₹14,047.00 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹13,340.00 is 0.9% above the first base's pivot ₹13,215.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-07 | Breakout on 2026-11-19 over the pivot ₹13,215.00 on volume +195.0% vs normal; last close ₹13,591.00, +2.8% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half |
| Flat base | 2026-04-10 | Breakout on 2026-06-30 over the pivot ₹13,976.00 on volume +227.1% vs normal; last close ₹13,591.00, -2.8% from the pivot | no | clear uptrend, prior uptrend |
| Flat base | 2025-09-26 | Breakout on 2026-01-02 over the pivot ₹16,818.00 on volume +16.0% vs normal; last close ₹13,591.00, -19.2% from the pivot — since fallen below the base's last low | no | breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
