# MFSL — Max Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹1,538.80 is 10.9% above the last close ₹1,387.00.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, upper half, handle drop.

![weekly chart](../charts/MFSL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,387.00 | ₹1,892.50 | ₹1,172.60 | 26.7% | ₹1,335.40 | ₹1,485.78 | 1,408,634 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-21 | ₹1,591.80 | |
| Cup low | 2026-11-02 | ₹1,172.60 | 26.3% below the peak |
| Handle starts (the pivot) | 2026-11-25 | ₹1,538.80 | 3.3% below the left peak |
| Handle low | 2026-12-04 | ₹1,353.30 | 12.1% below the pivot |
| Last close | 2026-12-07 | ₹1,387.00 | -9.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.9% under the year's high ₹1,892.50 (2026-02-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.8% from ₹1,423.60 (2026-09-16) to ₹1,591.80 (2026-09-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 10.2%, 5.1%, 8.6%, 7.9%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 43.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.3% from the left peak ₹1,591.80 (2026-09-21) to the low ₹1,172.60 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.3% against the Nifty 500's 6.6% over the same weeks: 4.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 8 weekly closes (62.5%) in its lower third (≤ ₹1,312.33) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-21 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,353.30 on 2026-12-04, 4.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 32.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,353.30 against the base's midpoint ₹1,382.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,353.30 against the 10-week average ₹1,335.90 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 12.1% from the pivot ₹1,538.80 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,538.80 is 3.3% below the left peak ₹1,591.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-07 | 10.9% | Cup without a handle: the right side ran past the left peak ₹1,752.20 on 2026-02-12 without a pullback of a week | no | depth, rounded, base length |
| 2026-02-23 | 24.2% | Breakout on 2026-05-25 over the pivot ₹1,722.40 on volume -40.1% vs normal; last close ₹1,387.00, -19.5% from the pivot — since fallen below the handle's low | no | rounded, upper half, above 10wk, breakout volume |
| 2026-05-26 | 11.8% | Base failed — the handle broke the cup's low | no | prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-06-23 | 14.4% | Base failed — the handle broke the cup's low | no | prior uptrend, vs market, base length, upper half, above 10wk |
| 2026-08-26 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-11-25 | 12.1% | Cup forming — right side not yet recovered: 9.9% below the left peak, 12.1% deep so far | no | clear uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
