# OBEROIRLTY — Oberoi Realty Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 107 sessions; pivot ₹2,002.30 is 4.8% above the last close ₹1,910.00.** Does not qualify — fails clear uptrend, prior uptrend, on top.

![weekly chart with the general market](../charts/OBEROIRLTY.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +18.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,910.00 | ₹2,002.30 | ₹1,391.20 | 4.6% | ₹1,777.19 | ₹1,787.41 | 474,892 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-24 | ₹1,753.10 |
| top +14% | 2026-07-06 | ₹1,986.10 |
| 2nd base low | 2026-10-26 | ₹1,569.00 |
| Pivot | 2026-12-01 | ₹2,002.30 |
| Last close | 2026-12-07 | ₹1,910.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-21): the left peak is 12.5% under the year's high ₹2,005.00 (2025-06-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-21): up 26.1% from ₹1,391.20 (2026-03-23) to ₹1,754.00 (2026-04-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 7.7%, 6.2%, 5.3%, 5.9%, 7.5%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 47.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03, 2026-08-21, 2026-12-04); 1 such down week(s) (2026-07-10) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-06-24 over ₹1,744.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.9% over that pivot, to ₹1,986.10 on 2026-07-06 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,569.00 is 10.0% under the first base's pivot ₹1,744.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 107 sessions (21.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-18 | Breakout on 2026-11-26 over the pivot ₹1,882.90 on volume +63.0% vs normal; last close ₹1,910.00, +1.4% from the pivot | no | vs market |
| Base on top of base | 2026-04-10 | Breakout on 2026-07-01 over the pivot ₹1,784.90 on volume +19.5% vs normal; last close ₹1,910.00, +7.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume |
| Cup with handle | 2026-04-21 | Breakout on 2026-06-24 over the pivot ₹1,744.00 on volume +99.2% vs normal; last close ₹1,910.00, +9.5% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-04-21 | Breakout on 2026-06-24 over the pivot ₹1,744.00 on volume +99.2% vs normal; last close ₹1,910.00, +9.5% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, upper half, above 10wk, no wedge |
| Double bottom | 2026-01-05 | Breakout on 2026-04-08 over the pivot ₹1,582.80 on volume +50.0% vs normal; last close ₹1,910.00, +20.7% from the pivot | no | clear uptrend, prior uptrend |
| Flat base | 2026-02-10 | Breakout on 2026-04-08 over the pivot ₹1,582.80 on volume +50.0% vs normal; last close ₹1,910.00, +20.7% from the pivot | no | clear uptrend, prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
