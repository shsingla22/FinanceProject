# MANYAVAR — Vedant Fashions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹518.70 is 5.6% above the last close ₹491.00.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/MANYAVAR.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -20.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹491.00 | ₹624.00 | ₹329.20 | 21.3% | ₹483.86 | ₹473.99 | 178,881 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹518.70 | 2026-11-05 | ₹518.70 |
| low −14% | 2026-11-25 | ₹447.00 |
| Pivot | 2026-11-05 | ₹518.70 |
| Last close | 2026-12-07 | ₹491.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.2% under the year's high ₹693.15 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.6% from ₹329.20 (2026-03-16) to ₹518.70 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 11.1%, 6.9%, 5.5%, 5.0%, 7.8%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 64.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.8% from the base's high ₹518.70 to its low ₹447.00 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +18.0% from the cup with handle pivot ₹439.50 (breakout 2026-08-04) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-20 | Breakout on 2026-09-03 over the pivot ₹554.00 on volume -26.2% vs normal; last close ₹491.00, -11.4% from the pivot — since fallen below the base's last low | no | clear uptrend, short advance, second length, market new lows, breakout volume |
| Cup with handle | 2026-05-11 | Breakout on 2026-08-04 over the pivot ₹439.50 on volume +12160.7% vs normal; last close ₹491.00, +11.7% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, no wedge |
| Flat base | 2026-04-23 | Breakout on 2026-08-04 over the pivot ₹475.40 on volume +12160.7% vs normal; last close ₹491.00, +3.3% from the pivot | no | clear uptrend, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
