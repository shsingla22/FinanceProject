# HIRECT — HIRECT LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-15 over the pivot ₹1,184.00 on volume +504.2% vs normal; last close ₹843.50, -28.8% from the pivot — since fallen below the base's last low.** Does not qualify — fails vs market, base length, second bottom, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/HIRECT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 907). It ranks 907 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +12.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹843.50 | ₹1,399.00 | ₹565.20 | 39.7% | ₹937.38 | ₹1,104.69 | 54,523 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,212.10 | 2026-05-29 | ₹1,212.10 |
| 1st bottom | 2026-06-11 | ₹1,043.20 |
| middle of the W | 2026-06-18 | ₹1,209.90 |
| 2nd bottom +2.6% | 2026-06-29 | ₹1,070.50 |
| Pivot | 2026-07-01 | ₹1,184.00 |
| Breakout | 2026-07-15 | ₹1,273.60 |
| Last close | 2026-12-07 | ₹843.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 133.1% from ₹519.98 (2025-05-22) to ₹1,212.10 (2026-05-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 6.0%; the stock's usual weekly range 10.0%); ranges 10.4%, 11.3%, 29.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 58.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.9% from the peak ₹1,212.10 (2026-05-29) to the low ₹1,043.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.9% against the Nifty 500's 2.4% over the same weeks: 5.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.5 months, 2026-05-29 to 2026-07-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,070.50 (2026-06-29) is +2.6% against the first ₹1,043.20 (2026-06-11) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,209.90 (2026-06-18) is 0.2% below the peak ₹1,212.10 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹1,184.00 (2026-07-01) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-07-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,001.00 on 2026-07-08, 6.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 27.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,001.00 against the base's midpoint ₹1,127.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,001.00 against the 10-week average ₹1,060.89 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 15.5% from the pivot ₹1,184.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +504.2% against the 50-day average on 2026-07-15 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,273.60, +7.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-27 | Breakout on 2026-07-15 over the pivot ₹1,212.10 on volume +504.2% vs normal; last close ₹843.50, -30.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Flat base | 2026-04-27 | Breakout on 2026-05-19 over the pivot ₹989.00 on volume +537.7% vs normal; last close ₹843.50, -14.7% from the pivot | no | clear uptrend, flat length, flat depth |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-10 over the pivot ₹815.00 on volume +1403.9% vs normal; last close ₹843.50, +3.5% from the pivot | no | clear uptrend, on top, second length |
| Cup with handle | 2026-02-11 | Breakout on 2026-03-12 over the pivot ₹740.95 on volume +35.4% vs normal; last close ₹843.50, +13.8% from the pivot (another base of the same kind, from 2025-12-26, broke out the same day) | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Double bottom | 2026-02-11 | Breakout on 2026-03-12 over the pivot ₹740.95 on volume +35.4% vs normal; last close ₹843.50, +13.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Flat base | 2026-02-11 | Breakout on 2026-03-12 over the pivot ₹754.00 on volume +35.4% vs normal; last close ₹843.50, +11.9% from the pivot | no | clear uptrend, flat length, flat depth, breakout volume |
| Ascending base | 2026-02-01 | Breakout on 2026-03-12 over the pivot ₹740.95 on volume +35.4% vs normal; last close ₹843.50, +13.8% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
