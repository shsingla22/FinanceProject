# AUBANK — AU Small Finance Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹1,021.95 is 5.2% above the last close ₹971.80.** Does not qualify — fails vs market, rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/AUBANK.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +2.2%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹971.80 | ₹1,144.10 | ₹831.65 | 15.1% | ₹956.88 | ₹1,010.57 | 2,355,368 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,144.10 | 2026-08-25 | ₹1,144.10 |
| cup low −26% ₹845.10 | 2026-10-28 | ₹845.10 |
| Pivot | 2026-11-30 | ₹1,021.95 |
| Last close | 2026-12-07 | ₹971.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.7% from ₹682.15 (2025-09-05) to ₹1,144.10 (2026-08-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 5.2%, 9.8%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 108.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.1% from the left peak ₹1,144.10 (2026-08-25) to the low ₹845.10 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.1% against the Nifty 500's 9.2% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 14 weekly closes (21.4%) in its lower third (≤ ₹944.77) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-25 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹927.80 on 2026-12-04, 3.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 81.2% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹927.80 against the base's midpoint ₹994.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹927.80 against the 10-week average ₹958.41 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.2% from the pivot ₹1,021.95 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,021.95 is 10.7% below the left peak ₹1,144.10 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-24 | Breakout on 2026-08-21 over the pivot ₹1,105.90 on volume +5.3% vs normal; last close ₹971.80, -12.1% from the pivot (the same base also meets the base on top of base and base on top of base and flat base rules) | no | market new lows, breakout volume |
| Cup with handle | 2026-07-06 | Breakout on 2026-08-06 over the pivot ₹1,068.80 on volume +252.2% vs normal; last close ₹971.80, -9.1% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-04-24 | Breakout on 2026-06-15 over the pivot ₹1,025.00 on volume -13.5% vs normal; last close ₹971.80, -5.2% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, breakout volume |
| Flat base | 2026-01-16 | Breakout on 2026-04-22 over the pivot ₹1,042.10 on volume -30.5% vs normal; last close ₹971.80, -6.7% from the pivot | no | flat depth, breakout volume |
| Flat base | 2025-12-10 | Breakout on 2026-01-05 over the pivot ₹1,011.00 on volume -9.1% vs normal; last close ₹971.80, -3.9% from the pivot | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
