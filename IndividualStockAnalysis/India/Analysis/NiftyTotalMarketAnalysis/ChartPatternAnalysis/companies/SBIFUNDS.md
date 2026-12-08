# SBIFUNDS — SBI FUNDS MANAGEMENT LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 8 sessions; pivot ₹538.50 is 4.6% above the last close ₹514.80.** Does not qualify — fails vs market, rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/SBIFUNDS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 101). Its size segment is the Nifty Midcap 150. Over the last year: the stock -15.6%, Nifty 500 +3.8%, Nifty Midcap 150 -1.6%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹514.80 | ₹624.95 | ₹433.65 | 17.6% | ₹504.96 | — | 1,519,806 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹579.00 | 2026-08-31 | ₹579.00 |
| cup low −25% ₹433.65 | 2026-10-26 | ₹433.65 |
| Pivot | 2026-11-26 | ₹538.50 |
| Last close | 2026-12-07 | ₹514.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 29 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 29 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 121.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 25.1% from the left peak ₹579.00 (2026-08-31) to the low ₹433.65 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 25.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.1% against the Nifty 500's 8.6% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 10 weekly closes (20.0%) in its lower third (≤ ₹482.10) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.2 months, 2026-08-31 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-11-26 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹497.30 on 2026-12-02, 2.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 41.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹497.30 against the base's midpoint ₹506.32 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹497.30 against the 10-week average ₹502.27 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.7% from the pivot ₹538.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹538.50 is 7.0% below the left peak ₹579.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
