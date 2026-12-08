# THOMASCOOK — Thomas Cook (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 9 sessions; pivot ₹155.00 is 17.3% above the last close ₹132.19.** Does not qualify — fails clear uptrend, prior uptrend, saucer shallow, vs market, handle drop.

![weekly chart with the general market](../charts/THOMASCOOK.png)

**The market around it.** It ranks 849 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -10.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹132.19 | ₹155.00 | ₹85.25 | 14.7% | ₹109.10 | ₹105.82 | 4,961,546 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹150.50 | 2026-01-01 | ₹150.50 |
| saucer low −43% ₹85.25 | 2026-10-30 | ₹85.25 |
| Pivot | 2026-11-25 | ₹155.00 |
| Last close | 2026-12-07 | ₹132.19 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.7% under the year's high ₹202.55 (2024-12-27) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.3% from ₹118.25 (2025-02-18) to ₹150.50 (2026-01-01) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.7%; the stock's usual weekly range 9.4%); ranges 30.6%, 12.6%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 13.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-20, 2026-11-27); 0 such down week(s) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 11.2 months, 2026-01-01 to 2026-12-07 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 43.4% from the left peak ₹150.50 (2026-01-01) to the low ₹85.25 (2026-10-30) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 29 of the saucer's 48 weekly closes (60.4%) in its lower third (≤ ₹107.00) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 43.4% against the Nifty 500's 14.8% over the same weeks: 2.9x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹123.00 on 2026-11-30, 3.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 214.6% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹123.00 against the base's midpoint ₹117.88 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹123.00 against the 10-week average ₹105.11 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 20.6% from the pivot ₹155.00 (a big base: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹155.00 is -3.0% ABOVE the left peak ₹150.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-01 | Breakout on 2026-11-23 over the pivot ₹120.87 on volume +4677.3% vs normal; last close ₹132.19, +9.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, middle |
| Cup with handle | 2026-06-18 | Breakout on 2026-08-21 over the pivot ₹111.45 on volume +1615.5% vs normal; last close ₹132.19, +18.6% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop |
| Double bottom | 2026-06-18 | Breakout on 2026-08-21 over the pivot ₹111.45 on volume +1615.5% vs normal; last close ₹132.19, +18.6% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
