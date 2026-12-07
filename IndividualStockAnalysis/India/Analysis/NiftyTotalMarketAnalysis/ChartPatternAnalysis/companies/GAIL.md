# GAIL — GAIL (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-05-25 over the pivot ₹168.09 on volume +169.3% vs normal; last close ₹196.41, +16.8% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, upper half, above 10wk.

![weekly chart](../charts/GAIL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹196.41 | ₹198.50 | ₹134.36 | 1.1% | ₹180.45 | ₹174.71 | 10,225,302 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-27 | ₹171.46 | |
| Cup low | 2026-03-23 | ₹134.36 | 21.6% below the peak |
| Handle starts (the pivot) | 2026-05-08 | ₹168.09 | 2.0% below the left peak |
| Handle low | 2026-05-22 | ₹151.41 | 9.9% below the pivot |
| Breakout | 2026-05-25 | ₹168.67 | volume 38,002,660 |
| Last close | 2026-12-07 | ₹196.41 | +16.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.4% under the year's high ₹202.79 (2025-06-12) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.9% from ₹150.52 (2025-03-04) to ₹171.46 (2026-02-27) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 7.3%, 7.2%, 4.1%, 3.4%, 4.2%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 82.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-05-22) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.6% from the left peak ₹171.46 (2026-02-27) to the low ₹134.36 (2026-03-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.6% against the Nifty 500's 10.8% over the same weeks: 2.0x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 7 weekly closes (42.9%) in its lower third (≤ ₹146.73) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.9 months, 2026-02-27 to 2026-05-25 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-05-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹151.41 on 2026-05-22, 5.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 30.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹151.41 against the base's midpoint ₹152.91 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹151.41 against the 10-week average ₹155.19 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.9% from the pivot ₹168.09 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹168.09 is 2.0% below the left peak ₹171.46 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +169.3% against the 50-day average on 2026-05-25 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹168.67, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-27 | 12.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |
| 2026-01-02 | 10.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, base length, handle length, upper half, above 10wk |
| 2026-08-03 | 11.9% | Cup without a handle: the right side ran past the left peak ₹182.38 on 2026-11-05 without a pullback of a week | no | clear uptrend, depth, rounded |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
