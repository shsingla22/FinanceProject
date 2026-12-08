# DABUR — Dabur India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹433.60 is 6.3% above the last close ₹408.00.** Does not qualify — fails clear uptrend, prior uptrend, shakeout, upper half.

![weekly chart with the general market](../charts/DABUR.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -20.8%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹408.00 | ₹534.00 | ₹354.30 | 23.6% | ₹388.35 | ₹404.98 | 2,467,129 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹456.00 | 2026-07-07 | ₹456.00 |
| cup low −22% ₹354.30 | 2026-10-27 | ₹354.30 |
| Pivot | 2026-11-25 | ₹433.60 |
| Last close | 2026-12-07 | ₹408.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.0% under the year's high ₹577.00 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.1% from ₹403.35 (2026-04-02) to ₹456.00 (2026-07-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 9.6%, 3.6%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 52.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.3% from the left peak ₹456.00 (2026-07-07) to the low ₹354.30 (2026-10-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.3% against the Nifty 500's 10.0% over the same weeks: 2.2x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 11 of the cup's 21 weekly closes (52.4%) in its lower third (≤ ₹388.20) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 5.0 months, 2026-07-07 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹404.40 on 2026-12-03, -0.7% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 99.0% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹404.40 against the base's midpoint ₹405.15 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹404.40 against the 10-week average ₹385.02 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.7% from the pivot ₹433.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹433.60 is 4.9% below the left peak ₹456.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-04 | Breakout on 2026-11-25 over the pivot ₹403.00 on volume +762.3% vs normal; last close ₹408.00, +1.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-09-23 | Breakout on 2026-11-04 over the pivot ₹392.90 on volume +92.0% vs normal; last close ₹408.00, +3.8% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom |
| Cup with handle | 2026-02-27 | Breakout on 2026-05-06 over the pivot ₹465.00 on volume +48.9% vs normal; last close ₹408.00, -12.3% from the pivot — since fallen below the base's last low | no | prior uptrend, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
