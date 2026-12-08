# HONDAPOWER — HONDA I POWER PRODUCT LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 13 sessions; pivot ₹2,060.20 is 9.7% above the last close ₹1,877.40.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/HONDAPOWER.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,190). It ranks 1,190 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -21.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,877.40 | ₹2,556.50 | ₹1,662.20 | 26.6% | ₹1,872.66 | ₹2,028.54 | 3,092 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,200.00 | 2026-08-17 | ₹2,200.00 |
| cup low −24% ₹1,662.20 | 2026-10-23 | ₹1,662.20 |
| Pivot | 2026-11-18 | ₹2,060.20 |
| Last close | 2026-12-07 | ₹1,877.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 31.6% under the year's high ₹3,216.00 (2025-08-20) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.1% from ₹1,816.60 (2026-03-30) to ₹2,200.00 (2026-08-17) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 14.6%, 3.8%, 10.3%, 4.5%, 3.2%, 3.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 60.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.4% from the left peak ₹2,200.00 (2026-08-17) to the low ₹1,662.20 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.4% against the Nifty 500's 9.2% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 12 weekly closes (33.3%) in its lower third (≤ ₹1,841.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.7 months, 2026-08-17 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,840.00 on 2026-11-26, 1.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 39.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,840.00 against the base's midpoint ₹1,931.10 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,840.00 against the 10-week average ₹1,880.83 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.7% from the pivot ₹2,060.20 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,060.20 is 6.4% below the left peak ₹2,200.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-12-12 | Right side of the W forming for 243 sessions; pivot ₹2,424.00 is 29.1% above the last close ₹1,877.40 | no | clear uptrend, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
