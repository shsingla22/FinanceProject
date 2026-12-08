# DIVGIITTS — DIVGI TORQTRANSFER SYST L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-11 over the pivot ₹1,074.25 on volume -34.8% vs normal; last close ₹757.45, -29.5% from the pivot — since fallen below the base's last low.** Does not qualify — fails flat depth, breakout volume.

![weekly chart with the general market](../charts/DIVGIITTS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 960). It ranks 960 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +28.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹757.45 | ₹1,329.80 | ₹573.70 | 43.0% | ₹870.58 | ₹964.56 | 121,672 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-07-21 | ₹890.00 |
| base high ₹1,074.25 | 2026-08-10 | ₹1,074.25 |
| Pivot | 2026-08-10 | ₹1,074.25 |
| Breakout | 2026-08-11 | ₹1,076.40 |
| Last close | 2026-12-07 | ₹757.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 86.1% from ₹572.30 (2025-06-23) to ₹1,065.00 (2026-07-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 9.4%, 10.5%, 8.0%, 6.7%, 9.2%, 21.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 7.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 29 sessions (5.8 weeks) from 2026-07-01 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.2% from the base's high ₹1,074.25 to its low ₹890.00 (2026-07-21) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +70.5% from the cup with handle pivot ₹624.50 (breakout 2026-02-04) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -34.8% against the 50-day average on 2026-08-11 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,076.40, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-16 | Breakout on 2026-06-15 over the pivot ₹850.00 on volume +282.9% vs normal; last close ₹757.45, -10.9% from the pivot (the same base also meets the ascending base rules) | no | short advance |
| Double bottom | 2026-02-16 | Breakout on 2026-04-15 over the pivot ₹774.40 on volume +1048.6% vs normal; last close ₹757.45, -2.2% from the pivot | no | base length, second bottom |
| Double bottom | 2025-08-25 | Breakout on 2026-02-13 over the pivot ₹673.65 on volume +4858.3% vs normal; last close ₹757.45, +12.4% from the pivot (another base of the same kind, from 2025-09-25, broke out the same day) | no | clear uptrend, vs market |
| Base on top of base | 2025-08-20 | Breakout on 2026-02-13 over the pivot ₹700.00 on volume +4858.3% vs normal; last close ₹757.45, +8.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Cup with handle | 2025-11-17 | Breakout on 2026-02-04 over the pivot ₹624.50 on volume +10.0% vs normal; last close ₹757.45, +21.3% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
