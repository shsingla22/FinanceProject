# MPIMANIPAL — MANIPAL PAYMENT & IDE S L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 16 sessions; pivot ₹325.30 is 7.4% above the last close ₹302.90.** Does not qualify — fails depth, vs market, base length.

![weekly chart with the general market](../charts/MPIMANIPAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 639). Its size segment is the Nifty Microcap 250. Over the last year: the stock -12.2%, Nifty 500 +7.0%, Nifty Microcap 250 -3.2%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹302.90 | ₹458.00 | ₹294.70 | 33.9% | ₹317.43 | — | 956,905 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹340.40 | 2026-11-13 | ₹340.40 |
| 1st bottom | 2026-11-19 | ₹307.10 |
| middle of the W | 2026-11-20 | ₹325.30 |
| 2nd bottom -2.3% | 2026-12-04 | ₹299.90 |
| Pivot | 2026-11-20 | ₹325.30 |
| Last close | 2026-12-07 | ₹302.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 39 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 39 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 2 (range ≤ 7.5%; the stock's usual weekly range 12.5%); ranges 4.5%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 11.9% from the peak ₹340.40 (2026-11-13) to the low ₹299.90 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.9% against the Nifty 500's 1.4% over the same weeks: 8.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-11-13 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹299.90 (2026-12-04) is -2.3% against the first ₹307.10 (2026-11-19) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹325.30 (2026-11-20) is 4.4% below the peak ₹340.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹325.30 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 16 sessions; pivot ₹340.40 is 12.4% above the last close ₹302.90 | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
