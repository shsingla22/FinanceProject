# JSWHL — JSW HOLDINGS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 85 sessions; pivot ₹12,370.00 is 12.3% above the last close ₹11,018.00 (another base of the same kind, from 2026-06-01, forming too).** Does not qualify — fails clear uptrend, prior uptrend, vs market, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/JSWHL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 537). Its size segment is the Nifty Microcap 250. Over the last year: the stock -47.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹11,018.00 | ₹22,790.00 | ₹10,237.00 | 51.6% | ₹11,042.70 | ₹11,523.43 | 8,383 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹12,453.00 | 2026-08-05 | ₹12,453.00 |
| 1st bottom | 2026-08-24 | ₹11,057.00 |
| middle of the W | 2026-08-31 | ₹12,210.00 |
| 2nd bottom -2.4% | 2026-09-15 | ₹10,787.00 |
| Pivot | 2026-10-29 | ₹12,370.00 |
| Last close | 2026-12-07 | ₹11,018.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 45.4% under the year's high ₹22,790.00 (2025-12-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.3% from ₹10,530.00 (2026-07-24) to ₹12,453.00 (2026-08-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 7.4%, 7.5%, 7.2%, 4.4%, 9.6%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 13.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 1 such down week(s) (2026-09-18) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.4% from the peak ₹12,453.00 (2026-08-05) to the low ₹10,787.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.4% against the Nifty 500's 5.3% over the same weeks: 2.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.1 months, 2026-08-05 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹10,787.00 (2026-09-15) is -2.4% against the first ₹11,057.00 (2026-08-24) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹12,210.00 (2026-08-31) is 2.0% below the peak ₹12,453.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹12,370.00 (2026-10-29) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 27 sessions (5.4 weeks) from 2026-10-29 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹10,237.00 on 2026-11-25, 4.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 19.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹10,237.00 against the base's midpoint ₹11,620.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹10,237.00 against the 10-week average ₹11,029.90 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 17.2% from the pivot ₹12,370.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-29 | Right side of the W forming for 27 sessions; pivot ₹11,753.00 is 6.7% above the last close ₹11,018.00 | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk |
| Flat base | 2026-08-05 | Flat base forming for 85 sessions; pivot ₹12,453.00 is 13.0% above the last close ₹11,018.00 | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
