# HINDPETRO — Hindustan Petroleum Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹404.60 is 6.1% above the last close ₹381.50.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/HINDPETRO.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -15.6%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹381.50 | ₹508.45 | ₹316.20 | 25.0% | ₹365.95 | ₹374.71 | 5,232,294 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹409.95 | 2026-07-21 | ₹409.95 |
| cup low −21% ₹323.25 | 2026-10-09 | ₹323.25 |
| Pivot | 2026-11-11 | ₹404.60 |
| Last close | 2026-12-07 | ₹381.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.4% under the year's high ₹508.45 (2026-01-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.6% from ₹316.20 (2026-03-23) to ₹409.95 (2026-07-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 12.4%, 6.3%, 4.1%, 5.2%, 5.6%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 55.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.1% from the left peak ₹409.95 (2026-07-21) to the low ₹323.25 (2026-10-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.1% against the Nifty 500's 9.2% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 7 of the cup's 16 weekly closes (43.8%) in its lower third (≤ ₹352.15) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.6 months, 2026-07-21 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹369.65 on 2026-12-02, 2.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 66.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹369.65 against the base's midpoint ₹366.60 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹369.65 against the 10-week average ₹361.48 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.6% from the pivot ₹404.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹404.60 is 1.3% below the left peak ₹409.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-05 | Right side of the W forming for 228 sessions; pivot ₹404.60 is 6.1% above the last close ₹381.50 | no | vs market, base length, second bottom, middle, upper half |
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹404.60 is 6.1% above the last close ₹381.50 | no | clear uptrend, prior uptrend, flat length |
| Cup with handle | 2026-05-25 | Breakout on 2026-06-24 over the pivot ₹410.50 on volume +5.5% vs normal; last close ₹381.50, -7.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, breakout volume |
| Ascending base | 2026-03-27 | Breakout on 2026-06-24 over the pivot ₹412.55 on volume +5.5% vs normal; last close ₹381.50, -7.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market pullbacks, breakout volume |
| Base on top of base | 2025-10-29 | Breakout on 2025-12-31 over the pivot ₹494.45 on volume +216.6% vs normal; last close ₹381.50, -22.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2025-11-12 | Breakout on 2025-12-19 over the pivot ₹469.30 on volume -19.3% vs normal; last close ₹381.50, -18.7% from the pivot | no | depth, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
