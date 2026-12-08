# NATIONALUM — National Aluminium Co. Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹313.25 is 2.4% above the last close ₹305.85.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/NATIONALUM.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +15.9%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹305.85 | ₹445.15 | ₹259.30 | 31.3% | ₹312.69 | ₹350.11 | 6,063,502 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹334.75 | 2026-11-12 | ₹334.75 |
| cup low −15% ₹285.20 | 2026-11-25 | ₹285.20 |
| Pivot | 2026-11-30 | ₹313.25 |
| Last close | 2026-12-07 | ₹305.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.8% under the year's high ₹445.15 (2026-04-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.8% from ₹228.00 (2025-11-07) to ₹334.75 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.5%; the stock's usual weekly range 7.6%); ranges 6.7%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 93.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.8% from the left peak ₹334.75 (2026-11-12) to the low ₹285.20 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.8% against the Nifty 500's 1.4% over the same weeks: 10.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹301.72) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-12 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹293.20 on 2026-12-04, 2.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 89.1% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹293.20 against the base's midpoint ₹309.98 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹293.20 against the 10-week average ₹315.59 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.4% from the pivot ₹313.25 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹313.25 is 6.4% below the left peak ₹334.75 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹334.75 is 9.4% above the last close ₹305.85 | no | clear uptrend, flat length |
| Cup with handle | 2026-04-27 | Breakout on 2026-05-27 over the pivot ₹420.95 on volume +28.9% vs normal; last close ₹305.85, -27.3% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-04-27 | Breakout on 2026-05-27 over the pivot ₹420.95 on volume +28.9% vs normal; last close ₹305.85, -27.3% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-15 over the pivot ₹421.70 on volume -33.7% vs normal; last close ₹305.85, -27.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | on top, breakout volume |
| Cup with handle | 2026-01-29 | Breakout on 2026-03-05 over the pivot ₹391.95 on volume +175.2% vs normal; last close ₹305.85, -22.0% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Double bottom | 2026-01-29 | Breakout on 2026-03-05 over the pivot ₹391.95 on volume +175.2% vs normal; last close ₹305.85, -22.0% from the pivot | no | vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
