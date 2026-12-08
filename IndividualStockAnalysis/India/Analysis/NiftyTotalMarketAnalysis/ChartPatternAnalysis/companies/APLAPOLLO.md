# APLAPOLLO — APL Apollo Tubes Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-10-27 over the pivot ₹2,188.70 on volume +344.6% vs normal; last close ₹1,560.00, -28.7% from the pivot — since fallen below the base's last low.** Does not qualify — fails depth, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/APLAPOLLO.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -10.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,560.00 | ₹2,312.30 | ₹1,342.20 | 32.5% | ₹1,968.20 | ₹1,974.08 | 4,298,370 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,281.00 | 2026-09-04 | ₹2,281.00 |
| 1st bottom | 2026-09-16 | ₹2,041.30 |
| middle of the W | 2026-09-18 | ₹2,270.10 |
| 2nd bottom -0.7% | 2026-10-09 | ₹2,026.20 |
| Pivot | 2026-10-13 | ₹2,188.70 |
| Breakout | 2026-10-27 | ₹2,213.90 |
| Last close | 2026-12-07 | ₹1,560.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.9% under the year's high ₹2,301.40 (2026-02-12); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.6% from ₹1,578.00 (2025-08-29) to ₹2,281.00 (2026-09-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 6.2%, 3.7%, 8.0%, 9.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 76.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 11.2% from the peak ₹2,281.00 (2026-09-04) to the low ₹2,026.20 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.2% against the Nifty 500's 7.0% over the same weeks: 1.6x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.7 months, 2026-09-04 to 2026-10-27 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹2,026.20 (2026-10-09) is -0.7% against the first ₹2,041.30 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,270.10 (2026-09-18) is 0.5% below the peak ₹2,281.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹2,188.70 (2026-10-13) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-10-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,994.10 on 2026-10-23, 6.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 50.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,994.10 against the base's midpoint ₹2,153.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,994.10 against the 10-week average ₹2,170.91 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.9% from the pivot ₹2,188.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +344.6% against the 50-day average on 2026-10-27 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,213.90, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-12 | Breakout on 2026-08-27 over the pivot ₹2,173.00 on volume +75.9% vs normal; last close ₹1,560.00, -28.2% from the pivot | no | base length |
| Double bottom | 2026-04-21 | Breakout on 2026-08-10 over the pivot ₹2,011.70 on volume -17.1% vs normal; last close ₹1,560.00, -22.5% from the pivot | no | vs market, breakout volume |
| Flat base | 2026-06-19 | Breakout on 2026-07-30 over the pivot ₹1,878.50 on volume -30.1% vs normal; last close ₹1,560.00, -17.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, breakout volume |
| Base on top of base | 2026-01-01 | Breakout on 2026-01-23 over the pivot ₹1,993.70 on volume +304.1% vs normal; last close ₹1,560.00, -21.8% from the pivot — since fallen below the base's last low | no | second length |
| Flat base | 2025-10-30 | Breakout on 2025-12-22 over the pivot ₹1,825.00 on volume -3.7% vs normal; last close ₹1,560.00, -14.5% from the pivot — since fallen below the base's last low | no | breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
