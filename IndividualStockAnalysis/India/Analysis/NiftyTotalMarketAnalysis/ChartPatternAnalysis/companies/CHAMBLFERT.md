# CHAMBLFERT — Chambal Fertilizers & Chemicals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 22 sessions; pivot ₹378.55 is 7.2% above the last close ₹353.20.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom.

![weekly chart with the general market](../charts/CHAMBLFERT.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -20.0%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹353.20 | ₹497.80 | ₹350.00 | 29.0% | ₹370.91 | ₹419.90 | 460,963 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹403.55 | 2026-11-05 | ₹403.55 |
| 1st bottom | 2026-11-19 | ₹368.80 |
| middle of the W | 2026-11-30 | ₹378.55 |
| 2nd bottom -4.7% | 2026-12-04 | ₹351.40 |
| Pivot | 2026-11-30 | ₹378.55 |
| Last close | 2026-12-07 | ₹353.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.0% under the year's high ₹498.35 (2025-10-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.3% from ₹350.00 (2026-10-30) to ₹403.55 (2026-11-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 7.7%, 0.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 12.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.9% from the peak ₹403.55 (2026-11-05) to the low ₹351.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.9% against the Nifty 500's 1.4% over the same weeks: 9.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-05 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹351.40 (2026-12-04) is -4.7% against the first ₹368.80 (2026-11-19) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹378.55 (2026-11-30) is 6.2% below the peak ₹403.55 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹378.55 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 22 sessions; pivot ₹403.55 is 14.3% above the last close ₹353.20 | no | clear uptrend, prior uptrend, flat length, sideways |
| Cup with handle | 2026-04-09 | Breakout on 2026-06-16 over the pivot ₹483.00 on volume +316.8% vs normal; last close ₹353.20, -26.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| Flat base | 2026-01-05 | Breakout on 2026-06-16 over the pivot ₹487.00 on volume +316.8% vs normal; last close ₹353.20, -27.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth |
| Base on top of base | 2026-05-26 | Breakout on 2026-06-16 over the pivot ₹483.00 on volume +316.8% vs normal; last close ₹353.20, -26.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-01-05 | Breakout on 2026-05-26 over the pivot ₹473.80 on volume +183.1% vs normal; last close ₹353.20, -25.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, handle length, upper half, above 10wk |
| Double bottom | 2026-04-09 | Breakout on 2026-05-25 over the pivot ₹460.15 on volume +50.1% vs normal; last close ₹353.20, -23.2% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
