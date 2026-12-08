# EIHAHOTELS — EIH ASSOCIATED HOTELS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 237 sessions; pivot ₹339.00 is 14.3% above the last close ₹296.55.** Does not qualify — fails clear uptrend, prior uptrend, base length, second bottom.

![weekly chart with the general market](../charts/EIHAHOTELS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,218). It ranks 1,218 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -18.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹296.55 | ₹370.00 | ₹265.35 | 19.9% | ₹288.81 | ₹301.26 | 19,208 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹370.00 | 2025-12-22 | ₹370.00 |
| 1st bottom | 2026-03-30 | ₹266.65 |
| middle of the W | 2026-05-07 | ₹339.00 |
| 2nd bottom +2.0% | 2026-10-23 | ₹272.00 |
| Pivot | 2026-05-07 | ₹339.00 |
| Last close | 2026-12-07 | ₹296.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.8% under the year's high ₹455.70 (2025-01-03) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.7% from ₹304.00 (2025-03-03) to ₹370.00 (2025-12-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 9.7%, 7.9%, 5.9%, 7.0%, 4.3%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-20) traded 125.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-02, 2026-04-10); 2 such down week(s) (2026-07-24, 2026-08-07) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 27.9% from the peak ₹370.00 (2025-12-22) to the low ₹266.65 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.9% against the Nifty 500's 14.8% over the same weeks: 1.9x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.5 months, 2025-12-22 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹272.00 (2026-10-23) is +2.0% against the first ₹266.65 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹339.00 (2026-05-07) is 8.4% below the peak ₹370.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹339.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-07 | Right side of the W forming for 147 sessions; pivot ₹334.90 is 12.9% above the last close ₹296.55 | no | clear uptrend, prior uptrend, vs market, base length |
| Double bottom | 2026-06-19 | Right side of the W forming for 117 sessions; pivot ₹310.00 is 4.5% above the last close ₹296.55 | no | clear uptrend, prior uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-09-03 | Right side of the W forming for 64 sessions; pivot ₹306.00 is 3.2% above the last close ₹296.55 | no | clear uptrend, prior uptrend, upper half, above 10wk, no wedge |
| Base on top of base | 2026-11-11 | Second base forming for 18 sessions; pivot ₹306.00 is 3.2% above the last close ₹296.55 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-10-15 | Breakout on 2026-11-11 over the pivot ₹292.95 on volume +40.5% vs normal; last close ₹296.55, +1.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
