# CMLL — CALIBER MINING AND LOG L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 13 sessions; pivot ₹585.20 is 5.7% above the last close ₹553.75.** Does not qualify — fails vs market, base length, upper half, above 10wk, no wedge.

![weekly chart with the general market](../charts/CMLL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 975). It ranks 975 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +4.8%, Nifty 500 +5.8%, Nifty Microcap 250 +0.8%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹553.75 | ₹653.00 | ₹460.00 | 15.2% | ₹538.35 | — | 1,115,287 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹653.00 | 2026-10-13 | ₹653.00 |
| cup low −25% ₹490.35 | 2026-10-23 | ₹490.35 |
| Pivot | 2026-11-18 | ₹585.20 |
| Last close | 2026-12-07 | ₹553.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 55 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 55 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 12.8%, 5.4%, 7.1%, 1.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 12.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.9% from the left peak ₹653.00 (2026-10-13) to the low ₹490.35 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.9% against the Nifty 500's 3.8% over the same weeks: 6.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 6 weekly closes (83.3%) in its lower third (≤ ₹544.57) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-13 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹519.00 on 2026-11-26, 2.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 14.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹519.00 against the base's midpoint ₹571.67 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹519.00 against the 10-week average ₹530.88 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.3% from the pivot ₹585.20 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹585.20 is 10.4% below the left peak ₹653.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-27 | Breakout on 2026-10-13 over the pivot ₹614.75 on volume +4501.9% vs normal; last close ₹553.75, -9.9% from the pivot | no | vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
