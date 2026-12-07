# YESBANK — Yes Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-15 over the pivot ₹23.77 on volume +33.7% vs normal; last close ₹17.51, -26.3% from the pivot — since fallen below the handle's low.** Does not qualify — fails rounded, shakeout, breakout volume.

![weekly chart](../charts/YESBANK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹17.51 | ₹25.78 | ₹15.10 | 32.1% | ₹17.45 | ₹21.20 | 142,977,604 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-01-19 | ₹23.99 | |
| Cup low | 2026-03-30 | ₹17.20 | 28.3% below the peak |
| Handle starts (the pivot) | 2026-06-01 | ₹23.77 | 0.9% below the left peak |
| Handle low | 2026-06-11 | ₹22.18 | 6.7% below the pivot |
| Breakout | 2026-06-15 | ₹23.78 | volume 178,961,659 |
| Last close | 2026-12-07 | ₹17.51 | -26.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.3% under the year's high ₹24.30 (2025-10-10); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.8% from ₹16.02 (2025-03-12) to ₹23.99 (2026-01-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.1%); ranges 14.3%, 5.9%, 6.4%, 6.7%, 6.7%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 72.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08); 1 such down week(s) (2026-04-24) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.3% from the left peak ₹23.99 (2026-01-19) to the low ₹17.20 (2026-03-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.3% against the Nifty 500's 13.7% over the same weeks: 2.1x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 16 weekly closes (31.2%) in its lower third (≤ ₹19.46) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.8 months, 2026-01-19 to 2026-06-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-06-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹22.18 on 2026-06-11, 0.1% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 82.2% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹22.18 against the base's midpoint ₹20.59 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹22.18 against the 10-week average ₹21.46 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.7% from the pivot ₹23.77 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹23.77 is 0.9% below the left peak ₹23.99 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +33.7% against the 50-day average on 2026-06-15 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹23.78, +0.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-10 | 13.0% | Base failed — the handle broke the cup's low | no | vs market, rounded, upper half, above 10wk, handle drop |
| 2026-06-18 | 15.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, upper half, above 10wk, handle drop |
| 2026-09-16 | 37.3% | Cup forming — right side not yet recovered: 27.3% below the left peak, 37.3% deep so far | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
