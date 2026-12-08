# NFL — National Fertilizers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹67.38 is 7.4% above the last close ₹62.76.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/NFL.png)

**The market around it.** It ranks 985 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -26.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹62.76 | ₹94.20 | ₹56.01 | 33.4% | ₹62.42 | ₹68.79 | 659,887 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹75.38 | 2026-08-25 | ₹75.38 |
| cup low −26% ₹56.01 | 2026-10-26 | ₹56.01 |
| Pivot | 2026-11-11 | ₹67.38 |
| Last close | 2026-12-07 | ₹62.76 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.8% under the year's high ₹102.97 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.0% from ₹63.35 (2026-03-30) to ₹75.38 (2026-08-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 7.4%, 4.3%, 6.2%, 4.7%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 64.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 25.7% from the left peak ₹75.38 (2026-08-25) to the low ₹56.01 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 25.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.7% against the Nifty 500's 9.2% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 12 weekly closes (25.0%) in its lower third (≤ ₹62.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-25 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹62.10 on 2026-11-25, 2.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 60.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹62.10 against the base's midpoint ₹65.69 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹62.10 against the 10-week average ₹62.72 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.8% from the pivot ₹67.38 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹67.38 is 10.6% below the left peak ₹75.38 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-12-30 | Right side of the W forming for 232 sessions; pivot ₹79.95 is 27.4% above the last close ₹62.76 | no | clear uptrend, base length, middle |
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹67.38 is 7.4% above the last close ₹62.76 | no | clear uptrend, prior uptrend, flat length |
| Double bottom | 2025-10-16 | Breakout on 2025-12-31 over the pivot ₹91.50 on volume +97.5% vs normal; last close ₹62.76, -31.4% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
