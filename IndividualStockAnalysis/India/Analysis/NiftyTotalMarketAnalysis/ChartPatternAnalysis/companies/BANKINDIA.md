# BANKINDIA — Bank of India

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹170.00 on volume +129.7% vs normal; last close ₹175.29, +3.1% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/BANKINDIA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +19.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹175.29 | ₹178.36 | ₹123.64 | 1.7% | ₹149.46 | ₹144.46 | 11,195,444 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-09 | ₹145.00 |
| top +18% | 2026-11-20 | ₹165.68 |
| 2nd base low | 2026-11-23 | ₹158.25 |
| Pivot | 2026-12-04 | ₹170.00 |
| Breakout | 2026-12-07 | ₹175.29 |
| Last close | 2026-12-07 | ₹175.29 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-21): the left peak is 16.3% under the year's high ₹178.36 (2026-02-27) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-21): up 37.2% from ₹108.81 (2025-08-01) to ₹149.33 (2026-07-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 8.7%, 6.6%, 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 91.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-09 over ₹140.49 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +17.9% over that pivot, to ₹165.68 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹158.25 is 12.6% above the first base's pivot ₹140.49 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock did not close at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +129.7% against the 50-day average on 2026-12-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹175.29, +3.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-15 | Breakout on 2026-11-11 over the pivot ₹147.90 on volume +206.5% vs normal; last close ₹175.29, +18.5% from the pivot | no | clear uptrend, depth, vs market, second bottom, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-07-21 | Breakout on 2026-11-09 over the pivot ₹140.49 on volume +120.3% vs normal; last close ₹175.29, +24.8% from the pivot | no | clear uptrend |
| Double bottom | 2026-04-22 | Breakout on 2026-05-27 over the pivot ₹146.40 on volume +12.3% vs normal; last close ₹175.29, +19.7% from the pivot | no | clear uptrend, depth, vs market, base length, breakout volume |
| Base on top of base | 2026-01-22 | Breakout on 2026-02-18 over the pivot ₹171.00 on volume +5.3% vs normal; last close ₹175.29, +2.5% from the pivot | no | second length, breakout volume |
| Ascending base | 2025-07-02 | Breakout on 2026-02-17 over the pivot ₹169.90 on volume +37.0% vs normal; last close ₹175.29, +3.2% from the pivot | no | three pullbacks, market pullbacks, breakout volume |
| Base on top of base | 2025-11-10 | Breakout on 2026-01-16 over the pivot ₹153.73 on volume +119.3% vs normal; last close ₹175.29, +14.0% from the pivot (the same base also meets the flat base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
