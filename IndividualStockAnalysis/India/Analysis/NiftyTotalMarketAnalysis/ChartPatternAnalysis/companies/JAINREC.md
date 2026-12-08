# JAINREC — Jain Resource Recycling Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 51 sessions; pivot ₹299.50 is 8.1% above the last close ₹277.05.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/JAINREC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -27.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹277.05 | ₹593.95 | ₹264.30 | 53.3% | ₹282.71 | ₹309.97 | 728,133 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹308.30 | 2026-09-23 | ₹308.30 |
| 1st bottom | 2026-09-29 | ₹277.10 |
| middle of the W | 2026-10-07 | ₹300.90 |
| 2nd bottom +0.1% | 2026-10-21 | ₹277.50 |
| Pivot | 2026-11-18 | ₹299.50 |
| Last close | 2026-12-07 | ₹277.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 48.1% under the year's high ₹593.95 (2026-05-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.5% from ₹247.57 (2025-10-01) to ₹308.30 (2026-09-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 6.1%; the stock's usual weekly range 10.2%); ranges 8.8%, 3.5%, 8.9%, 6.9%, 4.2%, 1.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 25.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.1% from the peak ₹308.30 (2026-09-23) to the low ₹277.10 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.1% against the Nifty 500's 3.6% over the same weeks: 2.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-23 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹277.50 (2026-10-21) is +0.1% against the first ₹277.10 (2026-09-29) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹300.90 (2026-10-07) is 2.4% below the peak ₹308.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹299.50 (2026-11-18) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹272.55 on 2026-11-25, 2.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 27.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹272.55 against the base's midpoint ₹292.70 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹272.55 against the 10-week average ₹284.47 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.0% from the pivot ₹299.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-23 | Flat base forming for 51 sessions; pivot ₹308.30 is 11.3% above the last close ₹277.05 | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-03-24 | Breakout on 2026-05-07 over the pivot ₹481.75 on volume +363.3% vs normal; last close ₹277.05, -42.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2025-11-18 | Breakout on 2026-03-18 over the pivot ₹435.00 on volume +108.3% vs normal; last close ₹277.05, -36.3% from the pivot | no | vs market, second bottom |
| Flat base | 2026-01-05 | Breakout on 2026-03-18 over the pivot ₹437.95 on volume +108.3% vs normal; last close ₹277.05, -36.7% from the pivot — since fallen below the base's last low | no | flat depth |
| Double bottom | 2026-01-05 | Breakout on 2026-03-11 over the pivot ₹427.00 on volume -24.8% vs normal; last close ₹277.05, -35.1% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
