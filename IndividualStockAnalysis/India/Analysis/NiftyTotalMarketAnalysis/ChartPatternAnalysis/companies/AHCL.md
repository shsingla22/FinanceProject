# AHCL — ANLON HEALTHCARE LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-03 over the pivot ₹28.40 on volume -54.3% vs normal; last close ₹28.87, +1.7% from the pivot.** Does not qualify — fails clear uptrend, flat length, flat depth, breakout volume.

![weekly chart with the general market](../charts/AHCL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,245). It ranks 1,245 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +74.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹28.87 | ₹37.24 | ₹10.37 | 22.5% | ₹26.82 | ₹20.50 | 10,068,015 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹28.40 | 2026-11-06 | ₹28.40 |
| low −16% | 2026-11-26 | ₹23.80 |
| Pivot | 2026-11-06 | ₹28.40 |
| Breakout | 2026-12-03 | ₹28.86 |
| Last close | 2026-12-07 | ₹28.87 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.7% under the year's high ₹37.24 (2026-09-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 173.8% from ₹10.37 (2026-03-02) to ₹28.40 (2026-11-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 6.9%; the stock's usual weekly range 11.5%); ranges 13.7%, 7.0%, 13.0%, 6.8%, 18.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 49.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-06 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.2% from the base's high ₹28.40 to its low ₹23.80 (2026-11-26) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +68.3% from the cup with handle pivot ₹16.87 (breakout 2026-09-10) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -54.3% against the 50-day average on 2026-12-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹28.86, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-04-24 | Breakout on 2026-09-10 over the pivot ₹16.87 on volume +657.1% vs normal; last close ₹28.87, +71.1% from the pivot | no | vs market, shakeout, no wedge |
| Double bottom | 2026-06-24 | Breakout on 2026-09-10 over the pivot ₹16.87 on volume +657.1% vs normal; last close ₹28.87, +71.1% from the pivot | no | vs market, base length, second bottom, shakeout, no wedge |
| Flat base | 2026-06-24 | Breakout on 2026-09-10 over the pivot ₹16.87 on volume +657.1% vs normal; last close ₹28.87, +71.1% from the pivot | no | flat depth |
| Base on top of base | 2026-04-24 | Breakout on 2026-09-10 over the pivot ₹17.20 on volume +657.1% vs normal; last close ₹28.87, +67.8% from the pivot | no | clear uptrend, short advance, market new lows |
| Flat base | 2026-03-09 | Breakout on 2026-04-17 over the pivot ₹14.18 on volume +1.7% vs normal; last close ₹28.87, +103.6% from the pivot | no | clear uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
