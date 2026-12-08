# FIVESTAR — Five-Star Business Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-09-11 over the pivot ₹540.00 on volume +185.6% vs normal; last close ₹368.80, -31.7% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/FIVESTAR.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -37.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹368.80 | ₹606.90 | ₹338.15 | 39.2% | ₹429.74 | ₹487.00 | 805,147 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹575.60 | 2026-07-20 | ₹575.60 |
| cup low −15% ₹489.50 | 2026-08-25 | ₹489.50 |
| Pivot | 2026-08-31 | ₹540.00 |
| Breakout | 2026-09-11 | ₹551.05 |
| Last close | 2026-12-07 | ₹368.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.5% under the year's high ₹794.45 (2025-07-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 70.2% from ₹338.15 (2026-03-23) to ₹575.60 (2026-07-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 9.3%, 5.3%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 147.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.0% from the left peak ₹575.60 (2026-07-20) to the low ₹489.50 (2026-08-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.0% against the Nifty 500's 1.9% over the same weeks: 8.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 6 weekly closes (0.0%) in its lower third (≤ ₹518.20) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2026-07-20 to 2026-09-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-08-31 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹512.50 on 2026-09-04, 1.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 39.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹512.50 against the base's midpoint ₹532.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹512.50 against the 10-week average ₹541.30 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.1% from the pivot ₹540.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹540.00 is 6.2% below the left peak ₹575.60 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +185.6% against the 50-day average on 2026-09-11 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹551.05, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
