# SUNDARMFIN — Sundaram Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹4,440.90 is 7.7% above the last close ₹4,123.80.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk.

![weekly chart with the general market](../charts/SUNDARMFIN.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -13.4%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,123.80 | ₹5,642.00 | ₹3,816.00 | 26.9% | ₹4,162.42 | ₹4,384.85 | 63,464 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹4,873.70 | 2026-09-22 | ₹4,873.70 |
| cup low −22% ₹3,816.00 | 2026-10-26 | ₹3,816.00 |
| Pivot | 2026-11-30 | ₹4,440.90 |
| Last close | 2026-12-07 | ₹4,123.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.6% under the year's high ₹5,642.00 (2026-03-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.8% from ₹4,000.00 (2026-06-08) to ₹4,873.70 (2026-09-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 6.5%, 4.1%, 6.0%, 8.7%, 2.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 64.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.7% from the left peak ₹4,873.70 (2026-09-22) to the low ₹3,816.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.7% against the Nifty 500's 6.6% over the same weeks: 3.3x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 8 weekly closes (37.5%) in its lower third (≤ ₹4,168.57) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-22 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹4,085.00 on 2026-12-07, -0.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 78.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹4,085.00 against the base's midpoint ₹4,344.85 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹4,085.00 against the 10-week average ₹4,162.42 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.0% from the pivot ₹4,440.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹4,440.90 is 8.9% below the left peak ₹4,873.70 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-03-04 | Right side of the W forming for 188 sessions; pivot ₹4,965.30 is 20.4% above the last close ₹4,123.80 | no | vs market, base length, second bottom |
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹4,440.90 is 7.7% above the last close ₹4,123.80 | no | clear uptrend, prior uptrend, flat length |
| Flat base | 2026-07-07 | Breakout on 2026-08-03 over the pivot ₹4,810.20 on volume +238.7% vs normal; last close ₹4,123.80, -14.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |
| Base on top of base | 2026-01-05 | Breakout on 2026-02-09 over the pivot ₹5,450.00 on volume +37.2% vs normal; last close ₹4,123.80, -24.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | breakout volume |
| Ascending base | 2025-09-23 | Breakout on 2026-02-04 over the pivot ₹5,392.00 on volume +17.9% vs normal; last close ₹4,123.80, -23.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, breakout volume |
| Cup with handle | 2025-08-22 | Breakout on 2025-12-19 over the pivot ₹4,890.50 on volume +62.1% vs normal; last close ₹4,123.80, -15.7% from the pivot — since fallen below the base's last low | no | vs market, handle length, upper half |
| Base on top of base | 2025-11-06 | Breakout on 2025-12-19 over the pivot ₹4,890.50 on volume +62.1% vs normal; last close ₹4,123.80, -15.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
