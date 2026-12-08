# BAJAJHFL — Bajaj Housing Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹83.75 is 5.6% above the last close ₹79.33.** Does not qualify — fails clear uptrend, prior uptrend, rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/BAJAJHFL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -24.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹79.33 | ₹105.55 | ₹72.65 | 24.8% | ₹80.38 | ₹83.70 | 3,506,881 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹88.40 | 2026-08-04 | ₹88.40 |
| cup low −14% ₹76.00 | 2026-10-26 | ₹76.00 |
| Pivot | 2026-11-05 | ₹83.75 |
| Last close | 2026-12-07 | ₹79.33 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.9% under the year's high ₹119.35 (2025-07-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.7% from ₹72.65 (2026-03-30) to ₹88.40 (2026-08-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 2.4%; the stock's usual weekly range 4.0%); ranges 7.5%, 3.6%, 3.1%, 3.5%, 2.3%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 100.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.0% from the left peak ₹88.40 (2026-08-04) to the low ₹76.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.0% against the Nifty 500's 9.8% over the same weeks: 1.4x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 14 weekly closes (14.3%) in its lower third (≤ ₹80.13) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-04 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹79.05 on 2026-12-04, 1.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 55.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹79.05 against the base's midpoint ₹82.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹79.05 against the 10-week average ₹80.74 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.6% from the pivot ₹83.75 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹83.75 is 5.3% below the left peak ₹88.40 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-03 | Right side of the W forming for 108 sessions; pivot ₹86.45 is 9.0% above the last close ₹79.33 | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| Base on top of base | 2026-07-06 | Second base forming for 107 sessions; pivot ₹91.85 is 15.8% above the last close ₹79.33 | no | clear uptrend, prior uptrend, on top |
| Double bottom | 2026-04-28 | Breakout on 2026-07-06 over the pivot ₹89.20 on volume +2.6% vs normal; last close ₹79.33, -11.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
