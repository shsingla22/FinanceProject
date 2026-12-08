# NAVNETEDUL — NAVNEET EDUCATION LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 204 sessions; pivot ₹162.60 is 37.3% above the last close ₹118.41.** Does not qualify — fails base length.

![weekly chart with the general market](../charts/NAVNETEDUL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,061). It ranks 1,061 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -18.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹118.41 | ₹165.90 | ₹115.96 | 28.6% | ₹121.88 | ₹132.04 | 164,639 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹165.90 | 2026-02-09 | ₹165.90 |
| 1st bottom | 2026-03-30 | ₹121.50 |
| middle of the W | 2026-04-17 | ₹162.60 |
| 2nd bottom -0.9% | 2026-09-29 | ₹120.35 |
| Pivot | 2026-04-17 | ₹162.60 |
| Last close | 2026-12-07 | ₹118.41 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.5% under the year's high ₹168.50 (2025-09-04); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.1% from ₹127.51 (2025-02-14) to ₹165.90 (2026-02-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 7.3%, 7.0%, 5.9%, 3.7%, 3.2%, 0.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 10.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08); 1 such down week(s) (2026-10-23) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 27.5% from the peak ₹165.90 (2026-02-09) to the low ₹120.35 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.5% against the Nifty 500's 13.7% over the same weeks: 2.0x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.9 months, 2026-02-09 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹120.35 (2026-09-29) is -0.9% against the first ₹121.50 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹162.60 (2026-04-17) is 2.0% below the peak ₹165.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹162.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-31 | Right side of the W forming for 67 sessions; pivot ₹135.03 is 14.0% above the last close ₹118.41 | no | clear uptrend, prior uptrend |
| Double bottom | 2026-11-05 | Right side of the W forming for 22 sessions; pivot ₹126.24 is 6.6% above the last close ₹118.41 | no | clear uptrend, prior uptrend, vs market, base length, second bottom |
| Flat base | 2026-08-31 | Flat base forming for 67 sessions; pivot ₹138.51 is 17.0% above the last close ₹118.41 | no | clear uptrend, prior uptrend, flat depth |
| Cup with handle | 2026-01-08 | Breakout on 2026-02-03 over the pivot ₹147.99 on volume +1861.1% vs normal; last close ₹118.41, -20.0% from the pivot — since fallen below the base's last low | no | prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk |
| Double bottom | 2025-10-30 | Breakout on 2026-02-03 over the pivot ₹158.00 on volume +1861.1% vs normal; last close ₹118.41, -25.1% from the pivot | no | vs market |
| Flat base | 2026-01-08 | Breakout on 2026-02-03 over the pivot ₹158.00 on volume +1861.1% vs normal; last close ₹118.41, -25.1% from the pivot — since fallen below the base's last low | no | prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
