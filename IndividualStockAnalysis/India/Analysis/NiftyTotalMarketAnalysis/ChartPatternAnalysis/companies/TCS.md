# TCS — Tata Consultancy Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-07 over the pivot ₹2,640.30 on volume +42.9% vs normal; last close ₹2,664.60, +0.9% from the pivot.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length.

![weekly chart with the general market](../charts/TCS.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -15.0%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,664.60 | ₹3,350.00 | ₹1,976.80 | 20.5% | ₹2,471.92 | ₹2,305.04 | 4,838,348 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,625.00 | 2026-10-23 | ₹2,625.00 |
| cup low −12% ₹2,317.00 | 2026-11-20 | ₹2,317.00 |
| Pivot | 2026-11-26 | ₹2,640.30 |
| Breakout | 2026-12-07 | ₹2,664.60 |
| Last close | 2026-12-07 | ₹2,664.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.6% under the year's high ₹3,350.00 (2026-02-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.8% from ₹1,976.80 (2026-07-01) to ₹2,625.00 (2026-10-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 2.8%; the stock's usual weekly range 4.7%); ranges 9.3%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 63.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.7% from the left peak ₹2,625.00 (2026-10-23) to the low ₹2,317.00 (2026-11-20) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.7% against the Nifty 500's 1.0% over the same weeks: 11.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹2,419.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.5 months, 2026-10-23 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-11-26 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,486.00 on 2026-12-03, 1.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 74.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,486.00 against the base's midpoint ₹2,471.00 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,486.00 against the 10-week average ₹2,408.36 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.8% from the pivot ₹2,640.30 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,640.30 is -0.6% ABOVE the left peak ₹2,625.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +42.9% against the 50-day average on 2026-12-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,664.60, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-23 | Breakout on 2026-11-26 over the pivot ₹2,565.00 on volume +26.1% vs normal; last close ₹2,664.60, +3.9% from the pivot | no | clear uptrend, depth, vs market, base length, breakout volume |
| Base on top of base | 2026-10-21 | Breakout on 2026-11-26 over the pivot ₹2,625.00 on volume +26.1% vs normal; last close ₹2,664.60, +1.5% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume |
| Base on top of base | 2026-07-29 | Breakout on 2026-10-21 over the pivot ₹2,497.00 on volume +50.7% vs normal; last close ₹2,664.60, +6.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Double bottom | 2026-04-21 | Breakout on 2026-08-03 over the pivot ₹2,457.40 on volume -43.1% vs normal; last close ₹2,664.60, +8.4% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, breakout volume |
| Cup with handle | 2026-06-02 | Breakout on 2026-07-27 over the pivot ₹2,283.40 on volume -26.3% vs normal; last close ₹2,664.60, +16.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, breakout volume |
| Saucer with handle | 2025-05-12 | Breakout on 2025-12-18 over the pivot ₹3,271.60 on volume -17.8% vs normal; last close ₹2,664.60, -18.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, upper half, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
