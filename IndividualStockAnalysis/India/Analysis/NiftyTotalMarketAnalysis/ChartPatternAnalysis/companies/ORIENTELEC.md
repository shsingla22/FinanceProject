# ORIENTELEC — ORIENT ELECTRIC LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 35 sessions; pivot ₹207.69 is 14.5% above the last close ₹181.38.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/ORIENTELEC.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 968). It ranks 968 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -3.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹181.38 | ₹215.00 | ₹149.05 | 15.6% | ₹188.22 | ₹180.68 | 1,427,495 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹215.00 | 2026-10-16 | ₹215.00 |
| 1st bottom | 2026-11-02 | ₹179.80 |
| middle of the W | 2026-11-12 | ₹207.69 |
| 2nd bottom -1.1% | 2026-12-07 | ₹177.80 |
| Pivot | 2026-11-12 | ₹207.69 |
| Last close | 2026-12-07 | ₹181.38 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.2% under the year's high ₹217.51 (2025-10-31); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.2% from ₹149.05 (2026-03-30) to ₹215.00 (2026-10-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 1.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.3% from the peak ₹215.00 (2026-10-16) to the low ₹177.80 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.3% against the Nifty 500's 3.8% over the same weeks: 4.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.7 months, 2026-10-16 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹177.80 (2026-12-07) is -1.1% against the first ₹179.80 (2026-11-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹207.69 (2026-11-12) is 3.4% below the peak ₹215.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹207.69 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-16 | Second base forming for 35 sessions; pivot ₹215.00 is 18.5% above the last close ₹181.38 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows |
| Double bottom | 2026-02-27 | Breakout on 2026-10-16 over the pivot ₹199.90 on volume +6928.6% vs normal; last close ₹181.38, -9.3% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom |
| Cup with handle | 2026-01-16 | Breakout on 2026-02-26 over the pivot ₹183.80 on volume +2090.0% vs normal; last close ₹181.38, -1.3% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| Flat base | 2026-01-16 | Breakout on 2026-02-26 over the pivot ₹184.80 on volume +2090.0% vs normal; last close ₹181.38, -1.9% from the pivot | no | clear uptrend, prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
