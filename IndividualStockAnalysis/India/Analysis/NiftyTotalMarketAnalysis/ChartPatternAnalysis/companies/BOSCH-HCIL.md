# BOSCH-HCIL — BOSCH HOME COMFRT IND LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹1,821.00 is 7.7% above the last close ₹1,690.60.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/BOSCH-HCIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 841). It ranks 841 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +4.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,690.60 | ₹2,037.00 | ₹1,021.30 | 17.0% | ₹1,754.95 | ₹1,608.83 | 44,353 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,037.00 | 2026-10-08 | ₹2,037.00 |
| cup low −22% ₹1,585.00 | 2026-10-26 | ₹1,585.00 |
| Pivot | 2026-11-23 | ₹1,821.00 |
| Last close | 2026-12-07 | ₹1,690.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 99.5% from ₹1,021.30 (2026-03-30) to ₹2,037.00 (2026-10-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 6.3%, 6.1%, 6.9%, 8.0%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 102.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.2% from the left peak ₹2,037.00 (2026-10-08) to the low ₹1,585.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.2% against the Nifty 500's 3.8% over the same weeks: 5.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹1,735.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-08 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,649.50 on 2026-11-30, 3.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 24.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,649.50 against the base's midpoint ₹1,811.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,649.50 against the 10-week average ₹1,778.83 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.4% from the pivot ₹1,821.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,821.00 is 10.6% below the left peak ₹2,037.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-07 | Breakout on 2026-09-29 over the pivot ₹1,891.30 on volume +262.3% vs normal; last close ₹1,690.60, -10.6% from the pivot | no | flat length |
| Base on top of base | 2026-08-20 | Breakout on 2026-09-04 over the pivot ₹1,808.90 on volume +29.1% vs normal; last close ₹1,690.60, -6.5% from the pivot | no | clear uptrend, short advance, second length, market new lows, breakout volume |
| Saucer with handle | 2025-08-08 | Breakout on 2026-08-19 over the pivot ₹1,745.00 on volume -30.3% vs normal; last close ₹1,690.60, -3.1% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, rounded, vs market, no wedge, breakout volume |
| Double bottom | 2026-05-12 | Breakout on 2026-08-05 over the pivot ₹1,440.00 on volume +118.4% vs normal; last close ₹1,690.60, +17.4% from the pivot | no | clear uptrend, vs market, second bottom |
| Base on top of base | 2026-04-28 | Breakout on 2026-08-05 over the pivot ₹1,499.00 on volume +118.4% vs normal; last close ₹1,690.60, +12.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows |
| Cup with handle | 2026-02-11 | Breakout on 2026-04-23 over the pivot ₹1,395.00 on volume -20.7% vs normal; last close ₹1,690.60, +21.2% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, shakeout, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
