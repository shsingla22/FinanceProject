# WINDMACHIN — WINDSOR MACHINES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 10 sessions; pivot ₹375.95 is 28.7% above the last close ₹292.20.** Does not qualify — fails clear uptrend, on top, second length, market new lows.

![weekly chart with the general market](../charts/WINDMACHIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,013). It ranks 1,013 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +6.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹292.20 | ₹375.95 | ₹200.65 | 22.3% | ₹294.81 | ₹299.27 | 162,056 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-23 | ₹354.70 |
| top +15% | 2026-11-23 | ₹375.95 |
| 2nd base low | 2026-12-07 | ₹285.40 |
| Pivot | 2026-11-23 | ₹375.95 |
| Last close | 2026-12-07 | ₹292.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-10): the left peak is 15.9% under the year's high ₹409.00 (2025-06-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-10): up 71.4% from ₹200.65 (2026-03-30) to ₹343.90 (2026-06-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 26.2%, 9.0%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 3.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-27) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-23 over ₹326.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +15.3% over that pivot, to ₹375.95 on 2026-11-23 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹285.40 is 12.5% under the first base's pivot ₹326.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-10 | Breakout on 2026-11-23 over the pivot ₹326.00 on volume +3971.9% vs normal; last close ₹292.20, -10.4% from the pivot | no | clear uptrend, vs market, second bottom |
| Cup with handle | 2026-05-11 | Breakout on 2026-06-09 over the pivot ₹306.80 on volume +1598.5% vs normal; last close ₹292.20, -4.8% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk |
| Double bottom | 2026-05-11 | Breakout on 2026-06-09 over the pivot ₹294.90 on volume +1598.5% vs normal; last close ₹292.20, -0.9% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
