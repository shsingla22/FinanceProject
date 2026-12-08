# VSTIND — VST INDUSTRIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹201.90 is 5.3% above the last close ₹191.77.** Does not qualify — fails clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/VSTIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 966). It ranks 966 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -24.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹191.77 | ₹286.78 | ₹184.11 | 33.1% | ₹195.26 | ₹219.73 | 125,282 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹214.70 | 2026-09-18 | ₹214.70 |
| cup low −14% ₹184.11 | 2026-11-02 | ₹184.11 |
| Pivot | 2026-11-11 | ₹201.90 |
| Last close | 2026-12-07 | ₹191.77 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.1% under the year's high ₹286.78 (2026-04-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 7.3% from ₹200.00 (2026-03-30) to ₹214.70 (2026-09-18) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 3.6%, 3.1%, 1.7%, 4.7%, 1.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 140.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.2% from the left peak ₹214.70 (2026-09-18) to the low ₹184.11 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.2% against the Nifty 500's 6.6% over the same weeks: 2.2x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 9 weekly closes (11.1%) in its lower third (≤ ₹194.31) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.6 months, 2026-09-18 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹191.30 on 2026-12-07, 2.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 48.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹191.30 against the base's midpoint ₹199.41 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹191.30 against the 10-week average ₹195.26 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.3% from the pivot ₹201.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹201.90 is 6.0% below the left peak ₹214.70 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-18 | Flat base forming for 54 sessions; pivot ₹214.70 is 12.0% above the last close ₹191.77 | no | clear uptrend, prior uptrend |
| Flat base | 2026-02-19 | Breakout on 2026-04-17 over the pivot ₹249.00 on volume +4678.1% vs normal; last close ₹191.77, -23.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth |
| Double bottom | 2026-01-01 | Breakout on 2026-02-18 over the pivot ₹246.04 on volume +47.2% vs normal; last close ₹191.77, -22.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
