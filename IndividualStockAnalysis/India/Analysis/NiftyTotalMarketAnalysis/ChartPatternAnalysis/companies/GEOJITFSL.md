# GEOJITFSL — GEOJIT FINANCIAL SER L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-08-13 over the pivot ₹79.80 on volume +122.3% vs normal; last close ₹80.36, +0.7% from the pivot.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/GEOJITFSL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,128). It ranks 1,128 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +10.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹80.36 | ₹86.50 | ₹50.86 | 7.1% | ₹74.21 | ₹77.09 | 1,206,243 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹83.92 | 2026-07-20 | ₹83.92 |
| cup low −14% ₹72.10 | 2026-07-28 | ₹72.10 |
| Pivot | 2026-08-06 | ₹79.80 |
| Breakout | 2026-08-13 | ₹79.90 |
| Last close | 2026-12-07 | ₹80.36 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.5% under the year's high ₹86.04 (2025-07-10); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.0% from ₹50.86 (2026-03-30) to ₹83.92 (2026-07-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 5.1%, 8.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 84.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.1% from the left peak ₹83.92 (2026-07-20) to the low ₹72.10 (2026-07-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.1% against the Nifty 500's 1.9% over the same weeks: 7.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 3 weekly closes (0.0%) in its lower third (≤ ₹76.04) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-07-20 to 2026-08-13 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-08-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹74.67 on 2026-08-12, 2.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 54.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹74.67 against the base's midpoint ₹78.01 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹74.67 against the 10-week average ₹77.98 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.4% from the pivot ₹79.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹79.80 is 4.9% below the left peak ₹83.92 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +122.3% against the 50-day average on 2026-08-13 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹79.90, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
