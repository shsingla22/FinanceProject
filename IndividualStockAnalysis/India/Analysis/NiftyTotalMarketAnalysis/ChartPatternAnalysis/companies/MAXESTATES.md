# MAXESTATES — MAX ESTATES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-18 over the pivot ₹584.00 on volume -3.1% vs normal; last close ₹613.00, +5.0% from the pivot.** Does not qualify — fails flat length, flat depth, breakout volume.

![weekly chart with the general market](../charts/MAXESTATES.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 590). Its size segment is the Nifty Microcap 250. Over the last year: the stock +27.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹613.00 | ₹652.80 | ₹305.45 | 6.1% | ₹555.80 | ₹500.21 | 134,113 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-09-02 | ₹485.10 |
| base high ₹584.00 | 2026-09-17 | ₹584.00 |
| Pivot | 2026-09-17 | ₹584.00 |
| Breakout | 2026-09-18 | ₹594.00 |
| Last close | 2026-12-07 | ₹613.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 89.6% from ₹305.45 (2026-03-30) to ₹579.00 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 15.5%, 14.0%, 6.9%, 8.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 101.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-08-26 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.9% from the base's high ₹584.00 to its low ₹485.10 (2026-09-02) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +7.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +37.9% from the cup with handle pivot ₹420.00 (breakout 2026-05-22) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -3.1% against the 50-day average on 2026-09-18 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹594.00, +1.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-26 | Breakout on 2026-06-17 over the pivot ₹460.20 on volume -5.4% vs normal; last close ₹613.00, +33.2% from the pivot | no | clear uptrend, second length, market new lows, breakout volume |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-22 over the pivot ₹420.00 on volume +82.5% vs normal; last close ₹613.00, +46.0% from the pivot | no | clear uptrend, vs market, rounded, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
