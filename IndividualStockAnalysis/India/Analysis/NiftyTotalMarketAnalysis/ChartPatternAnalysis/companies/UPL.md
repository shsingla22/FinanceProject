# UPL — UPL Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹577.40 is 3.8% above the last close ₹556.10.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half.

![weekly chart](../charts/UPL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹556.10 | ₹812.20 | ₹476.45 | 31.5% | ₹538.67 | ₹573.79 | 2,470,550 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-16 | ₹629.00 | |
| Cup low | 2026-10-08 | ₹476.45 | 24.3% below the peak |
| Handle starts (the pivot) | 2026-11-23 | ₹577.40 | 8.2% below the left peak |
| Handle low | 2026-12-03 | ₹543.60 | 5.9% below the pivot |
| Last close | 2026-12-07 | ₹556.10 | -3.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.6% under the year's high ₹812.20 (2026-01-02) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.7% from ₹563.15 (2026-07-01) to ₹629.00 (2026-07-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 6.8%, 7.2%, 5.3%, 5.7%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 43.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.3% from the left peak ₹629.00 (2026-07-16) to the low ₹476.45 (2026-10-08) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.3% against the Nifty 500's 9.2% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 18 weekly closes (22.2%) in its lower third (≤ ₹527.30) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.7 months, 2026-07-16 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹543.60 on 2026-12-03, 0.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 65.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹543.60 against the base's midpoint ₹552.73 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹543.60 against the 10-week average ₹535.84 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.9% from the pivot ₹577.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹577.40 is 8.2% below the left peak ₹629.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-02 | 20.6% | Breakout on 2026-02-19 over the pivot ₹764.35 on volume -24.4% vs normal; last close ₹556.10, -27.2% from the pivot — since fallen below the handle's low | no | vs market, rounded, base length, upper half, above 10wk, breakout volume |
| 2026-02-19 | 26.8% | Base failed — the handle broke the cup's low | no | handle length, upper half, above 10wk, handle drop |
| 2026-05-11 | 17.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk |
| 2026-08-27 | 19.4% | Breakout on 2026-11-11 over the pivot ₹549.65 on volume +73.5% vs normal; last close ₹556.10, +1.2% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
