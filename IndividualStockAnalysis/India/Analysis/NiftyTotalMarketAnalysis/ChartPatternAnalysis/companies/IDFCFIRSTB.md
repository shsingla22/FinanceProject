# IDFCFIRSTB — IDFC First Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹88.99 is 6.0% above the last close ₹83.98.** Does not qualify — fails vs market, rounded, base length.

![weekly chart with the general market](../charts/IDFCFIRSTB.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +4.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹83.98 | ₹89.61 | ₹58.08 | 6.3% | ₹80.31 | ₹80.68 | 24,308,631 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹89.61 | 2026-09-23 | ₹89.61 |
| cup low −22% ₹69.52 | 2026-10-26 | ₹69.52 |
| Pivot | 2026-11-27 | ₹88.99 |
| Last close | 2026-12-07 | ₹83.98 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 54.3% from ₹58.08 (2026-04-02) to ₹89.61 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 7.1%, 9.2%, 4.4%, 5.5%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.4% from the left peak ₹89.61 (2026-09-23) to the low ₹69.52 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.4% against the Nifty 500's 6.6% over the same weeks: 3.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 8 weekly closes (25.0%) in its lower third (≤ ₹76.22) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-23 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-11-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹82.62 on 2026-12-07, 4.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 108.0% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹82.62 against the base's midpoint ₹79.56 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹82.62 against the 10-week average ₹80.31 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.2% from the pivot ₹88.99 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹88.99 is 0.7% below the left peak ₹89.61 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-22 | Breakout on 2026-07-20 over the pivot ₹81.77 on volume +1.4% vs normal; last close ₹83.98, +2.7% from the pivot | no | second length, market new lows, breakout volume |
| Cup with handle | 2026-01-02 | Breakout on 2026-06-22 over the pivot ₹79.09 on volume +74.2% vs normal; last close ₹83.98, +6.2% from the pivot | no | rounded, shakeout, no wedge |
| Base on top of base | 2025-10-31 | Breakout on 2025-12-15 over the pivot ₹82.82 on volume +70.2% vs normal; last close ₹83.98, +1.4% from the pivot (the same base also meets the flat base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
