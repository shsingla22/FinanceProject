# NAVA — Nava Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹597.00 is 11.4% above the last close ₹535.70.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, above 10wk, handle drop.

![weekly chart with the general market](../charts/NAVA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +3.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹535.70 | ₹739.40 | ₹456.00 | 27.6% | ₹536.84 | ₹565.07 | 380,035 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹583.90 | 2026-10-07 | ₹583.90 |
| cup low −22% ₹456.00 | 2026-10-26 | ₹456.00 |
| Pivot | 2026-11-12 | ₹597.00 |
| Last close | 2026-12-07 | ₹535.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.0% under the year's high ₹739.40 (2026-05-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.4% from ₹501.65 (2025-11-25) to ₹583.90 (2026-10-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 6.9%, 11.7%, 10.5%, 5.4%, 4.6%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 52.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.9% from the left peak ₹583.90 (2026-10-07) to the low ₹456.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.9% against the Nifty 500's 3.8% over the same weeks: 5.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹498.63) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-07 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹520.95 on 2026-11-20, 5.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 77.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹520.95 against the base's midpoint ₹519.95 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹520.95 against the 10-week average ₹541.81 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.7% from the pivot ₹597.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹597.00 is -2.2% ABOVE the left peak ₹583.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-12 | Handle forming for 9 sessions; pivot ₹566.40 is 5.7% above the last close ₹535.70 | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹597.00 is 11.4% above the last close ₹535.70 | no | clear uptrend, flat length |
| Cup with handle | 2026-08-06 | Breakout on 2026-10-06 over the pivot ₹571.75 on volume +100.3% vs normal; last close ₹535.70, -6.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-08-06 | Breakout on 2026-10-06 over the pivot ₹571.75 on volume +100.3% vs normal; last close ₹535.70, -6.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, base length, upper half, above 10wk |
| Flat base | 2026-01-06 | Breakout on 2026-04-17 over the pivot ₹630.00 on volume +8249.2% vs normal; last close ₹535.70, -15.0% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2026-02-26 | Breakout on 2026-04-15 over the pivot ₹616.85 on volume +79.4% vs normal; last close ₹535.70, -13.2% from the pivot | no | clear uptrend, on top |
| Double bottom | 2026-01-06 | Breakout on 2026-04-13 over the pivot ₹605.45 on volume +142.7% vs normal; last close ₹535.70, -11.5% from the pivot | no | clear uptrend, vs market, second bottom |
| Double bottom | 2026-02-26 | Breakout on 2026-04-09 over the pivot ₹589.00 on volume +149.7% vs normal; last close ₹535.70, -9.0% from the pivot | no | clear uptrend, base length |
| Cup with handle | 2026-01-06 | Breakout on 2026-02-26 over the pivot ₹589.35 on volume +77.2% vs normal; last close ₹535.70, -9.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Base on top of base | 2025-12-19 | Breakout on 2026-01-06 over the pivot ₹589.00 on volume +861.7% vs normal; last close ₹535.70, -9.0% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |
| Cup with handle | 2025-11-03 | Breakout on 2025-12-19 over the pivot ₹574.20 on volume +14.4% vs normal; last close ₹535.70, -6.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
