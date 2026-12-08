# SUBROS — Subros Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 13 sessions; pivot ₹715.00 is 13.2% above the last close ₹631.45.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, shakeout, upper half.

![weekly chart with the general market](../charts/SUBROS.png)

**The market around it.** It ranks 863 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -26.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹631.45 | ₹921.00 | ₹572.10 | 31.4% | ₹628.54 | ₹713.87 | 241,039 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹742.00 | 2026-09-23 | ₹742.00 |
| cup low −23% ₹572.10 | 2026-11-02 | ₹572.10 |
| Pivot | 2026-11-18 | ₹715.00 |
| Last close | 2026-12-07 | ₹631.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 38.9% under the year's high ₹1,213.70 (2025-09-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.3% from ₹622.10 (2026-03-30) to ₹742.00 (2026-09-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 19.3%, 5.8%, 6.4%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 15.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.9% from the left peak ₹742.00 (2026-09-23) to the low ₹572.10 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.9% against the Nifty 500's 6.6% over the same weeks: 3.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 9 weekly closes (44.4%) in its lower third (≤ ₹628.73) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-23 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹629.90 on 2026-12-07, -1.6% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 48.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹629.90 against the base's midpoint ₹657.05 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹629.90 against the 10-week average ₹628.54 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.9% from the pivot ₹715.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹715.00 is 3.6% below the left peak ₹742.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-18 | Right side of the W forming for 13 sessions; pivot ₹674.75 is 6.9% above the last close ₹631.45 | no | clear uptrend, prior uptrend, depth, vs market, base length |
| Double bottom | 2026-06-23 | Breakout on 2026-08-05 over the pivot ₹829.00 on volume -76.3% vs normal; last close ₹631.45, -23.8% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-22 over the pivot ₹757.85 on volume +18374.3% vs normal; last close ₹631.45, -16.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-22 over the pivot ₹819.00 on volume +18374.3% vs normal; last close ₹631.45, -22.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-07 over the pivot ₹799.90 on volume +91.9% vs normal; last close ₹631.45, -21.1% from the pivot — since fallen below the base's last low | no | clear uptrend, shakeout |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
