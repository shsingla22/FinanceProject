# JAYNECOIND — Jayaswal Neco Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 35 sessions; pivot ₹103.90 is 9.1% above the last close ₹95.26.** Does not qualify — fails clear uptrend, vs market, handle length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/JAYNECOIND.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +34.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹95.26 | ₹117.00 | ₹64.40 | 18.6% | ₹91.83 | ₹92.02 | 3,340,006 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹105.17 | 2026-08-25 | ₹105.17 |
| cup low −19% ₹85.22 | 2026-09-04 | ₹85.22 |
| Pivot | 2026-10-16 | ₹103.90 |
| Last close | 2026-12-07 | ₹95.26 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.1% under the year's high ₹117.00 (2026-05-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 84.1% from ₹57.12 (2025-09-01) to ₹105.17 (2026-08-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.8%; the stock's usual weekly range 9.6%); ranges 7.6%, 3.9%, 5.3%, 6.7%, 7.7%, 2.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 33.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 1 such down week(s) (2026-09-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.0% from the left peak ₹105.17 (2026-08-25) to the low ₹85.22 (2026-09-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.0% against the Nifty 500's 1.6% over the same weeks: 11.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 6 weekly closes (83.3%) in its lower third (≤ ₹91.87) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-25 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 35 sessions (7.0 weeks) from 2026-10-16 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹86.21 on 2026-10-23, 6.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 28.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹86.21 against the base's midpoint ₹95.19 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹86.21 against the 10-week average ₹92.78 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 17.0% from the pivot ₹103.90 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹103.90 is 1.2% below the left peak ₹105.17 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-25 | Right side of the W forming for 71 sessions; pivot ₹103.90 is 9.1% above the last close ₹95.26 | no | clear uptrend, vs market, second bottom |
| Base on top of base | 2026-08-24 | Second base forming for 72 sessions; pivot ₹105.17 is 10.4% above the last close ₹95.26 (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Flat base | 2026-07-13 | Breakout on 2026-08-21 over the pivot ₹95.99 on volume +279.3% vs normal; last close ₹95.26, -0.8% from the pivot | no | clear uptrend |
| Double bottom | 2026-01-05 | Breakout on 2026-04-13 over the pivot ₹84.17 on volume +287.9% vs normal; last close ₹95.26, +13.2% from the pivot | no | vs market |
| Flat base | 2026-02-19 | Breakout on 2026-04-13 over the pivot ₹84.17 on volume +287.9% vs normal; last close ₹95.26, +13.2% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-02-19 | Breakout on 2026-04-02 over the pivot ₹77.16 on volume +48.5% vs normal; last close ₹95.26, +23.5% from the pivot | no | clear uptrend, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
