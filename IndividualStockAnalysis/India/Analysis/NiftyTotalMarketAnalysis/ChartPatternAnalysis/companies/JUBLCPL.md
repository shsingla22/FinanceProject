# JUBLCPL — JUBILANT AGRI N CON PRO L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 25 sessions; pivot ₹2,026.00 is 14.3% above the last close ₹1,772.40.** Does not qualify — fails clear uptrend, flat depth.

![weekly chart with the general market](../charts/JUBLCPL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 981). It ranks 981 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -22.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,772.40 | ₹2,550.00 | ₹1,460.00 | 30.5% | ₹1,826.15 | ₹1,953.23 | 6,339 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,026.00 | 2026-11-02 | ₹2,026.00 |
| low −15% | 2026-11-25 | ₹1,716.30 |
| Pivot | 2026-11-02 | ₹2,026.00 |
| Last close | 2026-12-07 | ₹1,772.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.4% under the year's high ₹2,753.10 (2025-11-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.8% from ₹1,460.00 (2026-03-30) to ₹2,026.00 (2026-11-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 6.2%; the stock's usual weekly range 10.4%); ranges 14.6%, 3.7%, 7.0%, 6.2%, 11.1%, 2.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 14.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 25 sessions (5.0 weeks) from 2026-11-02 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 15.3% from the base's high ₹2,026.00 to its low ₹1,716.30 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +2.7% from the double bottom pivot ₹1,972.00 (breakout 2026-06-23) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-03 | Breakout on 2026-08-13 over the pivot ₹2,200.00 on volume +2852.3% vs normal; last close ₹1,772.40, -19.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Double bottom | 2026-04-10 | Breakout on 2026-06-23 over the pivot ₹1,972.00 on volume +818.6% vs normal; last close ₹1,772.40, -10.1% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2026-04-10 | Breakout on 2026-06-23 over the pivot ₹1,979.90 on volume +818.6% vs normal; last close ₹1,772.40, -10.5% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
