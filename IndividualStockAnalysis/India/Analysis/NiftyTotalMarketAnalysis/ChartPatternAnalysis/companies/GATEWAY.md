# GATEWAY — GATEWAY DISTRIPARKS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2025-12-23 over the pivot ₹63.49 on volume +28.9% vs normal; last close ₹56.32, -11.3% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume.

![weekly chart with the general market](../charts/GATEWAY.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,075). It ranks 1,075 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -2.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹56.32 | ₹65.28 | ₹42.44 | 13.7% | ₹49.93 | ₹54.04 | 2,032,139 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹65.42 | 2025-10-31 | ₹65.42 |
| cup low −14% ₹56.49 | 2025-11-17 | ₹56.49 |
| Pivot | 2025-12-04 | ₹63.49 |
| Breakout | 2025-12-23 | ₹63.75 |
| Last close | 2026-12-07 | ₹56.32 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.9% under the year's high ₹98.91 (2024-10-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.1% from ₹56.85 (2025-03-03) to ₹65.42 (2025-10-31) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 8.4%, 4.9%, 11.5%, 8.2%, 5.7%, 8.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-11-28) traded 85.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2025-12-05); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.7% from the left peak ₹65.42 (2025-10-31) to the low ₹56.49 (2025-11-17) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.7% against the Nifty 500's 1.2% over the same weeks: 10.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 4 weekly closes (0.0%) in its lower third (≤ ₹59.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2025-10-31 to 2025-12-23 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2025-12-04 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹57.02 on 2025-12-08, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 67.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹57.02 against the base's midpoint ₹60.95 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹57.02 against the 10-week average ₹61.00 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.2% from the pivot ₹63.49 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹63.49 is 3.0% below the left peak ₹65.42 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +28.9% against the 50-day average on 2025-12-23 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹63.75, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
