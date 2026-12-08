# ADANIGREEN — Adani Green Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹1,479.00 is 22.7% above the last close ₹1,205.00.** Does not qualify — fails vs market, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/ADANIGREEN.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +15.9%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,205.00 | ₹1,631.50 | ₹765.00 | 26.1% | ₹1,302.92 | ₹1,371.09 | 3,077,418 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,631.50 | 2026-07-14 | ₹1,631.50 |
| cup low −28% ₹1,171.00 | 2026-10-23 | ₹1,171.00 |
| Pivot | 2026-11-11 | ₹1,479.00 |
| Last close | 2026-12-07 | ₹1,205.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 113.3% from ₹765.00 (2026-01-23) to ₹1,631.50 (2026-07-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 5.9%, 4.4%, 10.1%, 13.5%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 50.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.2% from the left peak ₹1,631.50 (2026-07-14) to the low ₹1,171.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.2% against the Nifty 500's 10.0% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 10 of the cup's 18 weekly closes (55.6%) in its lower third (≤ ₹1,324.50) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.8 months, 2026-07-14 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,190.00 on 2026-12-07, 14.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 116.4% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,190.00 against the base's midpoint ₹1,401.25 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,190.00 against the 10-week average ₹1,302.92 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 19.5% from the pivot ₹1,479.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,479.00 is 9.3% below the left peak ₹1,631.50 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-14 | Right side of the W forming for 101 sessions; pivot ₹1,479.00 is 22.7% above the last close ₹1,205.00 | no | vs market, second bottom |
| Base on top of base | 2026-11-09 | Second base forming for 19 sessions; pivot ₹1,479.00 is 22.7% above the last close ₹1,205.00 (the same base also meets the flat base rules) | no | clear uptrend, on top, second length, market new lows |
| Flat base | 2026-10-07 | Breakout on 2026-11-04 over the pivot ₹1,377.80 on volume +20.4% vs normal; last close ₹1,205.00, -12.5% from the pivot | no | clear uptrend, flat length, flat depth, breakout volume |
| Cup with handle | 2025-12-15 | Breakout on 2026-04-08 over the pivot ₹1,019.95 on volume +275.4% vs normal; last close ₹1,205.00, +18.1% from the pivot | no | clear uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
