# MIDWESTLTD — MIDWEST LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-04-17 over the pivot ₹1,369.90 on volume +42.1% vs normal; last close ₹1,034.50, -24.5% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/MIDWESTLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 978). It ranks 978 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -25.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,034.50 | ₹1,859.90 | ₹860.00 | 44.4% | ₹1,019.38 | ₹1,119.19 | 35,364 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-03-30 | ₹1,140.60 |
| base high ₹1,369.90 | 2026-04-16 | ₹1,369.90 |
| Pivot | 2026-04-16 | ₹1,369.90 |
| Breakout | 2026-04-17 | ₹1,377.90 |
| Last close | 2026-12-07 | ₹1,034.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.0% under the year's high ₹1,859.90 (2026-01-08) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.7% from ₹1,048.50 (2025-10-28) to ₹1,339.00 (2026-03-18) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 7.4%; the stock's usual weekly range 12.4%); ranges 15.9%, 9.9%, 7.2%, 12.7%, 9.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 41.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-03-18 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.7% from the base's high ₹1,369.90 to its low ₹1,140.60 (2026-03-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +6.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +42.1% against the 50-day average on 2026-04-17 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,377.90, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
