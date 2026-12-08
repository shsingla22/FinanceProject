# DHOOTTRANS — DHOOT TRANSMISSION LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹1,717.40 is 2.8% above the last close ₹1,670.20.** Does not qualify — fails depth, vs market, rounded, base length, upper half.

![weekly chart with the general market](../charts/DHOOTTRANS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 271). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +40.7%, Nifty 500 +2.9%, Nifty Smallcap 250 -1.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,670.20 | ₹1,735.30 | ₹1,131.00 | 3.8% | ₹1,567.36 | — | 751,811 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,708.90 | 2026-11-05 | ₹1,708.90 |
| cup low −11% ₹1,516.00 | 2026-11-25 | ₹1,516.00 |
| Pivot | 2026-12-01 | ₹1,717.40 |
| Last close | 2026-12-07 | ₹1,670.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 55 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 55 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 3 (range ≤ 8.8%; the stock's usual weekly range 14.7%); ranges 6.7%, 6.1%, 5.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 66.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.3% from the left peak ₹1,708.90 (2026-11-05) to the low ₹1,516.00 (2026-11-25) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.3% against the Nifty 500's 1.4% over the same weeks: 8.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 4 weekly closes (0.0%) in its lower third (≤ ₹1,580.30) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-05 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,603.00 on 2026-12-07, 3.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 30.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,603.00 against the base's midpoint ₹1,612.45 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,603.00 against the 10-week average ₹1,567.36 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.7% from the pivot ₹1,717.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,717.40 is -0.5% ABOVE the left peak ₹1,708.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-15 | Right side of the W forming for 57 sessions; pivot ₹1,685.00 is 0.9% above the last close ₹1,670.20 | no | vs market, base length |
| Double bottom | 2026-11-05 | Right side of the W forming for 22 sessions; pivot ₹1,706.50 is 2.2% above the last close ₹1,670.20 | no | depth, vs market, base length |
| Flat base | 2026-11-05 | Flat base forming for 22 sessions; pivot ₹1,717.40 is 2.8% above the last close ₹1,670.20 | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
