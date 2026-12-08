# GRINFRA — G R INFRAPROJECTS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 204 sessions; pivot ₹1,004.60 is 37.6% above the last close ₹730.30.** Does not qualify — fails clear uptrend, prior uptrend, base length.

![weekly chart with the general market](../charts/GRINFRA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 660). Its size segment is the Nifty Microcap 250. Over the last year: the stock -31.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹730.30 | ₹1,081.30 | ₹715.00 | 32.5% | ₹767.03 | ₹840.65 | 40,221 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,036.95 | 2026-02-09 | ₹1,036.95 |
| 1st bottom | 2026-03-30 | ₹785.00 |
| middle of the W | 2026-05-11 | ₹1,004.60 |
| 2nd bottom +0.9% | 2026-09-17 | ₹792.00 |
| Pivot | 2026-05-11 | ₹1,004.60 |
| Last close | 2026-12-07 | ₹730.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.2% under the year's high ₹1,444.40 (2025-06-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.7% from ₹896.05 (2026-01-21) to ₹1,036.95 (2026-02-09) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 10.3%, 7.0%, 8.1%, 4.9%, 4.6%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 83.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 6 such down week(s) (2026-08-07, 2026-09-25, 2026-11-20, 2026-12-04) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.3% from the peak ₹1,036.95 (2026-02-09) to the low ₹785.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.3% against the Nifty 500's 13.7% over the same weeks: 1.8x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.9 months, 2026-02-09 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹792.00 (2026-09-17) is +0.9% against the first ₹785.00 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,004.60 (2026-05-11) is 3.1% below the peak ₹1,036.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,004.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-07 | Right side of the W forming for 83 sessions; pivot ₹874.95 is 19.8% above the last close ₹730.30 | no | clear uptrend, prior uptrend |
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹831.00 is 13.8% above the last close ₹730.30 | no | clear uptrend, prior uptrend, flat length, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
