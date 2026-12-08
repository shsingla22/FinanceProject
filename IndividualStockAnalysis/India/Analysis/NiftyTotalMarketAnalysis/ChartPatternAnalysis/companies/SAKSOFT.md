# SAKSOFT — SAKSOFT LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-25 over the pivot ₹155.00 on volume +6906.3% vs normal; last close ₹154.32, -0.4% from the pivot.** Does not qualify — fails clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/SAKSOFT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,202). It ranks 1,202 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -24.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹154.32 | ₹217.33 | ₹107.59 | 29.0% | ₹135.24 | ₹148.70 | 3,024,157 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹155.00 | 2026-05-11 | ₹155.00 |
| cup low −17% ₹129.31 | 2026-05-18 | ₹129.31 |
| Pivot | 2026-05-19 | ₹155.00 |
| Breakout | 2026-06-25 | ₹160.45 |
| Last close | 2026-12-07 | ₹154.32 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 39.0% under the year's high ₹253.99 (2025-07-11) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.1% from ₹107.59 (2026-03-30) to ₹155.00 (2026-05-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.4%; the stock's usual weekly range 9.1%); ranges 18.5%, 9.1%, 9.5%, 5.7%, 7.7%, 15.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-15) traded 39.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22, 2026-05-29, 2026-06-25); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.6% from the left peak ₹155.00 (2026-05-11) to the low ₹129.31 (2026-05-18) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.6% against the Nifty 500's 2.2% over the same weeks: 7.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹137.87) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.5 months, 2026-05-11 to 2026-06-25 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 26 sessions (5.2 weeks) from 2026-05-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹135.20 on 2026-06-12, -1.1% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 52.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹135.20 against the base's midpoint ₹142.16 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹135.20 against the 10-week average ₹140.80 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.8% from the pivot ₹155.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹155.00 is 0.0% below the left peak ₹155.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +6906.3% against the 50-day average on 2026-06-25 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹160.45, +3.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-04-20 | Breakout on 2026-06-25 over the pivot ₹155.00 on volume +6906.3% vs normal; last close ₹154.32, -0.4% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
