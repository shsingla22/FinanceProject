# KTKBANK — Karnataka Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-03-05 over the pivot ₹209.70 on volume +237.8% vs normal; last close ₹321.75, +53.4% from the pivot.** Does not qualify — fails vs market, base length.

![weekly chart](../charts/KTKBANK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹321.75 | ₹370.80 | ₹175.32 | 13.2% | ₹326.06 | ₹305.48 | 2,060,394 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-01-02 | ₹212.40 | |
| Cup low | 2026-02-02 | ₹175.32 | 17.5% below the peak |
| Handle starts (the pivot) | 2026-02-18 | ₹209.70 | 1.3% below the left peak |
| Handle low | 2026-03-02 | ₹195.55 | 6.7% below the pivot |
| Breakout | 2026-03-05 | ₹213.59 | volume 10,303,919 |
| Last close | 2026-12-07 | ₹321.75 | +53.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.6% under the year's high ₹220.40 (2025-11-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.9% from ₹162.20 (2025-03-04) to ₹212.40 (2026-01-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 13.4%, 6.3%, 4.8%, 5.2%, 13.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 60.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-03-06); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.5% from the left peak ₹212.40 (2026-01-02) to the low ₹175.32 (2026-02-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.5% against the Nifty 500's 6.2% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹187.68) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-01-02 to 2026-03-05 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-02-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹195.55 on 2026-03-02, 2.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 41.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹195.55 against the base's midpoint ₹193.86 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹195.55 against the 10-week average ₹195.09 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.7% from the pivot ₹209.70 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹209.70 is 1.3% below the left peak ₹212.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +237.8% against the 50-day average on 2026-03-05 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹213.59, +1.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-27 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |
| 2026-05-04 | 13.3% | Cup without a handle: the right side ran past the left peak ₹275.30 on 2026-07-23 without a pullback of a week | no | vs market, rounded, base length |
| 2026-09-04 | 10.4% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-11-17 | 15.8% | Cup forming — right side not yet recovered: 13.2% below the left peak, 15.8% deep so far | no | vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
