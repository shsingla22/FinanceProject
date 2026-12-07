# TATASTEEL — Tata Steel Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-01-14 over the pivot ₹187.85 on volume +128.4% vs normal; last close ₹162.50, -13.5% from the pivot — since fallen below the handle's low.** Does not qualify — fails vs market, base length.

![weekly chart](../charts/TATASTEEL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹162.50 | ₹224.40 | ₹156.70 | 27.6% | ₹172.78 | ₹184.68 | 32,648,876 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-10-29 | ₹186.94 | |
| Cup low | 2025-12-09 | ₹160.06 | 14.4% below the peak |
| Handle starts (the pivot) | 2026-01-06 | ₹187.85 | -0.5% below the left peak |
| Handle low | 2026-01-09 | ₹177.33 | 5.6% below the pivot |
| Breakout | 2026-01-14 | ₹189.25 | volume 59,613,739 |
| Last close | 2026-12-07 | ₹162.50 | -13.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 52.5% from ₹122.62 (2025-01-13) to ₹186.94 (2025-10-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.8%; the stock's usual weekly range 4.6%); ranges 8.0%, 5.9%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-05) traded 72.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-01-02); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.4% from the left peak ₹186.94 (2025-10-29) to the low ₹160.06 (2025-12-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.4% against the Nifty 500's 1.9% over the same weeks: 7.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 10 weekly closes (40.0%) in its lower third (≤ ₹169.02) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2025-10-29 to 2026-01-14 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-01-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹177.33 on 2026-01-09, 1.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 72.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹177.33 against the base's midpoint ₹173.50 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹177.33 against the 10-week average ₹172.97 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.6% from the pivot ₹187.85 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹187.85 is -0.5% ABOVE the left peak ₹186.94 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +128.4% against the 50-day average on 2026-01-14 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹189.25, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-25 | 16.3% | Cup without a handle: the right side ran past the left peak ₹216.45 on 2026-05-15 without a pullback of a week | no | rounded, base length |
| 2026-05-15 | 30.2% | Cup forming — right side not yet recovered: 27.6% below the left peak, 30.2% deep so far | no | vs market, rounded, base length |
| 2026-08-06 | 15.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
