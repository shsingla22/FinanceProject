# AVALON — Avalon Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-07 over the pivot ₹1,871.90 on volume +420.7% vs normal; last close ₹2,046.10, +9.3% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/AVALON.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +113.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,046.10 | ₹2,618.00 | ₹777.30 | 21.8% | ₹1,977.99 | ₹1,944.07 | 512,521 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −13% | 2026-07-07 | ₹1,621.00 |
| base high ₹1,871.90 | 2026-08-06 | ₹1,871.90 |
| Pivot | 2026-08-06 | ₹1,871.90 |
| Breakout | 2026-08-07 | ₹1,965.30 |
| Last close | 2026-12-07 | ₹2,046.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 138.4% from ₹777.30 (2026-01-29) to ₹1,853.00 (2026-07-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 7.3%, 11.6%, 7.5%, 6.3%, 12.7%, 13.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 65.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 26 sessions (5.2 weeks) from 2026-07-02 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 13.4% from the base's high ₹1,871.90 to its low ₹1,621.00 (2026-07-07) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +420.7% against the 50-day average on 2026-08-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,965.30, +5.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-31 | Breakout on 2026-09-18 over the pivot ₹2,424.00 on volume +767.2% vs normal; last close ₹2,046.10, -15.6% from the pivot | no | short advance, second length |
| Double bottom | 2026-07-02 | Breakout on 2026-08-05 over the pivot ₹1,819.90 on volume +105.2% vs normal; last close ₹2,046.10, +12.4% from the pivot | no | vs market, base length |
| Base on top of base | 2026-02-04 | Breakout on 2026-05-07 over the pivot ₹1,222.00 on volume +1311.9% vs normal; last close ₹2,046.10, +67.4% from the pivot | no | clear uptrend, on top |
| Flat base | 2026-01-08 | Breakout on 2026-02-03 over the pivot ₹967.90 on volume +241.4% vs normal; last close ₹2,046.10, +111.4% from the pivot | no | clear uptrend, flat length, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
