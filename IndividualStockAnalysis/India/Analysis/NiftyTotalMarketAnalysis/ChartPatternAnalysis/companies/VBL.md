# VBL — Varun Beverages Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹443.40 is 1.8% above the last close ₹435.40.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/VBL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -10.1%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹435.40 | ₹555.80 | ₹381.00 | 21.7% | ₹424.71 | ₹452.71 | 5,220,585 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹444.35 | 2026-10-15 | ₹444.35 |
| cup low −13% ₹385.80 | 2026-10-23 | ₹385.80 |
| Pivot | 2026-11-11 | ₹443.40 |
| Last close | 2026-12-07 | ₹435.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.1% under the year's high ₹555.80 (2026-06-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.6% from ₹381.00 (2026-03-23) to ₹444.35 (2026-10-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 10.8%, 3.3%, 5.8%, 4.0%, 4.6%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 77.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.2% from the left peak ₹444.35 (2026-10-15) to the low ₹385.80 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.2% against the Nifty 500's 3.8% over the same weeks: 3.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹405.32) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2026-10-15 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹415.05 on 2026-11-19, 3.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 53.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹415.05 against the base's midpoint ₹415.08 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹415.05 against the 10-week average ₹422.89 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.4% from the pivot ₹443.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹443.40 is 0.2% below the left peak ₹444.35 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-26 | Flat base forming for 70 sessions; pivot ₹447.90 is 2.9% above the last close ₹435.40 | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-04-27 | Breakout on 2026-05-22 over the pivot ₹534.70 on volume +169.2% vs normal; last close ₹435.40, -18.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-02-18 | Breakout on 2026-04-17 over the pivot ₹466.00 on volume +108.7% vs normal; last close ₹435.40, -6.6% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways |
| Base on top of base | 2025-11-28 | Breakout on 2026-01-06 over the pivot ₹496.95 on volume +32.6% vs normal; last close ₹435.40, -12.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
