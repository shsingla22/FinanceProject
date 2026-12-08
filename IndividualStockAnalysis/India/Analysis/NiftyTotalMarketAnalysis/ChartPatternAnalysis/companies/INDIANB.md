# INDIANB — Indian Bank

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 11 sessions; pivot ₹964.45 is 4.0% above the last close ₹927.30.** Does not qualify — fails vs market.

![weekly chart with the general market](../charts/INDIANB.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +4.5%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹927.30 | ₹1,000.90 | ₹764.05 | 7.3% | ₹893.48 | ₹863.02 | 1,659,243 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,000.90 | 2026-04-15 | ₹1,000.90 |
| saucer low −23% ₹769.25 | 2026-07-08 | ₹769.25 |
| Pivot | 2026-11-20 | ₹964.45 |
| Last close | 2026-12-07 | ₹927.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 93.3% from ₹517.85 (2025-04-07) to ₹1,000.90 (2026-04-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 7.0%, 6.6%, 4.1%, 4.3%, 6.8%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 32.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-10, 2026-10-16, 2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 7.8 months, 2026-04-15 to 2026-12-07 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 23.1% from the left peak ₹1,000.90 (2026-04-15) to the low ₹769.25 (2026-07-08) | ✅ pass |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 10 of the saucer's 17 weekly closes (58.8%) in its lower third (≤ ₹846.47) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.1% against the Nifty 500's 4.7% over the same weeks: 4.9x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-11-20 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹899.00 on 2026-12-04, 2.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 109.0% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹899.00 against the base's midpoint ₹885.08 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹899.00 against the 10-week average ₹880.06 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.8% from the pivot ₹964.45 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹964.45 is 3.6% below the left peak ₹1,000.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-11 | Second base forming for 18 sessions; pivot ₹964.45 is 4.0% above the last close ₹927.30 | no | second length, market new lows |
| Base on top of base | 2026-08-07 | Breakout on 2026-11-09 over the pivot ₹907.00 on volume +150.9% vs normal; last close ₹927.30, +2.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Cup with handle | 2026-09-03 | Breakout on 2026-11-05 over the pivot ₹876.50 on volume +236.9% vs normal; last close ₹927.30, +5.8% from the pivot | no | rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-04-15 | Breakout on 2026-11-05 over the pivot ₹876.50 on volume +236.9% vs normal; last close ₹927.30, +5.8% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, no wedge |
| Cup with handle | 2026-06-18 | Breakout on 2026-08-06 over the pivot ₹874.90 on volume -23.9% vs normal; last close ₹927.30, +6.0% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |
| Flat base | 2026-07-10 | Breakout on 2026-08-06 over the pivot ₹874.90 on volume -23.9% vs normal; last close ₹927.30, +6.0% from the pivot | no | clear uptrend, flat length, breakout volume |
| Cup with handle | 2026-02-27 | Breakout on 2026-04-08 over the pivot ₹919.60 on volume +22.4% vs normal; last close ₹927.30, +0.8% from the pivot | no | base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-02-27 | Breakout on 2026-04-08 over the pivot ₹919.60 on volume +22.4% vs normal; last close ₹927.30, +0.8% from the pivot | no | base length, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Base on top of base | 2026-01-29 | Breakout on 2026-02-18 over the pivot ₹923.00 on volume +12.0% vs normal; last close ₹927.30, +0.5% from the pivot | no | second length, market new lows, breakout volume |
| Cup with handle | 2025-11-18 | Breakout on 2026-01-22 over the pivot ₹872.80 on volume +182.4% vs normal; last close ₹927.30, +6.2% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge |
| Ascending base | 2025-03-07 | Breakout on 2026-01-22 over the pivot ₹894.85 on volume +182.4% vs normal; last close ₹927.30, +3.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
