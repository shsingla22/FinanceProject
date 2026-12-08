# ERIS — Eris Lifesciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 13 sessions; pivot ₹1,381.10 is 4.5% above the last close ₹1,321.70.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half.

![weekly chart with the general market](../charts/ERIS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -16.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,321.70 | ₹1,740.00 | ₹1,069.00 | 24.0% | ₹1,234.57 | ₹1,322.33 | 148,619 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,499.00 | 2026-07-16 | ₹1,499.00 |
| cup low −29% ₹1,069.00 | 2026-10-26 | ₹1,069.00 |
| Pivot | 2026-11-18 | ₹1,381.10 |
| Last close | 2026-12-07 | ₹1,321.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.5% under the year's high ₹1,885.00 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.9% from ₹1,200.00 (2026-04-28) to ₹1,499.00 (2026-07-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 7.6%, 6.1%, 3.4%, 4.9%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 61.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.7% from the left peak ₹1,499.00 (2026-07-16) to the low ₹1,069.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.7% against the Nifty 500's 10.0% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 18 weekly closes (27.8%) in its lower third (≤ ₹1,212.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.7 months, 2026-07-16 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,269.60 on 2026-12-04, 2.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 26.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,269.60 against the base's midpoint ₹1,284.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,269.60 against the 10-week average ₹1,221.38 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.1% from the pivot ₹1,381.10 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,381.10 is 7.9% below the left peak ₹1,499.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-21 | Breakout on 2026-07-16 over the pivot ₹1,488.00 on volume +27.0% vs normal; last close ₹1,321.70, -11.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, breakout volume |
| Cup with handle | 2026-04-16 | Breakout on 2026-05-20 over the pivot ₹1,419.50 on volume +1399.9% vs normal; last close ₹1,321.70, -6.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk |
| Double bottom | 2026-02-12 | Breakout on 2026-05-20 over the pivot ₹1,419.50 on volume +1399.9% vs normal; last close ₹1,321.70, -6.9% from the pivot — since fallen below the base's last low | no | clear uptrend, shakeout, upper half, above 10wk |
| Base on top of base | 2025-11-24 | Breakout on 2025-12-09 over the pivot ₹1,700.00 on volume +4148.0% vs normal; last close ₹1,321.70, -22.3% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
