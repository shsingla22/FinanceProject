# SCI — Shipping Corporation of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹282.67 is 13.8% above the last close ₹248.48.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/SCI.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +8.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹248.48 | ₹368.75 | ₹195.55 | 32.6% | ₹259.03 | ₹281.29 | 2,735,810 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹293.80 | 2026-10-06 | ₹293.80 |
| cup low −21% ₹233.45 | 2026-10-23 | ₹233.45 |
| Pivot | 2026-11-05 | ₹282.67 |
| Last close | 2026-12-07 | ₹248.48 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.3% under the year's high ₹368.75 (2026-05-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.2% from ₹195.55 (2026-01-27) to ₹293.80 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 15.5%, 6.8%, 8.4%, 4.6%, 4.0%, 1.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 59.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.5% from the left peak ₹293.80 (2026-10-06) to the low ₹233.45 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.5% against the Nifty 500's 3.8% over the same weeks: 5.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹253.57) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-06 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹246.21 on 2026-11-20, 4.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 39.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹246.21 against the base's midpoint ₹263.62 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹246.21 against the 10-week average ₹265.54 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.9% from the pivot ₹282.67 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹282.67 is 3.8% below the left peak ₹293.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 22 sessions; pivot ₹282.67 is 13.8% above the last close ₹248.48 | no | clear uptrend, flat length |
| Double bottom | 2026-06-24 | Breakout on 2026-08-04 over the pivot ₹296.00 on volume +90.2% vs normal; last close ₹248.48, -16.1% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-08 over the pivot ₹328.80 on volume +284.1% vs normal; last close ₹248.48, -24.4% from the pivot — since fallen below the base's last low | no | short advance, second length, market new lows |
| Double bottom | 2026-02-12 | Breakout on 2026-04-16 over the pivot ₹258.00 on volume +502.0% vs normal; last close ₹248.48, -3.7% from the pivot | no | base length, second bottom |
| Base on top of base | 2026-02-12 | Breakout on 2026-04-16 over the pivot ₹280.38 on volume +502.0% vs normal; last close ₹248.48, -11.4% from the pivot | no | clear uptrend |
| Cup with handle | 2026-01-05 | Breakout on 2026-02-09 over the pivot ₹234.98 on volume +2508.9% vs normal; last close ₹248.48, +5.7% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Flat base | 2026-01-05 | Breakout on 2026-02-09 over the pivot ₹237.50 on volume +2508.9% vs normal; last close ₹248.48, +4.6% from the pivot | no | clear uptrend, flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
