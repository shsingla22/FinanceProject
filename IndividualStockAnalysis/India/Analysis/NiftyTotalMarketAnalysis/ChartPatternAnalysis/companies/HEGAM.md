# HEGAM — HEG Advanced Materials Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-10-06 over the pivot ₹251.95 on volume +19.3% vs normal; last close ₹366.20, +45.3% from the pivot.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, breakout volume.

![weekly chart with the general market](../charts/HEGAM.png)

**The market around it.** It ranks 862 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +96.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹366.20 | ₹384.80 | ₹168.08 | 4.8% | ₹272.91 | ₹239.32 | 6,252,770 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹273.00 | 2026-09-07 | ₹273.00 |
| cup low −22% ₹214.10 | 2026-09-16 | ₹214.10 |
| Pivot | 2026-09-25 | ₹251.95 |
| Breakout | 2026-10-06 | ₹252.21 |
| Last close | 2026-12-07 | ₹366.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 64.4% from ₹166.06 (2025-09-01) to ₹273.00 (2026-09-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.8%; the stock's usual weekly range 8.1%); ranges 9.2%, 7.6%, 11.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 79.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.6% from the left peak ₹273.00 (2026-09-07) to the low ₹214.10 (2026-09-16) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.6% against the Nifty 500's 2.9% over the same weeks: 7.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 3 weekly closes (0.0%) in its lower third (≤ ₹233.73) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-09-07 to 2026-10-06 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-09-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹232.00 on 2026-09-30, 1.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 12.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹232.00 against the base's midpoint ₹243.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹232.00 against the 10-week average ₹245.87 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.9% from the pivot ₹251.95 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹251.95 is 7.7% below the left peak ₹273.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +19.3% against the 50-day average on 2026-10-06 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹252.21, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-18 | Breakout on 2026-07-13 over the pivot ₹201.85 on volume +195.8% vs normal; last close ₹366.20, +81.4% from the pivot | no | clear uptrend, prior uptrend, flat length |
| Double bottom | 2025-12-31 | Breakout on 2026-04-16 over the pivot ₹214.20 on volume +153.7% vs normal; last close ₹366.20, +71.0% from the pivot | no | vs market, second bottom, handle length, upper half, above 10wk, handle drop |
| Base on top of base | 2025-10-30 | Breakout on 2025-12-31 over the pivot ₹216.54 on volume +1204.3% vs normal; last close ₹366.20, +69.1% from the pivot (the same base also meets the flat base rules) | no | on top, market new lows |
| Double bottom | 2025-11-03 | Breakout on 2025-12-29 over the pivot ₹207.67 on volume +458.2% vs normal; last close ₹366.20, +76.3% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
