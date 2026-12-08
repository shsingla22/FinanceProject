# WEWORK — WeWork India Management Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹724.00 is 1.4% above the last close ₹714.00.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/WEWORK.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +21.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹714.00 | ₹794.50 | ₹420.00 | 10.1% | ₹674.75 | ₹674.17 | 126,604 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −10% | 2026-11-25 | ₹650.20 |
| base high ₹724.00 | 2026-12-02 | ₹724.00 |
| Pivot | 2026-12-02 | ₹724.00 |
| Last close | 2026-12-07 | ₹714.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.6% under the year's high ₹794.50 (2026-08-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 69.0% from ₹420.00 (2026-03-30) to ₹709.90 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 5.0%, 4.4%, 7.3%, 6.4%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 134.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.2% from the base's high ₹724.00 to its low ₹650.20 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -3.2% from the cup with handle pivot ₹733.00 (breakout 2026-07-31) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-07 | Breakout on 2026-07-31 over the pivot ₹733.00 on volume -32.9% vs normal; last close ₹714.00, -2.6% from the pivot | no | vs market, rounded, base length, shakeout, upper half, breakout volume |
| Base on top of base | 2026-05-21 | Breakout on 2026-06-05 over the pivot ₹640.40 on volume +101.9% vs normal; last close ₹714.00, +11.5% from the pivot | no | clear uptrend, second length, market new lows |
| Base on top of base | 2026-04-27 | Breakout on 2026-05-21 over the pivot ₹571.50 on volume +2929.5% vs normal; last close ₹714.00, +24.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-03-18 | Breakout on 2026-04-16 over the pivot ₹511.95 on volume +161.1% vs normal; last close ₹714.00, +39.5% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
