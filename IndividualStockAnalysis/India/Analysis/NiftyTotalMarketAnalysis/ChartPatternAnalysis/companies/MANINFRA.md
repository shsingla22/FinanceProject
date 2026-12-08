# MANINFRA — MAN INFRA LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 48 sessions; pivot ₹131.95 is 23.7% above the last close ₹106.71.** Does not qualify — fails clear uptrend, saucer shallow, vs market, handle length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/MANINFRA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 814). It ranks 814 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -19.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹106.71 | ₹138.69 | ₹77.12 | 23.1% | ₹109.53 | ₹111.74 | 988,634 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹138.69 | 2026-05-08 | ₹138.69 |
| saucer low −31% ₹95.52 | 2026-07-24 | ₹95.52 |
| Pivot | 2026-09-28 | ₹131.95 |
| Last close | 2026-12-07 | ₹106.71 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.3% under the year's high ₹190.83 (2025-07-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 79.8% from ₹77.12 (2026-03-30) to ₹138.69 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 8.3%, 4.1%, 8.8%, 7.4%, 8.7%, 3.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 18.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-09-04); 0 such down week(s) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 7.0 months, 2026-05-08 to 2026-12-07 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 31.1% from the left peak ₹138.69 (2026-05-08) to the low ₹95.52 (2026-07-24) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 9 of the saucer's 17 weekly closes (52.9%) in its lower third (≤ ₹109.91) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.1% against the Nifty 500's 4.3% over the same weeks: 7.2x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 48 sessions (9.6 weeks) from 2026-09-28 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹99.90 on 2026-10-26, 20.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 14.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹99.90 against the base's midpoint ₹117.10 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹99.90 against the 10-week average ₹119.09 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 24.3% from the pivot ₹131.95 (a big base: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹131.95 is 4.9% below the left peak ₹138.69 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-01 | Second base forming for 66 sessions; pivot ₹131.95 is 23.7% above the last close ₹106.71 | no | clear uptrend, on top |
| Ascending base | 2026-10-29 | Ascending base forming for 27 sessions; pivot ₹117.97 is 10.6% above the last close ₹106.71 | no | clear uptrend, three pullbacks, higher lows, market pullbacks |
| Ascending base | 2026-04-08 | Breakout on 2026-08-28 over the pivot ₹117.30 on volume +302.9% vs normal; last close ₹106.71, -9.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
