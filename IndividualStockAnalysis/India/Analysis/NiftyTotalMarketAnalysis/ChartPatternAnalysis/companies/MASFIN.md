# MASFIN — MAS FINANCIAL SERV LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹276.21 is 12.7% above the last close ₹245.15.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/MASFIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 821). It ranks 821 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -22.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹245.15 | ₹358.85 | ₹238.40 | 31.7% | ₹256.51 | ₹288.24 | 139,412 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹310.20 | 2026-09-01 | ₹310.20 |
| cup low −23% ₹238.40 | 2026-10-26 | ₹238.40 |
| Pivot | 2026-11-05 | ₹276.21 |
| Last close | 2026-12-07 | ₹245.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.6% under the year's high ₹358.85 (2026-05-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.8% from ₹277.35 (2026-03-30) to ₹310.20 (2026-09-01) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 11.9%, 3.9%, 4.8%, 7.7%, 5.7%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 48.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.1% from the left peak ₹310.20 (2026-09-01) to the low ₹238.40 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.1% against the Nifty 500's 8.2% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 10 weekly closes (20.0%) in its lower third (≤ ₹262.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.2 months, 2026-09-01 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹243.40 on 2026-12-07, 5.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 24.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹243.40 against the base's midpoint ₹274.30 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹243.40 against the 10-week average ₹256.51 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.9% from the pivot ₹276.21 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹276.21 is 11.0% below the left peak ₹310.20 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-05 | Right side of the W forming for 22 sessions; pivot ₹264.59 is 7.9% above the last close ₹245.15 (another base of the same kind, from 2026-09-01, forming too) | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom |
| Flat base | 2026-11-05 | Flat base forming for 22 sessions; pivot ₹276.21 is 12.7% above the last close ₹245.15 | no | clear uptrend, prior uptrend, flat length |
| Cup with handle | 2026-05-04 | Breakout on 2026-07-13 over the pivot ₹327.80 on volume -7.7% vs normal; last close ₹245.15, -25.2% from the pivot — since fallen below the base's last low | no | vs market, base length, upper half, above 10wk, breakout volume |
| Cup with handle | 2026-02-23 | Breakout on 2026-04-16 over the pivot ₹317.20 on volume +10.4% vs normal; last close ₹245.15, -22.7% from the pivot — since fallen below the base's last low | no | base length, upper half, above 10wk, breakout volume |
| Cup with handle | 2026-01-07 | Breakout on 2026-02-09 over the pivot ₹331.45 on volume -20.6% vs normal; last close ₹245.15, -26.0% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-01-07 | Breakout on 2026-02-09 over the pivot ₹331.45 on volume -20.6% vs normal; last close ₹245.15, -26.0% from the pivot | no | base length, breakout volume |
| Base on top of base | 2025-11-03 | Breakout on 2026-01-06 over the pivot ₹332.80 on volume +556.6% vs normal; last close ₹245.15, -26.3% from the pivot — since fallen below the base's last low | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
