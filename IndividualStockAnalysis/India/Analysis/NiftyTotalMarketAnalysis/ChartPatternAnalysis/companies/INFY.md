# INFY — Infosys Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-07 over the pivot ₹1,198.80 on volume +17.8% vs normal; last close ₹1,221.90, +1.9% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, upper half, above 10wk, no wedge, breakout volume.

![weekly chart with the general market](../charts/INFY.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -21.9%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,221.90 | ₹1,728.00 | ₹980.40 | 29.3% | ₹1,147.90 | ₹1,115.57 | 13,785,484 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,195.00 | 2026-08-10 | ₹1,195.00 |
| cup low −18% ₹980.40 | 2026-09-29 | ₹980.40 |
| Pivot | 2026-11-06 | ₹1,198.80 |
| Breakout | 2026-12-07 | ₹1,221.90 |
| Last close | 2026-12-07 | ₹1,221.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.8% under the year's high ₹1,728.00 (2026-02-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.6% from ₹982.40 (2026-07-01) to ₹1,195.00 (2026-08-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 6.9%, 7.3%, 3.1%, 8.0%, 7.4%, 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 68.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-10-30); 1 such down week(s) (2026-10-23) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.0% from the left peak ₹1,195.00 (2026-08-10) to the low ₹980.40 (2026-09-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.0% against the Nifty 500's 6.9% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 10 weekly closes (50.0%) in its lower third (≤ ₹1,051.93) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2026-08-10 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,072.60 on 2026-11-19, 5.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 8.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,072.60 against the base's midpoint ₹1,087.70 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,072.60 against the 10-week average ₹1,101.50 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.5% from the pivot ₹1,198.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,198.80 is -0.3% ABOVE the left peak ₹1,195.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +17.8% against the 50-day average on 2026-12-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,221.90, +1.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-06 | Breakout on 2026-12-07 over the pivot ₹1,194.70 on volume +17.8% vs normal; last close ₹1,221.90, +2.3% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, breakout volume |
| Double bottom | 2026-06-02 | Breakout on 2026-12-07 over the pivot ₹1,198.80 on volume +17.8% vs normal; last close ₹1,221.90, +1.9% from the pivot | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, no wedge, breakout volume |
| Base on top of base | 2026-10-21 | Breakout on 2026-12-07 over the pivot ₹1,198.80 on volume +17.8% vs normal; last close ₹1,221.90, +1.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume |
| Double bottom | 2026-08-10 | Breakout on 2026-10-13 over the pivot ₹1,052.30 on volume +184.0% vs normal; last close ₹1,221.90, +16.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge |
| Base on top of base | 2025-06-17 | Breakout on 2025-12-22 over the pivot ₹1,654.90 on volume +168.0% vs normal; last close ₹1,221.90, -26.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows |
| Cup with handle | 2025-07-02 | Breakout on 2025-12-19 over the pivot ₹1,631.80 on volume +55.1% vs normal; last close ₹1,221.90, -25.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, shakeout |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
