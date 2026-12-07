# TATATECH — Tata Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 11 sessions; pivot ₹735.75 is 4.2% above the last close ₹706.25.** Does not qualify — fails vs market, base length, shakeout, upper half, above 10wk.

![weekly chart](../charts/TATATECH.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹706.25 | ₹891.00 | ₹507.40 | 20.7% | ₹693.47 | ₹735.57 | 1,144,457 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-15 | ₹807.55 | |
| Cup low | 2026-10-30 | ₹641.50 | 20.6% below the peak |
| Handle starts (the pivot) | 2026-11-20 | ₹735.75 | 8.9% below the left peak |
| Handle low | 2026-11-25 | ₹688.10 | 6.5% below the pivot |
| Last close | 2026-12-07 | ₹706.25 | -4.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.4% under the year's high ₹891.00 (2026-08-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 59.2% from ₹507.40 (2026-03-30) to ₹807.55 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 12.0%, 6.3%, 3.4%, 4.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 29.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.6% from the left peak ₹807.55 (2026-10-15) to the low ₹641.50 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.6% against the Nifty 500's 3.8% over the same weeks: 5.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 6 weekly closes (66.7%) in its lower third (≤ ₹696.85) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2026-10-15 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-11-20 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹688.10 on 2026-11-25, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 40.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹688.10 against the base's midpoint ₹724.52 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹688.10 against the 10-week average ₹690.81 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.5% from the pivot ₹735.75 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹735.75 is 8.9% below the left peak ₹807.55 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-19 | 12.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk |
| 2026-01-08 | 26.5% | Breakout on 2026-05-19 over the pivot ₹659.80 on volume +157.0% vs normal; last close ₹706.25, +7.0% from the pivot | no | clear uptrend, prior uptrend, rounded, shakeout |
| 2026-06-09 | 15.6% | Breakout on 2026-08-06 over the pivot ₹777.00 on volume +518.5% vs normal; last close ₹706.25, -9.1% from the pivot — since fallen below the handle's low | no | clear uptrend, vs market, rounded, base length, shakeout, above 10wk, no wedge |
| 2026-08-11 | 11.9% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
