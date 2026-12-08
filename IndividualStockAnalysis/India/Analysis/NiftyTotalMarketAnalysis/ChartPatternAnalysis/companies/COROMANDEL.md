# COROMANDEL — Coromandel International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 164 sessions; pivot ₹2,054.00 is 3.5% above the last close ₹1,985.20.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, shakeout, upper half.

![weekly chart with the general market](../charts/COROMANDEL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -17.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,985.20 | ₹2,499.00 | ₹1,651.10 | 20.6% | ₹1,855.11 | ₹1,923.77 | 268,000 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,197.90 | 2026-04-10 | ₹2,197.90 |
| 1st bottom | 2026-06-08 | ₹1,706.50 |
| middle of the W | 2026-08-04 | ₹2,129.90 |
| 2nd bottom -3.2% | 2026-10-09 | ₹1,651.10 |
| Pivot | 2026-11-11 | ₹2,054.00 |
| Last close | 2026-12-07 | ₹1,985.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.2% under the year's high ₹2,718.90 (2025-07-31) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.9% from ₹1,818.10 (2026-03-23) to ₹2,197.90 (2026-04-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 12.8%, 14.1%, 4.7%, 4.2%, 5.7%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 56.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.9% from the peak ₹2,197.90 (2026-04-10) to the low ₹1,651.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.9% against the Nifty 500's 9.2% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.9 months, 2026-04-10 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,651.10 (2026-10-09) is -3.2% against the first ₹1,706.50 (2026-06-08) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,129.90 (2026-08-04) is 3.1% below the peak ₹2,197.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹2,054.00 (2026-11-11) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,893.90 on 2026-12-02, -2.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,893.90 against the base's midpoint ₹1,924.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,893.90 against the 10-week average ₹1,831.35 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.8% from the pivot ₹2,054.00 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-11 | Second base forming for 18 sessions; pivot ₹2,054.00 is 3.5% above the last close ₹1,985.20 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-09-18 | Breakout on 2026-11-05 over the pivot ₹1,850.00 on volume +57.3% vs normal; last close ₹1,985.20, +7.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-09-18 | Breakout on 2026-11-05 over the pivot ₹1,850.00 on volume +57.3% vs normal; last close ₹1,985.20, +7.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Cup with handle | 2026-04-10 | Breakout on 2026-08-03 over the pivot ₹2,102.90 on volume -42.2% vs normal; last close ₹1,985.20, -5.6% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, no wedge, breakout volume |
| Double bottom | 2026-02-18 | Breakout on 2026-08-03 over the pivot ₹2,102.90 on volume -42.2% vs normal; last close ₹1,985.20, -5.6% from the pivot | no | clear uptrend, upper half, no wedge, breakout volume |
| Flat base | 2026-06-16 | Breakout on 2026-08-03 over the pivot ₹2,102.90 on volume -42.2% vs normal; last close ₹1,985.20, -5.6% from the pivot | no | clear uptrend, prior uptrend, breakout volume |
| Double bottom | 2025-12-19 | Breakout on 2026-02-17 over the pivot ₹2,363.00 on volume -2.4% vs normal; last close ₹1,985.20, -16.0% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, second bottom, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
