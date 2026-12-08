# INDIAMART — Indiamart Intermesh Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 28 sessions; pivot ₹1,652.00 is 8.3% above the last close ₹1,525.20.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/INDIAMART.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -34.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,525.20 | ₹2,345.50 | ₹1,465.40 | 35.0% | ₹1,562.17 | ₹1,745.87 | 81,995 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,652.00 | 2026-10-28 | ₹1,652.00 |
| low −11% | 2026-10-30 | ₹1,465.40 |
| Pivot | 2026-10-28 | ₹1,652.00 |
| Last close | 2026-12-07 | ₹1,525.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.6% under the year's high ₹2,525.90 (2025-11-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 7.3% from ₹1,540.00 (2026-10-23) to ₹1,652.00 (2026-10-28) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.8%; the stock's usual weekly range 4.7%); ranges 9.0%, 6.6%, 5.6%, 3.0%, 3.3%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 122.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 28 sessions (5.6 weeks) from 2026-10-28 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 11.3% from the base's high ₹1,652.00 to its low ₹1,465.40 (2026-10-30) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -19.3% from the double bottom pivot ₹2,047.00 (breakout 2026-06-15) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Second base forming for 17 sessions; pivot ₹1,644.40 is 7.8% above the last close ₹1,525.20 | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-10-28 | Breakout on 2026-11-12 over the pivot ₹1,619.00 on volume +130.7% vs normal; last close ₹1,525.20, -5.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, upper half, above 10wk |
| Double bottom | 2026-04-21 | Breakout on 2026-06-15 over the pivot ₹2,047.00 on volume +4.5% vs normal; last close ₹1,525.20, -25.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
