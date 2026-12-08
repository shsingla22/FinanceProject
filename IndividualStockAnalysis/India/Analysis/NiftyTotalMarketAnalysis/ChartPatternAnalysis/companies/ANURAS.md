# ANURAS — Anupam Rasayan India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-13 over the pivot ₹1,273.90 on volume +263.8% vs normal; last close ₹1,394.90, +9.5% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/ANURAS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +13.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,394.90 | ₹1,415.00 | ₹1,067.80 | 1.4% | ₹1,247.32 | ₹1,249.22 | 440,999 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,273.90 | 2026-08-24 | ₹1,273.90 |
| low −16% | 2026-10-22 | ₹1,067.80 |
| Pivot | 2026-08-24 | ₹1,273.90 |
| Breakout | 2026-11-13 | ₹1,300.60 |
| Last close | 2026-12-07 | ₹1,394.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.0% under the year's high ₹1,415.00 (2026-05-07); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.9% from ₹1,045.20 (2025-09-30) to ₹1,273.90 (2026-08-24) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 8.5%, 4.8%, 9.3%, 8.5%, 5.4%, 10.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 73.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 56 sessions (11.2 weeks) from 2026-08-24 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.2% from the base's high ₹1,273.90 to its low ₹1,067.80 (2026-10-22) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -6.0% from the double bottom pivot ₹1,355.10 (breakout 2026-05-08) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +263.8% against the 50-day average on 2026-11-13 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,300.60, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-12 | Breakout on 2026-05-08 over the pivot ₹1,355.10 on volume +70.5% vs normal; last close ₹1,394.90, +2.9% from the pivot | no | vs market, second bottom |
| Base on top of base | 2025-11-21 | Breakout on 2025-12-09 over the pivot ₹1,272.00 on volume +45.6% vs normal; last close ₹1,394.90, +9.7% from the pivot | no | second length, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
