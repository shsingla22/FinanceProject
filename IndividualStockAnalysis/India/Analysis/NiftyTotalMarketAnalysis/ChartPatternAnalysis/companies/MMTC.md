# MMTC — MMTC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 16 sessions; pivot ₹58.25 is 13.3% above the last close ₹51.39.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/MMTC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -13.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹51.39 | ₹78.35 | ₹49.41 | 34.4% | ₹52.78 | ₹60.47 | 2,855,090 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹61.00 | 2026-10-14 | ₹61.00 |
| cup low −19% ₹49.41 | 2026-10-23 | ₹49.41 |
| Pivot | 2026-11-13 | ₹58.25 |
| Last close | 2026-12-07 | ₹51.39 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.1% under the year's high ₹78.35 (2026-06-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.8% from ₹50.10 (2026-03-30) to ₹61.00 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 9.5%, 8.9%, 6.0%, 4.8%, 1.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 19.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.0% from the left peak ₹61.00 (2026-10-14) to the low ₹49.41 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.0% against the Nifty 500's 3.8% over the same weeks: 5.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹53.27) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-14 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹50.50 on 2026-11-25, 4.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 47.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹50.50 against the base's midpoint ₹55.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹50.50 against the 10-week average ₹53.94 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 13.3% from the pivot ₹58.25 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹58.25 is 4.5% below the left peak ₹61.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-14 | Right side of the W forming for 37 sessions; pivot ₹58.25 is 13.3% above the last close ₹51.39 | no | clear uptrend, prior uptrend, vs market, base length, second bottom |
| Flat base | 2026-10-14 | Flat base forming for 37 sessions; pivot ₹61.00 is 18.7% above the last close ₹51.39 | no | clear uptrend, prior uptrend, flat depth |
| Double bottom | 2025-05-30 | Breakout on 2026-06-16 over the pivot ₹72.70 on volume +1342.8% vs normal; last close ₹51.39, -29.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, middle |
| Base on top of base | 2026-04-17 | Breakout on 2026-06-16 over the pivot ₹72.19 on volume +1342.8% vs normal; last close ₹51.39, -28.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-04-17 | Breakout on 2026-06-04 over the pivot ₹67.44 on volume +475.8% vs normal; last close ₹51.39, -23.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-01-14 | Breakout on 2026-04-17 over the pivot ₹63.79 on volume +1723.8% vs normal; last close ₹51.39, -19.4% from the pivot | no | clear uptrend, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
