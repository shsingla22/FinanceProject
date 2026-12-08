# NCC — NCC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹138.50 is 11.8% above the last close ₹123.86.** Does not qualify — fails clear uptrend, prior uptrend, vs market, upper half, above 10wk.

![weekly chart with the general market](../charts/NCC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -27.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹123.86 | ₹175.38 | ₹113.50 | 29.4% | ₹125.14 | ₹138.16 | 3,226,199 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹153.86 | 2026-08-24 | ₹153.86 |
| cup low −26% ₹113.50 | 2026-10-26 | ₹113.50 |
| Pivot | 2026-11-11 | ₹138.50 |
| Last close | 2026-12-07 | ₹123.86 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 31.0% under the year's high ₹223.10 (2025-08-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.4% from ₹130.00 (2026-03-30) to ₹153.86 (2026-08-24) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 11.2%, 4.3%, 4.6%, 8.1%, 1.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 40.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.2% from the left peak ₹153.86 (2026-08-24) to the low ₹113.50 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.2% against the Nifty 500's 9.2% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 12 weekly closes (41.7%) in its lower third (≤ ₹126.95) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-24 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹123.50 on 2026-12-07, 5.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 43.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹123.50 against the base's midpoint ₹133.68 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹123.50 against the 10-week average ₹125.14 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.8% from the pivot ₹138.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹138.50 is 10.0% below the left peak ₹153.86 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹138.50 is 11.8% above the last close ₹123.86 | no | clear uptrend, prior uptrend, flat length |
| Cup with handle | 2026-06-22 | Breakout on 2026-08-21 over the pivot ₹149.45 on volume +1059.6% vs normal; last close ₹123.86, -17.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |
| Double bottom | 2026-01-01 | Breakout on 2026-04-15 over the pivot ₹155.25 on volume -23.9% vs normal; last close ₹123.86, -20.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, handle drop, breakout volume |
| Double bottom | 2026-02-10 | Breakout on 2026-04-15 over the pivot ₹155.00 on volume -23.9% vs normal; last close ₹123.86, -20.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge, handle drop, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
