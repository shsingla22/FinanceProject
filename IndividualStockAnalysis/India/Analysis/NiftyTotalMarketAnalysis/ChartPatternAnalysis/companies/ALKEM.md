# ALKEM — Alkem Laboratories Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 19 sessions; pivot ₹5,475.00 is 7.7% above the last close ₹5,082.50.** Does not qualify — fails clear uptrend, prior uptrend, rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/ALKEM.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -9.4%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,082.50 | ₹5,933.50 | ₹4,811.00 | 14.3% | ₹5,133.00 | ₹5,324.72 | 168,814 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹5,882.50 | 2026-07-30 | ₹5,882.50 |
| cup low −18% ₹4,811.00 | 2026-10-22 | ₹4,811.00 |
| Pivot | 2026-11-09 | ₹5,475.00 |
| Last close | 2026-12-07 | ₹5,082.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.9% under the year's high ₹5,933.50 (2026-01-13); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.1% from ₹4,738.50 (2025-08-11) to ₹5,882.50 (2026-07-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 2.4%; the stock's usual weekly range 4.0%); ranges 7.3%, 3.1%, 2.9%, 4.4%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 59.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-13) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.2% from the left peak ₹5,882.50 (2026-07-30) to the low ₹4,811.00 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.2% against the Nifty 500's 9.2% over the same weeks: 2.0x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 16 weekly closes (31.2%) in its lower third (≤ ₹5,168.17) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-07-30 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹5,052.50 on 2026-11-23, 2.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 101.1% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹5,052.50 against the base's midpoint ₹5,346.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹5,052.50 against the 10-week average ₹5,155.35 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.7% from the pivot ₹5,475.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹5,475.00 is 6.9% below the left peak ₹5,882.50 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-30 | Right side of the W forming for 89 sessions; pivot ₹5,475.00 is 7.7% above the last close ₹5,082.50 | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk |
| Flat base | 2026-07-30 | Flat base forming for 89 sessions; pivot ₹5,882.50 is 15.7% above the last close ₹5,082.50 | no | clear uptrend, prior uptrend, flat depth |
| Base on top of base | 2026-11-09 | Second base forming for 19 sessions; pivot ₹5,475.00 is 7.7% above the last close ₹5,082.50 | no | clear uptrend, prior uptrend, second length, market new lows |
| Base on top of base | 2026-11-11 | Second base forming for 18 sessions; pivot ₹5,448.00 is 7.2% above the last close ₹5,082.50 | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-09-18 | Breakout on 2026-11-11 over the pivot ₹5,407.00 on volume +5.6% vs normal; last close ₹5,082.50, -6.0% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom, breakout volume |
| Cup with handle | 2026-09-18 | Breakout on 2026-11-03 over the pivot ₹5,166.00 on volume -12.3% vs normal; last close ₹5,082.50, -1.6% from the pivot | no | clear uptrend, prior uptrend, depth, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Cup with handle | 2026-02-11 | Breakout on 2026-07-30 over the pivot ₹5,789.00 on volume +94.4% vs normal; last close ₹5,082.50, -12.2% from the pivot — since fallen below the base's last low | no | rounded, handle length, upper half, above 10wk, no wedge |
| Cup with handle | 2026-05-29 | Breakout on 2026-07-30 over the pivot ₹5,735.50 on volume +94.4% vs normal; last close ₹5,082.50, -11.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length |
| Double bottom | 2026-02-11 | Breakout on 2026-07-30 over the pivot ₹5,789.00 on volume +94.4% vs normal; last close ₹5,082.50, -12.2% from the pivot — since fallen below the base's last low | no | second bottom, handle length, upper half, above 10wk, no wedge |
| Ascending base | 2026-02-27 | Breakout on 2026-07-30 over the pivot ₹5,789.00 on volume +94.4% vs normal; last close ₹5,082.50, -12.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | prior uptrend, three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
