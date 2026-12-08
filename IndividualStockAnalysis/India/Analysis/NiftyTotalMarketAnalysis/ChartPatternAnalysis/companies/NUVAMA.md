# NUVAMA — Nuvama Wealth Management Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹1,964.30 is 9.2% above the last close ₹1,799.00.** Does not qualify — fails vs market, rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/NUVAMA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +20.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,799.00 | ₹2,066.00 | ₹1,096.90 | 12.9% | ₹1,787.46 | ₹1,752.79 | 418,885 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,066.00 | 2026-07-24 | ₹2,066.00 |
| cup low −24% ₹1,578.60 | 2026-08-10 | ₹1,578.60 |
| Pivot | 2026-11-12 | ₹1,964.30 |
| Last close | 2026-12-07 | ₹1,799.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 88.3% from ₹1,096.90 (2026-03-23) to ₹2,066.00 (2026-07-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 12.4%, 7.6%, 7.0%, 6.7%, 6.5%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 46.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.6% from the left peak ₹2,066.00 (2026-07-24) to the low ₹1,578.60 (2026-08-10) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.6% against the Nifty 500's 0.5% over the same weeks: 49.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹1,741.07) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.5 months, 2026-07-24 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,747.20 on 2026-11-25, 4.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 47.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,747.20 against the base's midpoint ₹1,822.30 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,747.20 against the 10-week average ₹1,759.62 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.1% from the pivot ₹1,964.30 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,964.30 is 4.9% below the left peak ₹2,066.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-12 | Handle forming for 5 sessions; pivot ₹1,913.70 is 6.4% above the last close ₹1,799.00 | no | depth, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-07-24 | Right side of the W forming for 93 sessions; pivot ₹1,964.30 is 9.2% above the last close ₹1,799.00 | no | vs market, second bottom, upper half, above 10wk |
| Base on top of base | 2026-07-10 | Second base forming for 103 sessions; pivot ₹2,066.00 is 14.8% above the last close ₹1,799.00 | no | clear uptrend, short advance |
| Base on top of base | 2026-11-17 | Second base forming for 14 sessions; pivot ₹1,919.00 is 6.7% above the last close ₹1,799.00 | no | second length, market new lows |
| Ascending base | 2026-09-02 | Ascending base forming for 65 sessions; pivot ₹1,964.30 is 9.2% above the last close ₹1,799.00 (the same base also meets the flat base rules) | no | higher lows, market pullbacks |
| Double bottom | 2026-09-02 | Breakout on 2026-11-17 over the pivot ₹1,886.50 on volume -5.2% vs normal; last close ₹1,799.00, -4.6% from the pivot | no | base length, breakout volume |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹1,647.90 on volume +66.1% vs normal; last close ₹1,799.00, +9.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2025-06-30 | Breakout on 2026-05-08 over the pivot ₹1,531.00 on volume +1387.6% vs normal; last close ₹1,799.00, +17.5% from the pivot | no | vs market, base length |
| Double bottom | 2025-12-26 | Breakout on 2026-05-07 over the pivot ₹1,406.30 on volume +155.0% vs normal; last close ₹1,799.00, +27.9% from the pivot | no | clear uptrend, vs market, second bottom |
| Flat base | 2025-11-10 | Breakout on 2025-12-24 over the pivot ₹1,519.70 on volume +303.8% vs normal; last close ₹1,799.00, +18.4% from the pivot | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
