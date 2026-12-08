# OPTIEMUS — Optiemus Infracom Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 14 sessions; pivot ₹870.50 is 11.3% above the last close ₹782.25.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/OPTIEMUS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +39.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹782.25 | ₹924.90 | ₹288.00 | 15.4% | ₹770.29 | ₹624.47 | 745,275 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹924.90 | 2026-10-06 | ₹924.90 |
| cup low −29% ₹658.00 | 2026-10-26 | ₹658.00 |
| Pivot | 2026-11-17 | ₹870.50 |
| Last close | 2026-12-07 | ₹782.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 221.1% from ₹288.00 (2026-03-30) to ₹924.90 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 14.2%, 11.9%, 11.3%, 12.5%, 6.1%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 41.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.9% from the left peak ₹924.90 (2026-10-06) to the low ₹658.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.9% against the Nifty 500's 3.8% over the same weeks: 7.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹746.97) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-06 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 14 sessions (2.8 weeks) from 2026-11-17 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹711.70 on 2026-11-27, 8.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 10.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹711.70 against the base's midpoint ₹791.45 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹711.70 against the 10-week average ₹774.15 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 18.2% from the pivot ₹870.50 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹870.50 is 5.9% below the left peak ₹924.90 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-03 | Breakout on 2026-09-22 over the pivot ₹661.00 on volume +2642.5% vs normal; last close ₹782.25, +18.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance |
| Double bottom | 2026-08-03 | Breakout on 2026-09-17 over the pivot ₹609.95 on volume +14.2% vs normal; last close ₹782.25, +28.2% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Flat base | 2026-05-08 | Breakout on 2026-07-03 over the pivot ₹509.50 on volume +62.4% vs normal; last close ₹782.25, +53.5% from the pivot | no | clear uptrend, flat depth, sideways |
| Double bottom | 2026-05-08 | Breakout on 2026-06-24 over the pivot ₹468.00 on volume +57.1% vs normal; last close ₹782.25, +67.1% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Ascending base | 2026-03-12 | Breakout on 2026-05-06 over the pivot ₹439.95 on volume -11.8% vs normal; last close ₹782.25, +77.8% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
