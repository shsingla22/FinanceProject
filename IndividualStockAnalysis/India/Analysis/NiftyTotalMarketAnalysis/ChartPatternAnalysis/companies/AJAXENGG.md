# AJAXENGG — AJAX ENGINEERING LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 12 sessions; pivot ₹635.00 is 6.3% above the last close ₹597.55.** Does not qualify — fails clear uptrend, vs market, rounded, base length.

![weekly chart with the general market](../charts/AJAXENGG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 708). Its size segment is the Nifty Microcap 250. Over the last year: the stock -4.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹597.55 | ₹640.00 | ₹394.80 | 6.6% | ₹574.47 | ₹572.59 | 114,370 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹619.90 | 2026-09-25 | ₹619.90 |
| cup low −16% ₹523.75 | 2026-10-27 | ₹523.75 |
| Pivot | 2026-11-19 | ₹635.00 |
| Last close | 2026-12-07 | ₹597.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.1% under the year's high ₹697.55 (2025-09-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.0% from ₹394.80 (2026-03-30) to ₹619.90 (2026-09-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.5%; the stock's usual weekly range 7.6%); ranges 9.8%, 5.6%, 10.7%, 6.9%, 4.4%, 3.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 28.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.5% from the left peak ₹619.90 (2026-09-25) to the low ₹523.75 (2026-10-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.5% against the Nifty 500's 5.2% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹555.80) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.4 months, 2026-09-25 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹581.90 on 2026-12-04, 3.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 20.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹581.90 against the base's midpoint ₹571.83 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹581.90 against the 10-week average ₹573.36 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.4% from the pivot ₹635.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹635.00 is -2.4% ABOVE the left peak ₹619.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-14 | Second base forming for 101 sessions; pivot ₹635.00 is 6.3% above the last close ₹597.55 (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, on top |
| Double bottom | 2026-07-14 | Breakout on 2026-11-18 over the pivot ₹619.90 on volume +582.8% vs normal; last close ₹597.55, -3.6% from the pivot | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| Saucer with handle | 2025-11-17 | Breakout on 2026-07-14 over the pivot ₹605.95 on volume +250.8% vs normal; last close ₹597.55, -1.4% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, rounded, vs market, handle length, upper half, above 10wk, handle drop |
| Flat base | 2026-05-27 | Breakout on 2026-07-14 over the pivot ₹605.95 on volume +250.8% vs normal; last close ₹597.55, -1.4% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
