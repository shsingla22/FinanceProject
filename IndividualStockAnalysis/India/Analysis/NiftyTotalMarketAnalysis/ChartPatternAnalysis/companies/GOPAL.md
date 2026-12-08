# GOPAL — GOPAL SNACKS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 75 sessions; pivot ₹278.00 is 3.0% above the last close ₹269.95.** Does not qualify — fails clear uptrend, prior uptrend, shakeout, upper half.

![weekly chart with the general market](../charts/GOPAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 987). It ranks 987 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -18.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹269.95 | ₹343.00 | ₹237.65 | 21.3% | ₹257.52 | ₹267.92 | 164,032 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹294.00 | 2026-08-19 | ₹294.00 |
| 1st bottom | 2026-09-15 | ₹248.10 |
| middle of the W | 2026-09-23 | ₹274.75 |
| 2nd bottom -0.2% | 2026-09-29 | ₹247.60 |
| Pivot | 2026-11-30 | ₹278.00 |
| Last close | 2026-12-07 | ₹269.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.1% under the year's high ₹398.00 (2025-09-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.8% from ₹247.55 (2026-03-27) to ₹294.00 (2026-08-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 8.7%, 7.3%, 4.8%, 4.3%, 4.5%, 1.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 54.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.8% from the peak ₹294.00 (2026-08-19) to the low ₹247.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.8% against the Nifty 500's 6.4% over the same weeks: 2.5x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.6 months, 2026-08-19 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹247.60 (2026-09-29) is -0.2% against the first ₹248.10 (2026-09-15) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹274.75 (2026-09-23) is 6.5% below the peak ₹294.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹278.00 (2026-11-30) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹266.00 on 2026-12-02, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 68.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹266.00 against the base's midpoint ₹270.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹266.00 against the 10-week average ₹256.17 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.3% from the pivot ₹278.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-22 | Flat base forming for 116 sessions; pivot ₹294.00 is 8.9% above the last close ₹269.95 | no | clear uptrend, prior uptrend, flat depth |
| Base on top of base | 2026-11-16 | Second base forming for 15 sessions; pivot ₹278.00 is 3.0% above the last close ₹269.95 | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-10-01 | Breakout on 2026-11-11 over the pivot ₹260.00 on volume +71.3% vs normal; last close ₹269.95, +3.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk |
| Double bottom | 2026-10-01 | Breakout on 2026-11-11 over the pivot ₹260.00 on volume +71.3% vs normal; last close ₹269.95, +3.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
