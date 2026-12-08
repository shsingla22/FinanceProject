# PIRAMALFIN — Piramal Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-04-28 over the pivot ₹1,954.50 on volume +3035.6% vs normal; last close ₹1,825.70, -6.6% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/PIRAMALFIN.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +17.4%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,825.70 | ₹2,326.40 | ₹1,416.50 | 21.5% | ₹1,952.36 | ₹2,061.73 | 386,922 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-01-02 | ₹1,712.50 |
| top +12% | 2026-01-07 | ₹1,915.00 |
| 2nd base low | 2026-04-20 | ₹1,620.10 |
| Pivot | 2026-01-19 | ₹1,954.50 |
| Breakout | 2026-04-28 | ₹2,008.80 |
| Last close | 2026-12-07 | ₹1,825.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-11-21): only 10 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-11-21): only 10 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.8%; the stock's usual weekly range 9.6%); ranges 11.3%, 7.8%, 4.7%, 6.6%, 13.9%, 12.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-06) traded 48.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-03-20, 2026-03-27, 2026-04-24, 2026-04-30); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-01-02 over ₹1,707.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.2% over that pivot, to ₹1,915.00 on 2026-01-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,620.10 is 5.1% under the first base's pivot ₹1,707.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 73 sessions (14.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 13 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-04-28 the stock closed at a 52-week high; the Nifty 500 stood 5.5% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +3035.6% against the 50-day average on 2026-04-28 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,008.80, +2.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-09 | Handle forming for 21 sessions; pivot ₹2,201.00 is 20.6% above the last close ₹1,825.70 | no | vs market, rounded, upper half, above 10wk, handle drop |
| Double bottom | 2026-09-09 | Right side of the W forming for 60 sessions; pivot ₹2,201.00 is 20.6% above the last close ₹1,825.70 | no | vs market, second bottom |
| Flat base | 2026-11-06 | Flat base forming for 21 sessions; pivot ₹2,201.00 is 20.6% above the last close ₹1,825.70 | no | flat length, flat depth, sideways |
| Base on top of base | 2026-07-01 | Breakout on 2026-08-26 over the pivot ₹2,220.00 on volume +122.3% vs normal; last close ₹1,825.70, -17.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-07-01 | Breakout on 2026-08-21 over the pivot ₹2,158.40 on volume +15.1% vs normal; last close ₹1,825.70, -15.4% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |
| Double bottom | 2026-04-28 | Breakout on 2026-06-19 over the pivot ₹2,031.00 on volume +265.3% vs normal; last close ₹1,825.70, -10.1% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2026-04-28 | Breakout on 2026-06-19 over the pivot ₹2,091.00 on volume +265.3% vs normal; last close ₹1,825.70, -12.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Ascending base | 2026-03-27 | Breakout on 2026-06-19 over the pivot ₹2,073.20 on volume +265.3% vs normal; last close ₹1,825.70, -11.9% from the pivot — since fallen below the base's last low | no | three pullbacks, higher lows, market pullbacks |
| Base on top of base | 2026-03-20 | Breakout on 2026-04-28 over the pivot ₹1,949.00 on volume +3035.6% vs normal; last close ₹1,825.70, -6.3% from the pivot | no | on top |
| Double bottom | 2026-01-19 | Breakout on 2026-03-20 over the pivot ₹1,828.50 on volume +80.0% vs normal; last close ₹1,825.70, -0.2% from the pivot | no | vs market, base length |
| Cup with handle | 2025-11-21 | Breakout on 2026-01-02 over the pivot ₹1,707.50; last close ₹1,825.70, +6.9% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
