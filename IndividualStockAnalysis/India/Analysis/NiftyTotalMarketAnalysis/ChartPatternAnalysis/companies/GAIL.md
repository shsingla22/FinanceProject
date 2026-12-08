# GAIL — GAIL (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹192.30 on volume +104.4% vs normal; last close ₹196.41, +2.1% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/GAIL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +12.0%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹196.41 | ₹198.50 | ₹134.36 | 1.1% | ₹180.45 | ₹174.71 | 10,225,302 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-04 | ₹186.22 |
| top +5% | 2026-11-19 | ₹192.30 |
| 2nd base low | 2026-11-30 | ₹184.31 |
| Pivot | 2026-11-19 | ₹192.30 |
| Breakout | 2026-12-07 | ₹196.41 |
| Last close | 2026-12-07 | ₹196.41 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-03): the left peak is 3.4% under the year's high ₹188.89 (2025-07-24); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-03): up 35.7% from ₹134.36 (2026-03-23) to ₹182.38 (2026-08-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 3.5%, 3.8%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 59.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-04 over ₹182.38 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.4% over that pivot, to ₹192.30 on 2026-11-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹184.31 is 1.1% above the first base's pivot ₹182.38 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock closed at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +104.4% against the 50-day average on 2026-12-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹196.41, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-31 | Breakout on 2026-11-04 over the pivot ₹182.38 on volume +129.6% vs normal; last close ₹196.41, +7.7% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend |
| Flat base | 2026-06-22 | Breakout on 2026-07-31 over the pivot ₹178.47 on volume +302.4% vs normal; last close ₹196.41, +10.1% from the pivot | no | clear uptrend |
| Base on top of base | 2026-05-25 | Breakout on 2026-06-15 over the pivot ₹171.20 on volume +56.1% vs normal; last close ₹196.41, +14.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-02-27 | Breakout on 2026-05-25 over the pivot ₹168.09 on volume +169.3% vs normal; last close ₹196.41, +16.8% from the pivot | no | clear uptrend, prior uptrend, upper half, above 10wk |
| Double bottom | 2026-01-02 | Breakout on 2026-02-18 over the pivot ₹167.12 on volume +8.5% vs normal; last close ₹196.41, +17.5% from the pivot | no | clear uptrend, prior uptrend, depth, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
