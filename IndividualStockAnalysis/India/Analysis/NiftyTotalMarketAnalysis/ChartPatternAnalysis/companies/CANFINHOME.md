# CANFINHOME — Can Fin Homes Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹808.85 is 3.1% above the last close ₹784.70.** Does not qualify — fails clear uptrend, prior uptrend, shakeout, upper half.

![weekly chart with the general market](../charts/CANFINHOME.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -13.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹784.70 | ₹971.50 | ₹693.00 | 19.2% | ₹754.87 | ₹804.21 | 270,143 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹852.35 | 2026-08-21 | ₹852.35 |
| cup low −19% ₹693.00 | 2026-10-23 | ₹693.00 |
| Pivot | 2026-11-23 | ₹808.85 |
| Last close | 2026-12-07 | ₹784.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.3% under the year's high ₹971.50 (2025-12-26) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.3% from ₹708.60 (2025-08-29) to ₹852.35 (2026-08-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 7.9%, 6.8%, 3.5%, 5.4%, 3.5%, 2.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 36.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.7% from the left peak ₹852.35 (2026-08-21) to the low ₹693.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.7% against the Nifty 500's 9.2% over the same weeks: 2.0x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 12 weekly closes (41.7%) in its lower third (≤ ₹746.12) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.5 months, 2026-08-21 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹766.30 on 2026-11-25, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 67.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹766.30 against the base's midpoint ₹772.67 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹766.30 against the 10-week average ₹742.77 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.3% from the pivot ₹808.85 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹808.85 is 5.1% below the left peak ₹852.35 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Second base forming for 17 sessions; pivot ₹808.85 is 3.1% above the last close ₹784.70 | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-10-13 | Breakout on 2026-11-08 over the pivot ₹761.50 on volume -81.4% vs normal; last close ₹784.70, +3.0% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume |
| Cup with handle | 2026-04-27 | Breakout on 2026-07-03 over the pivot ₹898.75 on volume +180.2% vs normal; last close ₹784.70, -12.7% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-04-27 | Breakout on 2026-07-03 over the pivot ₹898.75 on volume +180.2% vs normal; last close ₹784.70, -12.7% from the pivot — since fallen below the base's last low | no | vs market, base length, second bottom, upper half, above 10wk |
| Ascending base | 2026-03-12 | Breakout on 2026-04-22 over the pivot ₹888.15 on volume +54.3% vs normal; last close ₹784.70, -11.6% from the pivot | no | three pullbacks, higher lows, market pullbacks |
| Base on top of base | 2025-11-11 | Breakout on 2025-12-19 over the pivot ₹933.00 on volume -1.9% vs normal; last close ₹784.70, -15.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
