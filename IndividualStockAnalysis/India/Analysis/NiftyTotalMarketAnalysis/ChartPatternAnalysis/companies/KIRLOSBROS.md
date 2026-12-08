# KIRLOSBROS — Kirloskar Brothers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 25 sessions; pivot ₹1,864.00 is 17.3% above the last close ₹1,589.20.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/KIRLOSBROS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -5.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,589.20 | ₹2,189.20 | ₹1,335.00 | 27.4% | ₹1,621.92 | ₹1,760.50 | 96,512 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,936.10 | 2026-09-29 | ₹1,936.10 |
| cup low −23% ₹1,500.00 | 2026-10-28 | ₹1,500.00 |
| Pivot | 2026-11-02 | ₹1,864.00 |
| Last close | 2026-12-07 | ₹1,589.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.6% under the year's high ₹2,189.20 (2026-06-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.0% from ₹1,335.00 (2026-03-30) to ₹1,936.10 (2026-09-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 16.0%, 3.7%, 6.9%, 3.5%, 3.2%, 2.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 27.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.5% from the left peak ₹1,936.10 (2026-09-29) to the low ₹1,500.00 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.5% against the Nifty 500's 3.8% over the same weeks: 6.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹1,645.37) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.3 months, 2026-09-29 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 25 sessions (5.0 weeks) from 2026-11-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,544.40 on 2026-11-30, 3.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 45.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,544.40 against the base's midpoint ₹1,718.05 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,544.40 against the 10-week average ₹1,636.63 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 17.1% from the pivot ₹1,864.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,864.00 is 3.7% below the left peak ₹1,936.10 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-29 | Right side of the W forming for 47 sessions; pivot ₹1,864.00 is 17.3% above the last close ₹1,589.20 | no | clear uptrend, vs market, base length, second bottom |
| Flat base | 2026-11-02 | Flat base forming for 25 sessions; pivot ₹1,864.00 is 17.3% above the last close ₹1,589.20 | no | clear uptrend, flat depth, sideways |
| Base on top of base | 2026-04-13 | Breakout on 2026-06-18 over the pivot ₹1,869.80 on volume +132.2% vs normal; last close ₹1,589.20, -15.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-04-13 | Breakout on 2026-06-16 over the pivot ₹1,783.00 on volume +157.0% vs normal; last close ₹1,589.20, -10.9% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Double bottom | 2025-12-16 | Breakout on 2026-04-13 over the pivot ₹1,672.00 on volume +193.5% vs normal; last close ₹1,589.20, -5.0% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, upper half, above 10wk, handle drop |
| Double bottom | 2026-02-06 | Breakout on 2026-04-13 over the pivot ₹1,600.00 on volume +193.5% vs normal; last close ₹1,589.20, -0.7% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
