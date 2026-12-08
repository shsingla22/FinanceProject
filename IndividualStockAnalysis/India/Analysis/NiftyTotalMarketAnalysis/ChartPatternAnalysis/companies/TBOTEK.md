# TBOTEK — TBO Tek Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹1,590.00 is 4.7% above the last close ₹1,519.00.** Does not qualify — fails depth, vs market, rounded, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/TBOTEK.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -9.8%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,519.00 | ₹1,772.50 | ₹1,004.20 | 14.3% | ₹1,556.40 | ₹1,534.45 | 176,932 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,634.90 | 2026-11-13 | ₹1,634.90 |
| cup low −11% ₹1,461.50 | 2026-11-27 | ₹1,461.50 |
| Pivot | 2026-12-01 | ₹1,590.00 |
| Last close | 2026-12-07 | ₹1,519.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.8% under the year's high ₹1,772.50 (2026-10-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.8% from ₹1,004.20 (2026-03-23) to ₹1,634.90 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 8.4%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 112.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.6% from the left peak ₹1,634.90 (2026-11-13) to the low ₹1,461.50 (2026-11-27) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.6% against the Nifty 500's 1.4% over the same weeks: 7.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹1,519.30) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-13 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,495.10 on 2026-12-04, 1.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 22.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,495.10 against the base's midpoint ₹1,548.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,495.10 against the 10-week average ₹1,571.65 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.0% from the pivot ₹1,590.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,590.00 is 2.7% below the left peak ₹1,634.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-07 | Right side of the W forming for 42 sessions; pivot ₹1,634.90 is 7.6% above the last close ₹1,519.00 | no | vs market, base length |
| Flat base | 2026-08-31 | Flat base forming for 67 sessions; pivot ₹1,772.50 is 16.7% above the last close ₹1,519.00 | no | clear uptrend, flat depth, sideways |
| Base on top of base | 2026-08-03 | Breakout on 2026-08-17 over the pivot ₹1,685.00 on volume -23.4% vs normal; last close ₹1,519.00, -9.9% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, breakout volume |
| Base on top of base | 2026-07-02 | Breakout on 2026-08-03 over the pivot ₹1,569.00 on volume +294.5% vs normal; last close ₹1,519.00, -3.2% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-02-11 | Breakout on 2026-07-01 over the pivot ₹1,503.90 on volume +136.5% vs normal; last close ₹1,519.00, +1.0% from the pivot | no | vs market |
| Base on top of base | 2026-06-15 | Breakout on 2026-07-01 over the pivot ₹1,503.90 on volume +136.5% vs normal; last close ₹1,519.00, +1.0% from the pivot | no | clear uptrend, second length, market new lows |
| Flat base | 2026-04-17 | Breakout on 2026-06-12 over the pivot ₹1,315.00 on volume +68.6% vs normal; last close ₹1,519.00, +15.5% from the pivot | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
