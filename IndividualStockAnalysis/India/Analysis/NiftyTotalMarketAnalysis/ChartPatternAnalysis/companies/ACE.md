# ACE — Action Construction Equipment Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-26 over the pivot ₹1,258.00 on volume +876.4% vs normal; last close ₹1,343.30, +6.8% from the pivot.** Does not qualify — fails vs market, rounded, base length, shakeout, no wedge.

![weekly chart with the general market](../charts/ACE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +37.0%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,343.30 | ₹1,368.00 | ₹745.10 | 1.8% | ₹1,180.87 | ₹1,095.73 | 412,421 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,268.00 | 2026-09-21 | ₹1,268.00 |
| cup low −23% ₹979.20 | 2026-10-26 | ₹979.20 |
| Pivot | 2026-11-13 | ₹1,258.00 |
| Breakout | 2026-11-26 | ₹1,295.00 |
| Last close | 2026-12-07 | ₹1,343.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 70.2% from ₹745.10 (2026-03-30) to ₹1,268.00 (2026-09-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 17.3%, 9.2%, 3.7%, 12.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 80.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.8% from the left peak ₹1,268.00 (2026-09-21) to the low ₹979.20 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.8% against the Nifty 500's 6.6% over the same weeks: 3.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹1,075.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-09-21 to 2026-11-26 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-11-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,156.20 on 2026-11-18, 0.4% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 64.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,156.20 against the base's midpoint ₹1,123.60 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,156.20 against the 10-week average ₹1,150.59 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.1% from the pivot ₹1,258.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,258.00 is 0.8% below the left peak ₹1,268.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +876.4% against the 50-day average on 2026-11-26 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,295.00, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-19 | Breakout on 2026-09-17 over the pivot ₹1,189.00 on volume +40.7% vs normal; last close ₹1,343.30, +13.0% from the pivot | no | depth, vs market, rounded, base length, upper half |
| Base on top of base | 2026-08-18 | Breakout on 2026-09-17 over the pivot ₹1,196.00 on volume +40.7% vs normal; last close ₹1,343.30, +12.3% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend |
| Saucer with handle | 2025-10-21 | Breakout on 2026-08-18 over the pivot ₹1,149.00 on volume +201.3% vs normal; last close ₹1,343.30, +16.9% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, rounded |
| Base on top of base | 2026-06-22 | Breakout on 2026-08-03 over the pivot ₹1,087.50 on volume +59.1% vs normal; last close ₹1,343.30, +23.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2025-10-21 | Breakout on 2026-06-18 over the pivot ₹966.75 on volume +64.9% vs normal; last close ₹1,343.30, +39.0% from the pivot | no | clear uptrend, prior uptrend, base length, middle, shakeout, upper half, above 10wk, no wedge |
| Flat base | 2026-04-22 | Breakout on 2026-06-18 over the pivot ₹966.75 on volume +64.9% vs normal; last close ₹1,343.30, +39.0% from the pivot | no | clear uptrend, prior uptrend |
| Double bottom | 2026-05-08 | Breakout on 2026-06-12 over the pivot ₹926.25 on volume +62.1% vs normal; last close ₹1,343.30, +45.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
