# ANUP — The Anup Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹1,820.80 is 6.4% above the last close ₹1,711.40.** Does not qualify — fails clear uptrend, vs market, rounded, base length, shakeout, upper half.

![weekly chart with the general market](../charts/ANUP.png)

**The market around it.** It ranks 979 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -24.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,711.40 | ₹2,398.80 | ₹1,262.30 | 28.7% | ₹1,571.31 | ₹1,817.42 | 72,339 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,834.00 | 2026-11-16 | ₹1,834.00 |
| cup low −12% ₹1,605.00 | 2026-11-26 | ₹1,605.00 |
| Pivot | 2026-11-27 | ₹1,820.80 |
| Last close | 2026-12-07 | ₹1,711.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.0% under the year's high ₹2,479.90 (2025-11-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.3% from ₹1,262.30 (2026-11-06) to ₹1,834.00 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 12.5%, 5.6%, 1.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 71.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.5% from the left peak ₹1,834.00 (2026-11-16) to the low ₹1,605.00 (2026-11-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.5% against the Nifty 500's 1.4% over the same weeks: 8.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 2 weekly closes (0.0%) in its lower third (≤ ₹1,681.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.7 months, 2026-11-16 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-11-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,678.10 on 2026-11-30, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 26.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,678.10 against the base's midpoint ₹1,719.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,678.10 against the 10-week average ₹1,558.51 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.8% from the pivot ₹1,820.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,820.80 is 0.7% below the left peak ₹1,834.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-16 | Flat base forming for 15 sessions; pivot ₹1,834.00 is 7.2% above the last close ₹1,711.40 | no | clear uptrend, flat length |
| Double bottom | 2026-04-27 | Breakout on 2026-06-18 over the pivot ₹2,202.00 on volume +82.4% vs normal; last close ₹1,711.40, -22.3% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Cup with handle | 2026-02-10 | Breakout on 2026-04-23 over the pivot ₹2,110.00 on volume +51.2% vs normal; last close ₹1,711.40, -18.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
