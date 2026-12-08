# VMART — V-Mart Retail Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-02 over the pivot ₹805.00 on volume +92.7% vs normal; last close ₹793.25, -1.5% from the pivot.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, above 10wk.

![weekly chart with the general market](../charts/VMART.png)

**The market around it.** It ranks 762 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +0.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹793.25 | ₹868.90 | ₹457.90 | 8.7% | ₹779.62 | ₹769.60 | 78,762 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹847.70 | 2026-10-09 | ₹847.70 |
| cup low −19% ₹683.30 | 2026-11-04 | ₹683.30 |
| Pivot | 2026-11-16 | ₹805.00 |
| Breakout | 2026-12-02 | ₹816.10 |
| Last close | 2026-12-07 | ₹793.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.5% under the year's high ₹888.00 (2025-10-14); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 85.1% from ₹457.90 (2026-03-30) to ₹847.70 (2026-10-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 15.0%, 5.0%, 7.2%, 5.2%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 68.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.4% from the left peak ₹847.70 (2026-10-09) to the low ₹683.30 (2026-11-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.4% against the Nifty 500's 3.8% over the same weeks: 5.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 5 weekly closes (0.0%) in its lower third (≤ ₹738.10) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-09 to 2026-12-02 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹754.10 on 2026-11-23, -0.5% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 34.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹754.10 against the base's midpoint ₹765.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹754.10 against the 10-week average ₹768.40 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.3% from the pivot ₹805.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹805.00 is 5.0% below the left peak ₹847.70 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +92.7% against the 50-day average on 2026-12-02 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹816.10, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-11-13 | Breakout on 2026-08-21 over the pivot ₹824.45 on volume +265.5% vs normal; last close ₹793.25, -3.8% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, handle length, above 10wk, no wedge, handle drop |
| Base on top of base | 2026-06-19 | Breakout on 2026-08-21 over the pivot ₹824.45 on volume +265.5% vs normal; last close ₹793.25, -3.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-12 over the pivot ₹708.65 on volume -93.9% vs normal; last close ₹793.25, +11.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-07 over the pivot ₹661.00 on volume -69.3% vs normal; last close ₹793.25, +20.0% from the pivot | no | clear uptrend, prior uptrend, shakeout, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
