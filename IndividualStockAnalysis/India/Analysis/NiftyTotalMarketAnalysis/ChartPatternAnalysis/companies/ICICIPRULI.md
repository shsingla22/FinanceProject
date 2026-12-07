# ICICIPRULI — ICICI Prudential Life Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/ICICIPRULI.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹472.00 | ₹706.80 | ₹401.65 | 33.2% | ₹450.59 | ₹479.39 | 1,811,622 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-15 | ₹531.95 | |
| Cup low | 2026-09-10 | ₹455.30 | 14.4% below the peak |
| Handle starts (the pivot) | 2026-09-18 | ₹501.45 | 5.7% below the left peak |
| Handle low | 2026-09-24 | ₹445.35 | 11.2% below the pivot |
| Last close | 2026-12-07 | ₹472.00 | -5.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.7% under the year's high ₹706.80 (2026-01-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.8% from ₹459.50 (2026-06-11) to ₹531.95 (2026-07-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 9.0%, 11.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 68.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.4% from the left peak ₹531.95 (2026-07-15) to the low ₹455.30 (2026-09-10) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.4% against the Nifty 500's 3.6% over the same weeks: 4.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 10 weekly closes (10.0%) in its lower third (≤ ₹480.85) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.3 months, 2026-07-15 to 2026-09-24 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-09-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹445.35 on 2026-09-24, 8.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 39.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹445.35 against the base's midpoint ₹493.62 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹445.35 against the 10-week average ₹496.97 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 11.2% from the pivot ₹501.45 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹501.45 is 5.7% below the left peak ₹531.95 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-13 | 12.1% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk |
| 2026-02-26 | 18.4% | Base failed — the handle broke the cup's low | no | prior uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
