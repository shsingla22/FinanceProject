# KANSAINER — Kansai Nerolac Paints Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹207.40 is 7.4% above the last close ₹193.03.** Does not qualify — fails clear uptrend, vs market, upper half, above 10wk.

![weekly chart](../charts/KANSAINER.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹193.03 | ₹264.00 | ₹157.91 | 26.9% | ₹189.91 | ₹197.77 | 343,988 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-10 | ₹218.44 | |
| Cup low | 2026-10-01 | ₹173.13 | 20.7% below the peak |
| Handle starts (the pivot) | 2026-11-11 | ₹207.40 | 5.1% below the left peak |
| Handle low | 2026-12-07 | ₹187.50 | 9.6% below the pivot |
| Last close | 2026-12-07 | ₹193.03 | -6.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.3% under the year's high ₹264.00 (2025-12-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.3% from ₹157.91 (2026-03-23) to ₹218.44 (2026-08-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 15.0%, 5.4%, 4.9%, 6.0%, 6.4%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 50.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09, 2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.7% from the left peak ₹218.44 (2026-08-10) to the low ₹173.13 (2026-10-01) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.7% against the Nifty 500's 7.9% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 7 of the cup's 13 weekly closes (53.8%) in its lower third (≤ ₹188.23) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2026-08-10 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹187.50 on 2026-12-07, 4.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 32.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹187.50 against the base's midpoint ₹195.78 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹187.50 against the 10-week average ₹189.91 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.6% from the pivot ₹207.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹207.40 is 5.1% below the left peak ₹218.44 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-21 | 15.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| 2025-12-24 | 40.2% | Cup forming — right side not yet recovered: 26.9% below the left peak, 40.2% deep so far | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-02-02 | 33.7% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-05-25 | 10.3% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
