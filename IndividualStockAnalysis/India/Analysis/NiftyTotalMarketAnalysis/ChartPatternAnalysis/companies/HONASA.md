# HONASA — Honasa Consumer Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 10 sessions; pivot ₹561.00 is 3.4% above the last close ₹542.40.** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/HONASA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +89.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹542.40 | ₹561.00 | ₹248.40 | 3.3% | ₹490.19 | ₹463.48 | 2,302,610 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-03 | ₹457.20 |
| top +19% | 2026-11-23 | ₹543.00 |
| 2nd base low | 2026-11-27 | ₹507.75 |
| Pivot | 2026-12-04 | ₹561.00 |
| Last close | 2026-12-07 | ₹542.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-06): the left peak is 3.3% under the year's high ₹509.80 (2026-08-14); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-06): up 98.5% from ₹248.40 (2025-12-11) to ₹493.00 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 9.2%, 8.3%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 85.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-03 over ₹456.75 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.9% over that pivot, to ₹543.00 on 2026-11-23 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹507.75 is 11.2% above the first base's pivot ₹456.75 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-14 | Breakout on 2026-11-17 over the pivot ₹516.95 on volume +78.3% vs normal; last close ₹542.40, +4.9% from the pivot | no | flat depth |
| Double bottom | 2026-08-14 | Breakout on 2026-11-12 over the pivot ₹492.60 on volume -11.1% vs normal; last close ₹542.40, +10.1% from the pivot | no | depth, breakout volume |
| Cup with handle | 2026-10-06 | Breakout on 2026-11-03 over the pivot ₹456.75 on volume -65.7% vs normal; last close ₹542.40, +18.8% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Flat base | 2026-07-14 | Breakout on 2026-08-14 over the pivot ₹491.35 on volume +1254.6% vs normal; last close ₹542.40, +10.4% from the pivot | no | flat length |
| Base on top of base | 2026-05-27 | Breakout on 2026-06-29 over the pivot ₹438.35 on volume +128.0% vs normal; last close ₹542.40, +23.7% from the pivot | no | market new lows |
| Flat base | 2026-04-22 | Breakout on 2026-05-22 over the pivot ₹364.70 on volume +7328.3% vs normal; last close ₹542.40, +48.7% from the pivot | no | flat length |
| Base on top of base | 2026-01-06 | Breakout on 2026-04-09 over the pivot ₹319.00 on volume +870.8% vs normal; last close ₹542.40, +70.0% from the pivot (the same base also meets the ascending base rules) | no | clear uptrend, on top |
| Base on top of base | 2026-02-16 | Breakout on 2026-04-08 over the pivot ₹312.90 on volume -0.1% vs normal; last close ₹542.40, +73.3% from the pivot | no | clear uptrend, on top, breakout volume |
| Double bottom | 2025-09-17 | Breakout on 2026-02-16 over the pivot ₹299.00 on volume +101.1% vs normal; last close ₹542.40, +81.4% from the pivot | no | clear uptrend, vs market |
| Cup with handle | 2025-11-13 | Breakout on 2026-01-06 over the pivot ₹299.40 on volume -27.1% vs normal; last close ₹542.40, +81.2% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
