# ATHERENERG — Ather Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-03-18 over the pivot ₹749.50 on volume +189.1% vs normal; last close ₹1,936.70, +158.4% from the pivot.** Does not qualify — fails vs market, base length, upper half, above 10wk, handle drop.

![weekly chart](../charts/ATHERENERG.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,936.70 | ₹2,021.50 | ₹589.00 | 4.2% | ₹1,751.58 | ₹1,445.26 | 3,172,786 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-01-01 | ₹764.90 | |
| Cup low | 2026-01-21 | ₹589.00 | 23.0% below the peak |
| Handle starts (the pivot) | 2026-02-19 | ₹749.50 | 2.0% below the left peak |
| Handle low | 2026-03-09 | ₹650.60 | 13.2% below the pivot |
| Breakout | 2026-03-18 | ₹750.20 | volume 5,402,532 |
| Last close | 2026-12-07 | ₹1,936.70 | +158.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.2% under the year's high ₹790.00 (2025-10-21) | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 165.5% from ₹288.15 (2025-05-07) to ₹764.90 (2026-01-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.8%; the stock's usual weekly range 9.6%); ranges 7.3%, 7.4%, 6.9%, 7.0%, 10.0%, 14.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-01) traded 57.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-06, 2026-03-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.0% from the left peak ₹764.90 (2026-01-01) to the low ₹589.00 (2026-01-21) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.0% against the Nifty 500's 5.2% over the same weeks: 4.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 6 weekly closes (66.7%) in its lower third (≤ ₹647.63) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-01-01 to 2026-03-18 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-02-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹650.60 on 2026-03-09, 7.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 47.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹650.60 against the base's midpoint ₹676.95 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹650.60 against the 10-week average ₹668.90 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 13.2% from the pivot ₹749.50 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹749.50 is 2.0% below the left peak ₹764.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +189.1% against the 50-day average on 2026-03-18 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹750.20, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-01 | 12.2% | Cup without a handle: the right side ran past the left peak ₹724.70 on 2025-12-30 without a pullback of a week | no | vs market, rounded, base length |
| 2026-02-19 | 13.2% | Cup without a handle: the right side ran past the left peak ₹749.50 on 2026-03-18 without a pullback of a week | no | rounded, base length |
| 2026-09-01 | 10.5% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
