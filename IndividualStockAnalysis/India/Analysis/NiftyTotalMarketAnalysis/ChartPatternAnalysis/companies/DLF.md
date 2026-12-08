# DLF — DLF Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-10-29 over the pivot ₹685.85 on volume -4.5% vs normal; last close ₹786.00, +14.6% from the pivot.** Does not qualify — fails clear uptrend, depth, rounded, upper half, above 10wk, breakout volume.

![weekly chart with the general market](../charts/DLF.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +10.3%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹786.00 | ₹816.00 | ₹489.40 | 3.7% | ₹735.23 | ₹675.04 | 3,265,043 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹692.00 | 2026-07-10 | ₹692.00 |
| cup low −12% ₹611.50 | 2026-09-16 | ₹611.50 |
| Pivot | 2026-10-19 | ₹685.85 |
| Breakout | 2026-10-29 | ₹694.35 |
| Last close | 2026-12-07 | ₹786.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.2% under the year's high ₹856.45 (2025-07-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.4% from ₹489.40 (2026-04-02) to ₹692.00 (2026-07-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 5.8%, 4.5%, 6.5%, 5.6%, 5.8%, 7.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 61.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.6% from the left peak ₹692.00 (2026-07-10) to the low ₹611.50 (2026-09-16) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.6% against the Nifty 500's 5.6% over the same weeks: 2.1x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 11 weekly closes (0.0%) in its lower third (≤ ₹638.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.6 months, 2026-07-10 to 2026-10-29 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-10-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹647.60 on 2026-10-23, 1.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 61.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹647.60 against the base's midpoint ₹651.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹647.60 against the 10-week average ₹665.06 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.6% from the pivot ₹685.85 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹685.85 is 0.9% below the left peak ₹692.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -4.5% against the 50-day average on 2026-10-29 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹694.35, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-10 | Breakout on 2026-10-29 over the pivot ₹685.85 on volume -4.5% vs normal; last close ₹786.00, +14.6% from the pivot | no | clear uptrend, depth, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-07-10 | Breakout on 2026-10-29 over the pivot ₹692.00 on volume -4.5% vs normal; last close ₹786.00, +13.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-16 over the pivot ₹620.30 on volume +33.8% vs normal; last close ₹786.00, +26.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume |
| Ascending base | 2026-03-18 | Breakout on 2026-06-16 over the pivot ₹620.00 on volume +33.8% vs normal; last close ₹786.00, +26.8% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, breakout volume |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹607.90 on volume +157.3% vs normal; last close ₹786.00, +29.3% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹607.90 on volume +157.3% vs normal; last close ₹786.00, +29.3% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-07 over the pivot ₹614.80 on volume -28.2% vs normal; last close ₹786.00, +27.8% from the pivot | no | clear uptrend, prior uptrend, upper half, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
