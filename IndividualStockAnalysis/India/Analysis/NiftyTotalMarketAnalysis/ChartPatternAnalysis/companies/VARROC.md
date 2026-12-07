# VARROC — Varroc Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-16 over the pivot ₹606.55 on volume +314.7% vs normal; last close ₹815.00, +34.4% from the pivot.** **qualifies — every core rule passes**.

![weekly chart](../charts/VARROC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹815.00 | ₹912.20 | ₹462.00 | 10.7% | ₹799.33 | ₹744.15 | 198,160 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-04 | ₹630.00 | |
| Cup low | 2026-03-30 | ₹462.00 | 26.7% below the peak |
| Handle starts (the pivot) | 2026-06-05 | ₹606.55 | 3.7% below the left peak |
| Handle low | 2026-06-11 | ₹560.00 | 7.7% below the pivot |
| Breakout | 2026-06-16 | ₹623.00 | volume 554,743 |
| Last close | 2026-12-07 | ₹815.00 | +34.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.3% under the year's high ₹694.70 (2025-12-01); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 68.4% from ₹374.10 (2025-04-07) to ₹630.00 (2026-02-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 3.8%, 6.0%, 8.9%, 7.4%, 5.3%, 8.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-24) traded 42.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-29, 2026-06-19); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.7% from the left peak ₹630.00 (2026-02-04) to the low ₹462.00 (2026-03-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.7% against the Nifty 500's 13.7% over the same weeks: 1.9x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 14 weekly closes (42.9%) in its lower third (≤ ₹518.00) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-02-04 to 2026-06-16 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-06-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹560.00 on 2026-06-11, 1.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 27.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹560.00 against the base's midpoint ₹546.00 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹560.00 against the 10-week average ₹550.45 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.7% from the pivot ₹606.55 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹606.55 is 3.7% below the left peak ₹630.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +314.7% against the 50-day average on 2026-06-16 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹623.00, +2.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-01 | 13.5% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-09-22 | 18.5% | Handle forming for 14 sessions; pivot ₹872.45 is 7.0% above the last close ₹815.00 | no | vs market, base length, upper half, above 10wk, no wedge |
| 2026-11-17 | 11.6% | Right side at the high — handle not yet formed | no | depth, vs market, rounded, base length, handle length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
