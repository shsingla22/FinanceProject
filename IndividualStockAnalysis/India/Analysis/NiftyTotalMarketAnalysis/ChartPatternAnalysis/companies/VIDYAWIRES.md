# VIDYAWIRES — VIDYA WIRES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-10-07 over the pivot ₹99.72 on volume +369.9% vs normal; last close ₹69.93, -29.9% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, flat depth.

![weekly chart with the general market](../charts/VIDYAWIRES.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,195). It ranks 1,195 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +31.5%, Nifty 500 +3.5%, Nifty Microcap 250 +13.2%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹69.93 | ₹117.35 | ₹42.51 | 40.4% | ₹79.26 | ₹88.56 | 1,545,461 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹99.72 | 2026-08-11 | ₹99.72 |
| low −18% | 2026-09-16 | ₹82.00 |
| Pivot | 2026-08-11 | ₹99.72 |
| Breakout | 2026-10-07 | ₹100.62 |
| Last close | 2026-12-07 | ₹69.93 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.0% under the year's high ₹117.35 (2026-05-29) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 134.6% from ₹42.51 (2026-02-01) to ₹99.72 (2026-08-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.8%; the stock's usual weekly range 11.3%); ranges 7.3%, 5.7%, 9.1%, 6.8%, 8.2%, 14.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 40.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 39 sessions (7.8 weeks) from 2026-08-11 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.8% from the base's high ₹99.72 to its low ₹82.00 (2026-09-16) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +369.9% against the 50-day average on 2026-10-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹100.62, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-11 | Breakout on 2026-10-06 over the pivot ₹94.57 on volume +108.5% vs normal; last close ₹69.93, -26.1% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2026-03-12 | Breakout on 2026-04-09 over the pivot ₹59.47 on volume +631.2% vs normal; last close ₹69.93, +17.6% from the pivot | no | flat length, flat depth |
| Ascending base | 2026-03-18 | Breakout on 2026-04-09 over the pivot ₹56.50 on volume +631.2% vs normal; last close ₹69.93, +23.8% from the pivot | no | three pullbacks, higher lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
