# CMRGREEN — CMR GREEN TECHNOLOGIES L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 84 sessions; pivot ₹238.85 is 22.7% above the last close ₹194.71.** Does not qualify — fails vs market, second bottom, handle length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/CMRGREEN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 843). It ranks 843 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -19.3%, Nifty 500 +9.0%, Nifty Microcap 250 +6.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹194.71 | ₹268.96 | ₹190.90 | 27.6% | ₹207.14 | — | 349,412 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹237.00 | 2026-08-06 | ₹237.00 |
| 1st bottom | 2026-08-19 | ₹205.25 |
| middle of the W | 2026-09-01 | ₹234.80 |
| 2nd bottom +2.0% | 2026-09-16 | ₹209.32 |
| Pivot | 2026-09-22 | ₹238.85 |
| Last close | 2026-12-07 | ₹194.71 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 40 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 40 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 6.1%; the stock's usual weekly range 10.2%); ranges 12.7%, 7.7%, 6.0%, 9.4%, 4.8%, 2.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 89.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.4% from the peak ₹237.00 (2026-08-06) to the low ₹205.25 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.4% against the Nifty 500's 1.5% over the same weeks: 8.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.0 months, 2026-08-06 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹209.32 (2026-09-16) is +2.0% against the first ₹205.25 (2026-08-19) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹234.80 (2026-09-01) is 0.9% below the peak ₹237.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹238.85 (2026-09-22) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 52 sessions (10.4 weeks) from 2026-09-22 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹190.90 on 2026-12-03, 13.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 16.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹190.90 against the base's midpoint ₹221.12 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹190.90 against the 10-week average ₹209.60 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 20.1% from the pivot ₹238.85 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-22 | Right side of the W forming for 52 sessions; pivot ₹230.98 is 18.6% above the last close ₹194.71 | no | clear uptrend, prior uptrend, vs market, base length |
| Flat base | 2026-08-06 | Flat base forming for 84 sessions; pivot ₹238.85 is 22.7% above the last close ₹194.71 | no | flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
