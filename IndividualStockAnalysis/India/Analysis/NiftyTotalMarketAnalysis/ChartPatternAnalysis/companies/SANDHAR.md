# SANDHAR — SANDHAR TECHNOLOGIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-05-21 over the pivot ₹544.50 on volume +5701.6% vs normal; last close ₹484.35, -11.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails rounded, upper half, no wedge.

![weekly chart with the general market](../charts/SANDHAR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 969). It ranks 969 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -13.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹484.35 | ₹763.20 | ₹424.00 | 36.5% | ₹500.71 | ₹597.27 | 186,273 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹574.95 | 2026-02-11 | ₹574.95 |
| cup low −26% ₹424.00 | 2026-03-30 | ₹424.00 |
| Pivot | 2026-05-11 | ₹544.50 |
| Breakout | 2026-05-21 | ₹586.20 |
| Last close | 2026-12-07 | ₹484.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.3% under the year's high ₹601.00 (2025-11-13); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 82.5% from ₹315.00 (2025-02-17) to ₹574.95 (2026-02-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 8.1%, 11.2%, 7.7%, 8.8%, 9.7%, 25.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-27) traded 37.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08, 2026-05-22); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.3% from the left peak ₹574.95 (2026-02-11) to the low ₹424.00 (2026-03-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.3% against the Nifty 500's 13.7% over the same weeks: 1.9x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 10 weekly closes (30.0%) in its lower third (≤ ₹474.32) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.3 months, 2026-02-11 to 2026-05-21 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-05-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹495.00 on 2026-05-18, 1.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 61.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹495.00 against the base's midpoint ₹499.48 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹495.00 against the 10-week average ₹492.29 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.1% from the pivot ₹544.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹544.50 is 5.3% below the left peak ₹574.95 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +5701.6% against the 50-day average on 2026-05-21 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹586.20, +7.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-05 | Breakout on 2026-05-21 over the pivot ₹574.95 on volume +5701.6% vs normal; last close ₹484.35, -15.8% from the pivot | no | vs market |
| Ascending base | 2026-03-11 | Breakout on 2026-05-21 over the pivot ₹544.50 on volume +5701.6% vs normal; last close ₹484.35, -11.0% from the pivot — since fallen below the base's last low | no | clear uptrend, three pullbacks, market pullbacks |
| Ascending base | 2025-08-21 | Breakout on 2026-02-03 over the pivot ₹523.70 on volume +58.1% vs normal; last close ₹484.35, -7.5% from the pivot | no | clear uptrend, three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
