# GMBREW — G M BREWERIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 173 sessions; pivot ₹1,010.00 is 16.1% above the last close ₹869.70.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, handle length, upper half, above 10wk, no wedge, handle drop.

![weekly chart with the general market](../charts/GMBREW.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,137). It ranks 1,137 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -15.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹869.70 | ₹1,328.80 | ₹775.00 | 34.5% | ₹847.58 | ₹895.54 | 62,880 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,085.00 | 2026-03-25 | ₹1,085.00 |
| 1st bottom | 2026-06-08 | ₹860.00 |
| middle of the W | 2026-07-09 | ₹1,020.65 |
| 2nd bottom +1.3% | 2026-08-19 | ₹871.00 |
| Pivot | 2026-10-08 | ₹1,010.00 |
| Last close | 2026-12-07 | ₹869.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.3% under the year's high ₹1,328.80 (2026-01-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 82.7% from ₹594.00 (2025-04-07) to ₹1,085.00 (2026-03-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 9.0%, 4.1%, 3.6%, 9.0%, 3.2%, 3.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 22.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03); 2 such down week(s) (2026-07-10, 2026-10-09) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 20.7% from the peak ₹1,085.00 (2026-03-25) to the low ₹860.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.7% against the Nifty 500's 4.5% over the same weeks: 4.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 8.4 months, 2026-03-25 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹871.00 (2026-08-19) is +1.3% against the first ₹860.00 (2026-06-08) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,020.65 (2026-07-09) is 5.9% below the peak ₹1,085.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹1,010.00 (2026-10-08) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 41 sessions (8.2 weeks) from 2026-10-08 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹775.00 on 2026-10-27, 11.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 34.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹775.00 against the base's midpoint ₹972.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹775.00 against the 10-week average ₹895.51 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 23.3% from the pivot ₹1,010.00 (a big base: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-09 | Breakout on 2026-09-18 over the pivot ₹951.00 on volume +48.1% vs normal; last close ₹869.70, -8.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
