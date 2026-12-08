# GPIL — Godawari Power & Ispat Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 12 sessions; pivot ₹235.05 is 8.8% above the last close ₹216.09.** Does not qualify — fails clear uptrend, vs market, rounded, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/GPIL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -9.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹216.09 | ₹320.00 | ₹189.15 | 32.5% | ₹210.68 | ₹237.95 | 1,297,580 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹256.00 | 2026-08-18 | ₹256.00 |
| cup low −26% ₹189.15 | 2026-10-23 | ₹189.15 |
| Pivot | 2026-11-19 | ₹235.05 |
| Last close | 2026-12-07 | ₹216.09 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.0% under the year's high ₹320.00 (2026-05-20) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 37.6% from ₹186.00 (2025-08-11) to ₹256.00 (2026-08-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 12.1%, 8.0%, 6.4%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 50.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.1% from the left peak ₹256.00 (2026-08-18) to the low ₹189.15 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.1% against the Nifty 500's 9.2% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 14 weekly closes (21.4%) in its lower third (≤ ₹211.43) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.6 months, 2026-08-18 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹205.60 on 2026-12-02, 4.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 45.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹205.60 against the base's midpoint ₹222.57 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹205.60 against the 10-week average ₹209.61 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.5% from the pivot ₹235.05 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹235.05 is 8.2% below the left peak ₹256.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-19 | Second base forming for 12 sessions; pivot ₹235.05 is 8.8% above the last close ₹216.09 | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-09-09 | Breakout on 2026-11-19 over the pivot ₹225.00 on volume +281.6% vs normal; last close ₹216.09, -4.0% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk |
| Flat base | 2026-01-05 | Breakout on 2026-04-07 over the pivot ₹284.55 on volume +138.7% vs normal; last close ₹216.09, -24.1% from the pivot — since fallen below the base's last low | no | flat depth |
| Cup with handle | 2026-02-18 | Breakout on 2026-03-25 over the pivot ₹268.00 on volume +206.7% vs normal; last close ₹216.09, -19.4% from the pivot — since fallen below the base's last low | no | rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-01-05 | Breakout on 2026-03-25 over the pivot ₹268.00 on volume +206.7% vs normal; last close ₹216.09, -19.4% from the pivot — since fallen below the base's last low | no | vs market, base length, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
