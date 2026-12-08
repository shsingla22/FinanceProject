# NATCOPHARM — NATCO Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 15 sessions; pivot ₹881.80 is 8.4% above the last close ₹813.35.** Does not qualify — fails clear uptrend, prior uptrend, upper half, above 10wk.

![weekly chart with the general market](../charts/NATCOPHARM.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -9.9%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹813.35 | ₹1,226.80 | ₹773.60 | 33.7% | ₹800.22 | ₹870.36 | 667,695 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹964.85 | 2026-08-14 | ₹964.85 |
| cup low −20% ₹773.60 | 2026-10-22 | ₹773.60 |
| Pivot | 2026-11-16 | ₹881.80 |
| Last close | 2026-12-07 | ₹813.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.4% under the year's high ₹1,226.80 (2026-05-12) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 22.3% from ₹789.00 (2025-09-30) to ₹964.85 (2026-08-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 4 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 9.8%, 2.9%, 3.3%, 1.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 62.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.8% from the left peak ₹964.85 (2026-08-14) to the low ₹773.60 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.8% against the Nifty 500's 8.5% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 11 of the cup's 15 weekly closes (73.3%) in its lower third (≤ ₹837.35) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.8 months, 2026-08-14 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹794.50 on 2026-11-30, 1.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 70.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹794.50 against the base's midpoint ₹869.23 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹794.50 against the 10-week average ₹800.49 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.9% from the pivot ₹881.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹881.80 is 8.6% below the left peak ₹964.85 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-14 | Right side of the W forming for 78 sessions; pivot ₹881.80 is 8.4% above the last close ₹813.35 | no | clear uptrend, prior uptrend, second bottom |
| Flat base | 2026-11-16 | Flat base forming for 15 sessions; pivot ₹881.80 is 8.4% above the last close ₹813.35 | no | clear uptrend, prior uptrend, flat length |
| Base on top of base | 2026-04-08 | Breakout on 2026-05-06 over the pivot ₹1,134.85 on volume -10.3% vs normal; last close ₹813.35, -28.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, breakout volume |
| Base on top of base | 2026-03-10 | Breakout on 2026-04-07 over the pivot ₹1,053.00 on volume +85.6% vs normal; last close ₹813.35, -22.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length |
| Saucer with handle | 2025-07-24 | Breakout on 2026-02-25 over the pivot ₹960.40 on volume +328.3% vs normal; last close ₹813.35, -15.3% from the pivot | no | clear uptrend, saucer shallow, vs market, handle length, upper half, above 10wk, no wedge, handle drop |
| Base on top of base | 2025-12-04 | Breakout on 2026-02-25 over the pivot ₹960.40 on volume +328.3% vs normal; last close ₹813.35, -15.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Cup with handle | 2026-01-07 | Breakout on 2026-02-24 over the pivot ₹932.00 on volume +837.8% vs normal; last close ₹813.35, -12.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2025-07-24 | Breakout on 2026-02-24 over the pivot ₹932.00 on volume +837.8% vs normal; last close ₹813.35, -12.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-01-07 | Breakout on 2026-02-16 over the pivot ₹880.50 on volume +2900.1% vs normal; last close ₹813.35, -7.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
