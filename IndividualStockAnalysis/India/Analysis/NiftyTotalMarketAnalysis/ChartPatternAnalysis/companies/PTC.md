# PTC — PTC India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-28 over the pivot ₹197.75 on volume +295.7% vs normal; last close ₹136.11, -31.2% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart](../charts/PTC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹136.11 | ₹229.51 | ₹131.50 | 40.7% | ₹139.55 | ₹160.93 | 1,345,055 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-11 | ₹192.29 | |
| Cup low | 2026-03-09 | ₹152.62 | 20.6% below the peak |
| Handle starts (the pivot) | 2026-04-20 | ₹197.75 | -2.8% below the left peak |
| Handle low | 2026-04-24 | ₹182.69 | 7.6% below the pivot |
| Breakout | 2026-04-28 | ₹205.71 | volume 6,411,684 |
| Last close | 2026-12-07 | ₹136.11 | -31.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.1% under the year's high ₹207.00 (2025-07-24); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.3% from ₹128.80 (2025-02-12) to ₹192.29 (2026-02-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 14.0%, 8.2%, 12.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 51.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-17, 2026-04-30); 1 such down week(s) (2026-04-24) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.6% from the left peak ₹192.29 (2026-02-11) to the low ₹152.62 (2026-03-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.6% against the Nifty 500's 7.3% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 10 weekly closes (50.0%) in its lower third (≤ ₹165.84) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-02-11 to 2026-04-28 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-04-20 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹182.69 on 2026-04-24, 1.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 103.1% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹182.69 against the base's midpoint ₹172.45 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹182.69 against the 10-week average ₹168.02 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.6% from the pivot ₹197.75 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹197.75 is -2.8% ABOVE the left peak ₹192.29 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +295.7% against the 50-day average on 2026-04-28 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹205.71, +4.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-29 | 13.2% | Breakout on 2026-01-02 over the pivot ₹164.20 on volume +67.3% vs normal; last close ₹136.11, -17.1% from the pivot — since fallen below the handle's low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge |
| 2026-05-07 | 12.6% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, handle drop |
| 2026-08-07 | 35.6% | Cup forming — right side not yet recovered: 33.3% below the left peak, 35.6% deep so far | no | clear uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
