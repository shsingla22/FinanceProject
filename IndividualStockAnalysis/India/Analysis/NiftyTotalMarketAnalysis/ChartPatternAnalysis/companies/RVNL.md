# RVNL — Rail Vikas Nigam Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹220.32 is 18.4% above the last close ₹186.10.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/RVNL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -42.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹186.10 | ₹400.70 | ₹177.86 | 53.6% | ₹189.85 | ₹214.95 | 6,905,513 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹236.76 | 2026-08-07 | ₹236.76 |
| cup low −25% ₹177.86 | 2026-10-26 | ₹177.86 |
| Pivot | 2026-11-11 | ₹220.32 |
| Last close | 2026-12-07 | ₹186.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.9% under the year's high ₹400.70 (2025-12-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 7.5% from ₹220.16 (2026-07-28) to ₹236.76 (2026-08-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 14.3%, 6.6%, 6.3%, 5.8%, 1.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 51.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.9% from the left peak ₹236.76 (2026-08-07) to the low ₹177.86 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.9% against the Nifty 500's 9.8% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 15 weekly closes (33.3%) in its lower third (≤ ₹197.49) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.0 months, 2026-08-07 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹184.00 on 2026-11-25, 7.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 98.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹184.00 against the base's midpoint ₹207.31 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹184.00 against the 10-week average ₹192.49 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 16.5% from the pivot ₹220.32 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹220.32 is 6.9% below the left peak ₹236.76 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-07 | Right side of the W forming for 83 sessions; pivot ₹220.32 is 18.4% above the last close ₹186.10 | no | clear uptrend, prior uptrend, second bottom, upper half, above 10wk, handle drop |
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹220.32 is 18.4% above the last close ₹186.10 | no | clear uptrend, prior uptrend, flat length, flat depth |
| Flat base | 2025-09-17 | Breakout on 2025-12-26 over the pivot ₹369.85 on volume +2215.5% vs normal; last close ₹186.10, -49.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, sideways |
| Double bottom | 2025-09-17 | Breakout on 2025-12-23 over the pivot ₹335.65 on volume +440.6% vs normal; last close ₹186.10, -44.6% from the pivot | no | clear uptrend, prior uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
