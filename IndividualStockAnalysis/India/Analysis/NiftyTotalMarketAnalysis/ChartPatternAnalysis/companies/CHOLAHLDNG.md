# CHOLAHLDNG — Cholamandalam Financial Holdings Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹1,427.10 is 1.8% above the last close ₹1,401.60.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk.

![weekly chart with the general market](../charts/CHOLAHLDNG.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -26.0%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,401.60 | ₹1,978.90 | ₹1,236.70 | 29.2% | ₹1,388.08 | ₹1,494.67 | 199,927 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,512.90 | 2026-11-06 | ₹1,512.90 |
| cup low −12% ₹1,329.20 | 2026-11-25 | ₹1,329.20 |
| Pivot | 2026-11-27 | ₹1,427.10 |
| Last close | 2026-12-07 | ₹1,401.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.7% under the year's high ₹2,064.00 (2025-11-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 22.3% from ₹1,236.70 (2026-10-26) to ₹1,512.90 (2026-11-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 7.2%, 4.2%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 96.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.1% from the left peak ₹1,512.90 (2026-11-06) to the low ₹1,329.20 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.1% against the Nifty 500's 1.4% over the same weeks: 8.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹1,390.43) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-11-06 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-11-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,361.40 on 2026-12-04, -0.0% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 46.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,361.40 against the base's midpoint ₹1,421.05 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,361.40 against the 10-week average ₹1,384.88 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.6% from the pivot ₹1,427.10 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,427.10 is 5.7% below the left peak ₹1,512.90 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-12-10 | Right side of the W forming for 245 sessions; pivot ₹1,809.90 is 29.1% above the last close ₹1,401.60 | no | clear uptrend, base length, second bottom |
| Double bottom | 2026-11-06 | Right side of the W forming for 21 sessions; pivot ₹1,427.10 is 1.8% above the last close ₹1,401.60 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk |
| Flat base | 2026-11-06 | Flat base forming for 21 sessions; pivot ₹1,512.90 is 7.9% above the last close ₹1,401.60 | no | clear uptrend, prior uptrend, flat length |
| Flat base | 2026-04-08 | Breakout on 2026-05-08 over the pivot ₹1,769.20 on volume +2.0% vs normal; last close ₹1,401.60, -20.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume |
| Double bottom | 2025-11-06 | Breakout on 2025-12-09 over the pivot ₹1,932.70 on volume -21.9% vs normal; last close ₹1,401.60, -27.5% from the pivot — since fallen below the base's last low | no | vs market, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
