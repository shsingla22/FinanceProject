# CEATLTD — Ceat Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹3,707.00 is 5.7% above the last close ₹3,506.60.** Does not qualify — fails clear uptrend, prior uptrend, rounded.

![weekly chart with the general market](../charts/CEATLTD.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -8.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,506.60 | ₹4,128.30 | ₹3,012.60 | 15.1% | ₹3,381.69 | ₹3,432.03 | 85,445 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹3,824.80 | 2026-08-11 | ₹3,824.80 |
| cup low −21% ₹3,012.60 | 2026-10-23 | ₹3,012.60 |
| Pivot | 2026-11-25 | ₹3,707.00 |
| Last close | 2026-12-07 | ₹3,506.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.8% under the year's high ₹4,438.00 (2025-10-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.5% from ₹3,000.50 (2025-08-26) to ₹3,824.80 (2026-08-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 14.1%, 4.3%, 3.6%, 6.6%, 5.9%, 2.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 43.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.2% from the left peak ₹3,824.80 (2026-08-11) to the low ₹3,012.60 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.2% against the Nifty 500's 9.5% over the same weeks: 2.2x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 13 weekly closes (30.8%) in its lower third (≤ ₹3,283.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2026-08-11 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,445.00 on 2026-12-07, 1.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 68.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,445.00 against the base's midpoint ₹3,418.70 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,445.00 against the 10-week average ₹3,381.69 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.1% from the pivot ₹3,707.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,707.00 is 3.1% below the left peak ₹3,824.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-10 | Right side of the W forming for 103 sessions; pivot ₹3,707.00 is 5.7% above the last close ₹3,506.60 | no | clear uptrend, vs market, upper half |
| Base on top of base | 2026-11-05 | Second base forming for 22 sessions; pivot ₹3,707.00 is 5.7% above the last close ₹3,506.60 | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-08-11 | Breakout on 2026-11-05 over the pivot ₹3,432.90 on volume +173.3% vs normal; last close ₹3,506.60, +2.1% from the pivot | no | clear uptrend, prior uptrend, second bottom |
| Double bottom | 2025-10-23 | Breakout on 2026-02-09 over the pivot ₹3,995.00 on volume +129.9% vs normal; last close ₹3,506.60, -12.2% from the pivot | no | vs market, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
