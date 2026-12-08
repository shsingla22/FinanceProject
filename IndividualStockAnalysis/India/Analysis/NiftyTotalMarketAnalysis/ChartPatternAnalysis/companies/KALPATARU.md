# KALPATARU — KALPATARU LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 11 sessions; pivot ₹270.00 is 12.3% above the last close ₹240.53.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, handle drop.

![weekly chart with the general market](../charts/KALPATARU.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 777). It ranks 777 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -28.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹240.53 | ₹409.80 | ₹235.03 | 41.3% | ₹248.59 | ₹278.45 | 87,009 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹292.00 | 2026-09-29 | ₹292.00 |
| cup low −20% ₹235.03 | 2026-11-03 | ₹235.03 |
| Pivot | 2026-11-20 | ₹270.00 |
| Last close | 2026-12-07 | ₹240.53 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.9% under the year's high ₹410.70 (2025-10-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.8% from ₹250.00 (2026-09-16) to ₹292.00 (2026-09-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.1%; the stock's usual weekly range 8.5%); ranges 11.8%, 3.1%, 11.0%, 5.8%, 4.9%, 4.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 20.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.5% from the left peak ₹292.00 (2026-09-29) to the low ₹235.03 (2026-11-03) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.5% against the Nifty 500's 3.8% over the same weeks: 5.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹254.02) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.3 months, 2026-09-29 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-11-20 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹235.42 on 2026-11-25, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 32.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹235.42 against the base's midpoint ₹263.51 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹235.42 against the 10-week average ₹255.36 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.8% from the pivot ₹270.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹270.00 is 7.5% below the left peak ₹292.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-29 | Right side of the W forming for 47 sessions; pivot ₹270.00 is 12.3% above the last close ₹240.53 | no | clear uptrend, prior uptrend, vs market, base length |
| Flat base | 2026-09-29 | Flat base forming for 47 sessions; pivot ₹292.00 is 21.4% above the last close ₹240.53 | no | clear uptrend, prior uptrend, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
