# SHRIRAMFIN — Shriram Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹1,024.80 is 13.9% above the last close ₹899.95.** Does not qualify — fails vs market, rounded, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/SHRIRAMFIN.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +5.7%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹899.95 | ₹1,153.70 | ₹810.10 | 22.0% | ₹919.80 | ₹988.84 | 6,527,907 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,153.70 | 2026-08-06 | ₹1,153.70 |
| cup low −30% ₹810.10 | 2026-10-28 | ₹810.10 |
| Pivot | 2026-11-25 | ₹1,024.80 |
| Last close | 2026-12-07 | ₹899.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.7% from ₹566.50 (2025-08-29) to ₹1,153.70 (2026-08-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 11.5%, 7.2%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 81.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 3 such down week(s) (2026-10-30, 2026-11-27, 2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.8% from the left peak ₹1,153.70 (2026-08-06) to the low ₹810.10 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.8% against the Nifty 500's 9.8% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 17 weekly closes (17.6%) in its lower third (≤ ₹924.63) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.0 months, 2026-08-06 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹888.10 on 2026-12-04, 3.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 131.1% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹888.10 against the base's midpoint ₹981.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹888.10 against the 10-week average ₹924.31 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 13.3% from the pivot ₹1,024.80 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,024.80 is 11.2% below the left peak ₹1,153.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-02 | Breakout on 2026-08-03 over the pivot ₹1,087.30 on volume +23.0% vs normal; last close ₹899.95, -17.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Double bottom | 2026-02-26 | Breakout on 2026-07-02 over the pivot ₹1,062.70 on volume -0.6% vs normal; last close ₹899.95, -15.3% from the pivot | no | second bottom, breakout volume |
| Flat base | 2026-04-21 | Breakout on 2026-07-02 over the pivot ₹1,062.70 on volume -0.6% vs normal; last close ₹899.95, -15.3% from the pivot | no | flat depth, breakout volume |
| Double bottom | 2026-04-21 | Breakout on 2026-06-15 over the pivot ₹975.55 on volume +83.8% vs normal; last close ₹899.95, -7.7% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk |
| Base on top of base | 2026-02-12 | Breakout on 2026-02-26 over the pivot ₹1,095.00 on volume -31.8% vs normal; last close ₹899.95, -17.8% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume |
| Base on top of base | 2026-01-01 | Breakout on 2026-02-09 over the pivot ₹1,041.50 on volume +14.3% vs normal; last close ₹899.95, -13.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | breakout volume |
| Flat base | 2025-11-28 | Breakout on 2025-12-19 over the pivot ₹876.90 on volume +381.7% vs normal; last close ₹899.95, +2.6% from the pivot | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
