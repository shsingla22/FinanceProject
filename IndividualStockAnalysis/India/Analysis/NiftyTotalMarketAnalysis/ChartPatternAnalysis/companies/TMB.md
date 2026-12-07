# TMB — Tamilnad Mercantile Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-27 over the pivot ₹693.95 on volume +2272.3% vs normal; last close ₹760.80, +9.6% from the pivot.** Does not qualify — fails base length, upper half, above 10wk.

![weekly chart](../charts/TMB.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹760.80 | ₹954.20 | ₹491.50 | 20.3% | ₹832.32 | ₹824.71 | 191,204 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-23 | ₹721.00 | |
| Cup low | 2026-03-23 | ₹570.05 | 20.9% below the peak |
| Handle starts (the pivot) | 2026-04-20 | ₹693.95 | 3.8% below the left peak |
| Handle low | 2026-04-24 | ₹637.50 | 8.1% below the pivot |
| Breakout | 2026-04-27 | ₹697.30 | volume 7,376,195 |
| Last close | 2026-12-07 | ₹760.80 | +9.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 79.8% from ₹401.00 (2025-04-07) to ₹721.00 (2026-02-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.6%; the stock's usual weekly range 4.4%); ranges 7.9%, 8.0%, 8.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 50.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.9% from the left peak ₹721.00 (2026-02-23) to the low ₹570.05 (2026-03-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.9% against the Nifty 500's 12.0% over the same weeks: 1.7x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 7 weekly closes (42.9%) in its lower third (≤ ₹620.37) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.1 months, 2026-02-23 to 2026-04-27 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-04-20 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹637.50 on 2026-04-24, 1.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 51.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹637.50 against the base's midpoint ₹645.52 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹637.50 against the 10-week average ₹638.84 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.1% from the pivot ₹693.95 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹693.95 is 3.8% below the left peak ₹721.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +2272.3% against the 50-day average on 2026-04-27 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹697.30, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-01 | 11.8% | Cup without a handle: the right side ran past the left peak ₹557.00 on 2026-01-09 without a pullback of a week | no | depth, vs market, base length |
| 2026-05-04 | 15.2% | Cup without a handle: the right side ran past the left peak ₹770.00 on 2026-06-15 without a pullback of a week | no | vs market, rounded, base length |
| 2026-07-27 | 10.2% | Cup without a handle: the right side ran past the left peak ₹917.00 on 2026-09-03 without a pullback of a week | no | depth, vs market, rounded, base length |
| 2026-09-07 | 11.4% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-11-12 | 17.5% | Cup forming — right side not yet recovered: 16.9% below the left peak, 17.5% deep so far | no | vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
