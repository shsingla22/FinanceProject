# TRIVENI — Triveni Engineering & Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-04 over the pivot ₹256.84 on volume +472.0% vs normal; last close ₹270.69, +5.4% from the pivot.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/TRIVENI.png)

**The market around it.** It ranks 803 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +25.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹270.69 | ₹314.90 | ₹195.29 | 14.0% | ₹244.24 | ₹250.77 | 992,539 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹260.91 | 2026-10-14 | ₹260.91 |
| cup low −15% ₹222.22 | 2026-10-26 | ₹222.22 |
| Pivot | 2026-11-03 | ₹256.84 |
| Breakout | 2026-12-04 | ₹265.84 |
| Last close | 2026-12-07 | ₹270.69 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.1% under the year's high ₹314.90 (2026-08-20) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.6% from ₹195.29 (2026-01-21) to ₹260.91 (2026-10-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 13.4%, 6.9%, 9.8%, 6.3%, 16.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 39.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.8% from the left peak ₹260.91 (2026-10-14) to the low ₹222.22 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.8% against the Nifty 500's 3.8% over the same weeks: 3.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹235.12) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2026-10-14 to 2026-12-04 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹225.90 on 2026-11-23, 5.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 43.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹225.90 against the base's midpoint ₹241.56 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹225.90 against the 10-week average ₹237.99 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.0% from the pivot ₹256.84 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹256.84 is 1.6% below the left peak ₹260.91 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +472.0% against the 50-day average on 2026-12-04 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹265.84, +3.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-14 | Breakout on 2026-12-04 over the pivot ₹256.84 on volume +472.0% vs normal; last close ₹270.69, +5.4% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Ascending base | 2026-09-25 | Breakout on 2026-12-04 over the pivot ₹260.91 on volume +472.0% vs normal; last close ₹270.69, +3.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks |
| Ascending base | 2026-01-30 | Breakout on 2026-08-19 over the pivot ₹284.59 on volume +87.6% vs normal; last close ₹270.69, -4.9% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Cup with handle | 2026-04-23 | Breakout on 2026-07-01 over the pivot ₹261.68 on volume +746.5% vs normal; last close ₹270.69, +3.4% from the pivot | no | vs market, base length, shakeout |
| Base on top of base | 2026-04-23 | Breakout on 2026-07-01 over the pivot ₹267.52 on volume +746.5% vs normal; last close ₹270.69, +1.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Saucer with handle | 2025-05-28 | Breakout on 2026-04-23 over the pivot ₹258.05 on volume +147.2% vs normal; last close ₹270.69, +4.9% from the pivot | no | clear uptrend, saucer shallow, vs market, shakeout, upper half, above 10wk, no wedge |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-23 over the pivot ₹258.05 on volume +147.2% vs normal; last close ₹270.69, +4.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Cup with handle | 2025-12-29 | Breakout on 2026-02-10 over the pivot ₹239.05 on volume -25.8% vs normal; last close ₹270.69, +13.2% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2025-05-28 | Breakout on 2026-02-10 over the pivot ₹239.05 on volume -25.8% vs normal; last close ₹270.69, +13.2% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Cup with handle | 2025-09-02 | Breakout on 2025-12-22 over the pivot ₹233.09 on volume +131.0% vs normal; last close ₹270.69, +16.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, handle length, upper half, above 10wk |
| Flat base | 2025-07-22 | Breakout on 2025-12-22 over the pivot ₹234.93 on volume +131.0% vs normal; last close ₹270.69, +15.2% from the pivot | no | clear uptrend, prior uptrend |
| Base on top of base | 2025-11-12 | Breakout on 2025-12-22 over the pivot ₹233.05 on volume +131.0% vs normal; last close ₹270.69, +16.1% from the pivot | no | clear uptrend, prior uptrend, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
