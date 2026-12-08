# CHOLAFIN — Cholamandalam Investment and Finance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹1,902.50 is 10.8% above the last close ₹1,716.80.** Does not qualify — fails vs market, rounded.

![weekly chart with the general market](../charts/CHOLAFIN.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -0.5%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,716.80 | ₹1,952.50 | ₹1,299.40 | 12.1% | ₹1,695.77 | ₹1,726.33 | 1,995,100 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,952.50 | 2026-08-06 | ₹1,952.50 |
| cup low −28% ₹1,415.00 | 2026-10-26 | ₹1,415.00 |
| Pivot | 2026-11-25 | ₹1,902.50 |
| Last close | 2026-12-07 | ₹1,716.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.3% from ₹1,299.40 (2026-04-02) to ₹1,952.50 (2026-08-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 11.4%, 5.8%, 3.0%, 6.1%, 6.0%, 3.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 91.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.5% from the left peak ₹1,952.50 (2026-08-06) to the low ₹1,415.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.5% against the Nifty 500's 9.8% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 14 weekly closes (35.7%) in its lower third (≤ ₹1,594.17) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.0 months, 2026-08-06 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,700.10 on 2026-12-07, 5.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 39.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,700.10 against the base's midpoint ₹1,683.75 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,700.10 against the 10-week average ₹1,695.77 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.6% from the pivot ₹1,902.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,902.50 is 2.6% below the left peak ₹1,952.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-06 | Breakout on 2026-08-03 over the pivot ₹1,875.00 on volume +29.3% vs normal; last close ₹1,716.80, -8.4% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Double bottom | 2026-07-07 | Breakout on 2026-07-31 over the pivot ₹1,828.10 on volume +66.7% vs normal; last close ₹1,716.80, -6.1% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom |
| Flat base | 2026-05-07 | Breakout on 2026-06-24 over the pivot ₹1,742.80 on volume +47.5% vs normal; last close ₹1,716.80, -1.5% from the pivot | no | flat depth |
| Double bottom | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹1,629.90 on volume +111.2% vs normal; last close ₹1,716.80, +5.3% from the pivot | no | vs market, base length |
| Base on top of base | 2025-10-24 | Breakout on 2026-01-06 over the pivot ₹1,789.10 on volume +9.4% vs normal; last close ₹1,716.80, -4.0% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Double bottom | 2025-10-27 | Breakout on 2026-01-02 over the pivot ₹1,759.80 on volume +12.4% vs normal; last close ₹1,716.80, -2.4% from the pivot | no | vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
