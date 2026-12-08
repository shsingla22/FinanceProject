# MOLDTKPAC — MOLD-TEK PACKAGING LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹347.20 is 4.9% above the last close ₹331.00.** Does not qualify — fails depth, vs market, rounded, base length, shakeout, upper half.

![weekly chart with the general market](../charts/MOLDTKPAC.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,145). It ranks 1,145 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +5.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹331.00 | ₹372.48 | ₹232.45 | 11.1% | ₹325.00 | ₹337.90 | 259,768 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹366.00 | 2026-11-16 | ₹366.00 |
| cup low −11% ₹325.00 | 2026-11-26 | ₹325.00 |
| Pivot | 2026-11-30 | ₹347.20 |
| Last close | 2026-12-07 | ₹331.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.7% under the year's high ₹372.48 (2026-07-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.5% from ₹232.45 (2026-03-30) to ₹366.00 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 5.7%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 93.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.2% from the left peak ₹366.00 (2026-11-16) to the low ₹325.00 (2026-11-26) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.2% against the Nifty 500's 1.4% over the same weeks: 7.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹338.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.7 months, 2026-11-16 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹326.80 on 2026-12-07, 0.4% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 22.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹326.80 against the base's midpoint ₹345.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹326.80 against the 10-week average ₹325.00 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.9% from the pivot ₹347.20 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹347.20 is 5.1% below the left peak ₹366.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-16 | Flat base forming for 15 sessions; pivot ₹366.00 is 10.6% above the last close ₹331.00 | no | flat length |
| Cup with handle | 2026-07-27 | Breakout on 2026-08-21 over the pivot ₹351.45 on volume +261.8% vs normal; last close ₹331.00, -5.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
