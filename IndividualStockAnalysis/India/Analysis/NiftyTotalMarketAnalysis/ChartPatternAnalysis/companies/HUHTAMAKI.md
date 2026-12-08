# HUHTAMAKI — HUHTAMAKI INDIA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 27 sessions; pivot ₹243.41 is 5.2% above the last close ₹231.28.** Does not qualify — fails clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, handle drop.

![weekly chart with the general market](../charts/HUHTAMAKI.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,210). It ranks 1,210 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +6.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹231.28 | ₹330.00 | ₹148.60 | 29.9% | ₹222.54 | ₹229.49 | 331,028 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹262.78 | 2026-10-19 | ₹262.78 |
| cup low −30% ₹185.00 | 2026-10-27 | ₹185.00 |
| Pivot | 2026-10-29 | ₹243.41 |
| Last close | 2026-12-07 | ₹231.28 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.4% under the year's high ₹330.00 (2026-07-27) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 76.8% from ₹148.60 (2026-03-30) to ₹262.78 (2026-10-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 8.6%, 6.0%, 8.0%, 9.9%, 8.1%, 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 143.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.6% from the left peak ₹262.78 (2026-10-19) to the low ₹185.00 (2026-10-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.6% against the Nifty 500's 2.8% over the same weeks: 10.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹210.93) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.6 months, 2026-10-19 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 27 sessions (5.4 weeks) from 2026-10-29 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹205.10 on 2026-10-30, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 23.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹205.10 against the base's midpoint ₹223.89 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹205.10 against the 10-week average ₹237.77 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 15.7% from the pivot ₹243.41 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹243.41 is 7.4% below the left peak ₹262.78 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-04-20 | Breakout on 2026-06-24 over the pivot ₹199.00 on volume +127.2% vs normal; last close ₹231.28, +16.2% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-04-20 | Breakout on 2026-06-17 over the pivot ₹176.00 on volume +26.2% vs normal; last close ₹231.28, +31.4% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
