# NETWORK18 — Network18 Media & Investments Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹28.45 is 15.8% above the last close ₹24.56.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/NETWORK18.png)

**The market around it.** It ranks 913 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -45.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹24.56 | ₹46.85 | ₹22.86 | 47.6% | ₹25.22 | ₹28.35 | 3,733,081 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹31.68 | 2026-08-24 | ₹31.68 |
| cup low −28% ₹22.86 | 2026-10-26 | ₹22.86 |
| Pivot | 2026-11-12 | ₹28.45 |
| Last close | 2026-12-07 | ₹24.56 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 45.9% under the year's high ₹58.55 (2025-08-19) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.7% from ₹27.38 (2026-03-30) to ₹31.68 (2026-08-24) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 6.3%, 7.9%, 11.2%, 3.6%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 51.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.8% from the left peak ₹31.68 (2026-08-24) to the low ₹22.86 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.8% against the Nifty 500's 9.2% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 12 weekly closes (33.3%) in its lower third (≤ ₹25.80) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-24 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹23.00 on 2026-11-26, 11.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 37.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹23.00 against the base's midpoint ₹27.27 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹23.00 against the 10-week average ₹25.46 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 19.2% from the pivot ₹28.45 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹28.45 is 10.2% below the left peak ₹31.68 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-15 | Flat base forming for 36 sessions; pivot ₹28.45 is 15.8% above the last close ₹24.56 | no | clear uptrend, prior uptrend, flat depth |
| Double bottom | 2026-08-24 | Breakout on 2026-11-12 over the pivot ₹27.75 on volume -22.0% vs normal; last close ₹24.56, -11.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume |
| Double bottom | 2026-04-17 | Breakout on 2026-06-18 over the pivot ₹34.39 on volume -12.2% vs normal; last close ₹24.56, -28.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
