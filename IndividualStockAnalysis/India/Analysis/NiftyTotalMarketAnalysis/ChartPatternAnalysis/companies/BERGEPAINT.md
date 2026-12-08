# BERGEPAINT — Berger Paints India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹510.00 is 9.7% above the last close ₹465.00.** Does not qualify — fails clear uptrend, vs market, upper half, above 10wk.

![weekly chart with the general market](../charts/BERGEPAINT.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -16.4%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹465.00 | ₹569.15 | ₹391.10 | 18.3% | ₹470.59 | ₹491.28 | 381,164 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹565.90 | 2026-08-13 | ₹565.90 |
| cup low −22% ₹441.10 | 2026-09-29 | ₹441.10 |
| Pivot | 2026-11-05 | ₹510.00 |
| Last close | 2026-12-07 | ₹465.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.8% under the year's high ₹594.55 (2025-11-21); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.7% from ₹391.10 (2026-03-16) to ₹565.90 (2026-08-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 9.9%, 3.8%, 4.8%, 3.1%, 4.3%, 2.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 36.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.1% from the left peak ₹565.90 (2026-08-13) to the low ₹441.10 (2026-09-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.1% against the Nifty 500's 6.6% over the same weeks: 3.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 9 of the cup's 13 weekly closes (69.2%) in its lower third (≤ ₹482.70) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.8 months, 2026-08-13 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹458.00 on 2026-11-25, 3.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 85.0% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹458.00 against the base's midpoint ₹503.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹458.00 against the 10-week average ₹467.02 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.2% from the pivot ₹510.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹510.00 is 9.9% below the left peak ₹565.90 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 22 sessions; pivot ₹510.00 is 9.7% above the last close ₹465.00 | no | clear uptrend, flat length |
| Base on top of base | 2026-08-12 | Second base forming for 80 sessions; pivot ₹565.90 is 21.7% above the last close ₹465.00 | no | clear uptrend, on top |
| Base on top of base | 2026-06-19 | Breakout on 2026-08-12 over the pivot ₹559.70 on volume +223.2% vs normal; last close ₹465.00, -16.9% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | on top, market new lows |
| Double bottom | 2026-06-19 | Breakout on 2026-07-29 over the pivot ₹513.35 on volume +38.7% vs normal; last close ₹465.00, -9.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Cup with handle | 2025-12-22 | Breakout on 2026-06-19 over the pivot ₹540.35 on volume +1141.7% vs normal; last close ₹465.00, -13.9% from the pivot — since fallen below the base's last low | no | vs market, rounded, above 10wk |
| Double bottom | 2026-05-14 | Breakout on 2026-06-19 over the pivot ₹530.00 on volume +1141.7% vs normal; last close ₹465.00, -12.3% from the pivot | no | clear uptrend, depth, vs market, base length |
| Flat base | 2026-05-14 | Breakout on 2026-06-19 over the pivot ₹540.35 on volume +1141.7% vs normal; last close ₹465.00, -13.9% from the pivot — since fallen below the base's last low | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
