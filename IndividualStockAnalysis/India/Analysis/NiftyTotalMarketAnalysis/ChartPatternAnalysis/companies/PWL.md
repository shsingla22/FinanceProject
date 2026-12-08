# PWL — Physicswallah Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹141.97 is 2.7% above the last close ₹138.29.** Does not qualify — fails clear uptrend, vs market, rounded, base length, shakeout.

![weekly chart with the general market](../charts/PWL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +2.7%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹138.29 | ₹159.43 | ₹77.72 | 13.3% | ₹133.33 | ₹127.21 | 10,384,687 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹144.90 | 2026-10-09 | ₹144.90 |
| cup low −19% ₹117.42 | 2026-10-23 | ₹117.42 |
| Pivot | 2026-12-01 | ₹141.97 |
| Last close | 2026-12-07 | ₹138.29 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.6% under the year's high ₹161.99 (2025-11-18) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 86.4% from ₹77.72 (2026-03-04) to ₹144.90 (2026-10-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.6%; the stock's usual weekly range 11.0%); ranges 10.2%, 7.1%, 9.7%, 7.8%, 7.5%, 1.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 43.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.0% from the left peak ₹144.90 (2026-10-09) to the low ₹117.42 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.0% against the Nifty 500's 3.8% over the same weeks: 5.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹126.58) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.9 months, 2026-10-09 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹134.40 on 2026-12-03, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹134.40 against the base's midpoint ₹131.16 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹134.40 against the 10-week average ₹131.44 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.3% from the pivot ₹141.97 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹141.97 is 2.0% below the left peak ₹144.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-09 | Flat base forming for 40 sessions; pivot ₹144.90 is 4.8% above the last close ₹138.29 | no | clear uptrend, flat depth |
| Base on top of base | 2026-09-11 | Breakout on 2026-10-08 over the pivot ₹140.20 on volume +10.6% vs normal; last close ₹138.29, -1.4% from the pivot | no | clear uptrend, on top, second length, breakout volume |
| Flat base | 2026-08-07 | Breakout on 2026-09-11 over the pivot ₹133.50 on volume +186.6% vs normal; last close ₹138.29, +3.6% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
