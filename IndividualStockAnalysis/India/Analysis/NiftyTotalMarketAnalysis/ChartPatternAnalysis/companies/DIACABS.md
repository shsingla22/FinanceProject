# DIACABS — Diamond Power Infrastructure Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹398.50 is 6.7% above the last close ₹373.55.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/DIACABS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +150.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹373.55 | ₹404.00 | ₹115.57 | 7.5% | ₹363.38 | ₹310.57 | 1,581,216 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹390.00 | 2026-10-12 | ₹390.00 |
| cup low −22% ₹303.10 | 2026-10-26 | ₹303.10 |
| Pivot | 2026-11-05 | ₹398.50 |
| Last close | 2026-12-07 | ₹373.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.5% under the year's high ₹404.00 (2026-09-16); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 237.5% from ₹115.57 (2026-02-02) to ₹390.00 (2026-10-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.7%; the stock's usual weekly range 9.4%); ranges 15.8%, 6.6%, 9.4%, 7.2%, 11.5%, 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 65.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08, 2026-12-04); 1 such down week(s) (2026-11-27) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.3% from the left peak ₹390.00 (2026-10-12) to the low ₹303.10 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.3% against the Nifty 500's 3.8% over the same weeks: 5.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹332.07) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-12 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹338.15 on 2026-12-01, 7.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 70.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹338.15 against the base's midpoint ₹346.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹338.15 against the 10-week average ₹356.84 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 15.1% from the pivot ₹398.50 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹398.50 is -2.2% ABOVE the left peak ₹390.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 22 sessions; pivot ₹398.50 is 6.7% above the last close ₹373.55 | no | flat length, flat depth |
| High tight flag | 2026-08-12 | Breakout on 2026-09-15 over the pivot ₹379.00 on volume -68.3% vs normal; last close ₹373.55, -1.4% from the pivot (the same base also meets the flat base rules) | no | pole gain, pole weeks, breakout volume |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-06 over the pivot ₹171.90 on volume +200.2% vs normal; last close ₹373.55, +117.3% from the pivot | no | clear uptrend, second length, market new lows |
| Flat base | 2026-02-26 | Breakout on 2026-04-16 over the pivot ₹146.00 on volume +121.2% vs normal; last close ₹373.55, +155.9% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
