# MANYAVAR — Vedant Fashions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-08-04 over the pivot ₹439.50 on volume +12160.7% vs normal; last close ₹491.00, +11.7% from the pivot.** Does not qualify — fails clear uptrend, vs market, upper half, above 10wk, no wedge.

![weekly chart](../charts/MANYAVAR.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹491.00 | ₹624.00 | ₹329.20 | 21.3% | ₹483.86 | ₹473.99 | 178,881 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-05-11 | ₹475.40 | |
| Cup low | 2026-07-08 | ₹381.85 | 19.7% below the peak |
| Handle starts (the pivot) | 2026-07-21 | ₹439.50 | 7.6% below the left peak |
| Handle low | 2026-07-24 | ₹396.00 | 9.9% below the pivot |
| Breakout | 2026-08-04 | ₹485.90 | volume 32,507,732 |
| Last close | 2026-12-07 | ₹491.00 | +11.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 44.1% under the year's high ₹849.90 (2025-06-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.4% from ₹329.20 (2026-03-16) to ₹475.40 (2026-05-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 10.8%, 9.1%, 22.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 52.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-24, 2026-07-31, 2026-08-07); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.7% from the left peak ₹475.40 (2026-05-11) to the low ₹381.85 (2026-07-08) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.7% against the Nifty 500's 3.7% over the same weeks: 5.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 9 of the cup's 11 weekly closes (81.8%) in its lower third (≤ ₹413.03) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.8 months, 2026-05-11 to 2026-08-04 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-07-21 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹396.00 on 2026-07-24, 1.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 72.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹396.00 against the base's midpoint ₹428.62 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹396.00 against the 10-week average ₹405.64 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.9% from the pivot ₹439.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹439.50 is 7.6% below the left peak ₹475.40 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +12160.7% against the 50-day average on 2026-08-04 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹485.90, +10.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-09-04 | 26.0% | Cup forming — right side not yet recovered: 18.7% below the left peak, 26.0% deep so far | no | clear uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
