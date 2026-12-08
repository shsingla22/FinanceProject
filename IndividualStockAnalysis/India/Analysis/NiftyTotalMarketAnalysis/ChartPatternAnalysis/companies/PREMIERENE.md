# PREMIERENE — Premier Energies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 34 sessions; pivot ₹925.70 is 12.9% above the last close ₹820.10.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/PREMIERENE.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -15.6%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹820.10 | ₹1,134.00 | ₹660.00 | 27.7% | ₹858.77 | ₹965.09 | 1,175,461 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹931.60 | 2026-10-19 | ₹931.60 |
| 1st bottom | 2026-10-27 | ₹822.95 |
| middle of the W | 2026-11-05 | ₹925.70 |
| 2nd bottom -3.6% | 2026-11-27 | ₹792.95 |
| Pivot | 2026-11-05 | ₹925.70 |
| Last close | 2026-12-07 | ₹820.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.8% under the year's high ₹1,134.00 (2026-07-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.2% from ₹660.00 (2026-02-01) to ₹931.60 (2026-10-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 3 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 5.9%, 3.2%, 2.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 30.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.9% from the peak ₹931.60 (2026-10-19) to the low ₹792.95 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.9% against the Nifty 500's 2.8% over the same weeks: 5.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.6 months, 2026-10-19 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹792.95 (2026-11-27) is -3.6% against the first ₹822.95 (2026-10-27) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹925.70 (2026-11-05) is 0.6% below the peak ₹931.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹925.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-19 | Flat base forming for 34 sessions; pivot ₹931.60 is 13.6% above the last close ₹820.10 | no | clear uptrend |
| Base on top of base | 2026-06-03 | Breakout on 2026-07-10 over the pivot ₹1,103.90 on volume +43.8% vs normal; last close ₹820.10, -25.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Flat base | 2026-04-17 | Breakout on 2026-05-29 over the pivot ₹1,056.00 on volume +72.4% vs normal; last close ₹820.10, -22.3% from the pivot — since fallen below the base's last low | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
