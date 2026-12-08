# PITTIENG — PITTI ENGINEERING LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹970.40 is 7.7% above the last close ₹900.85.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/PITTIENG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 889). It ranks 889 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +4.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹900.85 | ₹1,228.00 | ₹675.00 | 26.6% | ₹920.12 | ₹986.07 | 161,614 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹970.40 | 2026-11-09 | ₹970.40 |
| low −14% | 2026-11-25 | ₹835.55 |
| Pivot | 2026-11-09 | ₹970.40 |
| Last close | 2026-12-07 | ₹900.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.0% under the year's high ₹1,228.00 (2026-09-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.8% from ₹675.00 (2026-01-21) to ₹970.40 (2026-11-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 7.0%, 6.7%, 13.8%, 5.9%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 425.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-09 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.9% from the base's high ₹970.40 to its low ₹835.55 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -0.4% from the cup with handle pivot ₹974.00 (breakout 2026-06-12) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-22 | Breakout on 2026-08-12 over the pivot ₹980.00 on volume +1587.1% vs normal; last close ₹900.85, -8.1% from the pivot | no | vs market, base length |
| Base on top of base | 2026-06-12 | Breakout on 2026-08-12 over the pivot ₹1,035.25 on volume +1587.1% vs normal; last close ₹900.85, -13.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-05-05 | Breakout on 2026-06-12 over the pivot ₹974.00 on volume +55.7% vs normal; last close ₹900.85, -7.5% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
