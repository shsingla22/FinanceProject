# DMART — Avenue Supermarts Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹3,619.00 is 3.0% above the last close ₹3,512.00.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, no wedge.

![weekly chart with the general market](../charts/DMART.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -11.4%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,512.00 | ₹4,644.00 | ₹3,102.30 | 24.4% | ₹3,420.29 | ₹3,787.09 | 625,678 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹3,880.00 | 2026-10-01 | ₹3,880.00 |
| cup low −20% ₹3,102.30 | 2026-10-23 | ₹3,102.30 |
| Pivot | 2026-12-01 | ₹3,619.00 |
| Last close | 2026-12-07 | ₹3,512.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.4% under the year's high ₹4,754.60 (2025-09-24) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.9% from ₹3,529.00 (2026-02-01) to ₹3,880.00 (2026-10-01) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 2.9%, 5.8%, 3.4%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 88.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.0% from the left peak ₹3,880.00 (2026-10-01) to the low ₹3,102.30 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.0% against the Nifty 500's 3.8% over the same weeks: 5.3x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 8 weekly closes (37.5%) in its lower third (≤ ₹3,361.53) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-10-01 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,498.00 on 2026-12-03, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 34.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,498.00 against the base's midpoint ₹3,491.15 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,498.00 against the 10-week average ₹3,449.71 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 3.3% from the pivot ₹3,619.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,619.00 is 6.7% below the left peak ₹3,880.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-09-04 | Breakout on 2026-04-17 over the pivot ₹4,562.60 on volume +119.9% vs normal; last close ₹3,512.00, -23.0% from the pivot — since fallen below the base's last low | no | saucer shallow, vs market |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-01 over the pivot ₹4,056.00 on volume +505.7% vs normal; last close ₹3,512.00, -13.4% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend |
| Flat base | 2026-01-12 | Breakout on 2026-02-05 over the pivot ₹3,918.60 on volume +91.1% vs normal; last close ₹3,512.00, -10.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
