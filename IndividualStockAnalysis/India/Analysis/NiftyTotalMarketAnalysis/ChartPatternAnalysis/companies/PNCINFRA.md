# PNCINFRA — PNC Infratech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-22 over the pivot ₹234.86 on volume +65.7% vs normal; last close ₹113.63, -51.6% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, flat depth.

![weekly chart with the general market](../charts/PNCINFRA.png)

**The market around it.** It ranks 965 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -53.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹113.63 | ₹262.22 | ₹113.26 | 56.7% | ₹128.12 | ₹179.83 | 2,661,463 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹234.86 | 2026-04-22 | ₹234.86 |
| low −16% | 2026-06-11 | ₹196.15 |
| Pivot | 2026-04-22 | ₹234.86 |
| Breakout | 2026-06-22 | ₹236.42 |
| Last close | 2026-12-07 | ₹113.63 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.2% under the year's high ₹331.80 (2025-07-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 48.5% from ₹158.17 (2026-03-30) to ₹234.86 (2026-04-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 6.9%); ranges 5.9%, 7.8%, 7.3%, 4.4%, 6.3%, 9.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-29) traded 52.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 41 sessions (8.2 weeks) from 2026-04-22 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.5% from the base's high ₹234.86 to its low ₹196.15 (2026-06-11) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +65.7% against the 50-day average on 2026-06-22 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹236.42, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-04-22 | Breakout on 2026-06-19 over the pivot ₹224.70 on volume +230.0% vs normal; last close ₹113.63, -49.4% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
