# INDNIPPON — INDIA NIPPON ELECT  LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-02 over the pivot ₹1,275.90 on volume +13763.9% vs normal; last close ₹1,229.60, -3.6% from the pivot.** Does not qualify — fails clear uptrend, flat depth.

![weekly chart with the general market](../charts/INDNIPPON.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,017). It ranks 1,017 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +42.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,229.60 | ₹1,564.00 | ₹675.00 | 21.4% | ₹1,165.83 | ₹1,118.53 | 172,547 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −18% | 2026-10-23 | ₹1,051.10 |
| base high ₹1,275.90 | 2026-11-12 | ₹1,275.90 |
| Pivot | 2026-11-12 | ₹1,275.90 |
| Breakout | 2026-12-02 | ₹1,292.80 |
| Last close | 2026-12-07 | ₹1,229.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.2% under the year's high ₹1,564.00 (2026-09-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 87.3% from ₹675.00 (2026-03-30) to ₹1,264.10 (2026-10-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 12.5%, 10.2%, 13.2%, 5.1%, 4.8%, 18.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 38.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 30 sessions (6.0 weeks) from 2026-10-19 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.6% from the base's high ₹1,275.90 to its low ₹1,051.10 (2026-10-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +54.7% from the cup with handle pivot ₹817.20 (breakout 2026-05-08) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +13763.9% against the 50-day average on 2026-12-02 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,292.80, +1.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-21 | Breakout on 2026-09-09 over the pivot ₹1,179.50 on volume +2776.3% vs normal; last close ₹1,229.60, +4.2% from the pivot | no | vs market, base length |
| Base on top of base | 2026-07-13 | Breakout on 2026-09-09 over the pivot ₹1,278.20 on volume +2776.3% vs normal; last close ₹1,229.60, -3.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Base on top of base | 2026-05-29 | Breakout on 2026-06-30 over the pivot ₹984.80 on volume +58.7% vs normal; last close ₹1,229.60, +24.9% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2025-10-08 | Breakout on 2026-05-29 over the pivot ₹917.90 on volume +6265.0% vs normal; last close ₹1,229.60, +34.0% from the pivot | no | vs market, base length, middle |
| Base on top of base | 2026-05-08 | Breakout on 2026-05-29 over the pivot ₹835.00 on volume +6265.0% vs normal; last close ₹1,229.60, +47.3% from the pivot | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-02-17 | Breakout on 2026-05-08 over the pivot ₹817.20 on volume +6.9% vs normal; last close ₹1,229.60, +50.5% from the pivot | no | clear uptrend, rounded, base length, upper half, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
