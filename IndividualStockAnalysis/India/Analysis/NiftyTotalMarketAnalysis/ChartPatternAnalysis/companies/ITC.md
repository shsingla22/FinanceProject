# ITC — ITC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 9 sessions; pivot ₹313.05 is 2.8% above the last close ₹304.50.** Does not qualify — fails clear uptrend, prior uptrend, rounded.

![weekly chart with the general market](../charts/ITC.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -24.7%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹304.50 | ₹409.50 | ₹252.80 | 25.6% | ₹283.19 | ₹279.88 | 30,320,435 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹317.90 | 2026-05-04 | ₹317.90 |
| saucer low −20% ₹252.80 | 2026-10-28 | ₹252.80 |
| Pivot | 2026-11-25 | ₹313.05 |
| Last close | 2026-12-07 | ₹304.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.4% under the year's high ₹444.20 (2025-05-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.8% from ₹287.00 (2026-03-30) to ₹317.90 (2026-05-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 2.0%; the stock's usual weekly range 3.3%); ranges 4.3%, 6.0%, 4.8%, 4.3%, 1.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 44.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 7.1 months, 2026-05-04 to 2026-12-07 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 20.5% from the left peak ₹317.90 (2026-05-04) to the low ₹252.80 (2026-10-28) | ✅ pass |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 11 of the saucer's 28 weekly closes (39.3%) in its lower third (≤ ₹274.50) | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.5% against the Nifty 500's 10.0% over the same weeks: 2.1x | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹297.90 on 2026-12-04, 0.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 47.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹297.90 against the base's midpoint ₹285.35 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹297.90 against the 10-week average ₹278.33 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.8% from the pivot ₹313.05 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹313.05 is 1.5% below the left peak ₹317.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-04 | Breakout on 2026-11-16 over the pivot ₹292.55 on volume +85.9% vs normal; last close ₹304.50, +4.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Flat base | 2026-09-23 | Breakout on 2026-11-03 over the pivot ₹271.05 on volume +22.7% vs normal; last close ₹304.50, +12.3% from the pivot | no | clear uptrend, prior uptrend, breakout volume |
| Cup with handle | 2026-02-19 | Breakout on 2026-04-29 over the pivot ₹311.10 on volume +49.9% vs normal; last close ₹304.50, -2.1% from the pivot | no | clear uptrend, prior uptrend, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
