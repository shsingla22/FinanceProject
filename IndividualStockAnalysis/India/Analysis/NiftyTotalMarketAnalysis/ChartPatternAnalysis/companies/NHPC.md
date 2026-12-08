# NHPC — NHPC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹83.53 is 5.7% above the last close ₹78.99.** Does not qualify — fails clear uptrend, prior uptrend, rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/NHPC.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +2.2%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹78.99 | ₹86.83 | ₹68.79 | 9.0% | ₹75.85 | ₹76.65 | 12,267,705 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹83.00 | 2026-07-21 | ₹83.00 |
| cup low −17% ₹68.79 | 2026-10-26 | ₹68.79 |
| Pivot | 2026-11-05 | ₹83.53 |
| Last close | 2026-12-07 | ₹78.99 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.5% under the year's high ₹89.75 (2025-07-14); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.9% from ₹71.62 (2026-03-04) to ₹83.00 (2026-07-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.9%; the stock's usual weekly range 4.9%); ranges 7.2%, 7.6%, 4.2%, 3.0%, 5.8%, 1.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 52.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.1% from the left peak ₹83.00 (2026-07-21) to the low ₹68.79 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.1% against the Nifty 500's 10.0% over the same weeks: 1.7x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 15 weekly closes (26.7%) in its lower third (≤ ₹73.53) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.6 months, 2026-07-21 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹73.56 on 2026-11-18, 6.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 69.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹73.56 against the base's midpoint ₹75.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹73.56 against the 10-week average ₹74.80 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.9% from the pivot ₹83.53 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹83.53 is -0.6% ABOVE the left peak ₹83.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-05 | Handle forming for 5 sessions; pivot ₹80.35 is 1.7% above the last close ₹78.99 | no | clear uptrend, prior uptrend, depth, vs market, base length, shakeout, upper half |
| Base on top of base | 2026-11-05 | Second base forming for 22 sessions; pivot ₹83.53 is 5.7% above the last close ₹78.99 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-07-21 | Breakout on 2026-11-02 over the pivot ₹77.89 on volume +18.9% vs normal; last close ₹78.99, +1.4% from the pivot | no | clear uptrend, prior uptrend, second bottom, breakout volume |
| Double bottom | 2026-09-09 | Breakout on 2026-10-28 over the pivot ₹73.80 on volume -5.9% vs normal; last close ₹78.99, +7.0% from the pivot | no | clear uptrend, prior uptrend, depth, base length, breakout volume |
| Double bottom | 2026-01-05 | Breakout on 2026-04-15 over the pivot ₹80.50 on volume +50.2% vs normal; last close ₹78.99, -1.9% from the pivot | no | clear uptrend, prior uptrend |
| Double bottom | 2025-09-19 | Breakout on 2026-01-02 over the pivot ₹82.85 on volume +251.3% vs normal; last close ₹78.99, -4.7% from the pivot | no | prior uptrend, vs market, second bottom |
| Flat base | 2025-12-10 | Breakout on 2026-01-02 over the pivot ₹80.23 on volume +251.3% vs normal; last close ₹78.99, -1.5% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
