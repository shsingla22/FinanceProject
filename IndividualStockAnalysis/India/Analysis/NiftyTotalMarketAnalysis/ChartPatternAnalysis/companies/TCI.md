# TCI — TRANSPORT CORPN OF INDIA

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-02-01 over the pivot ₹1,095.20 on volume -13.2% vs normal; last close ₹787.30, -28.1% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, flat length, breakout volume.

![weekly chart with the general market](../charts/TCI.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 719). Its size segment is the Nifty Microcap 250. Over the last year: the stock -27.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹787.30 | ₹1,129.00 | ₹702.05 | 30.3% | ₹827.73 | ₹881.24 | 243,222 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,095.20 | 2026-01-01 | ₹1,095.20 |
| low −13% | 2026-01-21 | ₹957.60 |
| Pivot | 2026-01-01 | ₹1,095.20 |
| Breakout | 2026-02-01 | ₹1,095.50 |
| Last close | 2026-12-07 | ₹787.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.0% under the year's high ₹1,289.00 (2025-07-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 25.0% from ₹876.00 (2025-03-03) to ₹1,095.20 (2026-01-01) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 3.5%, 3.8%, 5.4%, 7.5%, 13.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 129.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-01-01 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.6% from the base's high ₹1,095.20 to its low ₹957.60 (2026-01-21) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -8.5% from the cup with handle pivot ₹1,197.20 (breakout 2025-07-10) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -13.2% against the 50-day average on 2026-02-01 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,095.50, +0.0% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
