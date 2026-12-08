# EQUITASBNK — Equitas Small Finance Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-08-20 over the pivot ₹76.90 on volume -6.3% vs normal; last close ₹49.59, -35.5% from the pivot — since fallen below the base's last low.** Does not qualify — fails vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume.

![weekly chart with the general market](../charts/EQUITASBNK.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -21.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹49.59 | ₹83.90 | ₹47.32 | 40.9% | ₹58.03 | ₹68.82 | 13,331,178 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹83.90 | 2026-07-15 | ₹83.90 |
| 1st bottom | 2026-07-23 | ₹75.75 |
| middle of the W | 2026-07-27 | ₹80.29 |
| 2nd bottom -4.4% | 2026-08-10 | ₹72.40 |
| Pivot | 2026-08-10 | ₹76.90 |
| Breakout | 2026-08-20 | ₹76.99 |
| Last close | 2026-12-07 | ₹49.59 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.8% from ₹50.00 (2025-09-01) to ₹83.90 (2026-07-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 6.0%, 7.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 52.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.7% from the peak ₹83.90 (2026-07-15) to the low ₹72.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.7% against the Nifty 500's 1.9% over the same weeks: 7.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.2 months, 2026-07-15 to 2026-08-20 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹72.40 (2026-08-10) is -4.4% against the first ₹75.75 (2026-07-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹80.29 (2026-07-27) is 4.3% below the peak ₹83.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹76.90 (2026-08-10) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-08-10 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹73.26 on 2026-08-17, -1.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 26.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹73.26 against the base's midpoint ₹78.15 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹73.26 against the 10-week average ₹76.69 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.7% from the pivot ₹76.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -6.3% against the 50-day average on 2026-08-20 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹76.99, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-15 | Breakout on 2026-07-10 over the pivot ₹80.14 on volume +83.9% vs normal; last close ₹49.59, -38.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | second length, market new lows |
| Flat base | 2026-05-04 | Breakout on 2026-06-08 over the pivot ₹74.60 on volume +138.8% vs normal; last close ₹49.59, -33.5% from the pivot — since fallen below the base's last low | no | flat length |
| Cup with handle | 2025-07-01 | Breakout on 2026-01-05 over the pivot ₹66.62 on volume +155.1% vs normal; last close ₹49.59, -25.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, above 10wk |
| Flat base | 2025-11-24 | Breakout on 2026-01-05 over the pivot ₹66.62 on volume +155.1% vs normal; last close ₹49.59, -25.6% from the pivot — since fallen below the base's last low | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
