# DODLA — DODLA DAIRY LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-07 over the pivot ₹1,105.95 on volume +103.7% vs normal; last close ₹1,123.50, +1.6% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, shakeout.

![weekly chart with the general market](../charts/DODLA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 751). It ranks 751 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -10.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,123.50 | ₹1,286.50 | ₹923.70 | 12.7% | ₹1,009.25 | ₹1,057.53 | 145,212 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,113.00 | 2026-10-15 | ₹1,113.00 |
| cup low −17% ₹923.70 | 2026-10-19 | ₹923.70 |
| Pivot | 2026-11-27 | ₹1,105.95 |
| Breakout | 2026-12-07 | ₹1,123.50 |
| Last close | 2026-12-07 | ₹1,123.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.2% under the year's high ₹1,377.10 (2025-10-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.4% from ₹964.10 (2026-03-16) to ₹1,113.00 (2026-10-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 6.6%, 7.0%, 5.6%, 4.0%, 13.7%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 9.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 1 such down week(s) (2026-10-23) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.0% from the left peak ₹1,113.00 (2026-10-15) to the low ₹923.70 (2026-10-19) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.0% against the Nifty 500's 1.0% over the same weeks: 16.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹986.80) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2026-10-15 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,021.20 on 2026-11-30, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 164.5% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,021.20 against the base's midpoint ₹1,018.35 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,021.20 against the 10-week average ₹998.34 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.7% from the pivot ₹1,105.95 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,105.95 is 0.6% below the left peak ₹1,113.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +103.7% against the 50-day average on 2026-12-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,123.50, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-15 | Breakout on 2026-12-07 over the pivot ₹1,113.00 on volume +103.7% vs normal; last close ₹1,123.50, +0.9% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Cup with handle | 2026-07-06 | Breakout on 2026-08-20 over the pivot ₹1,137.00 on volume +108.0% vs normal; last close ₹1,123.50, -1.2% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-07-06 | Breakout on 2026-08-20 over the pivot ₹1,137.00 on volume +108.0% vs normal; last close ₹1,123.50, -1.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-02-10 | Breakout on 2026-07-06 over the pivot ₹1,153.90 on volume +90.8% vs normal; last close ₹1,123.50, -2.6% from the pivot | no | clear uptrend, handle length, upper half, above 10wk, no wedge, handle drop |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-22 over the pivot ₹1,131.90 on volume -40.1% vs normal; last close ₹1,123.50, -0.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Cup with handle | 2026-01-01 | Breakout on 2026-02-10 over the pivot ₹1,223.90 on volume -46.0% vs normal; last close ₹1,123.50, -8.2% from the pivot — since fallen below the base's last low | no | clear uptrend, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-01-01 | Breakout on 2026-02-10 over the pivot ₹1,227.60 on volume -46.0% vs normal; last close ₹1,123.50, -8.5% from the pivot — since fallen below the base's last low (another base of the same kind, from 2025-11-28, broke out the same day) | no | clear uptrend, base length, second bottom, shakeout, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
