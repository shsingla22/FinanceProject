# NTPC — NTPC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-04-20 over the pivot ₹397.25 on volume -22.1% vs normal; last close ₹328.75, -17.2% from the pivot — since fallen below the base's last low.** Does not qualify — fails prior uptrend, flat length, breakout volume.

![weekly chart with the general market](../charts/NTPC.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +0.5%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹328.75 | ₹414.40 | ₹292.05 | 20.7% | ₹317.52 | ₹336.84 | 9,903,605 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −11% | 2026-04-02 | ₹352.00 |
| base high ₹397.25 | 2026-04-16 | ₹397.25 |
| Pivot | 2026-04-16 | ₹397.25 |
| Breakout | 2026-04-20 | ₹398.00 |
| Last close | 2026-12-07 | ₹328.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 25.0% from ₹315.55 (2025-12-09) to ₹394.50 (2026-03-13) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.1%; the stock's usual weekly range 3.4%); ranges 6.0%, 4.0%, 3.1%, 8.3%, 7.6%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 79.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-03-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 11.4% from the base's high ₹397.25 to its low ₹352.00 (2026-04-02) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +11.2% from the cup with handle pivot ₹354.80 (breakout 2026-01-29) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -22.1% against the 50-day average on 2026-04-20 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹398.00, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-04 | Breakout on 2026-02-20 over the pivot ₹372.00 on volume +92.8% vs normal; last close ₹328.75, -11.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2025-09-25 | Breakout on 2026-01-29 over the pivot ₹354.80 on volume +129.6% vs normal; last close ₹328.75, -7.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market |
| Base on top of base | 2026-01-02 | Breakout on 2026-01-29 over the pivot ₹354.80 on volume +129.6% vs normal; last close ₹328.75, -7.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length |
| Flat base | 2025-10-29 | Breakout on 2026-01-02 over the pivot ₹350.00 on volume +186.8% vs normal; last close ₹328.75, -6.1% from the pivot | no | clear uptrend, prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
