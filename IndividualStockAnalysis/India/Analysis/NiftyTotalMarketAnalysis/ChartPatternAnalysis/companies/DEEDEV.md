# DEEDEV — DEE DEVELOPMENT ENG LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-02-20 over the pivot ₹226.00 on volume +632.6% vs normal; last close ₹505.65, +123.7% from the pivot.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/DEEDEV.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 834). It ranks 834 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +141.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹505.65 | ₹760.00 | ₹183.00 | 33.5% | ₹524.42 | ₹609.87 | 316,868 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹236.00 | 2026-01-08 | ₹236.00 |
| cup low −22% ₹183.00 | 2026-01-27 | ₹183.00 |
| Pivot | 2026-02-03 | ₹226.00 |
| Breakout | 2026-02-20 | ₹230.51 |
| Last close | 2026-12-07 | ₹505.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.8% under the year's high ₹336.20 (2025-07-02) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.3% from ₹167.00 (2025-02-18) to ₹236.00 (2026-01-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 17.6%, 8.3%, 19.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-01) traded 13.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.5% from the left peak ₹236.00 (2026-01-08) to the low ₹183.00 (2026-01-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.5% against the Nifty 500's 4.1% over the same weeks: 5.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹200.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.4 months, 2026-01-08 to 2026-02-20 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-02-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹198.00 on 2026-02-16, 3.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 17.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹198.00 against the base's midpoint ₹209.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹198.00 against the 10-week average ₹207.17 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.4% from the pivot ₹226.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹226.00 is 4.2% below the left peak ₹236.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +632.6% against the 50-day average on 2026-02-20 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹230.51, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
