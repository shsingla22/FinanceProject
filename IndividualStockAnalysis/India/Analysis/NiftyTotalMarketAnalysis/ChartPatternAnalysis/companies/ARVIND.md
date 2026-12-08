# ARVIND — Arvind Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 28 sessions; pivot ₹543.10 is 8.2% above the last close ₹501.90.** Does not qualify — fails clear uptrend.

![weekly chart with the general market](../charts/ARVIND.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +45.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹501.90 | ₹607.15 | ₹286.00 | 17.3% | ₹505.33 | ₹523.59 | 620,787 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹543.10 | 2026-11-23 | ₹543.10 |
| low −10% | 2026-12-04 | ₹486.60 |
| Pivot | 2026-11-23 | ₹543.10 |
| Last close | 2026-12-07 | ₹501.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.4% under the year's high ₹607.15 (2026-09-09) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 88.1% from ₹286.00 (2026-01-12) to ₹538.00 (2026-10-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 5.5%, 4.3%, 5.2%, 7.0%, 10.0%, 2.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 14.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 28 sessions (5.6 weeks) from 2026-10-28 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 10.4% from the base's high ₹543.10 to its low ₹486.60 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -2.7% from the double bottom pivot ₹553.00 (breakout 2026-08-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-11 | Breakout on 2026-09-08 over the pivot ₹578.00 on volume +32.2% vs normal; last close ₹501.90, -13.2% from the pivot — since fallen below the base's last low | no | market new lows, breakout volume |
| Double bottom | 2026-06-30 | Breakout on 2026-08-07 over the pivot ₹553.00 on volume -25.1% vs normal; last close ₹501.90, -9.2% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2026-05-19 | Breakout on 2026-06-24 over the pivot ₹527.85 on volume +133.1% vs normal; last close ₹501.90, -4.9% from the pivot | no | clear uptrend, market new lows |
| Base on top of base | 2026-04-08 | Breakout on 2026-05-07 over the pivot ₹418.95 on volume +2945.9% vs normal; last close ₹501.90, +19.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-02-13 | Breakout on 2026-04-06 over the pivot ₹373.00 on volume -31.1% vs normal; last close ₹501.90, +34.6% from the pivot | no | clear uptrend, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-02-13 | Breakout on 2026-04-06 over the pivot ₹373.00 on volume -31.1% vs normal; last close ₹501.90, +34.6% from the pivot | no | clear uptrend, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
