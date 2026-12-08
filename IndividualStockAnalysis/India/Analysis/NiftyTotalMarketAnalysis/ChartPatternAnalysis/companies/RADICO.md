# RADICO — Radico Khaitan Ltd

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-30 over the pivot ₹4,747.00 on volume +24.1% vs normal; last close ₹4,652.00, -2.0% from the pivot.** Does not qualify — fails flat depth, breakout volume.

![weekly chart with the general market](../charts/RADICO.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +44.6%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,652.00 | ₹4,808.60 | ₹2,500.00 | 3.3% | ₹4,493.48 | ₹4,257.58 | 414,785 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹4,747.00 | 2026-08-19 | ₹4,747.00 |
| low −15% | 2026-10-23 | ₹4,025.00 |
| Pivot | 2026-08-19 | ₹4,747.00 |
| Breakout | 2026-11-30 | ₹4,808.60 |
| Last close | 2026-12-07 | ₹4,652.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 89.9% from ₹2,500.00 (2026-03-02) to ₹4,747.00 (2026-08-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 11.5%, 6.8%, 11.5%, 5.6%, 4.4%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 72.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 69 sessions (13.8 weeks) from 2026-08-19 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 15.2% from the base's high ₹4,747.00 to its low ₹4,025.00 (2026-10-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +71.9% from the cup with handle pivot ₹2,761.00 (breakout 2026-04-08) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +24.1% against the 50-day average on 2026-11-30 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,808.60, +1.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-19 | Breakout on 2026-11-12 over the pivot ₹4,613.00 on volume +87.0% vs normal; last close ₹4,652.00, +0.8% from the pivot | no | depth, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2026-09-23 | Breakout on 2026-11-12 over the pivot ₹4,613.00 on volume +87.0% vs normal; last close ₹4,652.00, +0.8% from the pivot | no | base length, second bottom |
| Cup with handle | 2026-09-23 | Breakout on 2026-11-04 over the pivot ₹4,365.40 on volume +93.3% vs normal; last close ₹4,652.00, +6.6% from the pivot | no | rounded, base length, upper half, above 10wk |
| Base on top of base | 2026-07-06 | Breakout on 2026-07-28 over the pivot ₹4,201.00 on volume +373.6% vs normal; last close ₹4,652.00, +10.7% from the pivot | no | second length, market new lows |
| Flat base | 2026-05-20 | Breakout on 2026-06-18 over the pivot ₹3,679.00 on volume +163.1% vs normal; last close ₹4,652.00, +26.4% from the pivot | no | flat length |
| Base on top of base | 2026-04-29 | Breakout on 2026-05-19 over the pivot ₹3,532.90 on volume +41.1% vs normal; last close ₹4,652.00, +31.7% from the pivot | no | clear uptrend, short advance, second length, market new lows |
| Double bottom | 2025-12-30 | Breakout on 2026-04-16 over the pivot ₹2,921.00 on volume +136.6% vs normal; last close ₹4,652.00, +59.3% from the pivot | no | vs market, upper half, above 10wk, handle drop |
| Flat base | 2026-03-11 | Breakout on 2026-04-16 over the pivot ₹2,921.00 on volume +136.6% vs normal; last close ₹4,652.00, +59.3% from the pivot | no | clear uptrend, flat length |
| Cup with handle | 2026-03-11 | Breakout on 2026-04-08 over the pivot ₹2,761.00 on volume -5.5% vs normal; last close ₹4,652.00, +68.5% from the pivot | no | clear uptrend, rounded, base length, shakeout, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
