# JUSTDIAL — Justdial Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 100 sessions; pivot ₹802.00 is 12.7% above the last close ₹711.35.** Does not qualify — fails clear uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/JUSTDIAL.png)

**The market around it.** It ranks 784 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -3.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹711.35 | ₹838.30 | ₹480.50 | 15.1% | ₹683.17 | ₹647.95 | 735,668 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹838.30 | 2026-07-15 | ₹838.30 |
| 1st bottom | 2026-07-24 | ₹700.10 |
| middle of the W | 2026-07-29 | ₹777.75 |
| 2nd bottom -4.2% | 2026-08-10 | ₹671.00 |
| Pivot | 2026-10-19 | ₹802.00 |
| Last close | 2026-12-07 | ₹711.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.5% under the year's high ₹957.90 (2025-07-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 74.5% from ₹480.50 (2026-03-30) to ₹838.30 (2026-07-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 7.7%, 4.5%, 6.7%, 7.9%, 8.1%, 5.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 3.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-23) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 20.0% from the peak ₹838.30 (2026-07-15) to the low ₹671.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.0% against the Nifty 500's 1.9% over the same weeks: 10.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.8 months, 2026-07-15 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹671.00 (2026-08-10) is -4.2% against the first ₹700.10 (2026-07-24) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹777.75 (2026-07-29) is 7.2% below the peak ₹838.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹802.00 (2026-10-19) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 34 sessions (6.8 weeks) from 2026-10-19 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹640.00 on 2026-10-30, 7.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹640.00 against the base's midpoint ₹754.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹640.00 against the 10-week average ₹676.90 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 20.2% from the pivot ₹802.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-19 | Second base forming for 34 sessions; pivot ₹802.00 is 12.7% above the last close ₹711.35 (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-08-31 | Breakout on 2026-10-13 over the pivot ₹672.00 on volume -48.7% vs normal; last close ₹711.35, +5.9% from the pivot | no | clear uptrend, base length, upper half, above 10wk, breakout volume |
| Flat base | 2026-04-10 | Breakout on 2026-07-13 over the pivot ₹588.80 on volume +10229.9% vs normal; last close ₹711.35, +20.8% from the pivot | no | clear uptrend, prior uptrend |
| Double bottom | 2026-04-10 | Breakout on 2026-07-07 over the pivot ₹552.95 on volume +33.6% vs normal; last close ₹711.35, +28.6% from the pivot | no | clear uptrend, prior uptrend, vs market, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
