# KPIL — Kalpataru Projects International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 15 sessions; pivot ₹1,399.90 is 5.5% above the last close ₹1,327.50.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/KPIL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +12.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,327.50 | ₹1,490.00 | ₹1,007.10 | 10.9% | ₹1,339.33 | ₹1,349.06 | 165,162 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,490.00 | 2026-10-06 | ₹1,490.00 |
| cup low −16% ₹1,251.90 | 2026-10-23 | ₹1,251.90 |
| Pivot | 2026-11-16 | ₹1,399.90 |
| Last close | 2026-12-07 | ₹1,327.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 47.9% from ₹1,007.10 (2026-03-23) to ₹1,490.00 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 6.5%, 3.6%, 7.0%, 4.4%, 4.6%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 53.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.0% from the left peak ₹1,490.00 (2026-10-06) to the low ₹1,251.90 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.0% against the Nifty 500's 3.8% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹1,331.27) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-06 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,277.30 on 2026-11-25, 2.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 44.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,277.30 against the base's midpoint ₹1,370.95 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,277.30 against the 10-week average ₹1,348.57 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.8% from the pivot ₹1,399.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,399.90 is 6.0% below the left peak ₹1,490.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-06 | Right side of the W forming for 43 sessions; pivot ₹1,348.00 is 1.5% above the last close ₹1,327.50 | no | vs market, base length, second bottom, upper half, above 10wk |
| Base on top of base | 2026-06-22 | Second base forming for 116 sessions; pivot ₹1,490.00 is 12.2% above the last close ₹1,327.50 (the same base also meets the flat base rules) | no | clear uptrend |
| Flat base | 2026-05-08 | Breakout on 2026-06-16 over the pivot ₹1,335.00 on volume +1286.0% vs normal; last close ₹1,327.50, -0.6% from the pivot | no | clear uptrend |
| Base on top of base | 2026-02-27 | Breakout on 2026-04-22 over the pivot ₹1,262.00 on volume -22.9% vs normal; last close ₹1,327.50, +5.2% from the pivot | no | on top, breakout volume |
| Double bottom | 2025-11-06 | Breakout on 2026-02-27 over the pivot ₹1,227.20 on volume +141.4% vs normal; last close ₹1,327.50, +8.2% from the pivot | no | vs market, second bottom, handle length, upper half, above 10wk, handle drop |
| Cup with handle | 2026-01-01 | Breakout on 2026-02-23 over the pivot ₹1,174.50 on volume +167.1% vs normal; last close ₹1,327.50, +13.0% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-01-01 | Breakout on 2026-02-23 over the pivot ₹1,144.70 on volume +167.1% vs normal; last close ₹1,327.50, +16.0% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
