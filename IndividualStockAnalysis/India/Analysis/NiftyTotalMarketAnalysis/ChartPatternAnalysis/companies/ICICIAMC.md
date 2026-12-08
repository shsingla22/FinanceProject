# ICICIAMC — ICICI Prudential Asset Management Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹3,149.50 is 9.9% above the last close ₹2,864.90.** Does not qualify — fails prior uptrend, vs market, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/ICICIAMC.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +10.8%, Nifty 500 +2.4%, Nifty 100 +1.2%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,864.90 | ₹3,611.00 | ₹2,530.00 | 20.7% | ₹2,886.90 | ₹3,095.59 | 402,880 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹3,287.00 | 2026-09-21 | ₹3,287.00 |
| cup low −20% ₹2,621.00 | 2026-10-23 | ₹2,621.00 |
| Pivot | 2026-11-12 | ₹3,149.50 |
| Last close | 2026-12-07 | ₹2,864.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.0% under the year's high ₹3,611.00 (2026-05-29); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.9% from ₹2,530.00 (2025-12-22) to ₹3,287.00 (2026-09-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 9.1%, 6.8%, 4.9%, 2.9%, 6.0%, 1.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 86.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.3% from the left peak ₹3,287.00 (2026-09-21) to the low ₹2,621.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.3% against the Nifty 500's 6.6% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 7 weekly closes (42.9%) in its lower third (≤ ₹2,843.00) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-21 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,840.00 on 2026-12-04, 4.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 49.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,840.00 against the base's midpoint ₹2,954.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,840.00 against the 10-week average ₹2,908.85 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.8% from the pivot ₹3,149.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,149.50 is 4.2% below the left peak ₹3,287.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹3,149.50 is 9.9% above the last close ₹2,864.90 | no | clear uptrend, prior uptrend, flat length |
| Double bottom | 2026-04-22 | Breakout on 2026-05-25 over the pivot ₹3,329.50 on volume -9.3% vs normal; last close ₹2,864.90, -14.0% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Flat base | 2026-02-25 | Breakout on 2026-04-09 over the pivot ₹3,193.00 on volume +162.5% vs normal; last close ₹2,864.90, -10.3% from the pivot | no | flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
