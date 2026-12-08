# CIEINDIA — CIE Automotive India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 80 sessions; pivot ₹423.00 is 8.9% above the last close ₹388.55.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/CIEINDIA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -6.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹388.55 | ₹526.00 | ₹341.00 | 26.1% | ₹370.77 | ₹406.78 | 288,148 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹423.00 | 2026-08-12 | ₹423.00 |
| low −19% | 2026-10-23 | ₹341.00 |
| Pivot | 2026-08-12 | ₹423.00 |
| Last close | 2026-12-07 | ₹388.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.6% under the year's high ₹526.00 (2026-02-23) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.0% from ₹381.10 (2025-08-29) to ₹423.00 (2026-08-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 5.3%, 6.5%, 3.9%, 3.4%, 11.1%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 50.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 80 sessions (16.0 weeks) from 2026-08-12 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 19.4% from the base's high ₹423.00 to its low ₹341.00 (2026-10-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -6.2% from the cup with handle pivot ₹450.95 (breakout 2026-02-10) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-22 | Breakout on 2026-11-30 over the pivot ₹380.00 on volume +331.8% vs normal; last close ₹388.55, +2.2% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-02-23 | Breakout on 2026-04-10 over the pivot ₹485.00 on volume -48.7% vs normal; last close ₹388.55, -19.9% from the pivot | no | clear uptrend, base length, breakout volume |
| Flat base | 2025-09-22 | Breakout on 2026-02-23 over the pivot ₹479.80 on volume +2194.5% vs normal; last close ₹388.55, -19.0% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Cup with handle | 2025-10-17 | Breakout on 2026-02-10 over the pivot ₹450.95 on volume +326.9% vs normal; last close ₹388.55, -13.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2025-06-12 | Breakout on 2026-02-10 over the pivot ₹450.95 on volume +326.9% vs normal; last close ₹388.55, -13.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2025-10-17 | Breakout on 2026-02-10 over the pivot ₹450.95 on volume +326.9% vs normal; last close ₹388.55, -13.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, second bottom, shakeout, upper half, above 10wk, no wedge, handle drop |
| Base on top of base | 2025-10-20 | Breakout on 2026-02-10 over the pivot ₹450.95 on volume +326.9% vs normal; last close ₹388.55, -13.8% from the pivot | no | clear uptrend, prior uptrend, on top |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
