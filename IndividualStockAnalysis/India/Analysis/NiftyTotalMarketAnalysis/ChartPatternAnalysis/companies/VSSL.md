# VSSL — VARDHMAN SPC STEEL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-10 over the pivot ₹375.95 on volume +3705.3% vs normal; last close ₹385.80, +2.6% from the pivot.** Does not qualify — fails flat length.

![weekly chart with the general market](../charts/VSSL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 917). It ranks 917 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +36.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹385.80 | ₹428.25 | ₹206.40 | 9.9% | ₹368.32 | ₹338.12 | 137,582 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹375.95 | 2026-08-17 | ₹375.95 |
| low −9% | 2026-08-25 | ₹341.30 |
| Pivot | 2026-08-17 | ₹375.95 |
| Breakout | 2026-09-10 | ₹392.00 |
| Last close | 2026-12-07 | ₹385.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 82.1% from ₹206.40 (2026-03-30) to ₹375.95 (2026-08-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 8.5%, 8.5%, 7.9%, 18.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 21.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-11); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-08-17 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.2% from the base's high ₹375.95 to its low ₹341.30 (2026-08-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.2% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +30.7% from the double bottom pivot ₹287.55 (breakout 2026-06-17) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +3705.3% against the 50-day average on 2026-09-10 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹392.00, +4.3% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-20 | Breakout on 2026-08-05 over the pivot ₹325.85 on volume +560.9% vs normal; last close ₹385.80, +18.4% from the pivot | no | clear uptrend, second length, market new lows |
| Flat base | 2026-04-28 | Breakout on 2026-07-20 over the pivot ₹308.70 on volume +85.2% vs normal; last close ₹385.80, +25.0% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2026-06-17 | Breakout on 2026-07-13 over the pivot ₹293.70 on volume +1511.6% vs normal; last close ₹385.80, +31.4% from the pivot | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-04-28 | Breakout on 2026-06-17 over the pivot ₹287.55 on volume -24.0% vs normal; last close ₹385.80, +34.2% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
