# RAMCOIND — RAMCO INDUSTRIES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-01 over the pivot ₹322.95 on volume +128.0% vs normal; last close ₹325.20, +0.7% from the pivot.** Does not qualify — fails clear uptrend, flat depth, sideways.

![weekly chart with the general market](../charts/RAMCOIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,050). It ranks 1,050 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -0.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹325.20 | ₹395.50 | ₹230.65 | 17.8% | ₹305.73 | ₹318.51 | 109,860 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −15% | 2026-10-30 | ₹273.25 |
| base high ₹322.95 | 2026-11-12 | ₹322.95 |
| Pivot | 2026-11-12 | ₹322.95 |
| Breakout | 2026-12-01 | ₹323.85 |
| Last close | 2026-12-07 | ₹325.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.4% under the year's high ₹395.50 (2026-08-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.3% from ₹230.65 (2026-03-30) to ₹318.90 (2026-10-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 5.9%, 11.2%, 3.9%, 3.6%, 5.7%, 5.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 43.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 29 sessions (5.8 weeks) from 2026-10-19 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 15.4% from the base's high ₹322.95 to its low ₹273.25 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +11.3% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +5.2% from the cup with handle pivot ₹303.10 (breakout 2026-05-27) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +128.0% against the 50-day average on 2026-12-01 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹323.85, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-27 | Breakout on 2026-06-25 over the pivot ₹337.40 on volume +15661.2% vs normal; last close ₹325.20, -3.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-27 over the pivot ₹303.10 on volume +4366.8% vs normal; last close ₹325.20, +7.3% from the pivot | no | clear uptrend, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2025-11-03 | Breakout on 2026-02-09 over the pivot ₹327.35 on volume +4.3% vs normal; last close ₹325.20, -0.7% from the pivot | no | vs market, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
