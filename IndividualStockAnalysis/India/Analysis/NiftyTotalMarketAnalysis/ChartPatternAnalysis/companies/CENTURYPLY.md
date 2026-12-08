# CENTURYPLY — Century Plyboards (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 208 sessions; pivot ₹835.95 is 35.0% above the last close ₹619.30.** Does not qualify — fails base length.

![weekly chart with the general market](../charts/CENTURYPLY.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -23.9%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹619.30 | ₹859.00 | ₹607.05 | 27.9% | ₹649.31 | ₹719.76 | 107,025 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹859.00 | 2026-02-03 | ₹859.00 |
| 1st bottom | 2026-03-23 | ₹618.50 |
| middle of the W | 2026-04-29 | ₹835.95 |
| 2nd bottom -0.2% | 2026-10-23 | ₹617.50 |
| Pivot | 2026-04-29 | ₹835.95 |
| Last close | 2026-12-07 | ₹619.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.2% under the year's high ₹897.10 (2025-02-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.2% from ₹650.00 (2025-04-07) to ₹859.00 (2026-02-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 8.6%, 7.4%, 5.3%, 3.1%, 9.2%, 1.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 1 such down week(s) (2026-12-04) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 28.1% from the peak ₹859.00 (2026-02-03) to the low ₹617.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.1% against the Nifty 500's 13.7% over the same weeks: 2.1x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 10.1 months, 2026-02-03 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹617.50 (2026-10-23) is -0.2% against the first ₹618.50 (2026-03-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹835.95 (2026-04-29) is 2.7% below the peak ₹859.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹835.95 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 16 sessions; pivot ₹691.30 is 11.6% above the last close ₹619.30 | no | clear uptrend, prior uptrend, flat length |
| Cup with handle | 2026-05-25 | Breakout on 2026-07-10 over the pivot ₹786.00 on volume +20.3% vs normal; last close ₹619.30, -21.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |
| Base on top of base | 2025-11-26 | Breakout on 2025-12-10 over the pivot ₹821.00 on volume +67.3% vs normal; last close ₹619.30, -24.6% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
