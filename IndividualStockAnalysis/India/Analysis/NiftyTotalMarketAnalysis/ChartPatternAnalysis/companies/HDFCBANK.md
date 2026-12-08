# HDFCBANK — HDFC Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 5 sessions; pivot ₹875.00 is 0.7% above the last close ₹869.00.** Does not qualify — fails clear uptrend, prior uptrend, saucer shallow, shakeout, no wedge.

![weekly chart with the general market](../charts/HDFCBANK.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -13.3%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹869.00 | ₹1,017.50 | ₹669.20 | 14.6% | ₹784.41 | ₹763.37 | 37,300,723 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹994.00 | 2026-02-03 | ₹994.00 |
| saucer low −33% ₹669.20 | 2026-10-28 | ₹669.20 |
| Pivot | 2026-12-01 | ₹875.00 |
| Last close | 2026-12-07 | ₹869.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.6% under the year's high ₹1,020.50 (2025-10-23); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.7% from ₹823.50 (2025-01-28) to ₹994.00 (2026-02-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 1.9%; the stock's usual weekly range 3.1%); ranges 3.4%, 1.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 61.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 10.1 months, 2026-02-03 to 2026-12-07 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 32.7% from the left peak ₹994.00 (2026-02-03) to the low ₹669.20 (2026-10-28) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 23 of the saucer's 44 weekly closes (52.3%) in its lower third (≤ ₹777.47) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 32.7% against the Nifty 500's 13.7% over the same weeks: 2.4x | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹846.00 on 2026-12-04, 0.5% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 60.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹846.00 against the base's midpoint ₹831.60 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹846.00 against the 10-week average ₹769.63 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 3.3% from the pivot ₹875.00 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹875.00 is 12.0% below the left peak ₹994.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-22 | Breakout on 2026-11-04 over the pivot ₹734.90 on volume +58.8% vs normal; last close ₹869.00, +18.2% from the pivot | no | clear uptrend, prior uptrend, depth, base length |
| Flat base | 2026-04-16 | Breakout on 2026-07-06 over the pivot ₹820.05 on volume +72.1% vs normal; last close ₹869.00, +6.0% from the pivot | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-06-18 | Breakout on 2026-07-06 over the pivot ₹807.00 on volume +72.1% vs normal; last close ₹869.00, +7.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-04-16 | Breakout on 2026-06-18 over the pivot ₹790.85 on volume +7.2% vs normal; last close ₹869.00, +9.9% from the pivot | no | clear uptrend, prior uptrend, depth, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
