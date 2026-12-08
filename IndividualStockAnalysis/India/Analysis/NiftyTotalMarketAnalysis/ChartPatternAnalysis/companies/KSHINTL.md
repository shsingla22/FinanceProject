# KSHINTL — KSH INTERNATIONAL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-04 over the pivot ₹1,097.00 on volume +3845.9% vs normal; last close ₹1,126.10, +2.7% from the pivot (another base of the same kind, from 2026-11-05, broke out the same day).** Does not qualify — fails vs market, rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/KSHINTL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 703). Its size segment is the Nifty Microcap 250. Over the last year: the stock +217.2%, Nifty 500 +1.4%, Nifty Microcap 250 +10.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,126.10 | ₹1,198.00 | ₹330.00 | 6.0% | ₹1,005.52 | ₹949.72 | 498,248 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,198.00 | 2026-09-09 | ₹1,198.00 |
| cup low −29% ₹850.00 | 2026-10-23 | ₹850.00 |
| Pivot | 2026-11-05 | ₹1,097.00 |
| Breakout | 2026-12-04 | ₹1,107.90 |
| Last close | 2026-12-07 | ₹1,126.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 263.0% from ₹330.00 (2026-02-01) to ₹1,198.00 (2026-09-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 6.3%; the stock's usual weekly range 10.6%); ranges 17.5%, 10.6%, 9.1%, 6.2%, 16.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 53.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.0% from the left peak ₹1,198.00 (2026-09-09) to the low ₹850.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.0% against the Nifty 500's 6.7% over the same weeks: 4.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 9 weekly closes (33.3%) in its lower third (≤ ₹966.00) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.8 months, 2026-09-09 to 2026-12-04 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹970.00 on 2026-11-09, 1.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 41.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹970.00 against the base's midpoint ₹1,024.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹970.00 against the 10-week average ₹1,003.81 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.6% from the pivot ₹1,097.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,097.00 is 8.4% below the left peak ₹1,198.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +3845.9% against the 50-day average on 2026-12-04 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,107.90, +1.0% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-05 | Breakout on 2026-12-04 over the pivot ₹1,091.80 on volume +3845.9% vs normal; last close ₹1,126.10, +3.1% from the pivot | no | depth, vs market, base length |
| Flat base | 2026-11-05 | Breakout on 2026-12-04 over the pivot ₹1,097.00 on volume +3845.9% vs normal; last close ₹1,126.10, +2.7% from the pivot | no | flat length |
| Base on top of base | 2026-08-11 | Breakout on 2026-09-04 over the pivot ₹1,059.90 on volume +56.0% vs normal; last close ₹1,126.10, +6.2% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows |
| Cup with handle | 2026-06-16 | Breakout on 2026-08-11 over the pivot ₹930.00 on volume +803.5% vs normal; last close ₹1,126.10, +21.1% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Base on top of base | 2026-05-27 | Breakout on 2026-08-11 over the pivot ₹930.00 on volume +803.5% vs normal; last close ₹1,126.10, +21.1% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows |
| High tight flag | 2026-04-29 | Breakout on 2026-05-22 over the pivot ₹701.95 on volume +58.1% vs normal; last close ₹1,126.10, +60.4% from the pivot (the same base also meets the flat base rules) | no | flag volume |
| Cup with handle | 2026-04-29 | Breakout on 2026-05-21 over the pivot ₹679.00 on volume +38.9% vs normal; last close ₹1,126.10, +65.8% from the pivot | no | vs market, rounded, base length, upper half, breakout volume |
| Flat base | 2026-01-06 | Breakout on 2026-03-11 over the pivot ₹403.70 on volume +112.6% vs normal; last close ₹1,126.10, +178.9% from the pivot | no | flat depth |
| Cup with handle | 2026-01-06 | Breakout on 2026-03-10 over the pivot ₹385.60 on volume +229.5% vs normal; last close ₹1,126.10, +192.0% from the pivot | no | vs market, base length, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
