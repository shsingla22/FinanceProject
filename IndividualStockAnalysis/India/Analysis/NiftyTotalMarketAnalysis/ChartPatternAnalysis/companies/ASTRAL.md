# ASTRAL — Astral Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 132 sessions; pivot ₹1,600.00 is 30.4% above the last close ₹1,227.20.** Does not qualify — fails prior uptrend, vs market, base length.

![weekly chart with the general market](../charts/ASTRAL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -14.8%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,227.20 | ₹1,768.70 | ₹1,215.50 | 30.6% | ₹1,301.84 | ₹1,411.47 | 550,380 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,614.80 | 2026-05-29 | ₹1,614.80 |
| 1st bottom | 2026-07-09 | ₹1,311.60 |
| middle of the W | 2026-08-13 | ₹1,600.00 |
| 2nd bottom +0.3% | 2026-10-01 | ₹1,316.10 |
| Pivot | 2026-08-13 | ₹1,600.00 |
| Last close | 2026-12-07 | ₹1,227.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.7% under the year's high ₹1,768.70 (2026-03-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.8% from ₹1,263.70 (2025-08-12) to ₹1,614.80 (2026-05-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 17.7%, 4.0%, 3.2%, 4.9%, 4.7%, 1.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-10) traded 70.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14); 2 such down week(s) (2026-09-04, 2026-11-08) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.8% from the peak ₹1,614.80 (2026-05-29) to the low ₹1,311.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.8% against the Nifty 500's 2.4% over the same weeks: 7.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 6.3 months, 2026-05-29 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,316.10 (2026-10-01) is +0.3% against the first ₹1,311.60 (2026-07-09) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,600.00 (2026-08-13) is 0.9% below the peak ₹1,614.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,600.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-29 | Breakout on 2026-08-13 over the pivot ₹1,504.40 on volume +1939.7% vs normal; last close ₹1,227.20, -18.4% from the pivot — since fallen below the base's last low | no | prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| Base on top of base | 2025-11-12 | Breakout on 2026-02-16 over the pivot ₹1,615.50 on volume +135.0% vs normal; last close ₹1,227.20, -24.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Base on top of base | 2026-01-05 | Breakout on 2026-02-10 over the pivot ₹1,522.90 on volume +84.9% vs normal; last close ₹1,227.20, -19.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend |
| Double bottom | 2025-11-13 | Breakout on 2026-01-05 over the pivot ₹1,471.60 on volume +4.4% vs normal; last close ₹1,227.20, -16.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
