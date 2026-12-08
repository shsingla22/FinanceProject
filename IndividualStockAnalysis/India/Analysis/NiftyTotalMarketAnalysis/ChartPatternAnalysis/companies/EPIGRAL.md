# EPIGRAL — EPIGRAL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-04 over the pivot ₹962.75 on volume +11.3% vs normal; last close ₹1,013.80, +5.3% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length, breakout volume.

![weekly chart with the general market](../charts/EPIGRAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 876). It ranks 876 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -32.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,013.80 | ₹1,535.20 | ₹807.00 | 34.0% | ₹946.45 | ₹1,058.31 | 51,025 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹962.75 | 2026-11-11 | ₹962.75 |
| low −6% | 2026-11-26 | ₹900.75 |
| Pivot | 2026-11-11 | ₹962.75 |
| Breakout | 2026-12-04 | ₹973.45 |
| Last close | 2026-12-07 | ₹1,013.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 43.7% under the year's high ₹1,709.00 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.3% from ₹807.00 (2026-03-30) to ₹962.75 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 8.2%, 3.9%, 4.5%, 7.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 52.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 6.4% from the base's high ₹962.75 to its low ₹900.75 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 6.4% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -15.3% from the double bottom pivot ₹1,137.00 (breakout 2026-08-24) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +11.3% against the 50-day average on 2026-12-04 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹973.45, +1.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-24 | Breakout on 2026-08-25 over the pivot ₹1,228.30 on volume +44.1% vs normal; last close ₹1,013.80, -17.5% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length |
| Double bottom | 2026-07-24 | Breakout on 2026-08-24 over the pivot ₹1,137.00 on volume +284.6% vs normal; last close ₹1,013.80, -10.8% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
