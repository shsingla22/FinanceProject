# RITES — RITES Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 83 sessions; pivot ₹219.00 is 19.7% above the last close ₹183.01.** Does not qualify — fails clear uptrend, handle length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/RITES.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -20.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹183.01 | ₹257.38 | ₹175.00 | 28.9% | ₹192.24 | ₹206.31 | 2,547,578 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹234.90 | 2026-08-07 | ₹234.90 |
| 1st bottom | 2026-09-24 | ₹201.00 |
| middle of the W | 2026-09-30 | ₹218.90 |
| 2nd bottom -3.9% | 2026-10-09 | ₹193.10 |
| Pivot | 2026-10-15 | ₹219.00 |
| Last close | 2026-12-07 | ₹183.01 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.4% under the year's high ₹280.90 (2025-09-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 34.2% from ₹175.00 (2026-03-30) to ₹234.90 (2026-08-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 8.0%, 7.6%, 4.9%, 3.0%, 3.6%, 1.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 12.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.8% from the peak ₹234.90 (2026-08-07) to the low ₹193.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.8% against the Nifty 500's 9.0% over the same weeks: 2.0x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.0 months, 2026-08-07 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹193.10 (2026-10-09) is -3.9% against the first ₹201.00 (2026-09-24) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹218.90 (2026-09-30) is 6.8% below the peak ₹234.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹219.00 (2026-10-15) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 36 sessions (7.2 weeks) from 2026-10-15 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹182.52 on 2026-12-07, 9.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 19.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹182.52 against the base's midpoint ₹214.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹182.52 against the 10-week average ₹192.24 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 16.7% from the pivot ₹219.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-15 | Right side of the W forming for 36 sessions; pivot ₹208.95 is 14.2% above the last close ₹183.01 | no | clear uptrend, prior uptrend, vs market, base length |
| Flat base | 2026-10-15 | Flat base forming for 36 sessions; pivot ₹219.00 is 19.7% above the last close ₹183.01 | no | clear uptrend, prior uptrend, flat depth |
| Double bottom | 2026-07-07 | Breakout on 2026-08-06 over the pivot ₹228.85 on volume -54.3% vs normal; last close ₹183.01, -20.0% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Cup with handle | 2025-12-26 | Breakout on 2026-07-01 over the pivot ₹230.85 on volume +12150.7% vs normal; last close ₹183.01, -20.7% from the pivot — since fallen below the base's last low | no | clear uptrend, rounded, handle length, upper half, above 10wk |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-01 over the pivot ₹216.94 on volume +12150.7% vs normal; last close ₹183.01, -15.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-05-08 | Breakout on 2026-07-01 over the pivot ₹216.94 on volume +12150.7% vs normal; last close ₹183.01, -15.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk |
| Flat base | 2026-04-17 | Breakout on 2026-07-01 over the pivot ₹230.85 on volume +12150.7% vs normal; last close ₹183.01, -20.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
