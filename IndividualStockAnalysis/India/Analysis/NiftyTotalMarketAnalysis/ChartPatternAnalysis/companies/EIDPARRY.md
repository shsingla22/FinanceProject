# EIDPARRY — E.I.D. Parry (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹675.00 is 1.5% above the last close ₹664.90.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, no wedge.

![weekly chart with the general market](../charts/EIDPARRY.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -34.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹664.90 | ₹1,079.90 | ₹594.35 | 38.4% | ₹655.79 | ₹716.87 | 288,767 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹717.45 | 2026-10-14 | ₹717.45 |
| cup low −17% ₹594.35 | 2026-10-30 | ₹594.35 |
| Pivot | 2026-11-30 | ₹675.00 |
| Last close | 2026-12-07 | ₹664.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 35.8% under the year's high ₹1,118.00 (2025-10-28) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 6.7% from ₹672.30 (2026-10-01) to ₹717.45 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 10.4%, 5.1%, 3.2%, 4.5%, 2.9%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 72.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.2% from the left peak ₹717.45 (2026-10-14) to the low ₹594.35 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.2% against the Nifty 500's 3.8% over the same weeks: 4.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹635.38) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-14 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹657.10 on 2026-12-04, -0.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 58.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹657.10 against the base's midpoint ₹655.90 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹657.10 against the 10-week average ₹656.75 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 2.7% from the pivot ₹675.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹675.00 is 5.9% below the left peak ₹717.45 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-13 | Breakout on 2026-08-04 over the pivot ₹788.75 on volume +11.7% vs normal; last close ₹664.90, -15.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, breakout volume |
| Double bottom | 2025-10-28 | Breakout on 2025-12-23 over the pivot ₹1,054.00 on volume +87.3% vs normal; last close ₹664.90, -36.9% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
