# LICI — Life Insurance Corporation of India

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹419.90 is 2.7% above the last close ₹408.90.** Does not qualify — fails prior uptrend, depth, rounded, shakeout, upper half.

![weekly chart with the general market](../charts/LICI.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -7.3%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹408.90 | ₹454.00 | ₹360.75 | 9.9% | ₹398.29 | ₹409.86 | 11,468,011 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹428.15 | 2026-08-25 | ₹428.15 |
| cup low −12% ₹377.10 | 2026-10-23 | ₹377.10 |
| Pivot | 2026-12-01 | ₹419.90 |
| Last close | 2026-12-07 | ₹408.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.6% under the year's high ₹468.48 (2025-11-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.7% from ₹360.75 (2026-04-02) to ₹428.15 (2026-08-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 8.3%, 4.0%, 4.5%, 2.9%, 4.7%, 1.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 57.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.9% from the left peak ₹428.15 (2026-08-25) to the low ₹377.10 (2026-10-23) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.9% against the Nifty 500's 9.2% over the same weeks: 1.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 11 weekly closes (27.3%) in its lower third (≤ ₹394.12) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-25 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹401.00 on 2026-12-03, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 31.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹401.00 against the base's midpoint ₹402.62 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹401.00 against the 10-week average ₹396.49 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.5% from the pivot ₹419.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹419.90 is 1.9% below the left peak ₹428.15 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-19 | Right side of the W forming for 117 sessions; pivot ₹428.15 is 4.7% above the last close ₹408.90 | no | clear uptrend, prior uptrend, vs market |
| Base on top of base | 2026-06-19 | Second base forming for 117 sessions; pivot ₹450.20 is 10.1% above the last close ₹408.90 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Base on top of base | 2026-08-20 | Second base forming for 74 sessions; pivot ₹428.15 is 4.7% above the last close ₹408.90 | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-11-04 | Second base forming for 23 sessions; pivot ₹419.90 is 2.7% above the last close ₹408.90 | no | prior uptrend, market new lows |
| Double bottom | 2026-08-25 | Breakout on 2026-11-04 over the pivot ₹401.90 on volume -14.7% vs normal; last close ₹408.90, +1.7% from the pivot | no | prior uptrend, depth, base length, upper half, above 10wk, breakout volume |
| Cup with handle | 2026-07-17 | Breakout on 2026-08-20 over the pivot ₹417.00 on volume +122.4% vs normal; last close ₹408.90, -1.9% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk |
| Cup with handle | 2026-02-09 | Breakout on 2026-06-18 over the pivot ₹428.55 on volume +152.9% vs normal; last close ₹408.90, -4.6% from the pivot | no | clear uptrend, prior uptrend, upper half, above 10wk |
| Flat base | 2026-04-16 | Breakout on 2026-06-18 over the pivot ₹428.55 on volume +152.9% vs normal; last close ₹408.90, -4.6% from the pivot | no | clear uptrend, prior uptrend |
| Flat base | 2026-01-05 | Breakout on 2026-02-06 over the pivot ₹431.80 on volume +1547.5% vs normal; last close ₹408.90, -5.3% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
