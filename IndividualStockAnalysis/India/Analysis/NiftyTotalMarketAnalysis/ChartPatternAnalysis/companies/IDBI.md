# IDBI — IDBI Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 70 sessions; pivot ₹93.60 is 23.0% above the last close ₹76.10.** Does not qualify — fails clear uptrend, second bottom.

![weekly chart with the general market](../charts/IDBI.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -24.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹76.10 | ₹118.38 | ₹61.01 | 35.7% | ₹79.37 | ₹81.67 | 11,831,567 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹96.25 | 2026-08-26 | ₹96.25 |
| 1st bottom | 2026-09-08 | ₹79.05 |
| middle of the W | 2026-10-14 | ₹93.60 |
| 2nd bottom -4.2% | 2026-10-26 | ₹75.70 |
| Pivot | 2026-10-14 | ₹93.60 |
| Last close | 2026-12-07 | ₹76.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.7% under the year's high ₹118.38 (2026-01-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.8% from ₹61.01 (2026-03-30) to ₹96.25 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 5.0%, 3.5%, 2.9%, 4.0%, 4.4%, 1.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 4.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 21.4% from the peak ₹96.25 (2026-08-26) to the low ₹75.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.4% against the Nifty 500's 9.0% over the same weeks: 2.4x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.4 months, 2026-08-26 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹75.70 (2026-10-26) is -4.2% against the first ₹79.05 (2026-09-08) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹93.60 (2026-10-14) is 2.8% below the peak ₹96.25 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹93.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹81.57 is 7.2% above the last close ₹76.10 | no | clear uptrend, flat length |
| Base on top of base | 2026-08-26 | Second base forming for 70 sessions; pivot ₹96.25 is 26.5% above the last close ₹76.10 | no | clear uptrend, on top |
| Cup with handle | 2026-08-26 | Breakout on 2026-10-14 over the pivot ₹88.53 on volume +1061.4% vs normal; last close ₹76.10, -14.0% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-06-17 | Breakout on 2026-08-26 over the pivot ₹89.40 on volume +204.5% vs normal; last close ₹76.10, -14.9% from the pivot | no | clear uptrend, vs market, base length |
| Base on top of base | 2026-06-17 | Breakout on 2026-08-26 over the pivot ₹92.25 on volume +204.5% vs normal; last close ₹76.10, -17.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-07-15 | Breakout on 2026-08-24 over the pivot ₹87.44 on volume +321.9% vs normal; last close ₹76.10, -13.0% from the pivot | no | clear uptrend, depth, vs market, base length |
| Flat base | 2026-04-08 | Breakout on 2026-06-17 over the pivot ₹79.90 on volume +2019.7% vs normal; last close ₹76.10, -4.8% from the pivot | no | clear uptrend, prior uptrend |
| Ascending base | 2025-08-21 | Breakout on 2026-02-27 over the pivot ₹115.70 on volume +97.0% vs normal; last close ₹76.10, -34.2% from the pivot — since fallen below the base's last low | no | market pullbacks |
| Cup with handle | 2026-01-05 | Breakout on 2026-02-17 over the pivot ₹113.50 on volume +67.9% vs normal; last close ₹76.10, -33.0% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, no wedge |
| Double bottom | 2025-10-31 | Breakout on 2026-01-02 over the pivot ₹105.94 on volume +888.8% vs normal; last close ₹76.10, -28.2% from the pivot | no | depth, vs market, base length, second bottom |
| Base on top of base | 2025-10-28 | Breakout on 2026-01-02 over the pivot ₹106.97 on volume +888.8% vs normal; last close ₹76.10, -28.9% from the pivot — since fallen below the base's last low | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
