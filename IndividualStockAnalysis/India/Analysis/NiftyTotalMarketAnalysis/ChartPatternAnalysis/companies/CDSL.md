# CDSL — Central Depository Services (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 6 sessions; pivot ₹1,511.00 is 6.7% above the last close ₹1,416.00.** Does not qualify — fails clear uptrend, saucer shallow, rounded, upper half.

![weekly chart with the general market](../charts/CDSL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -11.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,416.00 | ₹1,638.90 | ₹1,116.30 | 13.6% | ₹1,352.19 | ₹1,338.37 | 1,454,071 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,673.70 | 2025-11-20 | ₹1,673.70 |
| saucer low −33% ₹1,116.30 | 2026-03-30 | ₹1,116.30 |
| Pivot | 2026-11-30 | ₹1,511.00 |
| Last close | 2026-12-07 | ₹1,416.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.9% under the year's high ₹1,989.80 (2024-12-17) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 59.8% from ₹1,047.45 (2025-03-17) to ₹1,673.70 (2025-11-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 10.2%, 5.5%, 5.8%, 8.2%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 39.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19, 2026-07-10, 2026-11-08, 2026-11-13); 1 such down week(s) (2026-05-08) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 12.5 months, 2025-11-20 to 2026-12-07 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 33.3% from the left peak ₹1,673.70 (2025-11-20) to the low ₹1,116.30 (2026-03-30) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 19 of the saucer's 52 weekly closes (36.5%) in its lower third (≤ ₹1,302.10) | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.3% against the Nifty 500's 14.8% over the same weeks: 2.2x | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,393.00 on 2026-12-04, 2.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 95.7% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,393.00 against the base's midpoint ₹1,395.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,393.00 against the 10-week average ₹1,334.84 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.8% from the pivot ₹1,511.00 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,511.00 is 9.7% below the left peak ₹1,673.70 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Second base forming for 17 sessions; pivot ₹1,511.00 is 6.7% above the last close ₹1,416.00 | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-07-13 | Breakout on 2026-11-11 over the pivot ₹1,394.40 on volume +237.8% vs normal; last close ₹1,416.00, +1.5% from the pivot | no | clear uptrend, depth, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-08-27 | Breakout on 2026-11-11 over the pivot ₹1,394.40 on volume +237.8% vs normal; last close ₹1,416.00, +1.5% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom |
| Cup with handle | 2026-04-20 | Breakout on 2026-07-10 over the pivot ₹1,396.80 on volume +364.4% vs normal; last close ₹1,416.00, +1.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout |
| Flat base | 2026-04-20 | Breakout on 2026-07-10 over the pivot ₹1,401.10 on volume +364.4% vs normal; last close ₹1,416.00, +1.1% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Base on top of base | 2026-06-18 | Breakout on 2026-07-10 over the pivot ₹1,396.80 on volume +364.4% vs normal; last close ₹1,416.00, +1.4% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-04-20 | Breakout on 2026-06-18 over the pivot ₹1,291.00 on volume +390.4% vs normal; last close ₹1,416.00, +9.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
