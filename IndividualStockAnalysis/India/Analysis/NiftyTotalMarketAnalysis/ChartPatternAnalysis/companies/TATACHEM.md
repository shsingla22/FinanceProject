# TATACHEM — Tata Chemicals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹735.00 is 5.9% above the last close ₹693.85.** Does not qualify — fails clear uptrend, vs market, base length, upper half, no wedge, handle drop.

![weekly chart with the general market](../charts/TATACHEM.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -12.8%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹693.85 | ₹854.85 | ₹570.05 | 18.8% | ₹631.38 | ₹668.10 | 2,322,869 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹832.00 | 2026-09-17 | ₹832.00 |
| cup low −31% ₹570.05 | 2026-10-23 | ₹570.05 |
| Pivot | 2026-12-01 | ₹735.00 |
| Last close | 2026-12-07 | ₹693.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.0% under the year's high ₹1,026.65 (2025-09-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.4% from ₹580.30 (2026-03-30) to ₹832.00 (2026-09-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 12.6%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 15.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 31.5% from the left peak ₹832.00 (2026-09-17) to the low ₹570.05 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 31.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.5% against the Nifty 500's 6.6% over the same weeks: 4.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 9 of the cup's 12 weekly closes (75.0%) in its lower third (≤ ₹657.37) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-09-17 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹645.85 on 2026-12-04, 1.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 45.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹645.85 against the base's midpoint ₹701.02 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹645.85 against the 10-week average ₹622.77 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.1% from the pivot ₹735.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹735.00 is 11.7% below the left peak ₹832.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-19 | Breakout on 2026-11-17 over the pivot ₹647.05 on volume +433.8% vs normal; last close ₹693.85, +7.2% from the pivot | no | clear uptrend, prior uptrend, flat length |
| Double bottom | 2026-06-25 | Breakout on 2026-09-15 over the pivot ₹674.80 on volume +216.8% vs normal; last close ₹693.85, +2.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk |
| Flat base | 2026-08-12 | Breakout on 2026-09-15 over the pivot ₹708.90 on volume +216.8% vs normal; last close ₹693.85, -2.1% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
